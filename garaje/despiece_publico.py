"""Páginas públicas del despiece, para que Google las encuentre: /despiece/, /despiece/<moto>/,
/despiece/<moto>/<sistema>/, /despiece/<moto>/pieza/<pieza>/ y /despiece/<moto>/esquema/<lamina>/ (las láminas
interactivas del esquema pedagógico, ver esquemas.py).

Solo contenido propio de TallerYa: dibujos propios, nombres en español y guías de las piezas. Sin códigos
de repuesto de los catálogos de las marcas (decisión del usuario, 19-nov-2026) ni planos originales.
"""
from itertools import groupby
from types import SimpleNamespace
from urllib.parse import urlsplit

from django.core.cache import cache, caches
from django.http import Http404
from django.shortcuts import render
from django.urls import reverse
from django.utils.text import slugify

from . import esquemas
from .models import Despiece


def despieces():
    """El despiece activo más nuevo de cada línea, ordenado por marca y modelo, con su slug público."""
    por_linea = {}
    from . import diagramas
    con_dibujo = Despiece.objects.filter(activo=True, laminas__diagrama__in=list(diagramas.DIAGRAMAS)).distinct()
    for d in con_dibujo.select_related("linea__marca").order_by("-anio", "-pk"):
        por_linea.setdefault(d.linea_id, d)
    lista = sorted(por_linea.values(), key=lambda d: str(d.linea).lower())
    for d in lista:
        d.slug = slugify(str(d.linea))
        d.url_publica = reverse("garaje:despiece_moto", args=[d.slug])
    return lista


def _por_slug(slug):
    d = next((d for d in despieces() if d.slug == slug), None)
    if d is None:
        raise Http404("No hay despiece de esa moto")
    return d


def _publicable(laminas):
    """Las láminas con dibujo propio, sin códigos ni planos originales; las guías sin repetir por nombre."""
    salida, usados = [], set()
    for lam in laminas:
        if not lam.get("dibujo_propio"):
            continue
        slug = slugify(lam["nombre"]) or f"figura-{lam['figura']}"
        if slug in usados:
            slug = f"{slug}-{lam['figura']}"
        usados.add(slug)
        partes, guias, vistas = [], [], set()
        for p in lam["partes"]:
            # x, y: dónde va el número sobre el dibujo; ancla: el punto de la pieza (fracciones del dibujo)
            ancla = p.get("ancla") or (p.get("x"), p.get("y"))
            partes.append({"ref": p["ref"], "nombre": p["nombre"], "ayuda": p.get("ayuda") or "",
                           "cantidad": p.get("cantidad") or 1, "x": p.get("x"), "y": p.get("y"),
                           "ax": ancla[0], "ay": ancla[1]})
            g = p.get("guia")
            if isinstance(g, dict) and g.get("que_hace") and p["nombre"].lower() not in vistas:
                vistas.add(p["nombre"].lower())
                guias.append({"nombre": p["nombre"], **g})
        salida.append({"slug": slug, "nombre": lam["nombre"], "sistema": lam.get("sistema") or "Otros", "figura": lam["figura"],
                       "codigo": lam.get("codigo", ""),
                       "imagen": lam["imagen"], "partes": partes, "guias": guias})
    return salida


def _clave_laminas(d):
    from .views import _version_codigo_despiece
    return f"despiece_publico3:{d.pk}:{_version_codigo_despiece()}"


def miniatura_lista(d, esquema):
    """La miniatura de un esquema solo si el despiece ya está armado en caché (no lo arma: tarda); si no, None."""
    datos = cache.get(_clave_laminas(d)) if d and esquema else None
    return _miniatura(esquema, datos) if datos else None


def laminas_de(d):
    """Láminas publicables del despiece (en caché: armarlas toma hasta un segundo)."""
    from .views import datos_despiece
    clave = _clave_laminas(d)
    datos = cache.get(clave)
    if datos is None:
        sin_moto = SimpleNamespace(pk=0, km_actual=0, nombre_completo=str(d.linea))
        crudo = datos_despiece(d, SimpleNamespace(moto=sin_moto, tareas=[], piezas=lambda: {}))
        datos = _publicable(crudo["laminas"])
        cache.set(clave, datos, 60 * 60 * 24)
        indexar(d, datos)
    return datos


# Índice de direcciones públicas de cada despiece, para el sitemap: armar un despiece toma de 10 a 30 s, así que el
# sitemap nunca lo hace. Se guarda sin vencimiento y sin la versión del código (una dirección rara vez cambia); lo
# escriben `precalentar_despiece` y la primera visita a cada moto. El prefijo "zz_" lo deja de último en el
# descarte de la caché en base de datos, que borra por orden de clave.
def _clave_indice(pk):
    return f"zz_publico_indice:{pk}"


def indexar(d, laminas):
    caches["despiece"].set(_clave_indice(d.pk),
                           {"laminas": [lam["slug"] for lam in laminas], "piezas": list(piezas_de(laminas)),
                            "minis": _minis(laminas)}, None)


def _minis(laminas, n=6):
    """Hasta n dibujos para la muestra de la página de la moto: primero uno por sistema y luego los que sigan."""
    primeros = list({lam["sistema"]: lam for lam in reversed(laminas)}.values())[::-1]
    elegidos = (primeros + [lam for lam in laminas if lam not in primeros])[:n]
    return [{c: lam[c] for c in ("slug", "nombre", "imagen")} for lam in elegidos]


def muestra(d):
    """Los dibujos de _minis solo si ya están guardados (armar un despiece tarda: aquí nunca se hace); si no, []."""
    datos = cache.get(_clave_laminas(d))
    return _minis(datos) if datos else indices([d]).get(d.pk, {}).get("minis", [])


def indices(lista):
    """{pk: {"laminas": [slug], "piezas": [slug]}} de los despieces ya indexados, en una sola consulta."""
    claves = {_clave_indice(d.pk): d.pk for d in lista}
    return {claves[k]: v for k, v in caches["despiece"].get_many(claves).items()}


def piezas_de(laminas):
    """{slug: pieza} de las que tienen guía: una por nombre, con las láminas donde aparece. Sin la tornillería ni los
    empaques: su página no diría nada propio."""
    from .views import _TORNILLERIA
    salida = {}
    for lam in laminas:
        for g in lam["guias"]:
            slug = slugify(g["nombre"])
            if slug and not _TORNILLERIA.search(g["nombre"]):
                salida.setdefault(slug, {"slug": slug, "nombre": g["nombre"], "guia": g, "laminas": []})
    for lam in laminas:
        for slug in dict.fromkeys(slugify(p["nombre"]) for p in lam["partes"]):
            if slug in salida:
                salida[slug]["laminas"].append(lam)
    return salida


def indice(request):
    lista = despieces()
    marcas = [(marca, list(ds)) for marca, ds in groupby(lista, key=lambda d: d.linea.marca)]
    return render(request, "garaje/despiece_publico/indice.html", {
        "marcas": marcas, "total": len(lista),
        "seo_desc": f"Despiece de {len(lista)} motos populares en Colombia con dibujos propios: qué hace cada pieza, "
                    "señales de falla y cada cuánto revisarla.",
    })



def volver(request, url, texto):
    """El botón «volver» sigue la jerarquía (lámina o conjunto → portada del despiece → página de la moto): lleva al
    padre natural (url, texto). Solo respeta el origen si vienes de otra sección; nunca el referer de una página del
    despiece de la moto, porque si es hija de la actual los dos «volver» se mandan el uno al otro."""
    ref = urlsplit(request.META.get("HTTP_REFERER", ""))
    if ref.netloc == request.get_host():
        nombre = {reverse("garaje:despiece_indice"): "Despiece",
                  reverse("garaje:motos_publicas"): "Todas las motos"}.get(ref.path)
        if ref.path.startswith("/garaje/"):
            nombre = "Mi garaje"
        elif ref.path.startswith("/diagnostico"):
            nombre = "Diagnóstico"
        if nombre:
            return {"url": ref.path + (f"?{ref.query}" if ref.query else ""), "texto": nombre}
    return {"url": url, "texto": texto}


def _solo_esquemas(slug):
    """Una línea sin despiece dibujado pero con láminas del esquema: su página muestra solo esas láminas."""
    linea = esquemas.lineas().get(slug)
    if linea is None:
        raise Http404("No hay despiece de esa moto")
    return SimpleNamespace(pk=None, linea=linea, linea_id=linea.pk, slug=slug,
                           url_publica=reverse("garaje:despiece_moto", args=[slug]))


FAMILIAS = ("Motor", "Transmisión", "Chasis", "Eléctrico", "Otros")
ESQUEMAS_VISIBLES = 3  # por sistema; el resto con «Ver más» al final de cada grupo (paginar.js)


def _familia(sistema):
    if sistema in ("Motor", "Lubricación", "Admisión", "Escape", "Refrigeración"):
        return "Motor"
    if sistema in ("Caja de cambios y clutch", "Kit de arrastre", "Transmisión CVT", "Transmisión final"):
        return "Transmisión"
    if sistema in ("Frenos", "Ruedas", "Suspensión"):
        return "Chasis"
    return "Eléctrico" if sistema == "Eléctrico" else "Otros"


def _miniatura(esquema, laminas):
    """El dibujo del despiece de la misma figura; si el catálogo numera distinto, el que empieza con el mismo
    nombre («freno-delantero», «rueda-trasera»). None si no hay ninguno."""
    inicio = "-".join(esquema["slug"].split("-")[:2])
    lam = (next((l for l in laminas if esquemas.coincide(esquema, l["figura"], l.get("codigo"))), None)
           or next((l for l in laminas if l["slug"].startswith(inicio)), None))
    return lam and lam["imagen"]


def moto(request, moto):
    try:
        d = _por_slug(moto)
        laminas = laminas_de(d)
    except Http404:
        d, laminas = _solo_esquemas(moto), []
    interactivas = esquemas.de_linea(d.linea)
    if not laminas and not interactivas:
        raise Http404("Esta moto aún no tiene dibujos propios")
    # El mosaico va por familia y, dentro de ella, por sistema; el filtro usa solo las familias
    dibujos = sorted(({**l, "familia": _familia(l["sistema"])} for l in laminas),
                     key=lambda l: (FAMILIAS.index(l["familia"]), l["sistema"]))
    familias = list(dict.fromkeys(l["familia"] for l in dibujos))
    grupos_esq = [{"nombre": g["nombre"], "tarjetas": [{**e, "sistema": g["nombre"], "imagen": _miniatura(e, laminas)}
                                                      for e in g["laminas"]]} for g in esquemas.por_sistema(interactivas)]
    from .motos_publico import lineas
    n_esq = f" y {len(interactivas)} esquema{'s' if len(interactivas) != 1 else ''} interactivo{'s' if len(interactivas) != 1 else ''}" if interactivas else ""
    ficha_moto = next((x for x in lineas() if x.pk == d.linea_id), None)
    return render(request, "garaje/despiece_publico/moto.html", {
        "ficha_moto": ficha_moto, "familias": familias,
        "volver": (volver(request, ficha_moto.url_publica, str(d.linea)) if ficha_moto
                   else volver(request, reverse("garaje:despiece_indice"), "Todas las motos")),
        "d": d, "moto": str(d.linea), "dibujos": dibujos, "n_laminas": len(laminas),
        "n_piezas": sum(len(l["partes"]) for l in laminas),
        "grupos_esq": grupos_esq, "esquemas_visibles": ESQUEMAS_VISIBLES,
        "seo_desc": f"Despiece de la {d.linea}: {len(laminas)} dibujos por sistema{n_esq} (motor, frenos, suspensión, "
                    "eléctrico…) con qué hace cada pieza y cuándo revisarla.",
    })


def pieza(request, moto, pieza):
    from .motos_publico import json_ld, lineas, migas, resumir
    d = _por_slug(moto)
    todas = piezas_de(laminas_de(d))
    p = todas.get(pieza)
    if p is None:
        raise Http404("Esa pieza no está en el despiece")
    linea = str(d.linea)
    h1 = f"{p['nombre']} de la {linea}"
    desc = resumir(f"{h1}. {p['guia']['que_hace']}")
    url = request.build_absolute_uri(reverse("garaje:despiece_pieza", args=[d.slug, p["slug"]]))
    vecinas = {}
    for lam in p["laminas"]:
        for g in lam["guias"]:
            s = slugify(g["nombre"])
            if s != p["slug"] and s in todas:
                vecinas[s] = todas[s]
    lamina = next((e for l in p["laminas"] if (e := esquemas.de_figura(d.linea, l.get("figura"), l.get("codigo")))), None)
    return render(request, "garaje/despiece_publico/pieza.html", {
        "url_funciona": esquemas.url_lamina(d.linea, lamina) if lamina else "",
        "d": d, "moto": linea, "p": p, "g": p["guia"], "h1": h1, "vecinas": list(vecinas.values())[:10],
        "imagen": p["laminas"][0] if p["laminas"] else None,
        "ficha_moto": next((x for x in lineas() if x.pk == d.linea_id), None),
        "seo_titulo": f"{h1}: para qué sirve y cuándo revisarla · TallerYa", "seo_desc": desc,
        "ld": json_ld(
            migas(request, [("Despiece", reverse("garaje:despiece_indice")), (linea, d.url_publica), (p["nombre"], None)]),
            {"@type": "Article", "headline": h1[:110], "description": desc, "inLanguage": "es-CO", "url": url,
             "about": {"@type": "Vehicle", "name": linea, "brand": {"@type": "Brand", "name": d.linea.marca.nombre}},
             "publisher": {"@type": "Organization", "name": "TallerYa", "url": request.build_absolute_uri("/")}}),
    })


def sistema(request, moto, sistema):
    d = _por_slug(moto)
    laminas = laminas_de(d)
    i = next((i for i, l in enumerate(laminas) if l["slug"] == sistema), None)
    if i is None:
        raise Http404("Ese sistema no está en el despiece")
    lam = laminas[i]
    con_pagina = piezas_de(laminas)
    from .views import _TORNILLERIA
    guias = {g["nombre"].lower(): {**g, "slug": s if (s := slugify(g["nombre"])) in con_pagina else ""}
             for g in lam["guias"]}
    # Lista compacta: las piezas con nombre propio y, aparte y plegada, la tornillería
    piezas, tornilleria = [], []
    for p in lam["partes"]:
        x = {**p, "guia": guias.get(p["nombre"].lower())}
        if p.get("x") is not None:  # posiciones en % como texto (sin la coma decimal del idioma)
            x["pos"] = {k: f"{p[c] * 100:.1f}" for k, c in (("x", "x"), ("y", "y"), ("ax", "ax"), ("ay", "ay"))}
        (tornilleria if _TORNILLERIA.search(p["nombre"]) else piezas).append(x)
    return render(request, "garaje/despiece_publico/sistema.html", {
        "piezas": piezas, "tornilleria": tornilleria,
        "d": d, "moto": str(d.linea), "esquema": esquemas.de_figura(d.linea, lam.get("figura"), lam.get("codigo")),
        "lam": lam,
        "anterior": laminas[i - 1] if i > 0 else None, "siguiente": laminas[i + 1] if i + 1 < len(laminas) else None,
        "seo_desc": f"{lam['nombre']} de la {d.linea}: dibujo del despiece con sus {len(lam['partes'])} piezas, "
                    "qué hace cada una, señales de falla y cada cuánto revisarla.",
    })


def esquema(request, moto, lamina):
    """Una lámina interactiva del esquema pedagógico con el motor de láminas (armado, desarme, cómo funciona, si
    falla, cuándo y fichas). Los datos son estáticos (garaje/static/garaje/esquemas/): la vista solo arma la página."""
    linea = esquemas.lineas().get(moto)
    todas = esquemas.de_linea(linea) if linea else []
    lam = next((e for e in todas if e["slug"] == lamina), None)
    if lam is None:
        raise Http404("Esa lámina no está publicada")
    from talleres.seo import servicios_con_talleres, slug_servicio
    from .motos_publico import _talleres_falla
    servicios = {slug_servicio(s) for s in servicios_con_talleres()}
    talleres = (reverse("talleres:servicio", args=[lam["servicio"]]) if lam["servicio"] in servicios
                else reverse("talleres:directorio") + f"?marca={linea.marca_id}")
    linea_url = reverse("garaje:despiece_moto", args=[moto])
    # «Talleres» de la ficha abre la misma lista de la ventana de diagnóstico
    sistema = esquemas.por_sistema([lam])[0]["nombre"].split()[0]
    # «Más esquemas»: las mismas tarjetas de la portada, primero las del mismo sistema
    grupos = sorted(esquemas.por_sistema(todas), key=lambda g: all(e["slug"] != lam["slug"] for e in g["laminas"]))
    otros = [{**e, "sistema": g["nombre"]} for g in grupos for e in g["laminas"] if e["slug"] != lam["slug"]]
    try:
        d = _por_slug(moto) if otros else None
    except Http404:
        d = None  # línea con esquemas pero sin despiece dibujado
    # ?ventana=1: la lámina sola (sin menú ni pie), para la ventana del despiece del garaje
    ventana = request.GET.get("ventana") == "1"
    respuesta = render(request, f"garaje/despiece_publico/esquema{'_ventana' if ventana else ''}.html", {
        "linea": linea, "linea_slug": moto, "moto": str(linea), "lam": lam, "linea_url": linea_url, "talleres": talleres,
        "talleres_marca": _talleres_falla(linea, {}, sistema),
        "volver": volver(request, linea_url + "#como-funciona", f"Esquemas de la {linea}"),
        "otros": [{**e, "imagen": miniatura_lista(d, e)} for e in otros[:ESQUEMAS_VISIBLES]],
        "hay_mas": len(otros) > ESQUEMAS_VISIBLES, "d": d or SimpleNamespace(slug=moto),
        # los rótulos de contexto del dibujo enlazan a la lámina de esa pieza, si la moto la tiene
        "laminas_moto": {e["slug"]: reverse("garaje:despiece_esquema", args=[moto, e["slug"]]) for e in todas},
        "seo_desc": f"{lam['titulo']} de la {linea}: dibujo interactivo con armado y desarme paso a paso, cómo "
                    "funciona, qué arrastra cuando falla y cuándo revisar cada pieza.",
    })
    if ventana:  # solo nuestras páginas pueden incrustarla (la CSP pasa a frame-ancestors 'self')
        respuesta["X-Frame-Options"] = "SAMEORIGIN"
        respuesta["X-Robots-Tag"] = "noindex"
    return respuesta
