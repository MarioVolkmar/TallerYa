"""Qué tiene y qué le falta a cada línea del catálogo (informe de la consola, PDF y `agregar-moto/auditar.py`).

Solo lee: la base (líneas, despieces, partes, tareas) y archivos del repo. Las carpetas solo locales
(`FOTOS_MODELADO_TRIPO/`, `manual_despiece/`) pueden no existir en producción: entonces la columna sale «sin datos».

Cada columna tiene un estado:
  completo  la información está y es exacta
  parcial   está a medias, aproximada o tomada de otra referencia de la misma línea
  falta     no hay nada
  na        no se puede saber aquí (carpeta solo local ausente); no suma ni resta
"""
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from django.conf import settings
from django.db.models import Count

COMPLETO, PARCIAL, FALTA, NA = "completo", "parcial", "falta", "na"
ETIQUETA_ESTADO = {COMPLETO: "Completo", PARCIAL: "Parcial", FALTA: "Falta", NA: "Sin datos"}
VALOR = {COMPLETO: 1, PARCIAL: 0.5, FALTA: 0}

# (clave, etiqueta, peso): el peso ordena qué completar primero (lo que afecta la seguridad pesa más)
COLUMNAS = [
    ("intervalos", "Intervalos", 2),
    ("fallas", "Fallas frecuentes", 1.5),
    ("despiece", "Despiece y tareas", 1.5),
    ("traduccion", "Traducción", 0.5),
    ("mapa", "Mapa", 0.5),
    ("laminas", "Láminas", 1),
    ("tres_d", "3D", 1),
    ("fotos", "Fotos", 0.5),
    ("fuentes", "Fuentes y manuales", 1),
]
ETIQUETA_COLUMNA = {c: e for c, e, _ in COLUMNAS}
CORTA = {"intervalos": "Interv.", "fallas": "Fallas", "despiece": "Desp.", "traduccion": "Trad.", "mapa": "Mapa",
         "laminas": "Lám.", "tres_d": "3D", "fotos": "Fotos", "fuentes": "Fuentes"}
PESO = {c: p for c, _, p in COLUMNAS}

RAIZ = Path(settings.BASE_DIR)
GARAJE = RAIZ / "garaje"
DATOS_LAMINAS = RAIZ / "informes_noche/piloto-esquema/motor/datos"
JS3D = GARAJE / "static/garaje/js/moto3d"
FOTOS = RAIZ / "FOTOS_MODELADO_TRIPO"
MANUALES = RAIZ / "manual_despiece"
FOTOS_META = 7  # vistas de referencia por moto (01-lateral ... 07-tres-cuartos-delantero-b)
INGLES = re.compile(r"(ASSY|BOLT|SCREW|WASHER|COVER|GEAR|PLATE|SPRING|NUT|SEAL|CAP|BEARING|SHAFT|LEVER|HOSE|PIPE|"
                    r"BRACKET|CABLE|PLUG|CLIP|GASKET|HOLDER|STAY|GUIDE|BAND|CASE|WHEEL|TIRE|TUBE)", re.I)
INTERVALOS_LAMINA = re.compile(r'^\s{0,2}"intervalos"\s*:\s*"([^"]+)"', re.M)
ES_MANUAL = re.compile(r"manual|servicio|service|usuario|propietario|owner|taller|garant", re.I)
ES_CATALOGO = re.compile(r"catalog|partes|parts|repuest", re.I)


@dataclass
class Columna:
    clave: str
    estado: str
    detalle: str  # lo que hay, corto («12/14 exactas · 2 aprox.»)
    falta: str = ""  # qué falta, en una frase («2 tareas aproximadas: confirmar con el manual»)
    cifras: dict = field(default_factory=dict)  # números sueltos para el resumen (intervalos: exactas, aprox, sin_dato)

    @property
    def etiqueta(self):
        return ETIQUETA_COLUMNA[self.clave]

    @property
    def corta(self):
        return CORTA[self.clave]

    @property
    def etiqueta_estado(self):
        return ETIQUETA_ESTADO[self.estado]

    @property
    def peso(self):
        return PESO[self.clave]


@dataclass
class Ficha:
    nombre: str
    marca: str
    slug: str
    columnas: list = field(default_factory=list)

    @property
    def por_clave(self):
        return {c.clave: c for c in self.columnas}

    @property
    def porcentaje(self):
        """0-100 ponderado; las columnas «sin datos» no cuentan."""
        medibles = [c for c in self.columnas if c.estado != NA]
        total = sum(c.peso for c in medibles)
        return round(100 * sum(c.peso * VALOR[c.estado] for c in medibles) / total) if total else 0

    @property
    def prioridad(self):
        p = self.porcentaje
        return "alta" if p < 50 else "media" if p < 80 else "baja"

    @property
    def pendientes(self):
        """Columnas que no están completas, lo que más pesa primero; cada una con su prioridad."""
        filas = [c for c in self.columnas if c.estado in (FALTA, PARCIAL)]
        filas.sort(key=lambda c: (-c.peso * (1 if c.estado == FALTA else 0.5), -c.peso, c.etiqueta))
        return [(c, prioridad_pendiente(c)) for c in filas]


def prioridad_pendiente(col):
    if col.estado == FALTA:
        return "alta" if col.peso >= 1.5 else "media"
    return "media" if col.peso >= 1.5 else "baja"


def _json(ruta):
    try:
        return json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _plural(n, uno, varios):
    return f"{n} {uno if n == 1 else varios}"


# ---------- columnas ----------

def col_intervalos(d):
    """d: el JSON de garaje/intervalos/<slug>.json (None si no hay)."""
    if not d:
        return Columna("intervalos", FALTA, "Sin archivo", "No hay plan de mantenimiento: buscar el manual del usuario.")
    grupos = [d] + [v for v in d.get("versiones", []) if isinstance(v, dict)]  # Gixxer: versiones por año
    todas = [t for g in grupos for t in (g.get("tareas") or {}).values() if isinstance(t, dict)]
    sin_dato = sum(len(g.get("sin_dato") or {}) for g in grupos)
    aprox = sum(1 for t in todas if t.get("aproximado"))
    exactas = len(todas) - aprox
    detalle = f"{exactas}/{len(todas)} exactas"
    if aprox:
        detalle += f" · {aprox} aprox."
    if sin_dato:
        detalle += f" · {sin_dato} sin dato"
    if not todas:
        return Columna("intervalos", FALTA, detalle, "El archivo no trae tareas.")
    cifras = {"exactas": exactas, "aprox": aprox, "sin_dato": sin_dato}
    nota = f" {_plural(sin_dato, 'tarea', 'tareas')} sin dato en el manual." if sin_dato else ""
    if aprox:
        return Columna("intervalos", PARCIAL, detalle,
                       f"{_plural(aprox, 'tarea aproximada', 'tareas aproximadas')}: confirmar con el manual.{nota}", cifras)
    return Columna("intervalos", COMPLETO, detalle, nota.strip(), cifras)


def col_fallas(d):
    """d: el JSON de garaje/fallas_frecuentes/<slug>.json (None si no hay)."""
    if not d:
        return Columna("fallas", FALTA, "Sin archivo", "Sin fallas frecuentes: armar el archivo con la skill fallas-modelo.")
    lista = d.get("fallas", [])
    modelo = sum(1 for f in lista if f.get("alcance") == "modelo")
    detalle = f"{modelo}/{len(lista)} del modelo"
    if not lista:
        return Columna("fallas", FALTA, detalle, "El archivo no trae fallas.")
    if not modelo:
        return Columna("fallas", PARCIAL, detalle, "Solo fallas genéricas de la familia: faltan las propias del modelo.")
    return Columna("fallas", COMPLETO, detalle)


def col_mapa(tiene):
    if tiene:
        return Columna("mapa", COMPLETO, "Sí")
    return Columna("mapa", FALTA, "No", "Sin mapa del despiece en garaje/despiece_mapas/.")


def col_laminas(n):
    if n >= 3:
        return Columna("laminas", COMPLETO, _plural(n, "lámina", "láminas"))
    if n:
        return Columna("laminas", PARCIAL, _plural(n, "lámina", "láminas"), f"Faltan {3 - n} para las 3 clave (hacer-lamina).")
    return Columna("laminas", FALTA, "Ninguna", "Sin láminas del esquema pedagógico.")


def col_tres_d(nombre, modelos):
    tipo = tipo_3d(nombre, modelos)
    if tipo == "textura":
        return Columna("tres_d", COMPLETO, "Tripo con textura")
    if tipo == "glb":
        return Columna("tres_d", COMPLETO, "Modelo realista")
    if tipo == "tripo":
        return Columna("tres_d", PARCIAL, "Tripo sin textura", "Falta pasarla al método con textura (moto-3d-textura).")
    if tipo == "rasgos":
        return Columna("tres_d", PARCIAL, "Rasgos propios", "Sin modelo de Tripo: se ve la familia con rasgos.")
    return Columna("tres_d", FALTA, "Familia genérica", "Sin 3D propio: falta el modelo de Tripo.")


def col_fotos(slug):
    if not FOTOS.is_dir():
        return Columna("fotos", NA, "Solo local")
    carpeta = FOTOS / slug / "texturizado"
    n = sum(1 for r in carpeta.glob("*") if r.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")) if carpeta.is_dir() else 0
    if n >= FOTOS_META:
        return Columna("fotos", COMPLETO, f"{n} de {FOTOS_META}")
    if n:
        return Columna("fotos", PARCIAL, f"{n} de {FOTOS_META}", f"Faltan {FOTOS_META - n} vistas de referencia.")
    return Columna("fotos", FALTA, f"0 de {FOTOS_META}", "Sin fotos de referencia para Tripo.")


def col_fuentes(pdfs, citas):
    """pdfs: nombres de los PDF locales de la línea (None si no hay carpeta local); citas: fuentes citadas."""
    manual = [p for p in pdfs or [] if ES_MANUAL.search(p) and not ES_CATALOGO.search(p)]
    catalogo = [p for p in pdfs or [] if ES_CATALOGO.search(p)]
    cita = f" · {_plural(citas, 'fuente citada', 'fuentes citadas')}" if citas else ""
    if pdfs is None:  # sin la carpeta local: solo se ve lo citado
        if citas:
            return Columna("fuentes", PARCIAL, f"{citas} citadas", "Manuales solo en la copia local: revisar allá.")
        return Columna("fuentes", FALTA, "Nada citado", "Sin fuentes citadas ni manuales.")
    detalle = f"{'manual' if manual else 'sin manual'} · {'catálogo' if catalogo else 'sin catálogo'}{cita}"
    if manual and catalogo:
        return Columna("fuentes", COMPLETO, detalle)
    if manual or catalogo or pdfs or citas:
        falta = []
        if not manual:
            falta.append("el manual del usuario o de servicio")
        if not catalogo:
            falta.append("el catálogo de partes")
        return Columna("fuentes", PARCIAL, detalle, "Falta " + " y ".join(falta) + ".")
    return Columna("fuentes", FALTA, detalle, "Sin manual ni catálogo: buscarlos (busqueda-faltantes).")


# ---------- datos compartidos ----------

def _norma(texto):
    return re.sub(r"[^a-z0-9]", "", texto.lower())


def carpetas_manuales():
    """{nombre normalizado de la carpeta: [PDF]} de manual_despiece/; None si no hay carpeta local (producción)."""
    if not MANUALES.is_dir():
        return None
    return {_norma(c.name): [p.name for p in c.glob("*.pdf")] for c in MANUALES.iterdir() if c.is_dir()}


def pdfs_de(slug, carpetas):
    """PDF de las carpetas que corresponden a la línea (auteco-bajaj-boxer-ct125, bajaj-boxer-ct125, hero-eco-deluxe…)."""
    if carpetas is None:
        return None
    s = _norma(slug)
    return [p for c, pdfs in carpetas.items()
            if len(c) >= 6 and (c == s or s.endswith(c) or s.startswith(c) or c.startswith(s)) for p in pdfs]


def mapas_por_linea():
    salida = set()
    for ruta in (GARAJE / "despiece_mapas").glob("*.json"):
        d = _json(ruta) or {}
        salida.add((d.get("marca", ""), d.get("linea", "")))
    return salida


def laminas_por_slug():
    cuenta = {}
    if not DATOS_LAMINAS.exists():
        return cuenta
    for ruta in DATOS_LAMINAS.glob("*.json"):
        n = ruta.name
        if n.endswith((".antes.json", ".esqueleto.json", "-v1.json")) or "-estilo" in n:
            continue
        try:  # leer el JSON entero cuesta ~0,5 s en total: basta la clave de primer nivel "intervalos"
            m = INTERVALOS_LAMINA.search(ruta.read_text(encoding="utf-8"))
        except OSError:
            m = None
        slug = m.group(1) if m else None
        if slug:
            cuenta[slug] = cuenta.get(slug, 0) + 1
    return cuenta


def _claves(texto, nombre):
    bloque = re.search(r"const " + nombre + r" = \{(.*?)\};", texto, re.S)
    if not bloque:
        return []
    return [re.compile(k.strip("\"'"), re.I) for k in re.findall(r"(\"[^\"]+\"|'[^']+'|\w+)\s*:", bloque.group(1))]


def modelos_3d():
    """Patrones (regex sobre «Marca Línea») de cada tipo de 3D, leídos de moto3d/glb.js y rasgos.js."""
    salida = {"textura": [], "glb": [], "tripo": [], "rasgos": []}
    try:
        glb = (JS3D / "glb.js").read_text(encoding="utf-8")
        salida["textura"] = _claves(glb, "MODELOS_TEXTURA")
        salida["glb"] = _claves(glb, "MODELOS")
        salida["tripo"] = _claves(glb, "MODELOS_TRIPO")
        salida["rasgos"] = [re.compile(m.group(1), re.I) for m in
                            re.finditer(r"^\s*\[/(.+?)/i,", (JS3D / "rasgos.js").read_text(encoding="utf-8"), re.M)]
    except OSError:
        pass
    return salida


def tipo_3d(nombre, modelos):
    for tipo in ("textura", "glb", "tripo", "rasgos"):
        if any(p.search(nombre) for p in modelos.get(tipo, [])):
            return tipo
    return "familia"


def _citas(d, f):
    """Cuántas fuentes distintas citan los JSON de intervalos (d) y de fallas (f) de la línea."""
    vistas = set()
    d = d or {}
    for g in [d] + [v for v in d.get("versiones", []) if isinstance(v, dict)]:
        for t in (g.get("tareas") or {}).values():
            if isinstance(t, dict) and t.get("fuente"):
                vistas.add(t["fuente"].split(",")[0].strip().lower())
    f = f or {}
    for fuente in f.get("fuentes", []) or []:
        vistas.add(str(fuente.get("titulo") or fuente.get("url") or fuente if isinstance(fuente, dict) else fuente).lower())
    return len(vistas)


# ---------- auditoría ----------

def datos_despiece():
    """{linea_id: {"laminas", "partes", "sin_traducir", "tareas"}} de los despieces activos, en dos consultas."""
    from .models import Despiece, ParteDespiece
    salida = {}
    for linea_id, n in (Despiece.objects.filter(activo=True).values_list("linea_id")
                        .annotate(n=Count("laminas", distinct=True)).values_list("linea_id", "n")):
        d = salida.setdefault(linea_id, {"laminas": 0, "partes": 0, "sin_traducir": 0, "tareas": set()})
        d["laminas"] += n
    filas = (ParteDespiece.objects.filter(lamina__despiece__activo=True)
             .values_list("lamina__despiece__linea_id", "nombre_es", "descripcion", "tarea__clave"))
    for linea_id, nombre_es, descripcion, tarea in filas.iterator(chunk_size=5000):
        d = salida[linea_id]
        d["partes"] += 1
        # Sin traducir = sin nombre_es y con la descripción del catálogo en inglés (los catálogos en español no la necesitan)
        if not nombre_es and INGLES.search(descripcion or ""):
            d["sin_traducir"] += 1
        if tarea:
            d["tareas"].add(tarea)
    return salida


def col_despiece(datos, aplican):
    """datos: lo de datos_despiece() para la línea (o None); aplican: claves de las tareas del plan de la línea."""
    if not datos:
        return (Columna("despiece", FALTA, "Sin despiece", "No hay despiece importado: buscar el catálogo de partes."),
                Columna("traduccion", FALTA, "Sin partes", "Sin partes que traducir."))
    n_partes, sin = datos["partes"], datos["sin_traducir"]
    trad = (n_partes - sin) * 100 // max(n_partes, 1)
    enlazadas = len(datos["tareas"] & aplican)
    detalle = f"{datos['laminas']} láminas · {n_partes} partes · {enlazadas}/{len(aplican)} tareas"
    if enlazadas >= len(aplican) - 1:
        c_desp = Columna("despiece", COMPLETO, detalle)
    else:
        c_desp = Columna("despiece", PARCIAL, detalle,
                         f"{_plural(len(aplican) - enlazadas, 'tarea', 'tareas')} del plan sin pieza enlazada.")
    if trad >= 90:
        c_trad = Columna("traduccion", COMPLETO, f"{trad} %")
    else:
        c_trad = Columna("traduccion", PARCIAL, f"{trad} %", f"{_plural(sin, 'parte', 'partes')} con nombre en inglés.")
    return c_desp, c_trad


def auditar(filtro=""):
    """[Ficha] de las líneas activas, la que más le falta primero. filtro: texto que debe contener «Marca Línea»."""
    from .intervalos import slug_linea
    from .models import LineaMoto, TareaMantenimiento
    mapas, lams, modelos, manuales = mapas_por_linea(), laminas_por_slug(), modelos_3d(), carpetas_manuales()
    tareas = list(TareaMantenimiento.objects.all())
    despieces = datos_despiece()
    fichas = []
    for linea in LineaMoto.objects.filter(activo=True).select_related("marca"):
        nombre = f"{linea.marca.nombre} {linea.nombre}"
        if filtro and filtro.lower() not in nombre.lower():
            continue
        slug = slug_linea(linea)
        specs = linea.specs()
        c_desp, c_trad = col_despiece(despieces.get(linea.pk), {t.clave for t in tareas if t.aplica_a(specs)})
        interv = _json(GARAJE / "intervalos" / f"{slug}.json")
        fallas = _json(GARAJE / "fallas_frecuentes" / f"{slug}.json")
        fichas.append(Ficha(nombre=nombre, marca=linea.marca.nombre, slug=slug, columnas=[
            col_intervalos(interv), col_fallas(fallas), c_desp, c_trad,
            col_mapa((linea.marca.nombre, linea.nombre) in mapas), col_laminas(lams.get(slug, 0)),
            col_tres_d(nombre, modelos), col_fotos(slug),
            col_fuentes(pdfs_de(slug, manuales), _citas(interv, fallas)),
        ]))
    fichas.sort(key=lambda f: (f.porcentaje, f.nombre))
    return fichas


def resumen(fichas):
    """Totales por columna y generales para el tablero y el PDF."""
    por_columna = []
    for clave, etiqueta, peso in COLUMNAS:
        cuenta = {COMPLETO: 0, PARCIAL: 0, FALTA: 0, NA: 0}
        for f in fichas:
            cuenta[f.por_clave[clave].estado] += 1
        medibles = cuenta[COMPLETO] + cuenta[PARCIAL] + cuenta[FALTA]
        por_columna.append({
            "clave": clave, "etiqueta": etiqueta, "peso": peso, **cuenta, "medibles": medibles,
            "pct_completo": round(100 * cuenta[COMPLETO] / medibles) if medibles else 0,
            "pct_parcial": round(100 * cuenta[PARCIAL] / medibles) if medibles else 0,
        })
    n = len(fichas)
    return {
        "motos": n,
        "promedio": round(sum(f.porcentaje for f in fichas) / n) if n else 0,
        "completas": sum(1 for f in fichas if f.porcentaje == 100),
        "alta": sum(1 for f in fichas if f.prioridad == "alta"),
        "media": sum(1 for f in fichas if f.prioridad == "media"),
        "baja": sum(1 for f in fichas if f.prioridad == "baja"),
        "pendientes": sum(len(f.pendientes) for f in fichas),
        "tareas": {k: sum(f.por_clave["intervalos"].cifras.get(k, 0) for f in fichas) for k in ("exactas", "aprox", "sin_dato")},
        "columnas": por_columna,
    }
