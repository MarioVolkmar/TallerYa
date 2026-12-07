"""Esquemas pedagógicos del despiece (las láminas interactivas del piloto) dentro del sitio.

Las láminas se hacen fuera del sitio, en `informes_noche/piloto-esquema/motor/` (skill `hacer-lamina`): cada una es
`datos/<lamina>.json` + `datos/<arte>-arte.js` sobre el motor común (`esquema.js`, `esquema.css`, `esquema3d.js`,
`piezas-comunes.js`) y la capa UX v3 (`prototipo-v3/prototipo.js|css`).

`publicar()` (o `manage.py publicar_esquemas`) copia al sitio, en `garaje/static/garaje/esquemas/`, el motor con su CSS
acotado a `.esq-sitio` (para que no pise los estilos del sitio) y las láminas terminadas, y escribe `indice.json`.
El sitio solo lee esa carpeta: sumar una lámina nueva es dejarla en `motor/datos/` y publicar (en DEBUG se publica
sola al abrir una página del despiece si la fuente cambió). Sin tocar código.

Qué lámina se publica: los `datos/*.json` que no son copias (`.antes`, `.esqueleto`, `.hallazgos`, `-v1`, `_…`), con su
arte, con `moto`, `figura` e `intervalos` (el slug de `garaje/intervalos/`, que dice de qué línea es) y sin
`"publicar": false`. Si dos son de la misma figura de la misma moto (p. ej. una prueba de estilo), va la de nombre
más corto. La línea se reconoce por `intervalos.slug_linea(linea) == intervalos` del JSON.
"""
import hashlib
import json
import re
import shutil
import time
from pathlib import Path

from django.conf import settings
from django.urls import reverse
from django.utils.text import slugify

DESTINO = Path(settings.BASE_DIR) / "garaje" / "static" / "garaje" / "esquemas"
PREFIJO = ".esq-sitio"
MOTOR = ("esquema.js", "esquema3d.js", "piezas-comunes.js")
_COPIAS = re.compile(r"\.(antes|esqueleto|hallazgos|remap)$|-v1$|^_")
_PROTOTIPO = re.compile(r"\s*Prototipo local[^.]*\.")
# Servicio del directorio de talleres según el sistema de la lámina (el JSON puede traer "servicio" propio)
_SERVICIOS = (
    (re.compile(r"fren|bomba", re.I), "frenos"),
    (re.compile(r"horquilla|suspensi|tijera|amortigu|direcci", re.I), "suspension"),
    (re.compile(r"aceite|c[aá]rter|lubric", re.I), "cambio-de-aceite"),
    (re.compile(r"el[eé]ctric|bater|luces", re.I), "sistema-electrico"),
    (re.compile(r"carbur|admisi|inyecc", re.I), "sincronizacion"),
)


def fuente():
    return Path(getattr(settings, "ESQUEMAS_FUENTE",
                        Path(settings.BASE_DIR) / "informes_noche" / "piloto-esquema" / "motor"))


# ---------- CSS acotado ----------
def acotar_css(css, prefijo=PREFIJO):
    """Antepone `prefijo` a cada selector (también dentro de @media/@supports); `:root`, `html` y `body` pasan a ser
    el prefijo mismo. Deja intactos @keyframes y @font-face. Sin dependencias: el CSS del motor es plano."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    salida, i, n = [], 0, len(css)

    def bloque(desde):
        """Índice justo después de la llave que cierra el bloque que abre en `desde` (que apunta a «{»)."""
        prof = 0
        for j in range(desde, n):
            if css[j] == "{":
                prof += 1
            elif css[j] == "}":
                prof -= 1
                if prof == 0:
                    return j + 1
        return n

    def selector(s):
        s = s.strip()
        if not s:
            return s
        if re.fullmatch(r":root|html|body", s):
            return prefijo
        s = re.sub(r"^(?::root|html|body)(?=[\s.:#\[>])", "", s).strip()
        return f"{prefijo} {s}" if s else prefijo

    def procesar(texto):
        nonlocal css, n
        guardado = (css, n)
        css, n = texto, len(texto)
        partes, k = [], 0
        while k < n:
            a = css.find("{", k)
            if a < 0:
                partes.append(css[k:])
                break
            cabeza = css[k:a]
            fin = bloque(a)
            cab = cabeza.strip()
            if cab.startswith("@"):
                if re.match(r"@(media|supports|layer|container)\b", cab):
                    partes.append(f"{cab}{{{procesar(css[a + 1:fin - 1])}}}")
                else:
                    partes.append(css[k:fin].strip())
            else:
                sels = ",".join(selector(x) for x in cab.split(","))
                partes.append(f"{sels}{css[a:fin]}")
            k = fin
        css, n = guardado
        return "\n".join(p for p in partes if p.strip())

    salida.append(procesar(css))
    return "\n".join(salida) + "\n"


# ---------- descubrir ----------
def _servicio(d):
    if d.get("servicio"):
        return d["servicio"]
    texto = f"{d.get('sistema') or ''} {d['cabeza'].get('titulo', '')} {d['visor'].get('titulo', '')}"
    return next((s for rx, s in _SERVICIOS if rx.search(texto)), "mantenimiento-general")


def descubrir(origen=None):
    """[(stem, datos)] de las láminas publicables de la fuente, sin repetir figura de la misma moto."""
    origen = Path(origen or fuente())
    carpeta = origen / "datos"
    if not carpeta.is_dir():
        return []
    elegidas = {}
    for p in sorted(carpeta.glob("*.json"), key=lambda x: (len(x.stem), x.stem)):
        if _COPIAS.search(p.stem):
            continue
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(d, dict) or d.get("publicar") is False:
            continue
        if not all(d.get(k) not in (None, "") for k in ("figura", "intervalos", "arte", "cabeza", "visor", "piezas")):
            continue
        if not (carpeta / f"{d['arte']}-arte.js").is_file():
            continue
        elegidas.setdefault((d["intervalos"], str(d["figura"])), (p.stem, d))
    return sorted(elegidas.values())


def _limpiar(d):
    """El JSON tal cual, sin los avisos de «Prototipo local» (en el sitio ya no lo es)."""
    d = dict(d)
    d["cabeza"] = {**d["cabeza"], "aviso": _PROTOTIPO.sub("", d["cabeza"].get("aviso", "")).strip()}
    pie = _PROTOTIPO.sub("", d.get("pie", "")).strip()
    # Los pies del piloto («TallerYa · piloto de esquema CVT · 16-nov-2026 · solo local») no van al sitio
    d["pie"] = "" if re.search(r"piloto|solo local", pie, re.I) else pie
    return d


def _entrada(stem, d):
    titulo = re.split(r"\s+·\s+", d["cabeza"].get("titulo") or d["visor"].get("titulo") or stem)[0]
    nums = {str(p.get("n") or p.get("id")) for p in d["piezas"]}  # también las de adentro (ocultas en el armado)
    return {
        "slug": slugify(titulo) or stem, "archivo": stem, "titulo": titulo, "figura": str(d["figura"]),
        "intervalos": d["intervalos"], "sistema": d.get("sistema") or d["visor"].get("titulo") or titulo,
        "sub": d["visor"].get("sub", ""), "piezas": len(nums), "arte": d["arte"], "servicio": _servicio(d),
        "intro": d.get("textos", {}).get("laminaAria", ""),
    }


# ---------- publicar ----------
def _escribir(ruta, texto):
    """Escribe solo si cambió (así runserver y el control de versiones no ven cambios de más)."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    if not ruta.is_file() or ruta.read_text(encoding="utf-8") != texto:
        ruta.write_text(texto, encoding="utf-8")
        return True
    return False


def publicar(origen=None, destino=None):
    """Copia motor y láminas terminadas al sitio. Devuelve la lista del índice."""
    origen, destino = Path(origen or fuente()), Path(destino or DESTINO)
    if not (origen / "esquema.js").is_file():
        raise FileNotFoundError(f"No está el motor en {origen}")
    for nombre in MOTOR:
        _escribir(destino / nombre, (origen / nombre).read_text(encoding="utf-8"))
    _escribir(destino / "esquema.css", acotar_css((origen / "esquema.css").read_text(encoding="utf-8")))
    proto = origen / "prototipo-v3"
    if (proto / "prototipo.js").is_file():
        _escribir(destino / "esquema-v3.js", (proto / "prototipo.js").read_text(encoding="utf-8"))
        _escribir(destino / "esquema-v3.css", acotar_css((proto / "prototipo.css").read_text(encoding="utf-8")))

    indice, vivos, usados = [], set(), {}
    for stem, d in descubrir(origen):
        e = _entrada(stem, d)
        # dos láminas de la misma moto con el mismo título: la segunda lleva la figura
        clave = (e["intervalos"], e["slug"])
        if clave in usados:
            e["slug"] = f"{e['slug']}-{slugify(e['figura'])}"
        usados[clave] = True
        js = f"{stem}.json"
        texto = json.dumps(_limpiar(d), ensure_ascii=False, separators=(",", ":"))
        _escribir(destino / "datos" / js, texto)
        arte = f"{d['arte']}-arte.js"
        _escribir(destino / "datos" / arte, (origen / "datos" / arte).read_text(encoding="utf-8"))
        vivos |= {js, arte}
        e["version"] = hashlib.md5(texto.encode()).hexdigest()[:8]
        indice.append(e)
    for viejo in (destino / "datos").glob("*"):
        if viejo.name not in vivos:
            viejo.unlink()
    _escribir(destino / "indice.json", json.dumps(indice, ensure_ascii=False, indent=1) + "\n")
    (destino / "indice.json").touch()  # si nada cambió, el índice quedaba más viejo que la fuente y se republicaba en cada visita (DEBUG)
    _cache.clear()
    return indice


# ---------- leer (lo que usa el sitio) ----------
_cache = {}


def _fuente_mas_nueva(origen, indice):
    """En DEBUG: ¿algún archivo de la fuente es más nuevo que el índice publicado?"""
    try:
        base = indice.stat().st_mtime
        archivos = [origen / n for n in (*MOTOR, "esquema.css")] + list((origen / "datos").glob("*.js*"))
        archivos += list((origen / "prototipo-v3").glob("prototipo.*"))
        return any(a.stat().st_mtime > base for a in archivos if a.is_file())
    except OSError:
        return True


def indice():
    """Lista de láminas publicadas (de `indice.json`, en memoria mientras no cambie el archivo)."""
    ruta = DESTINO / "indice.json"
    # En DEBUG se revisa la fuente a lo sumo cada 3 s (antes: ~450 stat() por llamada y varias llamadas por página)
    if settings.DEBUG and time.monotonic() - _cache.get("revisado", -99) > 3:
        _cache["revisado"] = time.monotonic()
        if (fuente() / "esquema.js").is_file() and (not ruta.is_file() or _fuente_mas_nueva(fuente(), ruta)):
            try:
                publicar()
            except (OSError, ValueError):
                pass
    try:
        mtime = ruta.stat().st_mtime
    except OSError:
        return []
    if _cache.get("mtime") != mtime:
        try:
            _cache.update(mtime=mtime, lista=json.loads(ruta.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            return []
    return _cache["lista"]


def activo():
    """Interruptor de la consola (Configuración › «Esquemas interactivos del despiece»), apagado por defecto.
    Apagado, el sitio queda como sin esquemas: ni páginas (404) ni enlaces, y en DEBUG tampoco se publica."""
    from consola.ajustes import ajuste
    return ajuste("esquemas_activo")


def de_linea(linea):
    """Láminas de esa línea, en el orden del índice (ninguna con el interruptor apagado)."""
    from .intervalos import slug_linea
    if not activo():
        return []
    slug = slug_linea(linea)
    return [e for e in indice() if e["intervalos"] == slug]


# Algunos catálogos (AKT, Hero, Honda) numeran «F-13-1 REAR WHEEL»: la figura guardada es un número (213) y la lámina
# se llama como el código del título sin el primer guion («F13-1»)
_CODIGO_FIGURA = re.compile(r"^\s*([A-Z])-(\d+[A-Z]?(?:-\d+)?)(?![\w-])")


def codigo_figura(titulo):
    """«F13-1» de un título de catálogo «F-13-1 REAR WHEEL», o "" si no trae código."""
    m = _CODIGO_FIGURA.match(titulo or "")
    return m.group(1) + m.group(2) if m else ""


def coincide(lamina, figura, codigo=""):
    """¿La lámina del esquema es la de ese conjunto del catálogo? Por número de figura o por su código, exacto."""
    return lamina["figura"] == str(figura) or bool(codigo) and lamina["figura"] == codigo


def de_figura(linea, figura, codigo="", laminas=None):
    """La lámina de esa línea para el conjunto del catálogo (número de figura y código), o None."""
    laminas = de_linea(linea) if laminas is None else laminas
    return next((e for e in laminas if coincide(e, figura, codigo)), None)


# Tarjetas «Aprende cómo funciona tu moto»: el sistema sale del slug de la lámina (lo que no encaja es motor)
SISTEMAS = (("Motor", ()), ("Transmisión", ("transmision", "variador", "clutch", "embrague")),
            ("Frenos", ("freno",)), ("Suspensión y ruedas", ("suspension", "horquilla", "brazo-trasero", "rueda")),
            ("Chasis y carrocería", ("chasis", "guardabarros", "manubrio", "caballete", "pisadera", "carenaje", "carroceria",
                                     "sillin", "tanque", "espejo", "manillar")),
            ("Eléctrico", ("generador", "arranque", "encendido", "bateria", "faro", "luces", "electric", "cdi", "regulador")))

# Tarea del plan que menciona una falla → trozos de slug de la lámina que la explica, en orden de preferencia
LAMINAS_DE_TAREA = {
    "correa-cvt": ("variador",), "bujia": ("bujia", "culata"), "filtro-aire": ("filtro-de-aire",),
    "valvulas": ("valvulas", "arbol-de-levas"), "cadena-lubricar": ("rueda-trasera",),
    "kit-arrastre": ("rueda-trasera",), "bandas-tras": ("freno-trasero", "rueda-trasera"),
}


def por_sistema(laminas):
    """[{nombre, laminas}] en el orden de SISTEMAS, solo los que tienen alguna."""
    grupos = {nombre: [] for nombre, _ in SISTEMAS}
    for e in laminas:
        grupos[next((n for n, claves in SISTEMAS if any(c in e["slug"] for c in claves)), "Motor")].append(e)
    return [{"nombre": n, "laminas": ls} for n, ls in grupos.items() if ls]


def url_lamina(linea, lamina):
    return reverse("garaje:despiece_esquema", args=[slugify(str(linea)), lamina["slug"]])


def url_moto(linea):
    """La sección de esquemas de esa línea en su despiece público, o "" (sin láminas o apagado)."""
    if not de_linea(linea):
        return ""
    return reverse("garaje:despiece_moto", args=[slugify(str(linea))]) + "#como-funciona"


def lamina_falla(linea, falla):
    """La lámina que explica el sistema de esa falla (según sus tareas), o None si ninguna lo hace."""
    laminas = de_linea(linea)
    for tarea in falla.get("tareas") or ():
        for trozo in LAMINAS_DE_TAREA.get(tarea, ()):
            e = next((x for x in laminas if trozo in x["slug"]), None)
            if e:
                return e
    return None


def url_falla(linea, falla):
    """URL de lamina_falla, o "" si ninguna lámina lo explica."""
    e = lamina_falla(linea, falla)
    return url_lamina(linea, e) if e else ""


def lineas():
    """{slug público de la línea: Linea} de las líneas que tienen alguna lámina."""
    from .intervalos import slug_linea
    from .models import LineaMoto
    if not activo():
        return {}
    slugs = {e["intervalos"] for e in indice()}
    if not slugs:
        return {}
    return {slugify(str(l)): l for l in LineaMoto.objects.select_related("marca") if slug_linea(l) in slugs}
