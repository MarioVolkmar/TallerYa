"""Plan que aprende: cada cuántos km se hace DE VERDAD cada mantenimiento, según la hoja de vida de motos parecidas.

Criterio (29-nov-2026):
- Solo servicios verificados por un taller o mecánico con PIN (RegistroServicio.verificado ligado a un Mantenimiento del
  plan). Un intervalo es la distancia entre dos servicios verificados seguidos de la MISMA tarea en la MISMA moto.
- Valores raros fuera: menos de KM_MIN o más de KM_MAX km, el mismo día, o más de KM_DIA_MAX km por día entre los dos
  (odómetro mal escrito). Cada moto aporta UN valor (la mediana de los suyos) para que una sola no pese más; luego se
  quitan las motos fuera de las vallas de Tukey (1,5 × rango intercuartílico).
- Grupos: línea + uso de la moto cuando se hizo el servicio (RegistroServicio.perfil_uso) y, aparte, línea con todos los
  usos (TODOS). Un grupo cuenta solo con MIN_CASOS motos distintas de MIN_CASOS dueños distintos o más.
- Ley 1581 (habeas data): solo se guardan cifras agregadas (km redondeados a REDONDEO y número de motos) en IntervaloReal;
  nunca qué motos, dueños, talleres o fechas. La interfaz no muestra nada de otras personas.
- Se calcula con el comando calcular_intervalos_reales (cron diario o POST /tareas/intervalos/), nunca en una visita. La
  lectura va a la caché. Todo detrás del interruptor «plan_aprende» de la consola (apagado por defecto).
- El manual siempre manda (regla del usuario: nada de recomendaciones falsas ni por encima del fabricante): no cambia
  colores ni estados del plan, y el dato real solo se muestra si es MÁS CORTO que el del manual (ver prediccion).
"""
from dataclasses import dataclass
from statistics import median, quantiles

from django.core.cache import cache
from django.db import transaction

MIN_CASOS = 5
KM_MIN, KM_MAX = 100, 60_000
KM_DIA_MAX = 400
REDONDEO = 100
TODOS = "*"
CACHE_VERSION = "intervalo_real:version"
CACHE_SEGUNDOS = 60 * 60  # el comando corre a diario; con Redis la versión invalida en el acto

USOS = {"fines_semana": "fines de semana", "ciudad": "ciudad a diario", "trabajo": "trabajo o domicilios",
        "carretera": "mucha carretera"}


def activo():
    from consola.ajustes import ajuste
    return ajuste("plan_aprende")


# ---------------- Cálculo (solo el comando) ----------------

def _redondear(km):
    return max(REDONDEO, int(round(km / REDONDEO)) * REDONDEO)


def _sin_raros(valores):
    """Quita los valores fuera de las vallas de Tukey. Con menos de 4 no hay cuartiles fiables: se dejan."""
    if len(valores) < 4:
        return valores
    q1, _, q3 = quantiles([v for v, _ in valores], n=4, method="inclusive")
    margen = 1.5 * (q3 - q1)
    return [(v, d) for v, d in valores if q1 - margen <= v <= q3 + margen]


def intervalos_por_grupo():
    """{(linea_id, uso, tarea_id): {moto_id: (dueño_id, [km entre servicios, ...])}} con los intervalos válidos."""
    from .models import Mantenimiento
    filas = (Mantenimiento.objects.filter(registro_hoja__verificado=True, moto__linea__isnull=False)
             .values_list("moto_id", "moto__linea_id", "moto__motociclista_id", "moto__perfil_uso", "tarea_id", "km",
                          "fecha", "registro_hoja__perfil_uso")
             .order_by("moto_id", "tarea_id", "km", "fecha"))
    grupos, previo = {}, None
    for moto, linea, dueno, uso_moto, tarea, km, fecha, uso in filas:
        if previo and previo[0] == moto and previo[1] == tarea:
            dk, dd = km - previo[2], (fecha - previo[3]).days
            if KM_MIN <= dk <= KM_MAX and dd > 0 and dk / dd <= KM_DIA_MAX:
                for clave_uso in {uso or uso_moto or "", TODOS}:
                    grupos.setdefault((linea, clave_uso, tarea), {}).setdefault(moto, (dueno, []))[1].append(dk)
        previo = (moto, tarea, km, fecha)
    return grupos


def resumir(por_moto):
    """(intervalo_km, casos) de un grupo, o None si no llega a MIN_CASOS motos y dueños distintos tras quitar lo raro."""
    valores = _sin_raros([(median(kms), dueno) for dueno, kms in por_moto.values()])
    if len(valores) < MIN_CASOS or len({d for _, d in valores}) < MIN_CASOS:
        return None
    return _redondear(median(v for v, _ in valores)), len(valores)


def recalcular():
    """Rehace la tabla IntervaloReal entera. Devuelve cuántos grupos quedaron con datos suficientes."""
    from .models import IntervaloReal
    nuevos = []
    for (linea, uso, tarea), por_moto in intervalos_por_grupo().items():
        if resultado := resumir(por_moto):
            nuevos.append(IntervaloReal(linea_id=linea, perfil_uso=uso, tarea_id=tarea, intervalo_km=resultado[0],
                                        casos=resultado[1]))
    with transaction.atomic():
        IntervaloReal.objects.all().delete()
        IntervaloReal.objects.bulk_create(nuevos)
    try:
        cache.incr(CACHE_VERSION)
    except ValueError:
        cache.set(CACHE_VERSION, 1, None)
    return len(nuevos)


# ---------------- Lectura (plan y recordatorios) ----------------

def de_linea(linea_id):
    """{(uso, tarea_id): (intervalo_km, casos)} de una línea, desde la caché."""
    clave = f"intervalo_real:{cache.get(CACHE_VERSION, 0)}:{linea_id}"
    datos = cache.get(clave)
    if datos is None:
        from .models import IntervaloReal
        datos = {(u, t): (km, n) for u, t, km, n in IntervaloReal.objects.filter(linea_id=linea_id)
                 .values_list("perfil_uso", "tarea_id", "intervalo_km", "casos")}
        cache.set(clave, datos, CACHE_SEGUNDOS)
    return datos


@dataclass
class Prediccion:
    intervalo_km: int
    casos: int
    mismo_uso: bool             # True: misma línea y uso; False: misma línea, todos los usos
    uso: str = ""
    proximo_km: int | None = None     # odómetro en el que ellas lo suelen hacer (si sabemos cuándo se hizo el último)
    intervalo_manual: int | None = None

    @property
    def quienes(self):
        return f"{self.casos} motos como la tuya" if self.mismo_uso else f"{self.casos} motos de tu misma línea"

    @property
    def cuando(self):
        if self.proximo_km is not None:
            return f"hacia los {_miles(self.proximo_km)} km"
        return f"cada ~{_miles(self.intervalo_km)} km"

    @property
    def texto(self):
        """«7 motos como la tuya suelen hacerlo antes, hacia los 13.200 km.» (siempre antes que el manual)"""
        return f"{self.quienes[:1].upper()}{self.quienes[1:]} suelen hacerlo antes, {self.cuando}."

    @property
    def texto_corto(self):
        """Para los recordatorios: «7 motos como la tuya suelen hacerlo hacia los 13.200 km»."""
        return f"{self.quienes} suelen hacerlo {self.cuando}"

    @property
    def comparacion(self):
        """«El plan del fabricante manda: cada 6.000 km. Ellas lo hacen cada ~3.300 km (uso: ciudad a diario). …»"""
        uso = USOS.get(self.uso) if self.mismo_uso else None
        partes = [f"El plan del fabricante manda: cada {_miles(self.intervalo_manual)} km."]
        if self.proximo_km is not None:
            partes.append(f"Ellas lo hacen cada ~{_miles(self.intervalo_km)} km" + (f" (uso: {uso})." if uso else "."))
        elif uso:
            partes.append(f"Uso: {uso}.")
        partes.append("Datos anónimos de servicios verificados por talleres.")
        return " ".join(partes)


def _miles(n):
    return f"{n:,}".replace(",", ".")


def prediccion(moto, estado, datos):
    """Predicción para una tarea del plan, o None si no hay grupo con datos suficientes.

    Regla del usuario (29-nov): «no podemos caer en recomendaciones falsas o ir por encima de lo que dice el fabricante».
    El manual manda: el dato real solo se muestra si es MÁS CORTO que el intervalo del manual en km (adelanta, nunca
    alarga). Igual o más largo, o sin intervalo del manual en km con qué comparar: nada (queda solo el manual). Vale
    para todas las tareas, así que en frenos, llantas, suspensión/dirección y arrastre nunca sugiere esperar más."""
    manual = estado.tarea.intervalo_km
    if not manual:
        return None
    tarea_id = estado.tarea.pk
    uso = getattr(moto, "perfil_uso", "") or ""
    dato, mismo_uso = (datos.get((uso, tarea_id)), True) if uso else (None, False)
    if not dato:
        dato, mismo_uso = datos.get((TODOS, tarea_id)), False
    if not dato or dato[0] >= manual:
        return None
    km, casos = dato
    proximo = None
    if estado.origen in ("exacto", "aproximado", "supuesto") and estado.km_desde is not None:
        proximo = _redondear(moto.km_actual - estado.km_desde + km)
    return Prediccion(intervalo_km=km, casos=casos, mismo_uso=mismo_uso, uso=uso, proximo_km=proximo,
                      intervalo_manual=manual)


def anotar(plan, moto):
    """Pone t.prediccion en cada tarea del plan (o None). Sin interruptor o sin línea, no consulta nada."""
    for t in plan.tareas:
        t.prediccion = None
    if not getattr(moto, "linea_id", None) or not activo():
        return plan
    datos = de_linea(moto.linea_id)
    if datos:
        for t in plan.tareas:
            t.prediccion = prediccion(moto, t, datos)
    return plan
