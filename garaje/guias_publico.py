"""Guía pública «mantenimiento por kilometraje» de cada moto (/motos/<moto>/kilometraje/) y los rangos de precio de
Medellín que acompañan las páginas de motos_publico.py.

Los precios son los que publican talleres y mecánicos, siempre agregados (nunca el de uno solo)."""
from django.db.models import Q
from django.shortcuts import redirect, render
from django.http import Http404
from django.urls import reverse
from statistics import median
import re

from consola.ajustes import ajuste
from domicilio.models import PrecioMecanico
from talleres.demo_prueba import DOMINIO_PRUEBA, DOMINIOS_DEMO
from talleres.models import PrecioServicio
from talleres.precios import MINIMO_TALLERES, limite_vencimiento

from . import motos_publico as mp

KM_TOPE = 36000      # hasta dónde llega la tabla
KM_SEGUIDO = 3000    # lo que se repite más seguido va aparte: si no, llenaría todas las filas
MINIMO_TAREAS = 3    # con menos, la guía no aporta nada sobre la página de la moto

# Solo mantenimientos cuyo trabajo corresponde a la categoría de precio (el nombre del servicio, igual en talleres y
# mecánicos). «Mantenimiento general» o «Sistema eléctrico» mezclan trabajos muy distintos: no se muestran.
SERVICIO_DE_TAREA = {
    "aceite": "Cambio de aceite", "pastillas-del": "Frenos", "pastillas-tras": "Frenos", "bandas-del": "Frenos",
    "bandas-tras": "Frenos", "liquido-frenos": "Frenos", "kit-arrastre": "Kit de arrastre",
    "suspension-del": "Suspensión", "suspension-tras": "Suspensión", "llanta-del": "Llantas", "llanta-tras": "Llantas",
}


def rango_cc(cc):
    return ("baja", "hasta 150 cc") if cc <= 150 else ("media", "de 150 a 400 cc") if cc <= 400 else (
        "alta", "de más de 400 cc")


def _de_prueba(prefijo):
    q = Q()
    for dominio in (*DOMINIOS_DEMO, DOMINIO_PRUEBA):
        q |= Q(**{f"{prefijo}__usuario__email__iendswith": dominio})
    return q


def costos(linea, claves):
    """[{servicio, desde, hasta, publican, cilindraje}] para las tareas dadas, en Medellín y para el cilindraje de la
    línea. Exige 3 o más publicaciones vigentes, visibles y de cuentas reales. [] con la sección apagada."""
    servicios = list(dict.fromkeys(SERVICIO_DE_TAREA[c] for c in claves if c in SERVICIO_DE_TAREA))
    if not servicios or not ajuste("precio_tipico"):
        return []
    cil, texto_cil = rango_cc(linea.cilindraje)
    comunes = dict(servicio__nombre__in=servicios, cilindraje__in=["", cil], actualizado__gte=limite_vencimiento())
    fuentes = [("t", PrecioServicio.objects.filter(
        taller__activo=True, taller__mostrar_precios=True, taller__barrio__ciudad="Medellín", **comunes
    ).exclude(_de_prueba("taller")), "taller_id")]
    if ajuste("mecanicos_activo"):
        from domicilio.models import MecanicoDomicilio
        en_medellin = MecanicoDomicilio.objects.publicados().filter(mostrar_precios=True, zonas__ciudad="Medellín")
        fuentes.append(("m", PrecioMecanico.objects.filter(mecanico__in=en_medellin, **comunes)
                        .exclude(_de_prueba("mecanico")), "mecanico_id"))
    # Uno por quien publica: si tiene precio para este cilindraje, ese gana sobre «cualquier cilindraje»
    por_quien = {}
    for tipo, consulta, campo in fuentes:
        for servicio, quien, c, desde, hasta in consulta.order_by("cilindraje").values_list(
                "servicio__nombre", campo, "cilindraje", "desde", "hasta"):
            por_quien.setdefault(servicio, {})[(tipo, quien)] = (desde, hasta)
    salida = []
    for servicio in servicios:
        publicados = por_quien.get(servicio, {})
        if len(publicados) < MINIMO_TALLERES:
            continue
        salida.append({"servicio": servicio, "cilindraje": texto_cil, "publican": len(publicados),
                       "desde": int(round(median(d for d, _ in publicados.values()), -3)),
                       "hasta": int(round(median(h for _, h in publicados.values()), -3))})
    return salida


def tabla_km(tareas):
    """(seguido, hitos, por_tiempo) a partir de las tareas de mp.tareas_de: qué toca en cada kilometraje."""
    seguido = [t for t in tareas if 0 < t["km"] < KM_SEGUIDO]
    resto = [t for t in tareas if t["km"] >= KM_SEGUIDO]
    hitos = {}
    for t in resto:
        for km in range(t["km"], max(KM_TOPE, t["km"]) + 1, t["km"]):
            hitos.setdefault(km, []).append(t)
    return seguido, sorted(hitos.items()), [t for t in tareas if not t["km"]]


def corto(objeto):
    """«el filtro de aire» → «Filtro de aire»: la etiqueta corta de las fichas de la línea de tiempo."""
    o = re.sub(r"^(el|la|los|las)\s+", "", objeto.strip(), flags=re.I)
    return o[:1].upper() + o[1:]


def tiene_guia(tareas):
    return sum(1 for t in tareas if t["km"]) >= MINIMO_TAREAS


def redirigir(request, moto):
    """La guía por kilometraje repetía la página de la moto (29-nov): su dirección lleva allá, a «Mantenimiento»."""
    return redirect(mp._linea(moto).url_publica + "#mantenimiento", permanent=True)


def kilometraje(request, moto):
    """Sin ruta desde el 29-nov (ver redirigir); se conserva por su «Próximo mantenimiento» según los km."""
    linea = mp._linea(moto)
    tareas = mp.tareas_de(linea)
    if not tiene_guia(tareas):
        raise Http404("No tenemos suficientes datos de esta moto")
    nombre = str(linea)
    seguido, hitos, por_tiempo = tabla_km(tareas)
    for t in tareas:
        t["corto"] = corto(t["objeto"])
    # «Cada cuánto»: un renglón por trabajo, de lo más seguido a lo más espaciado; lo que va solo por tiempo al final
    esencial = sorted(tareas, key=lambda t: (not t["km"], t["km"]))
    titulo = f"Mantenimiento por kilometraje: {nombre}"
    desc = mp.resumir(f"{nombre}: qué hacerle según los kilómetros (aceite, frenos, transmisión, válvulas y más), "
                      "qué fallas vigilar y cada cuánto toca cada cosa según el manual.")
    url = request.build_absolute_uri()
    from . import esquemas
    return render(request, "garaje/motos_publico/kilometraje.html", {
        "url_funciona": esquemas.url_moto(linea),
        "rapidos": (5000, 10000, 20000),
        "pasos": [{"km": km, "lista": lista, "sig": hitos[i + 1] if i + 1 < len(hitos) else None}
                  for i, (km, lista) in enumerate(hitos)],
        "linea": linea, "moto": nombre, "seguido": seguido, "hitos": hitos, "esencial": esencial, "km_tope": KM_TOPE, "por_tiempo": por_tiempo, "tareas": tareas,
        "fallas": mp.fallas_de(linea), "despiece": mp._despiece(linea),
        "costos": costos(linea, [t["clave"] for t in tareas]),
        "seo_titulo": f"{titulo} · TallerYa", "seo_desc": desc,
        "ld": mp.json_ld(
            mp.migas(request, [("Motos", reverse("garaje:motos_publicas")), (nombre, linea.url_publica),
                               ("Por kilometraje", None)]),
            {"@type": "Article", "headline": titulo[:110], "description": desc, "inLanguage": "es-CO",
             "url": url.split("?")[0], "about": {"@type": "Vehicle", "name": nombre,
                                                 "brand": {"@type": "Brand", "name": linea.marca.nombre}},
             "publisher": {"@type": "Organization", "name": "TallerYa", "url": request.build_absolute_uri("/")}}),
    })
