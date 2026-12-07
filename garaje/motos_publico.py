"""Páginas públicas por moto, para que Google las encuentre: /motos/, /motos/<moto>/, sus fallas frecuentes y
cada cuánto se le hace cada mantenimiento.

Solo sale contenido del catálogo (garaje/fallas_frecuentes/ y garaje/intervalos/): nada de las motos, placas ni
historiales de los usuarios. Del modelo Moto solo se pregunta si quien visita ya tiene esa línea en su garaje.
"""
import json
import os
import re
import time
from itertools import groupby
from pathlib import Path

from django.core.cache import cache, caches
from django.db.models import Avg, F, Q
from django.http import Http404
from django.shortcuts import render
from django.urls import reverse
from django.utils.dateparse import parse_date
from django.utils.safestring import mark_safe
from django.utils.text import Truncator, slugify

from consola.ajustes import ajuste

from . import despiece_publico as dp
from . import fallas, guia_mantenimiento, intervalos
from .models import LineaMoto, Moto, TareaMantenimiento, Tipo

# Cómo lo pregunta la gente en Google: verbo y objeto de cada tarea del plan
_PREGUNTAS = {
    "aceite": ("cambiar", "el aceite"),
    "aceite-caja": ("cambiar", "el aceite de la transmisión"),
    "cadena-lubricar": ("limpiar y lubricar", "la cadena"),
    "kit-arrastre": ("cambiar", "el kit de arrastre"),
    "correa-cvt": ("cambiar", "la correa CVT"),
    "filtro-aire": ("limpiar o cambiar", "el filtro de aire"),
    "bujia": ("revisar o cambiar", "la bujía"),
    "valvulas": ("calibrar", "las válvulas"),
    "pastillas-del": ("revisar", "las pastillas de adelante"),
    "pastillas-tras": ("revisar", "las pastillas de atrás"),
    "bandas-del": ("revisar", "las bandas de adelante"),
    "bandas-tras": ("revisar", "las bandas de atrás"),
    "liquido-frenos": ("cambiar", "el líquido de frenos"),
    "llanta-del": ("revisar o cambiar", "la llanta delantera"),
    "llanta-tras": ("revisar o cambiar", "la llanta trasera"),
    "suspension-del": ("revisar", "la suspensión delantera"),
    "suspension-tras": ("revisar", "los amortiguadores"),
    "refrigerante": ("cambiar", "el refrigerante"),
    "bateria": ("revisar", "la batería"),
}


def json_ld(*bloques):
    """<script> de datos estructurados; «<» va escapado para que ningún texto cierre la etiqueta."""
    return mark_safe("".join(
        '<script type="application/ld+json">%s</script>'
        % json.dumps({"@context": "https://schema.org", **b}, ensure_ascii=False).replace("<", "\\u003c")
        for b in bloques))


def migas(request, pasos):
    """BreadcrumbList; pasos = [(nombre, ruta o None para la página actual)]."""
    items = []
    for i, (nombre, ruta) in enumerate(pasos, 1):
        item = {"@type": "ListItem", "position": i, "name": nombre}
        if ruta:
            item["item"] = request.build_absolute_uri(ruta)
        items.append(item)
    return {"@type": "BreadcrumbList", "itemListElement": items}


def resumir(texto, largo=158):
    return Truncator(" ".join(texto.split())).chars(largo)


def fuente_publica(texto):
    """Del texto de la fuente solo el nombre del manual: lo demás son notas internas de dónde salió la copia."""
    return re.split(r"[(,;]", texto or "")[0].strip()


# Frases de las notas que hablan de dónde salió el dato: en la ficha van dentro de «Fuente ›»
_DE_FUENTE = re.compile(r"Dato prestado|confirma con|^Manual de|^Cifras del manual|^Versión india|^Misma? ")


def _separar_notas(notas):
    frases = re.split(r"(?<=\.)\s+(?=[A-ZÁÉÍÓÚÑ])", notas)
    return {"notas": " ".join(f for f in frases if not _DE_FUENTE.search(f)),
            "notas_fuente": " ".join(f for f in frases if _DE_FUENTE.search(f))}


def tareas_de(linea, tareas=None, plan_general=False):
    """Mantenimientos de la línea. Por defecto solo los que tienen dato propio (guía por kilometraje y sitemap: sin él
    no aportarían nada de la moto). Con plan_general, todo el plan que aplica a la moto: lo que su archivo no trae sale
    con el plazo general, marcado como aproximado."""
    propios = intervalos.de_linea(linea)
    if not propios and not plan_general:
        return []
    if tareas is None:
        tareas = TareaMantenimiento.objects.filter(activo=True).order_by("orden", "pk")
    specs, salida = linea.specs(), []
    for base in tareas:
        dato = propios.get(base.clave)
        if not (dato or plan_general) or base.clave not in _PREGUNTAS or not base.aplica_a(specs):
            continue
        t = intervalos.aplicar(base, linea, propios)
        verbo, objeto = _PREGUNTAS[base.clave]
        notas = getattr(t, "notas_intervalo", "")
        if notas.startswith("Es revisión"):
            verbo = "revisar"
        # Cada medida lleva su marca: del manual, o aproximada (archivo marcado así o medida que el manual no da)
        aproximado = getattr(t, "intervalo_aproximado", True)  # sin dato propio: plan general
        plazo = [{"texto": intervalos.texto(**{campo: valor}),
                  "manual": bool(dato) and dato.get(campo) is not None and not aproximado}
                 for campo, valor in (("km", t.intervalo_km), ("dias", t.intervalo_dias)) if valor]
        if len(plazo) == 2:
            plazo[1]["texto"] = plazo[1]["texto"].lower()
        texto = intervalos.texto(t.intervalo_km, t.intervalo_dias)
        if not texto:
            continue
        versiones = []
        for v in intervalos._leer(intervalos.slug_linea(linea)).get("versiones", []):
            if base.clave in v["tareas"]:
                tv = intervalos.aplicar(base, linea, {base.clave: v["tareas"][base.clave]})
                versiones.append({"nombre": v.get("nombre") or "", "desde": v["desde"], "hasta": v.get("hasta"),
                                  "texto": intervalos.texto(tv.intervalo_km, tv.intervalo_dias)})
        salida.append({
            "clave": base.clave, "nombre": base.nombre, "descripcion": base.descripcion, "verbo": verbo,
            "objeto": objeto, "texto": texto, "km": t.intervalo_km or 0, "plazo": plazo,
            "guia": guia_mantenimiento.GUIA.get(base.clave),
            "especificacion": getattr(t, "especificacion", ""),
            **_separar_notas(notas), "aproximado": aproximado,
            # Insignia «≈ aprox.» de la fila: la cifra principal (la primera) no es del manual
            "fila_aprox": not plazo[0]["manual"],
            "fuente": fuente_publica(getattr(t, "fuente_intervalo", "")), "versiones": versiones,
            "url": reverse("garaje:moto_mantenimiento", args=[slugify(str(linea)), base.clave]),
        })
    return salida


def fallas_de(linea):
    """Fallas que se muestran para la línea, cada una con su nivel (fallas.por_niveles) y su URL; [] si no tiene
    archivo o la sección está apagada."""
    if not (ajuste("fallas_activo") and fallas.de_linea(linea)):
        return []
    slug = slugify(str(linea))
    return [{**f, "gravedad_texto": fallas.GRAVEDADES[f["gravedad"]], "nivel_texto": fallas.NIVELES[f["nivel"]],
             "url": reverse("garaje:moto_falla", args=[slug, f["clave"]])} for f in fallas.por_niveles(linea)["fallas"]]


def _grupos(linea, lista):
    """[{titulo, fallas}] para la página de la moto, un grupo por nivel: el título nunca promete más de lo que su nivel
    permite, y por eso cada tarjeta no lo repite."""
    por_nivel = {n: [f for f in lista if f["nivel"] == n] for n in ("modelo", "motor", "tipo")}
    grupos = []
    if por_nivel["modelo"]:
        grupos.append({"titulo": f"Fallas comunes de la {linea}", "fallas": por_nivel["modelo"]})
    if por_nivel["motor"]:
        nombre = fallas.por_niveles(linea)["familia"]["nombre"]
        grupos.append({"titulo": f"Típicas de motos con este motor ({nombre})", "fallas": por_nivel["motor"]})
    if por_nivel["tipo"]:
        titulo = "Además, comunes en motos de este tipo" if grupos else "Comunes en motos de este tipo"
        grupos.append({"titulo": titulo, "fallas": por_nivel["tipo"]})
    return grupos


def _frase_fallas(lista):
    """El comienzo de la meta descripción, según el nivel de lo que hay."""
    if not lista:
        return ""
    nivel = lista[0]["nivel"]
    if nivel == "modelo":
        n = sum(f["nivel"] == "modelo" for f in lista)
        return f"{n} {'falla que reportan' if n == 1 else 'fallas que reportan'} sus dueños, "
    return "fallas típicas de su motor, " if nivel == "motor" else "fallas comunes en motos de su tipo, "


def lineas():
    """Líneas del catálogo con algo propio que contar, con slug y URL."""
    salida = []
    for linea in LineaMoto.objects.filter(activo=True).select_related("marca"):
        if not (intervalos.de_linea(linea) or (ajuste("fallas_activo") and fallas.de_linea(linea))):
            continue
        linea.slug = slugify(str(linea))
        linea.url_publica = reverse("garaje:moto_publica", args=[linea.slug])
        salida.append(linea)
    return salida


def _linea(slug):
    linea = next((x for x in lineas() if x.slug == slug), None)
    if linea is None:
        raise Http404("No tenemos esa moto")
    return linea


def _despiece(linea):
    return next((d for d in dp.despieces() if d.linea_id == linea.pk), None)


# Nombre corto de cada tipo en el índice, en el orden de los filtros
TIPOS_INDICE = {Tipo.SCOOTER: "Scooter", Tipo.SEMI: "Semiautomática", Tipo.CALLE: "Urbana", Tipo.SPORT: "Deportiva",
                Tipo.ENDURO: "Enduro"}
_VISOR_GLB = Path(__file__).resolve().parent / "static" / "garaje" / "js" / "moto3d" / "glb.js"


def _patrones_3d(lista="MODELOS_TRIPO"):
    """Las líneas con modelo 3D realista según el visor (MODELOS_TRIPO de moto3d/glb.js, la única lista)."""
    bloque = re.search(rf"const {lista} = \{{(.*?)\}};", _VISOR_GLB.read_text(encoding="utf-8"), re.S)
    claves = re.findall(r'(?:"([^"]+)"|(\w+))\s*:\s*"[^"]*\.glb', bloque[1] if bloque else "")
    return [re.compile(a or b, re.I) for a, b in claves]


def _marcar(lista):
    """Pone en cada línea lo que muestra su tarjeta del índice: tipo y qué contenido tiene."""
    con_despiece = {d.linea_id for d in dp.despieces()}
    con_fallas = ajuste("fallas_activo")
    patrones = _patrones_3d()
    for linea in lista:
        linea.tipo_corto = TIPOS_INDICE.get(linea.tipo, linea.get_tipo_display())
        linea.tiene = [texto for texto, si in (
            ("Fallas", con_fallas and fallas.de_linea(linea)),
            ("Despiece", linea.pk in con_despiece),
            ("3D", any(p.search(str(linea)) for p in patrones)),
        ) if si]


# Las tarjetas del índice salen de ~90 archivos y varias tablas: se arman una vez y se guardan. La llave cambia con
# los archivos (_firma_archivos), con los interruptores y con la base (señales en garaje/apps.py, anotadas en la caché
# en base de datos, que ven todos los procesos). El vencimiento cubre los cambios sin señales (queryset.update).
_GENERACION = "zz_motos_indice_generacion"
_SEGUNDOS = 60 * 60


def renovar_indice():
    """Cambió el catálogo (marca, línea o tarea de mantenimiento): el índice se vuelve a armar."""
    caches["despiece"].set(_GENERACION, time.time_ns(), None)


def _firma_archivos():
    """Número y fecha más nueva de los archivos que deciden las tarjetas, sin abrir ninguno."""
    from . import diagramas
    fechas = [os.stat(r).st_mtime_ns for r in (_VISOR_GLB, __file__, diagramas.__file__)]
    for carpeta in (intervalos.CARPETA, fallas.CARPETA):
        with os.scandir(carpeta) as entradas:
            fechas += [e.stat().st_mtime_ns for e in entradas if e.name.endswith(".json")]
    return f"{len(fechas)}.{max(fechas)}"


def _armar_indice():
    # Lo leído de los JSON queda en memoria: si se está rearmando es porque algo pudo cambiar
    intervalos._leer.cache_clear()
    fallas.limpiar_cache()
    lista = lineas()
    _marcar(lista)
    presentes = {x.tipo for x in lista}
    campos = ("slug", "url_publica", "nombre", "cilindraje", "tipo", "tipo_corto", "tiene")
    return {
        "marcas": [(str(marca), [{c: getattr(x, c) for c in campos} for x in ls])
                   for marca, ls in groupby(lista, key=lambda x: x.marca)],
        "tipos": [(str(clave), nombre) for clave, nombre in TIPOS_INDICE.items() if clave in presentes],
        "total": len(lista),
    }


def datos_indice():
    cambios = caches["despiece"].get_many([_GENERACION, "generacion"])  # una consulta: catálogo y despieces
    llave = (f"motos_indice:{cambios.get(_GENERACION, 0)}:{cambios.get('generacion', 0)}:{_firma_archivos()}:"
             f"{int(ajuste('fallas_activo'))}")
    datos = cache.get(llave)
    if datos is None:
        datos = {**_armar_indice(), "llave": llave}  # la plantilla guarda con ella el HTML de las tarjetas
        cache.set(llave, datos, _SEGUNDOS)
    return datos


def indice(request):
    datos = datos_indice()
    ruta = reverse("garaje:motos_publicas")
    return render(request, "garaje/motos_publico/indice.html", {
        **datos,
        "seo_titulo": "Fallas y mantenimiento por moto · TallerYa",
        "seo_desc": f"Fallas más comunes y cada cuánto hacer cada mantenimiento en {datos['total']} motos populares en "
                    "Colombia: aceite, correa, cadena, frenos, válvulas y más.",
        "ld": json_ld(migas(request, [("Inicio", "/"), ("Motos", None)]), {
            "@type": "CollectionPage", "name": "Fallas y mantenimiento por moto",
            "url": request.build_absolute_uri(ruta)}),
    })


def _talleres_moto(linea, usuario, n=6):
    """Hasta n tarjetas del directorio para la página de la moto: los que trabajan la marca (primero los destacados,
    luego los especialistas, los verificados y los mejor calificados). Sin ninguno, los generales (generales=True)."""
    from talleres.models import Taller
    from talleres.views import _base_talleres, _preparar_tarjetas
    orden = ("-destacado", "multimarca", "-verificado", F("nota_orden").desc(nulls_last=True), "nombre")
    base = _base_talleres().annotate(nota_orden=Avg("resenas__estrellas", filter=Q(resenas__visible=True)))
    de_la_marca = Taller.marcas.through.objects.filter(marca_id=linea.marca_id).values("taller_id")
    lista = list(base.filter(Q(multimarca=True) | Q(pk__in=de_la_marca)).order_by(*orden)[:n])
    generales = not lista
    if generales:
        lista = list(base.order_by(*orden)[:n])
    return {"lista": _preparar_tarjetas(lista, usuario), "generales": generales}


def moto(request, moto):
    linea = _linea(moto)
    nombre = str(linea)
    lista_fallas, tareas = fallas_de(linea), tareas_de(linea, plan_general=True)
    datos = fallas.de_linea(linea) if ajuste("fallas_activo") else None
    from . import guias_publico as guias
    from . import esquemas
    grupos, despiece = _grupos(linea, lista_fallas), _despiece(linea)
    tips = datos["tips"] if datos else []
    url_funciona = esquemas.url_moto(linea)
    costos = guias.costos(linea, [t["clave"] for t in tareas])
    # Secciones de la página: se numeran solo las que tienen algo
    posibles = [("fallas", grupos or tips), ("mantenimiento", tareas or costos),
                ("dentro", url_funciona or despiece), ("talleres", True)]
    num = {k: f"{i:02d}" for i, k in enumerate((k for k, si in posibles if si), 1)}
    tiene_moto = (request.user.is_authenticated
                  and Moto.objects.filter(motociclista__usuario=request.user, linea=linea).exists())
    laminas_muestra = dp.muestra(despiece) if despiece else []
    # Sin dibujos guardados todavía (o línea sin despiece), la muestra son los esquemas animados
    esquemas_muestra = [] if laminas_muestra else [
        {**e, "sistema": g["nombre"]} for g in esquemas.por_sistema(esquemas.de_linea(linea)) for e in g["laminas"]][:3]
    return render(request, "garaje/motos_publico/moto.html", {
        "talleres": _talleres_moto(linea, request.user), "tiene_moto": tiene_moto,
        "laminas_muestra": laminas_muestra, "esquemas_muestra": esquemas_muestra, "d": {"slug": linea.slug},
        "url_funciona": url_funciona, "num": num,
        "costos": costos,
        "linea": linea, "moto": nombre, "grupos": grupos, "tareas": tareas,
        "tips": tips, "revisado": datos.get("revisado", "") if datos else "",
        "despiece": despiece,
        "seo_titulo": f"{nombre}: fallas comunes y mantenimiento · TallerYa",
        "seo_desc": resumir(f"{nombre}: " + _frase_fallas(lista_fallas)
                            + "cada cuánto cambiar el aceite y hacerle cada mantenimiento según el manual."),
        "ld": json_ld(migas(request, [("Inicio", "/"), ("Motos", reverse("garaje:motos_publicas")), (nombre, None)]),
                      {"@type": "ItemList", "name": f"Fallas y mantenimientos de la {nombre}", "itemListElement": [
                          {"@type": "ListItem", "position": i, "url": request.build_absolute_uri(x["url"])}
                          for i, x in enumerate(lista_fallas + tareas, 1)]}),
    })


# «¿Puedo seguir rodando?» según la gravedad de la falla (ventana «Hacer el diagnóstico» de la página de la falla)
RODAR = {
    "molestia": ("si", "Puedes seguir rodando", "No es urgente: revísala en tu próximo mantenimiento."),
    "cuidado": ("pronto", "Rueda con cuidado y llévala pronto", "Si empeora, no esperes: puede dejarte varado o dañar otras piezas."),
    "peligro": ("no", "Mejor no la ruedes", "Puede afectar los frenos, la dirección o el motor: pide revisión antes de seguir."),
}


def _talleres_falla(linea, f, sistema, n=3):
    """Hasta n talleres para revisar la falla (de los que trabajan la marca, primero quien atiende ese sistema o hace
    el servicio) y cuántos hay en total. Cada uno lleva en .rasgos solo lo que el taller sí tiene registrado."""
    from talleres.perfil import ESPECIALIDADES_DICT
    from talleres.views import _base_talleres, _preparar_tarjetas
    from .vista_ficha_diagnostico import ESPECIALIDAD_POR_SISTEMA, ordenar
    qs = _base_talleres().filter(Q(multimarca=True) | Q(marcas=linea.marca_id)).distinct()
    talleres = _preparar_tarjetas(list(qs.order_by("-verificado", "nombre")[:60]))
    claves = ESPECIALIDAD_POR_SISTEMA.get(sistema, set())
    talleres = ordenar(talleres, sistema, {t.pk for t in talleres if t.destacado})
    for t in talleres:
        t.hace = next((s.nombre for s in t.servicios.all() if s.nombre == f.get("taller")), "")
        marca = next((m.nombre for m in t.marcas.all() if m.pk == linea.marca_id), "")
        especialidad = [ESPECIALIDADES_DICT[c] for c in t.especialidades or [] if c in claves and c in ESPECIALIDADES_DICT]
        t.rasgos = ([f"Trabaja {marca}" if marca and not t.multimarca else "Multimarca"]
                    + ([f"Hace {t.hace.lower()}"] if t.hace else [])
                    + [f"Especialidad: {x.lower()}" for x in especialidad[:1]])
    talleres.sort(key=lambda t: (not t.es_destacado, not (t.atiende or t.hace)))  # estable: respeta el orden de «ordenar»
    return {"lista": talleres[:n], "total": qs.count()}


def _causas(linea, f):
    """Las causas del síntoma de la falla según el diagnóstico guiado: «probables» (las de las respuestas que
    corresponden a esta falla) y «otras». None si la falla no tiene diagnóstico o no aplica a la transmisión."""
    from . import diagnostico as dx
    datos = dict(f.get("diagnostico") or {})
    s = datos.pop("s", "")
    contexto = {"t": linea.transmision, "r": linea.refrigeracion}
    sintomas = dict(dx.sintomas_para(linea.transmision))
    if s not in sintomas:
        return None

    def caminos(respuestas, textos):
        actual = {**respuestas, **contexto}
        for p in dx.preguntas_visibles(s, actual):
            if p["clave"] not in respuestas:
                for valor, texto in p["opciones"]:
                    yield from caminos({**respuestas, p["clave"]: valor}, textos + [texto])
                return
        clave = dx.resultado(s, actual)
        if clave:
            yield respuestas, " · ".join(textos), clave

    causas = {}
    for respuestas, texto, clave in caminos({}, []):
        probable = all(respuestas.get(k) == x for k, x in datos.items())
        r = dx.RESULTADOS[clave]
        c = causas.setdefault(clave, {**r, "probable": False, "caminos": [], "urgencia_info": dx.URGENCIAS[r["urgencia"]]})
        if probable and not c["probable"]:
            c["probable"], c["caminos"] = True, []
        if probable == c["probable"]:
            c["caminos"].append(texto)
    if not causas:
        return None
    return {"sintoma": sintomas[s]["nombre"], "probables": [c for c in causas.values() if c["probable"]],
            "otras": [c for c in causas.values() if not c["probable"]]}


def mensaje_falla(ref, taller):
    """Texto de WhatsApp para un taller desde la página de una falla (ref = «moto/falla»); "" si no existe."""
    slug, _, clave = ref.partition("/")
    linea = next((x for x in lineas() if x.slug == slug), None)
    f = linea and next((x for x in fallas_de(linea) if x["clave"] == clave), None)
    if not f:
        return ""
    return "\n".join([f"Hola {taller}, te encontré en TallerYa.", f"Moto: {linea}",
                      f"Síntoma: {f['titulo']}. {f['sintoma']}", f"Posible causa: {f['causa']}"])


def _pagina_o_ventana(request, pagina, ventana, contexto):
    """La página completa (Google y sin JS) o, con ?ventana=1, solo la ventana que se abre en la página de la moto."""
    if "ventana" not in request.GET:
        return render(request, f"garaje/motos_publico/{pagina}", contexto)
    r = render(request, f"garaje/motos_publico/{ventana}", contexto)
    r["X-Robots-Tag"] = "noindex"
    return r


def falla(request, moto, clave):
    linea = _linea(moto)
    lista = fallas_de(linea)
    f = next((x for x in lista if x["clave"] == clave), None)
    if f is None:
        raise Http404("Esa falla no está registrada para esta moto")
    nombre, datos = str(linea), fallas.de_linea(linea)
    h1 = f"{f['titulo']}: {nombre}"
    desc = resumir(f"{nombre}. {f['sintoma']} Causas probables y qué hacer.")
    familia = fallas.por_niveles(linea)["familia"]
    tareas_linea = tareas_de(linea, plan_general=True)
    relacionadas = [t for t in tareas_linea if t["clave"] in f.get("tareas", [])]
    from urllib.parse import urlencode
    despiece, dx = _despiece(linea), f.get("diagnostico")
    consulta = {**({"despiece": despiece.pk} if despiece else {}), **(dx or {})}
    url = request.build_absolute_uri(f["url"])
    articulo = {"@type": "Article", "headline": h1[:110], "description": desc, "inLanguage": "es-CO", "url": url,
                "mainEntityOfPage": url, "about": {"@type": "Vehicle", "name": nombre,
                                                   "brand": {"@type": "Brand", "name": linea.marca.nombre}},
                "publisher": {"@type": "Organization", "name": "TallerYa", "url": request.build_absolute_uri("/")}}
    if datos.get("revisado"):
        articulo["dateModified"] = datos["revisado"]
    from . import guias_publico as guias
    from . import esquemas
    lamina = esquemas.lamina_falla(linea, f)
    url_dx = reverse("garaje:diagnostico")
    causas = _causas(linea, f)
    sistema = causas["probables"][0]["sistema"] if causas and causas["probables"] else ""
    # «Describe la falla» dentro de la ventana: el mismo cuadro del diagnóstico, que busca contra esa página
    from .vista_diagnostico_libre import contexto_libre
    t = linea.transmision if linea.transmision in ("cadena", "cvt") else ""
    fijos = {"despiece": despiece.pk} if despiece else {"t": t}
    cuadro = contexto_libre(request, url_dx, fijos, t, linea.refrigeracion) if t and "q" not in request.GET else {}
    return _pagina_o_ventana(request, "falla.html", "_dx_falla.html", {
        **cuadro, "url_diagnostico_base": url_dx,
        "url_funciona": esquemas.url_lamina(linea, lamina) if lamina else "", "lamina": lamina,
        "rodar": RODAR[f["gravedad"]], "talleres_marca": _talleres_falla(linea, f, sistema),
        "causas": causas, "ref_falla": f"{linea.slug}/{f['clave']}",
        "pasos": re.split(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÑ¿¡])", f["que_hacer"].strip()),
        "lamina_mini": dp.miniatura_lista(despiece, lamina),
        # Las fuentes se muestran sin la ruta del código que algunas traen en el nombre
        "fuentes": [{**x, "nombre": re.sub(r"\s*\(garaje/[^)]*\)", "", x["nombre"])} for x in f["refs"]],
        "costos": guias.costos(linea, f.get("tareas", [])),
        "linea": linea, "moto": nombre, "f": f, "h1": h1, "familia": familia, "tareas": relacionadas,
        "otras": [x for x in lista if x["clave"] != clave], "despiece": despiece,
        "url_diagnostico": f"{reverse('garaje:diagnostico')}?{urlencode(consulta)}" if dx else "",
        "revisado_fecha": parse_date(datos.get("revisado") or ""),
        "seo_titulo": f"{h1} · TallerYa", "seo_desc": desc,
        "ld": json_ld(migas(request, [("Motos", reverse("garaje:motos_publicas")), (nombre, linea.url_publica),
                                      (f["titulo"], None)]), articulo),
    })


def mantenimiento(request, moto, clave):
    linea = _linea(moto)
    tareas = tareas_de(linea, plan_general=True)
    t = next((x for x in tareas if x["clave"] == clave), None)
    if t is None:
        raise Http404("No tenemos ese dato para esta moto")
    nombre = str(linea)
    pregunta = f"¿Cada cuánto {t['verbo']} {t['objeto']} de la {nombre}?"
    respuesta = f"{t['texto']}, lo que se cumpla primero." if " o " in t["texto"] else f"{t['texto']}."
    from . import guias_publico as guias
    return _pagina_o_ventana(request, "mantenimiento.html", "_ventana_tarea.html", {
        "costos": guias.costos(linea, [clave]),
        "linea": linea, "moto": nombre, "t": t, "pregunta": pregunta, "respuesta": respuesta,
        "otras": [x for x in tareas if x["clave"] != clave],
        "fallas": [f for f in fallas_de(linea) if clave in f.get("tareas", [])], "despiece": _despiece(linea),
        "seo_titulo": f"Cada cuánto {t['verbo']} {t['objeto']}: {nombre} · TallerYa",
        "seo_desc": resumir(f"{nombre}: {t['verbo']} {t['objeto']} {t['texto'][0].lower()}{t['texto'][1:]}. "
                            f"{t['especificacion'] or t['notas']}"),
        "ld": json_ld(migas(request, [("Motos", reverse("garaje:motos_publicas")), (nombre, linea.url_publica),
                                      (t["nombre"], None)]),
                      {"@type": "FAQPage", "mainEntity": [{
                          "@type": "Question", "name": pregunta, "acceptedAnswer": {"@type": "Answer", "text": " ".join(
                              x for x in (respuesta, t["especificacion"], t["notas"]) if x)}}]}),
    })
