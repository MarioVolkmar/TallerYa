"""«Ver 3D» (solo staff): /garaje/ver-3d/. El visor y Personalizar de la página de la moto para cualquier línea del
catálogo con modelo 3D, sin crear motos. Nada se guarda: no hay URL de guardado y no se toca ninguna Moto."""
from django.conf import settings
from django.http import Http404
from django.shortcuts import render

from consola.permisos import solo_admin

from .colores_fabrica import color_por_defecto, paleta_personalizar
from .models import COLORES_SECUNDARIOS, DISENOS_CALCA, LineaMoto, Moto, TareaMantenimiento
from .motos_publico import _patrones_3d


def _lineas():
    """Las líneas del catálogo con 3D, cada una con `con_textura` (según las listas de moto3d/glb.js)."""
    normales, textura = _patrones_3d(), _patrones_3d("MODELOS_TEXTURA")
    lista = []
    for linea in LineaMoto.objects.select_related("marca").order_by("marca__nombre", "nombre"):
        nombre = str(linea)
        linea.con_textura = any(p.search(nombre) for p in textura)
        linea.con_normal = any(p.search(nombre) for p in normales)
        if linea.con_textura or linea.con_normal:
            lista.append(linea)
    return lista


@solo_admin
def indice(request):
    return render(request, "garaje/ver_3d_indice.html", {"lineas": _lineas()})


@solo_admin
def linea(request, pk):
    lineas = _lineas()
    elegida = next((l for l in lineas if l.pk == pk), None)
    if not elegida:
        raise Http404("Esa línea no tiene modelo 3D")
    nombre, specs = str(elegida), elegida.specs()
    # Como una moto recién registrada: las piezas de su ficha, sin historial, para que Rayos X tenga qué mostrar
    piezas = {t.pieza: {"nombre": t.get_pieza_display(), "estado": "desconocido", "tareas": []}
              for t in TareaMantenimiento.objects.filter(activo=True) if t.aplica_a(specs)}
    # El anterior solo se ofrece si hay dos: glbDeLinea lee ?modelo3d=tripo de la URL de la página
    dos = elegida.con_textura and elegida.con_normal
    return render(request, "garaje/ver_3d.html", {
        "linea": elegida, "lineas": lineas, "dos_modelos": dos,
        "anterior": dos and request.GET.get("modelo3d") == "tripo",
        "datos_3d": {"specs": specs, "color": color_por_defecto(nombre), "piezas": piezas, "linea": nombre, "placa": "",
                     "color_secundario": Moto._meta.get_field("color_secundario").get_default(), "calcas": [],
                     "estilo": {}, "calcas_personalizadas": settings.CALCAS_PERSONALIZADAS},
        "personalizacion": {"colores": paleta_personalizar(nombre), "secundarios": COLORES_SECUNDARIOS,
                            "disenos": DISENOS_CALCA, "url": "", "calcas_personalizadas": settings.CALCAS_PERSONALIZADAS},
    })
