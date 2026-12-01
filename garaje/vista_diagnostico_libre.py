"""«Describe la falla» en el diagnóstico guiado: texto libre → 2-3 causas del árbol y, si está prendido, la explicación
del modelo local, que llega aparte por fetch para no frenar la página.

Tres interruptores independientes de la consola (apagados por defecto):
- `diagnostico_semantico_activo`: búsqueda con embeddings, en el navegador (Transformers.js manda el vector en `qv`) o,
  si el equipo no puede, en el servidor. Apagado: solo la capa léxica (jerga + BM25).
- `diagnostico_ia_activo`: explicación del modelo local (usuarios registrados).
- `diagnostico_nube_activo`: lo mismo con un modelo en la nube (necesita llave; va antes que el local).
Con todos apagados no hay cuadro: queda el árbol guiado. Cada búsqueda y cada clic a la ficha o al taller se
registra con su camino (navegador / servidor_semantico / servidor_lexico, y la IA que explicó, si la hubo) para
comparar en las métricas con el árbol guiado."""
import time

from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.http import require_POST

from consola.ajustes import ajuste
from metricas.nucleo import registrar_evento

from . import diagnostico as dx
from . import diagnostico_ia as ia
from . import diagnostico_libre as libre

SESION = "diag_descripcion"
SESION_IA = "diag_ia_motor"  # qué IA explicó la búsqueda actual
SESION_VIA = "diag_via_sintoma"  # síntoma al que llegó desde una tarjeta (ese paso al taller no es del árbol)
CAMINOS = ("navegador", "servidor_semantico", "servidor_lexico")


def semantico_activo():
    return bool(ajuste("diagnostico_semantico_activo"))


def cuadro_activo():
    return semantico_activo() or ia.activo()


def descripcion_guardada(request, maximo=libre.MAX_TEXTO):
    """La última descripción que la persona escribió (en su sesión), para prellenar el mensaje al taller."""
    texto = request.session.get(SESION, "") if hasattr(request, "session") else ""
    return texto[:maximo] if isinstance(texto, str) and cuadro_activo() else ""


def registrar_clic(request, destino):
    """?via=libre.<camino>.<puesto> en los enlaces de las tarjetas: cuenta el clic a la ficha o al taller. Sin `via`,
    el resultado (o el paso al taller) es del árbol guiado."""
    partes = request.GET.get("via", "").split(".")
    sintoma = request.GET.get("s", "")
    if len(partes) == 3 and partes[0] == "libre" and partes[1] in CAMINOS and partes[2] in ("1", "2", "3"):
        con_ia = request.session.get(SESION_IA)
        registrar_evento(request, "diag_libre_clic", camino=partes[1], destino=destino, puesto=int(partes[2]),
                         **({"ia": con_ia} if con_ia else {}))
        request.session[SESION_VIA] = sintoma
    elif not partes[0] and not (destino == "taller" and sintoma and request.session.get(SESION_VIA) == sintoma):
        if destino == "ficha":
            request.session.pop(SESION_VIA, None)
        registrar_evento(request, "diag_arbol", destino=destino)


def contexto_libre(request, base, fijos, t, r):
    """Datos del cuadro «Describe la falla» para el paso del síntoma. Con ?q= busca y guarda la descripción."""
    if not cuadro_activo():
        return {}
    from .vista_diagnostico import _url
    semantico = semantico_activo()
    q = libre.limpiar(request.GET.get("q", ""))
    datos = {"libre_activo": True, "libre_semantico": semantico, "libre_q": q or descripcion_guardada(request),
             "libre_nube": request.user.is_authenticated and ia.motor() == "nube",
             "libre_fijos": {k: v for k, v in fijos.items() if v not in (None, "")}}
    if "q" in request.GET and not q:
        request.session.pop(SESION, None)  # la borró a propósito
    if not q:
        return datos
    request.session[SESION] = q
    request.session.pop(SESION_IA, None)
    inicio = time.perf_counter()
    vector = libre.vector_de_navegador(request.GET.get("qv", "")) if semantico else None
    candidatos, camino = libre.buscar_con_camino(q, t, r, semantico=semantico, vector=vector)
    for puesto, c in enumerate(candidatos, 1):
        via = f"libre.{camino}.{puesto}"
        c["url"] = _url(base, **fijos, s=c["sintoma"], **c["respuestas"], via=via)
        c["enviar_url"] = _url(reverse("garaje:diagnostico_enviar"), **fijos, s=c["sintoma"], **c["respuestas"], via=via)
        c["urgencia_info"] = dx.URGENCIAS[c["res"]["urgencia"]]
        c["seguridad"] = libre.es_de_seguridad(c["res"])
    ms = round((time.perf_counter() - inicio) * 1000, 1)
    registrar_evento(request, "diag_libre_busqueda", camino=camino, resultados=len(candidatos))
    datos.update(libre=candidatos, libre_buscado=True, libre_ms=ms, libre_camino=camino,
                 libre_ia=ia.disponible(request.user) and bool(candidatos))
    return datos


@require_POST
def explicar(request):
    """Fragmento con la explicación del modelo local, o 204 (la página se queda con la fase 1)."""
    if not ia.disponible(request.user):
        raise Http404
    from .models import Despiece
    from .vista_diagnostico import _motos_del_usuario
    q = libre.limpiar(request.POST.get("q", ""))
    linea, t = None, request.POST.get("t", "")
    if request.POST.get("moto", "").isdigit():
        moto = next((m for m in _motos_del_usuario(request) if m.pk == int(request.POST["moto"])), None)
        linea = getattr(moto, "linea", None)
    elif request.POST.get("despiece", "").isdigit():
        d = Despiece.objects.filter(pk=int(request.POST["despiece"]), activo=True).select_related("linea").first()
        linea = getattr(d, "linea", None)
    t = getattr(linea, "transmision", "") or t
    r = getattr(linea, "refrigeracion", "") or ""
    # Los ids que se ven en la página solo acotan la elección: se rearman desde el árbol de esa moto (los que no
    # existan en él se descartan) y, si no queda ninguno, se recalculan con la capa léxica
    candidatos = libre.candidatos_por_claves(request.POST.get("ids", "").split(",")[:libre.MAX_CANDIDATOS], t, r)         or libre.buscar(q, t, r, semantico=False)
    cual = ia.motor()
    salida = ia.explicar(q, candidatos, request.user)
    registrar_evento(request, "diag_libre_ia", motor=cual, resultado="ok" if salida else "sin_respuesta")
    if salida:
        request.session[SESION_IA] = cual
    if not salida:
        return HttpResponse(status=204)
    return render(request, "garaje/_diag_ia.html", {"ia": salida})
