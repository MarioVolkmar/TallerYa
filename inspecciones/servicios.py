"""Lógica de las inspecciones: agenda en el taller interno, lista adaptada a la ficha, puntajes, cierre y paso al garaje."""
from django.db import transaction
from django.utils import timezone

from . import protocolo as protocolos
from .models import FotoLlegada, Inspeccion, Punto, Resultado, RevisionLegal

SLUG_TALLER = "tallerya-inspecciones"
VALOR = {Resultado.Estado.BIEN: 100, Resultado.Estado.REGULAR: 50, Resultado.Estado.MAL: 0}


def taller_interno():
    """Taller «TallerYa Inspecciones» (oculto del directorio): las citas de inspección salen en su agenda de /mi-negocio/."""
    from talleres.models import Barrio, Taller
    taller = Taller.objects.filter(slug=SLUG_TALLER).first()
    if taller:
        return taller
    barrio = Barrio.objects.filter(ciudad="Medellín").first() or Barrio.objects.create(nombre="El Poblado")
    return Taller.objects.create(nombre="TallerYa Inspecciones", slug=SLUG_TALLER, responsable="Equipo TallerYa",
                                 whatsapp="", direccion="A domicilio", barrio=barrio, activo=False)


def agendar(inspeccion, fecha, hora=None):
    """Crea (o mueve) la cita de la inspección en la agenda del taller interno."""
    from talleres.models import SolicitudCita
    cita = inspeccion.cita
    if cita is None:
        cita = SolicitudCita(taller=taller_interno(), usuario=inspeccion.comprador)
    cita.nombre = (inspeccion.comprador.get_full_name() or inspeccion.comprador.username)[:120]
    cita.telefono = inspeccion.telefono
    cita.moto = f"Inspección: {inspeccion.nombre_moto}"[:80]
    cita.fecha_preferida = fecha
    cita.hora = hora
    cita.detalle = f"{inspeccion.paquete} · {inspeccion.direccion or 'remota'}"[:500]
    cita.estado = SolicitudCita.Estado.CONFIRMADA
    cita.save()
    inspeccion.cita = cita
    inspeccion.estado = Inspeccion.Estado.AGENDADA
    inspeccion.save(update_fields=["cita", "estado", "actualizado"])
    return cita


@transaction.atomic
def preparar(inspeccion):
    """Copia los puntos de la última versión del protocolo que aplican a la ficha (cadena o CVT, disco o tambor…) y crea
    la revisión legal. La remota (sin revisión técnica) lleva solo las secciones marcadas «va en la remota»."""
    if not inspeccion.resultados.exists():
        version = protocolos.vigente()
        filas = protocolos.secciones_para(version, inspeccion.specs(), solo_remota=not inspeccion.paquete.incluye_tecnica)
        ids = {p["id"] for _, _, puntos in filas for p in puntos}
        vivos = set(Punto.objects.filter(pk__in=ids).values_list("pk", flat=True))  # un punto borrado después: sin enlace
        Resultado.objects.bulk_create([
            Resultado(inspeccion=inspeccion, punto_id=p["id"] if p["id"] in vivos else None, seccion=s["nombre"], seccion_orden=n,
                      seccion_descripcion=s["descripcion"], codigo=p["codigo"], peso=p["peso"], critico=p["critico"],
                      texto=p["texto"], ayuda=p["ayuda"], foto_obligatoria=p["foto_obligatoria"], orden=k)
            for n, s, puntos in filas for k, p in enumerate(puntos, start=1)])
        Inspeccion.objects.filter(pk=inspeccion.pk).update(protocolo_version=version.version)
        inspeccion.protocolo_version = version.version
    if inspeccion.paquete.incluye_legal:
        RevisionLegal.objects.get_or_create(inspeccion=inspeccion)
    if inspeccion.estado in (Inspeccion.Estado.PAGADA, Inspeccion.Estado.AGENDADA):
        inspeccion.estado = Inspeccion.Estado.EN_CURSO
        inspeccion.save(update_fields=["estado", "actualizado"])


def puntajes(inspeccion, resultados=None):
    """[{seccion, puntaje}] (0-100 por sección) y el total: promedio ponderado por el peso de cada punto (1, 2 o 3).
    La sección solo agrupa y muestra su subtotal; «No aplica» y lo pendiente no cuentan."""
    grupos = {}
    for r in resultados if resultados is not None else inspeccion.resultados.all():
        if r.estado in VALOR:
            g = grupos.setdefault((r.seccion_orden, r.seccion), [0, 0])
            g[0] += VALOR[r.estado] * r.peso
            g[1] += r.peso
    filas = [{"seccion": nombre, "puntaje": round(suma / peso), "peso": peso}
             for (_, nombre), (suma, peso) in sorted(grupos.items())]
    suma, peso = sum(g[0] for g in grupos.values()), sum(g[1] for g in grupos.values())
    return filas, (round(suma / peso) if peso else None)


def progreso(resultados):
    """Por sección, en orden: {seccion, orden, hechos, total, fotos_faltan, completa} para el formulario de campo."""
    salida = {}
    for r in resultados:
        g = salida.setdefault(r.seccion_orden, {"seccion": r.seccion, "orden": r.seccion_orden, "hechos": 0, "total": 0, "fotos_faltan": 0})
        g["total"] += 1
        g["hechos"] += r.estado != Resultado.Estado.PENDIENTE
        g["fotos_faltan"] += r.falta_foto
    for g in salida.values():
        g["completa"] = g["hechos"] == g["total"] and not g["fotos_faltan"]
    return [salida[k] for k in sorted(salida)]


def fotos_llegada_faltan(inspeccion):
    if not inspeccion.paquete.incluye_tecnica:
        return []
    hay = set(inspeccion.fotos_llegada.values_list("vista", flat=True))
    return [nombre for clave, nombre in FotoLlegada.Vista.choices if clave not in hay]


def faltantes(inspeccion):
    """Lo que impide terminar la inspección (lista de textos; vacía = se puede cerrar)."""
    faltan = []
    resultados = list(inspeccion.resultados.all())
    sin = sum(r.estado == Resultado.Estado.PENDIENTE for r in resultados)
    sin_foto = sum(r.falta_foto for r in resultados)
    if inspeccion.paquete.incluye_tecnica and not resultados:
        faltan.append("La lista de puntos está vacía.")
    if sin:
        faltan.append(f"{sin} punto{'s' if sin > 1 else ''} sin revisar.")
    if sin_foto:
        faltan.append(f"{sin_foto} foto{'s' if sin_foto > 1 else ''} obligatoria{'s' if sin_foto > 1 else ''} sin subir.")
    if inspeccion.paquete.incluye_tecnica:
        llegada = fotos_llegada_faltan(inspeccion)
        if llegada:
            faltan.append(f"Fotos de llegada sin tomar: {', '.join(llegada).lower()}.")
        if not inspeccion.km:
            faltan.append("Falta el kilometraje.")
    if inspeccion.paquete.incluye_legal:
        legal = getattr(inspeccion, "legal", None)
        if not legal or not legal.completa:
            faltan.append("Falta la revisión legal de RUNT y SIMIT con sus capturas.")
    if not inspeccion.conclusion.strip():
        faltan.append("Falta la conclusión.")
    return faltan


def terminar(inspeccion):
    if faltantes(inspeccion):
        raise ValueError("La inspección no está completa.")
    resultados = list(inspeccion.resultados.all())
    filas, total = puntajes(inspeccion, resultados)
    inspeccion.puntajes = [{"seccion": f["seccion"], "puntaje": f["puntaje"]} for f in filas]
    inspeccion.puntaje = total
    inspeccion.criticos_mal = sum(r.critico and r.estado == Resultado.Estado.MAL for r in resultados)
    inspeccion.cerrar()
    inspeccion.save()
    if inspeccion.cita_id:
        from talleres.models import SolicitudCita
        SolicitudCita.objects.filter(pk=inspeccion.cita_id).update(estado=SolicitudCita.Estado.ATENDIDA)
    _sellar_publicacion(inspeccion)
    _avisar(inspeccion, "Tu inspección está lista", "Ya puedes ver el informe y descargar el PDF.")


def _sellar_publicacion(inspeccion):
    """Si el vendedor pidió certificar su publicación de usadas, la enlaza para mostrar sello y puntaje."""
    if not inspeccion.publicacion_id:
        return
    from usadas.models import Publicacion
    Publicacion.objects.filter(pk=inspeccion.publicacion_id, vendedor=inspeccion.comprador).update(inspeccion=inspeccion)


def _avisar(inspeccion, titulo, texto):
    try:
        from notificaciones.servicios import notificar
        notificar(inspeccion.comprador, f"inspeccion-{inspeccion.pk}-{inspeccion.estado}", titulo=titulo, texto=texto, url=inspeccion.get_absolute_url())
    except Exception:  # un aviso que falla no debe tumbar el cierre
        pass


class NoSePuede(Exception):
    pass


@transaction.atomic
def pasar_al_garaje(inspeccion, usuario, max_motos):
    """Tras comprarla, crea la moto en el garaje de quien pidió la inspección con los datos revisados."""
    from garaje.models import Moto
    if inspeccion.comprador_id != usuario.pk or inspeccion.estado != Inspeccion.Estado.TERMINADA:
        raise NoSePuede("Esta inspección no se puede pasar a tu garaje.")
    if inspeccion.moto_garaje_id:
        raise NoSePuede("Esta moto ya está en tu garaje.")
    perfil = getattr(usuario, "motociclista", None)
    if not perfil:
        raise NoSePuede("Tu cuenta necesita un celular de motociclista para usar el garaje.")
    if perfil.motos.count() >= max_motos:
        raise NoSePuede(f"Tu garaje ya tiene {max_motos} motos. Elimina una para agregar esta.")
    km = inspeccion.km or 0
    moto = Moto.objects.create(
        motociclista=perfil, linea=inspeccion.linea,
        linea_otra="" if inspeccion.linea else inspeccion.moto_texto[:80],
        tipo_otra="" if inspeccion.linea else inspeccion.tipo,
        modelo=inspeccion.modelo or timezone.localdate().year, placa=inspeccion.placa[:8],
        km_inicial=km, km_actual=km, dueno_desde=timezone.now())
    inspeccion.moto_garaje = moto
    inspeccion.save(update_fields=["moto_garaje", "actualizado"])
    return moto
