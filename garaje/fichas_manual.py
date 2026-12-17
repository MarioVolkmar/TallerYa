"""Fichas mecánicas resumidas de los manuales de servicio: «datos de taller».

Un JSON por línea en `garaje/fichas_manual/<marca>_<linea>.json` (mismo slug que intervalos y fallas), redactado por
TallerYa. Los manuales no se publican ni entran al repo: aquí solo van cifras y textos propios.

Quién ve qué (se decide en el servidor, nunca en el navegador):
- Quién ve algo se escoge en Consola › Configuración: talleres publicados (lo de fábrica), mecánicos a domicilio
  aprobados y dueños de moto (cualquier cuenta registrada). Se combinan. La administración siempre ve; sin cuenta, nadie.
- Límites, holguras, fluidos y fallas: los de arriba, con el módulo «Datos de taller» prendido.
- Pares de apriete y códigos: solo quien entra como taller, mecánico o administración (nunca como dueño), y con su
  propio interruptor.
`permisos` es el único punto a cambiar cuando pasen a ser premium.

«Equipo del taller»: `Taller.equipo` son solo nombres, sin cuenta. Las cuentas ligadas a un taller son la suya
(`Taller.usuario`) y la de sus inspectores (`Inspector.taller`); las dos cuentan como «taller».
"""
import json
import re
import unicodedata
from functools import lru_cache
from pathlib import Path

from django.urls import reverse

from consola.ajustes import ajuste

from .intervalos import slug_linea

CARPETA = Path(__file__).resolve().parent / "fichas_manual"
LISTAS = ("torques", "holguras", "fluidos", "limites", "fallas", "codigos", "revisiones")
CAMPOS = {"torques": ("comp", "union", "nm"), "holguras": ("comp", "que", "valor"), "fluidos": ("comp", "que", "especificacion"),
          "limites": ("comp", "pieza", "limite"), "fallas": ("sintoma", "urgencia", "causas"),
          "codigos": ("codigo", "parte", "que_revisar"), "revisiones": ("que", "accion")}

# Vocabulario cerrado de componentes: con él se cruzan las cifras con las piezas del despiece y el diagnóstico.
COMPONENTES = (
    "aceite_motor", "filtro_aceite", "aceite_transmision", "bujia", "valvulas", "culata", "cilindro_piston",
    "distribucion", "ciguenal", "motor", "clutch", "variador", "correa", "cadena_arrastre", "caja_cambios",
    "pastillas", "disco", "bandas", "tambor", "bomba_freno", "liquido_frenos", "llanta", "rin", "eje_rueda",
    "suspension_del", "suspension_tras", "basculante", "direccion", "refrigeracion", "filtro_aire", "combustible",
    "escape", "bateria", "carga", "encendido", "arranque", "sensores", "luces", "chasis",
)


class FichaInvalida(ValueError):
    pass


def validar(datos, nombre="archivo"):
    """Revisa el formato; lanza FichaInvalida con un mensaje claro para quien llena el archivo."""
    def mal(que):
        raise FichaInvalida(f"{nombre}: {que}")
    if not isinstance(datos, dict) or not datos.get("linea"):
        mal("falta «linea»")
    if "servicio" not in datos.get("fuentes", {}):
        mal("falta «fuentes.servicio»")
    for lista in LISTAS:
        if not isinstance(datos.get(lista), list):
            mal(f"«{lista}» debe ser una lista (puede ir vacía)")
        for i, e in enumerate(datos[lista]):
            faltan = [c for c in CAMPOS[lista] if e.get(c) in (None, "", [])]
            if faltan:
                mal(f"{lista}[{i}] sin {', '.join(faltan)}")
            if "comp" in CAMPOS[lista] and e["comp"] not in COMPONENTES:
                mal(f"{lista}[{i}] comp «{e['comp']}» no está en COMPONENTES")
            if e.get("lado") not in (None, "", "del", "tras"):
                mal(f"{lista}[{i}] lado debe ser «del» o «tras»")
    for i, f in enumerate(datos["fallas"]):
        if f["urgencia"] not in ("seguir", "pronto", "parar"):
            mal(f"fallas[{i}] urgencia debe ser seguir, pronto o parar")
    return datos


@lru_cache(maxsize=64)
def _cargar(slug):
    ruta = CARPETA / f"{slug}.json"
    if not ruta.is_file():
        return None
    return validar(json.loads(ruta.read_text(encoding="utf-8")), ruta.name)


def activo():
    return ajuste("datos_taller_activo")


def de_slug(slug):
    if not activo() or not re.fullmatch(r"[a-z0-9_]+", slug or ""):
        return None
    return _cargar(slug)


def de_linea(linea):
    return de_slug(slug_linea(linea)) if linea else None


def disponibles():
    """(slug, ficha) de todas las líneas con ficha."""
    if not activo():
        return []
    return [(r.stem, _cargar(r.stem)) for r in sorted(CARPETA.glob("*.json"))]


def _es_taller(usuario):
    """Cuenta de un taller publicado: la del taller o la de un inspector activo de ese taller."""
    taller = getattr(usuario, "taller", None)
    if taller and taller.activo:
        return True
    inspector = getattr(usuario, "inspector", None)
    return bool(inspector and inspector.activo and inspector.taller and inspector.taller.activo)


def _es_mecanico(usuario):
    mecanico = getattr(usuario, "mecanico_domicilio", None)
    return bool(mecanico and mecanico.estado == mecanico.Estado.APROBADO)


def permisos(usuario):
    """(ve los datos, ve además pares de apriete y códigos)."""
    if not (activo() and usuario and usuario.is_authenticated and usuario.is_active):
        return False, False
    profesional = (usuario.is_staff
                   or (ajuste("datos_taller_ve_taller") and _es_taller(usuario))
                   or (ajuste("datos_taller_ve_mecanico") and _es_mecanico(usuario)))
    ve = profesional or ajuste("datos_taller_ve_dueno")
    return ve, profesional and ajuste("pares_taller_activo")


def puede_ver_datos(usuario):
    return permisos(usuario)[0]


def puede_ver_pares(usuario):
    return permisos(usuario)[1]


def origen(ficha):
    """Cómo se cita en pantalla: sin páginas ni códigos de un documento que el lector no tiene."""
    s = ficha["fuentes"]["servicio"]
    # Un mercado como «Varios, incluye Colombia (XR150LEK)» no puede quedar en paréntesis dentro de paréntesis
    mercado = re.sub(r"\s*\(([^()]*)\)", r", \1", s.get("mercado") or "mercado sin confirmar")
    texto = f"Manual de servicio {s.get('anio') or ''} ({mercado})".replace("  ", " ")
    return texto + (", dato aproximado" if ficha.get("aproximado") else "")


def nota(ficha):
    """Por qué es aproximado (p. ej. «datos de la de carburador»): va junto a las cifras, no solo «dato aproximado»."""
    return (ficha.get("nota_aproximado") or "") if ficha.get("aproximado") else ""


def sin_codigos(texto):
    """Quita menciones como «(código 67)» de un texto que va a alguien sin permiso de códigos."""
    return re.sub(r"\s*\((?:c[oó]digos?)\s+[^()]*\)", "", texto or "", flags=re.IGNORECASE)


# ---------- Cruce con las piezas del despiece ----------
# (patrón sobre la descripción del catálogo y el nombre en español, sin tildes y en mayúsculas) -> componentes
_PIEZAS = [
    (r"PAD KIT|BRAKE PAD|PASTILLA", ("pastillas",)),
    (r"DISK, ?(FRONT |REAR )?BRAKE|DISC(O)? (DE )?FRENO|BRAKE DIS[CK]", ("disco",)),
    (r"BRAKE SHOE|SHOE SET, BRAKE|BANDAS? DE FRENO", ("bandas",)),
    (r"BRAKE DRUM|CAMPANA (DE )?FRENO|TAMBOR", ("tambor",)),
    (r"V-?BELT|CORREA", ("correa",)),
    (r"^WEIGHT\b|ROLLER, ?WEIGHT|RODILLO|PESAS? (DEL )?VARIADOR", ("variador",)),
    (r"CLUTCH|EMBRAGUE", ("clutch",)),
    (r"SPARK PLUG|PLUG, SPARK|^BUJIA", ("bujia",)),
    (r"\bVALVE, (INTAKE|EXHAUST)\b|VALVULA DE (ADMISION|ESCAPE)", ("valvulas",)),
    (r"CAMSHAFT|ARBOL DE LEVAS|CAM CHAIN|TIMING CHAIN|CADENILLA|TENSIONER", ("distribucion",)),
    (r"^PISTON|^RING SET|PISTON RING|ANILLOS|^CYLINDER$|^CILINDRO\b", ("cilindro_piston",)),
    (r"CHAIN, DRIVE|DRIVE CHAIN|SPROCKET|CADENA DE (ARRASTRE|TRANSMISION)|PINON DE SALIDA|CATALINA", ("cadena_arrastre",)),
    (r"AIR ?CLEANER|ELEMENT ASSY, AIR|FILTRO DE AIRE", ("filtro_aire",)),
    (r"OIL FILTER|ELEMENT, OIL|FILTRO DE ACEITE|STRAINER, OIL", ("filtro_aceite",)),
    (r"^BATTERY|^BATERIA", ("bateria",)),
    (r"^TIRE|^TYRE|^LLANTA", ("llanta",)),
    (r"CAST WHEEL|^RIM\b|^RIN\b", ("rin",)),
    (r"AXLE, ?WHEEL|WHEEL AXLE|^EJE (DE )?(LA )?RUEDA", ("eje_rueda",)),
    (r"RADIATOR|THERMOSTAT|WATER PUMP|RADIADOR|TERMOSTATO|BOMBA DE AGUA", ("refrigeracion",)),
    (r"MASTER CYLINDER|BOMBA DE FRENO", ("bomba_freno", "liquido_frenos")),
    (r"CALIPER|MORDAZA", ("pastillas", "liquido_frenos")),
    (r"FRONT FORK|FORK ASSY|BARRA(S)? DE SUSPENSION|HORQUILLA", ("suspension_del",)),
    (r"SHOCK ABSORBER|REAR CUSHION|AMORTIGUADOR", ("suspension_tras",)),
    (r"MUFFLER|EXHAUST PIPE|MOFLE|EXHOSTO", ("escape",)),
]


def _plano(texto):
    return unicodedata.normalize("NFD", texto or "").encode("ascii", "ignore").decode().upper()


def componentes_de(descripcion, nombre=""):
    textos = [_plano(descripcion), _plano(nombre)]
    # Tornillos, empaques, sellos y demás herraje no llevan la cifra de la pieza a la que sujetan
    if re.match(r"(BOLT|SCREW|NUT|WASHER|O-RING|GASKET|CLIP|PIN|SEAL|COVER|BRACKET|HOSE|SPRING|HOLDER|"
                r"TORNILLO|TUERCA|ARANDELA|EMPAQUE|SELLO|TAPA|SOPORTE|MANGUERA|RESORTE)\b", textos[0]):
        return ()
    vistos = []
    for patron, comps in _PIEZAS:
        if any(re.search(patron, t) for t in textos if t):
            vistos += [c for c in comps if c not in vistos]
    return tuple(vistos)


def lado_de_lamina(pieza):
    """El lado según la pieza de la lámina («freno_del», «llanta_tras»)."""
    return "del" if (pieza or "").endswith("_del") else "tras" if (pieza or "").endswith("_tras") else ""


def para_pieza(ficha, descripcion, nombre, pieza_lamina, pares=False):
    """Bloque «Datos de taller» de una pieza del despiece: {filas, origen, nota} o None."""
    componentes = componentes_de(descripcion, nombre)
    if not componentes:
        return None
    hallados = filas(datos_de(ficha, componentes, lado_de_lamina(pieza_lamina), pares))
    return {"filas": hallados, "origen": origen(ficha), "nota": nota(ficha)} if hallados else None


def agregar_a_guias(guias, laminas, linea, usuario):
    """Pone «taller» en las guías de las piezas (copias: las guías salen de la caché compartida entre usuarios)."""
    ve, pares = permisos(usuario)
    ficha = de_linea(linea) if ve else None
    if not ficha:
        return guias
    for lamina in laminas:
        for parte in lamina["partes"]:
            clave = str(parte["id"])
            bloque = clave in guias and para_pieza(ficha, parte.get("descripcion"), parte.get("nombre"), lamina.get("pieza"), pares)
            if bloque:
                guias[clave] = {**guias[clave], "taller": bloque}
    return guias


def para_diagnostico(linea, clave, subgrupo, usuario):
    """Bloque del resultado del diagnóstico guiado: {filas, pares, origen, nota, url} o None."""
    ve, pares = permisos(usuario)
    ficha = de_linea(linea) if ve else None
    if not ficha:
        return None
    lado = {"Delantero": "del", "Trasero": "tras"}.get(subgrupo, "")
    datos = datos_de(ficha, componentes_del_diagnostico(clave), lado, pares)
    # Los pares van aparte para plegarlos: en frenos o suspensión son muchos y tapan los límites
    pares_filas = filas({"torques": datos.pop("torques", [])})
    hallados = filas(datos)
    return {"filas": hallados, "pares": pares_filas, "origen": origen(ficha), "nota": nota(ficha),
            "url": reverse("garaje:datos_taller", args=[slug_linea(linea)])}


def datos_de(ficha, componentes, lado="", pares=False):
    """Cifras de la ficha para esos componentes: {limites, holguras, fluidos, torques} (vacío si no hay nada)."""
    salida = {}
    for lista in ("limites", "holguras", "fluidos", "torques"):
        if lista == "torques" and not pares:
            continue
        hallados = [e for e in ficha[lista] if e["comp"] in componentes and (not lado or e.get("lado") in (None, "", lado))]
        if hallados:
            salida[lista] = hallados
    return salida


def nm(valor):
    """El par con coma decimal, como el resto de las cifras («17,2»)."""
    return str(valor).replace(".", ",")


def filas(datos):
    """Las cifras como [qué, cuánto, referencia] listas para pintar; «referencia» es la nota corta de una cifra."""
    con_lado = {"del": " (adelante)", "tras": " (atrás)"}
    out = [[e["pieza"] + con_lado.get(e.get("lado"), ""), e["limite"], e.get("referencia", "")] for e in datos.get("limites", [])]
    out += [[e["que"], f"{e['valor']} {e.get('unidad', '')}".strip(), e.get("referencia", "")] for e in datos.get("holguras", [])]
    out += [[e["que"], ", ".join(x for x in (e["especificacion"], e.get("cantidad")) if x), e.get("referencia", "")] for e in datos.get("fluidos", [])]
    out += [["Par: " + e["union"] + con_lado.get(e.get("lado"), ""), f"{nm(e['nm'])} N·m" + (f". {e['nota']}" if e.get("nota") else ""), e.get("referencia", "")]
            for e in datos.get("torques", [])]
    out = [[que[:1].upper() + que[1:], cuanto, ref] for que, cuanto, ref in out]   # varias cifras vienen en minúscula
    return out


# ---------- Diagnóstico guiado ----------
# Resultado de garaje/diagnostico.py -> componentes que el taller mide. Se busca por fragmento de la clave.
_DIAGNOSTICO = [
    (r"valvula", ("valvulas",)), (r"cadenilla|distribu", ("distribucion",)), (r"bujia|chispa|encendido", ("bujia", "encendido")),
    (r"clutch|embrague", ("clutch",)), (r"correa|variador|cvt|rodillo", ("correa", "variador", "clutch")),
    (r"cadena|arrastre", ("cadena_arrastre",)), (r"freno|pastilla|disco|banda", ("pastillas", "disco", "bandas", "tambor", "liquido_frenos")),
    (r"bateria", ("bateria", "carga")), (r"carga|estator|regulador", ("carga",)), (r"arranque", ("arranque", "bateria")),
    (r"recalent|refriger|termostato", ("refrigeracion",)), (r"llanta|pinchazo", ("llanta", "rin")),
    (r"direccion", ("direccion",)), (r"suspension|barra|amortigua", ("suspension_del", "suspension_tras")),
    (r"rin|rodamiento|balinera|rueda", ("rin", "eje_rueda")), (r"aceite|humo|compres|biela|anillo|piston", ("cilindro_piston", "aceite_motor")),
    (r"aire", ("filtro_aire",)), (r"gasolina|inyec|carburador|ralenti", ("combustible",)),
]


def componentes_del_diagnostico(clave):
    plano = _plano(clave).lower()
    vistos = []
    for patron, comps in _DIAGNOSTICO:
        if re.search(patron, plano):
            vistos += [c for c in comps if c not in vistos]
    return tuple(vistos)
