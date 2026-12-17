"""Sección «Datos de taller»: revisar, moto por moto, lo resumido de los manuales de servicio y marcarlo.

Se lee el JSON directo del disco (sin la caché ni los interruptores del sitio): hay que poder revisarlo antes de
publicarlo, y ver enseguida si cambió.
"""
import hashlib
import json
import re

from django import forms
from django.http import Http404

from garaje import fichas_manual as fm

from .. import reloj
from ..acciones import ErrorAccion, accion
from ..models import RevisionFicha

E = RevisionFicha.Estado

LISTAS = (("torques", "Pares de apriete"), ("limites", "Límites de desgaste"), ("holguras", "Holguras y valores"),
          ("fluidos", "Fluidos"), ("fallas", "Si falla"), ("codigos", "Códigos de falla"), ("revisiones", "Revisiones"))
# Orden de las columnas: primero qué es y su valor; al final de dónde salió. Una clave nueva sale igual, sin traducir.
COLUMNAS = {"sintoma": "Síntoma", "urgencia": "Urgencia", "codigo": "Código", "parte": "Parte", "que_revisar": "Qué revisar",
            "union": "Unión", "nm": "N·m", "pieza": "Pieza", "limite": "Límite", "nuevo": "Nuevo", "referencia": "Referencia", "que": "Qué",
            "valor": "Valor", "unidad": "Unidad", "especificacion": "Especificación", "cantidad": "Cantidad",
            "accion": "Acción", "km": "Km", "meses": "Meses", "causas": "Causas", "aviso": "Aviso", "nota": "Nota",
            "lado": "Lado", "comp": "Componente", "sistema": "Sistema", "fuente": "Fuente", "pag": "Página"}
DATOS_FUENTE = {"nombre": "Documento", "anio": "Año", "mercado": "Mercado", "codigo": "Código"}


def leer(slug):
    """(ficha, huella) leídas del disco, o None. La huella es del contenido: no cambia por saltos de línea."""
    ruta = fm.CARPETA / f"{slug}.json"
    if not re.fullmatch(r"[a-z0-9_]+", slug or "") or not ruta.is_file():
        return None
    ficha = json.loads(ruta.read_text(encoding="utf-8"))
    canonico = json.dumps(ficha, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return ficha, hashlib.sha256(canonico.encode()).hexdigest()


def estado_de(revision, huella):
    """(estado que vale hoy, ¿cambió la ficha desde que se revisó?)."""
    if not revision or revision.estado == E.SIN_REVISAR:
        return E.SIN_REVISAR, False
    if revision.huella != huella:
        return E.SIN_REVISAR, True
    return E(revision.estado), False


def _fila(slug, ficha, huella, revision):
    estado, cambio = estado_de(revision, huella)
    return {"slug": slug, "linea": ficha["linea"], "estado": estado, "estado_nombre": estado.label, "cambio": cambio,
            "revision": revision, "aproximado": ficha.get("aproximado"), "diferencias": len(ficha.get("diferencias") or [])}


class FiltroFichas(forms.Form):
    q = forms.CharField(required=False, max_length=80)
    estado = forms.ChoiceField(required=False, choices=[("", "Todos")] + E.choices,
                               widget=forms.Select(attrs={"class": "cs-campo campo"}))


@accion("fichas.revisar", modelo=RevisionFicha, nombre="Revisar ficha de taller",
        campos={"estado": ("Estado", lambda r: r.get_estado_display()), "nota": ("Nota", lambda r: r.nota),
                "huella": ("Versión de la ficha", lambda r: r.huella[:8])},
        frase="Marcó la ficha de taller de {obj} como «{d[estado]}»", exito="Guardado: {obj}, {d[estado]}.")
def _revisar(request, obj):
    ficha = leer(obj.slug)
    estado = request.POST.get("estado")
    nota = request.POST.get("nota", "").replace("\r\n", "\n").strip()[:1000]
    if not ficha or estado not in E.values:
        raise ErrorAccion("Elige un estado.")
    if request.POST.get("huella") != ficha[1]:
        raise ErrorAccion("La ficha cambió mientras la revisabas. Recarga la página y revísala de nuevo.")
    if estado == E.POR_CORREGIR and len(nota) < 4:
        raise ErrorAccion("Escribe en la nota qué hay que corregir.")
    obj.estado, obj.nota, obj.huella, obj.linea = estado, nota, ficha[1], ficha[0]["linea"]
    obj.revisado_por = request.user
    obj.revisado_por_nombre = (request.user.get_full_name() or request.user.email or request.user.username)[:200]
    obj.revisado_en = reloj.ahora()
    obj.save()


def _texto(clave, valor):
    if clave == "lado":
        return {"del": "Adelante", "tras": "Atrás"}.get(valor, valor)
    if clave == "nm":
        return fm.nm(valor)
    return valor


def _tabla(clave, titulo, filas):
    presentes = {k for e in filas for k, v in e.items() if v not in (None, "", [])}
    columnas = [k for k in COLUMNAS if k in presentes] + sorted(presentes - set(COLUMNAS))
    salida = []
    for e in filas:
        celdas = []
        for k in columnas:
            v = e.get(k)
            lista = ([" · ".join(str(x) for x in c.values() if x) if isinstance(c, dict) else str(c) for c in v]
                     if isinstance(v, list) else None)
            vacio = v in (None, "", [])
            celdas.append({"etq": COLUMNAS.get(k, k), "lista": lista,
                           "texto": "" if vacio or lista is not None else _texto(k, v)})
        salida.append(celdas)
    return {"clave": clave, "titulo": titulo, "columnas": [COLUMNAS.get(k, k) for k in columnas], "filas": salida}


def _detalle(slug):
    leida = leer(slug)
    if not leida:
        raise Http404("Sin ficha de taller.")
    ficha, huella = leida
    revision = RevisionFicha.objects.filter(slug=slug).first()
    fuentes = [(clave.replace("_", " ").capitalize(),
                [(DATOS_FUENTE.get(k, k), v) for k, v in datos.items() if v] if isinstance(datos, dict) else [("Documento", datos)])
               for clave, datos in (ficha.get("fuentes") or {}).items()]
    return "consola/ficha_manual.html", {
        "f": _fila(slug, ficha, huella, revision), "huella": huella, "fuentes": fuentes, "estados": E.choices,
        "nota_aproximado": ficha.get("nota_aproximado", ""), "diferencias_ficha": ficha.get("diferencias") or [],
        "tablas": [_tabla(c, t, ficha.get(c) or []) for c, t in LISTAS],
    }


def seccion(request):
    if request.GET.get("ficha"):
        return _detalle(request.GET["ficha"])
    revisiones = {r.slug: r for r in RevisionFicha.objects.all()}
    filas = []
    for ruta in sorted(fm.CARPETA.glob("*.json")):
        ficha, huella = leer(ruta.stem)
        filas.append(_fila(ruta.stem, ficha, huella, revisiones.get(ruta.stem)))
    contadores = [(valor, nombre, sum(f["estado"] == valor for f in filas)) for valor, nombre in E.choices]
    form = FiltroFichas(request.GET)
    datos = form.cleaned_data if form.is_valid() else {}
    q, estado = (datos.get("q") or "").strip().lower(), datos.get("estado")
    total = len(filas)
    filas = [f for f in filas if (not q or q in f["linea"].lower()) and (not estado or f["estado"] == estado)]
    return "consola/fichas.html", {"form": form, "filas": filas, "total": total, "contadores": contadores,
                                   "filtrado": bool(q or estado)}
