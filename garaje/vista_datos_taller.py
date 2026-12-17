"""Ficha de taller: el resumen completo de un manual de servicio, para quien se escoja en la consola (por defecto,
talleres) y la administración. Pares de apriete y códigos, nunca al dueño."""
from django.contrib.auth.views import redirect_to_login
from django.http import Http404
from django.shortcuts import render

from consola.ajustes import ajuste

from . import diagnostico as dx
from . import fichas_manual


def _quienes():
    """Los que hoy pueden verla, para decírselo a quien no puede."""
    return [texto for clave, texto in (("datos_taller_ve_taller", "talleres publicados"),
                                       ("datos_taller_ve_mecanico", "mecánicos a domicilio aprobados"),
                                       ("datos_taller_ve_dueno", "cuentas registradas")) if ajuste(clave)]


def _negado(request):
    """None si puede verla; si no, a iniciar sesión o la página que dice quién la ve."""
    if fichas_manual.puede_ver_datos(request.user):
        return None
    if not request.user.is_authenticated:
        return redirect_to_login(request.get_full_path())
    return render(request, "garaje/datos_taller.html", {"negado": True, "quienes": _quienes()}, status=403)


def _privada(respuesta):
    respuesta["Cache-Control"] = "private, no-store"
    respuesta["X-Robots-Tag"] = "noindex, nofollow"
    return respuesta


def indice(request):
    negado = _negado(request)
    if negado:
        return negado
    marcas = {}
    for slug, f in fichas_manual.disponibles():
        marca, _, modelo = f["linea"].removeprefix("Auteco ").partition(" ")   # «Auteco Bajaj» y «Bajaj» son la misma
        marcas.setdefault(marca, []).append((slug, modelo or marca))
    return _privada(render(request, "garaje/datos_taller.html", {
        "marcas": list(marcas.items()), "pares": fichas_manual.puede_ver_pares(request.user)}))


def _con_lado(e, campo):
    return e[campo] + {"del": " (adelante)", "tras": " (atrás)"}.get(e.get("lado"), "")


def ficha(request, slug):
    negado = _negado(request)
    if negado:
        return negado
    f = fichas_manual.de_slug(slug)
    if not f:
        raise Http404("Sin ficha de taller")
    pares = fichas_manual.puede_ver_pares(request.user)
    limpio = (lambda texto: texto) if pares else fichas_manual.sin_codigos
    secciones = [
        ("pares", "Pares de apriete", [[_con_lado(e, "union"), f"{fichas_manual.nm(e['nm'])} N·m",
                                       ". ".join(x for x in (e.get("referencia"), e.get("nota")) if x)]
                                       for e in f["torques"]] if pares else []),
        ("limites", "Límites de desgaste", [[_con_lado(e, "pieza"), e["limite"], e.get("referencia", "")] for e in f["limites"]]),
        ("holguras", "Holguras y valores", [[_con_lado(e, "que"), f"{e['valor']} {e.get('unidad', '')}", e.get("referencia", "")] for e in f["holguras"]]),
        ("fluidos", "Fluidos", [[e["que"], e["especificacion"],
                              ". ".join(x for x in (e.get("cantidad"), e.get("referencia")) if x)] for e in f["fluidos"]]),
        ("codigos", "Códigos de falla", [[e["codigo"], e["parte"], e["que_revisar"]] for e in f["codigos"]] if pares else []),
    ]
    return _privada(render(request, "garaje/datos_taller.html", {
        "ficha": f, "origen": fichas_manual.origen(f), "secciones": [s for s in secciones if s[2]],
        "fallas": [dict(x, info=dx.URGENCIAS.get(x["urgencia"]), aviso=limpio(x.get("aviso")),
                        causas=[{"causa": limpio(c.get("causa")), "como_comprobar": limpio(c.get("como_comprobar"))}
                                for c in x["causas"]]) for x in f["fallas"]],
    }))
