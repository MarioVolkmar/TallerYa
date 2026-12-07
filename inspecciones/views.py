"""Inspecciones: página informativa, pedido, pago (Nequi o simulado en local), seguimiento, informe PDF, verificación
pública y panel del inspector. Todo /inspecciones/ y /verificar/ da 404 con el interruptor apagado (config/piloto.py)."""
import mimetypes
from pathlib import Path
from urllib.parse import quote

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Prefetch
from django.http import FileResponse, Http404, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from consola.ajustes import ajuste

from . import servicios
from . import protocolo as protocolos
from .forms import AgendarForm, ConclusionForm, DatosMotoForm, FotoLlegadaForm, LegalForm, PedidoForm, ResultadoForm
from .models import (DESCARGO, DIAS_VIGENCIA, PUNTAJE_SELLO, FotoLlegada, Inspeccion, Paquete, Protocolo, Resultado,
                     puede_inspeccionar)

E = Inspeccion.Estado


def _publicacion_propia(request):
    """Publicación de usadas que el vendedor quiere certificar (?publicacion=ID), solo si es suya."""
    pk = request.GET.get("publicacion") or request.POST.get("publicacion")
    if not (pk and str(pk).isdigit()):
        return None
    try:
        from usadas.models import Publicacion
    except ImportError:
        return None
    return Publicacion.objects.filter(pk=pk, vendedor=request.user).select_related("linea").first()


def informacion(request):
    paquetes = Paquete.objects.filter(activo=True)
    return render(request, "inspecciones/informacion.html", {
        "paquetes": paquetes, "descargo": DESCARGO, "dias_vigencia": DIAS_VIGENCIA, "puntaje_sello": PUNTAJE_SELLO,
        "consulta": request.GET.urlencode()})


@login_required
def pedir(request, slug):
    paquete = get_object_or_404(Paquete, slug=slug, activo=True)
    publicacion = _publicacion_propia(request)
    inicial = {k: request.GET[k] for k in ("placa", "enlace_anuncio") if request.GET.get(k)}
    perfil = getattr(request.user, "motociclista", None)
    if perfil:
        inicial.setdefault("telefono", perfil.celular)
    if publicacion:
        inicial.update(linea=publicacion.linea_id, moto_texto="" if publicacion.linea_id else f"{publicacion.marca_texto} {publicacion.moto_texto}".strip(), modelo=publicacion.modelo,
                       barrio=publicacion.barrio_id, enlace_anuncio=request.build_absolute_uri(publicacion.get_absolute_url()))
    form = PedidoForm(request.POST or None, paquete=paquete, initial=inicial)
    if request.method == "POST" and form.is_valid():
        inspeccion = form.save(commit=False)
        inspeccion.comprador = request.user
        inspeccion.paquete = paquete
        inspeccion.precio = paquete.precio
        inspeccion.publicacion_id = publicacion.pk if publicacion else None
        inspeccion.save()
        messages.success(request, "Recibimos tu pedido. Haz el pago para agendar la inspección.")
        return redirect(inspeccion)
    return render(request, "inspecciones/pedir.html", {"paquete": paquete, "form": form, "publicacion": publicacion,
                                                        "descargo": DESCARGO})


@login_required
def mis(request):
    return render(request, "inspecciones/mis.html", {
        "inspecciones": request.user.inspecciones.select_related("paquete", "linea", "linea__marca")})


def _de(request, pk):
    inspeccion = get_object_or_404(Inspeccion.objects.select_related("paquete", "linea", "linea__marca", "cita",
                                                                     "barrio", "comprador"), pk=pk)
    if inspeccion.comprador_id != request.user.pk and not puede_inspeccionar(request.user):
        raise Http404
    return inspeccion


@login_required
def detalle(request, pk):
    inspeccion = _de(request, pk)
    texto = (f"Hola TallerYa, pagué la inspección #{inspeccion.pk} ({inspeccion.paquete}) por "
             f"${inspeccion.precio:,}. Adjunto el comprobante.".replace(",", "."))
    return render(request, "inspecciones/detalle.html", {
        "i": inspeccion, "nequi": settings.PLUS_NEQUI, "descargo": DESCARGO,
        "whatsapp_pago": f"https://wa.me/{settings.TALLERYA_WHATSAPP}?text={quote(texto)}",
        "pago_simulado": settings.INSPECCIONES_PAGO_SIMULADO,
        "hallazgos": inspeccion.resultados.filter(estado__in=[Resultado.Estado.MAL, Resultado.Estado.REGULAR]),
        "url_verificar": request.build_absolute_uri(inspeccion.url_verificar()),
    })


def marcar_pagada(inspeccion, referencia):
    inspeccion.estado = E.PAGADA
    inspeccion.referencia_pago = referencia[:120]
    inspeccion.save(update_fields=["estado", "referencia_pago", "actualizado"])
    if inspeccion.fecha_preferida:
        servicios.agendar(inspeccion, inspeccion.fecha_preferida)
    elif not inspeccion.paquete.a_domicilio:
        servicios.preparar(inspeccion)  # remota: no hay visita que agendar


@login_required
@require_POST
def simular_pago(request, pk):
    inspeccion = _de(request, pk)
    if not settings.INSPECCIONES_PAGO_SIMULADO or inspeccion.comprador_id != request.user.pk or inspeccion.estado != E.PEDIDA:
        raise Http404
    marcar_pagada(inspeccion, "Pago simulado (local)")
    messages.success(request, "Pago simulado: la inspección quedó pagada.")
    return redirect(inspeccion)


@login_required
@require_POST
def cancelar(request, pk):
    inspeccion = _de(request, pk)
    if inspeccion.comprador_id != request.user.pk or inspeccion.estado != E.PEDIDA:
        messages.error(request, "Esta inspección ya no se puede cancelar desde aquí. Escríbenos por WhatsApp.")
        return redirect(inspeccion)
    inspeccion.estado = E.CANCELADA
    inspeccion.save(update_fields=["estado", "actualizado"])
    messages.success(request, "Cancelaste el pedido.")
    return redirect("inspecciones:mis")


@login_required
def informe_pdf(request, pk):
    inspeccion = _de(request, pk)
    if inspeccion.estado != E.TERMINADA:
        raise Http404
    from .pdf import generar
    datos = generar(inspeccion, request.build_absolute_uri(inspeccion.url_verificar()))
    respuesta = HttpResponse(datos, content_type="application/pdf")
    respuesta["Content-Disposition"] = f'inline; filename="inspeccion-tallerya-{inspeccion.codigo}.pdf"'
    respuesta["Cache-Control"] = "private, no-store"
    return respuesta


@login_required
def archivo(request, pk, tipo, rid=0):
    """Fotos y capturas (almacén privado): solo para quien pidió la inspección y el equipo."""
    inspeccion = _de(request, pk)
    if tipo == "punto":
        campo = get_object_or_404(Resultado, pk=rid, inspeccion=inspeccion).foto
    elif tipo == "llegada":
        campo = get_object_or_404(FotoLlegada, pk=rid, inspeccion=inspeccion).foto
    elif tipo in ("runt", "simit") and hasattr(inspeccion, "legal"):
        campo = getattr(inspeccion.legal, f"{tipo}_captura")
    else:
        raise Http404
    if not campo:
        raise Http404
    respuesta = FileResponse(campo.open("rb"), content_type=mimetypes.guess_type(campo.name)[0] or "image/jpeg")
    respuesta["Content-Disposition"] = f'inline; filename="foto{Path(campo.name).suffix}"'
    respuesta["Cache-Control"] = "private, no-store"
    respuesta["X-Content-Type-Options"] = "nosniff"
    return respuesta


@login_required
@require_POST
def al_garaje(request, pk):
    inspeccion = _de(request, pk)
    from garaje.views import MAX_MOTOS
    try:
        moto = servicios.pasar_al_garaje(inspeccion, request.user, MAX_MOTOS)
    except servicios.NoSePuede as error:
        messages.error(request, str(error))
        return redirect(inspeccion)
    messages.success(request, "¡Felicitaciones por la compra! La moto ya está en tu garaje con su plan de mantenimiento.")
    return redirect("garaje:moto", pk=moto.pk)


def _enmascarar(placa):
    return f"{placa[:3]}•••" if placa else ""


def _publicacion_de(request, inspeccion):
    """Publicación visible de usadas ligada al informe, para que «volver» lleve a esa moto. Con ?pub=<id> (enlace desde
    la publicación) se usa esa, solo si de verdad está ligada a este informe; si no, la más reciente."""
    if not ajuste("usadas_activo"):
        return None
    from usadas.models import Publicacion
    qs = Publicacion.objects.visibles().filter(inspeccion=inspeccion).select_related("linea", "linea__marca")
    pub = request.GET.get("pub", "")
    return (qs.filter(pk=pub).first() if pub.isdigit() else None) or qs.first()


def verificar(request, codigo):
    inspeccion = get_object_or_404(Inspeccion.objects.select_related("paquete", "linea", "linea__marca"),
                                   codigo=codigo.upper(), estado=E.TERMINADA)
    respuesta = render(request, "inspecciones/verificar.html", {
        "i": inspeccion, "placa": _enmascarar(inspeccion.placa),
        "publicacion": _publicacion_de(request, inspeccion),
        "legal": getattr(inspeccion, "legal", None) if inspeccion.paquete.incluye_legal else None})
    respuesta["X-Robots-Tag"] = "noindex"
    return respuesta


# --- Panel del inspector ------------------------------------------------------------------------------------------

def _solo_inspector(vista):
    @login_required
    def envoltura(request, *args, **kwargs):
        if not puede_inspeccionar(request.user):
            raise Http404
        return vista(request, *args, **kwargs)
    envoltura.__name__ = vista.__name__
    return envoltura


def contacto(inspeccion):
    """Enlaces para el perito: llamar, WhatsApp y mapa de la dirección (a domicilio)."""
    digitos = "".join(c for c in inspeccion.telefono if c.isdigit())
    internacional = f"57{digitos}" if len(digitos) == 10 else digitos
    lugar = ", ".join(x for x in (inspeccion.direccion, str(inspeccion.barrio or ""), "Medellín") if x)
    return {
        "tel": f"tel:+{internacional}" if digitos else "",
        "whatsapp": f"https://wa.me/{internacional}?text=" + quote(f"Hola, soy el perito de TallerYa para la inspección de la {inspeccion.nombre_moto}.") if digitos else "",
        "mapa": f"https://www.google.com/maps/search/?api=1&query={quote(lugar)}" if inspeccion.direccion else "",
    }


def _visibles(usuario, qs=None):
    """El perito ve solo los peritajes asignados a él; el equipo de TallerYa (staff) los ve todos."""
    qs = Inspeccion.objects.all() if qs is None else qs
    return qs if usuario.is_staff else qs.filter(inspector=usuario)


def _fecha_cita(i):
    return i.cita.fecha_preferida if i.cita else i.fecha_preferida


@_solo_inspector
def panel(request):
    """Agenda del perito: hoy (y lo atrasado), en revisión, próximas por día, por agendar, por pagar y terminadas."""
    qs = Inspeccion.objects.select_related("paquete", "linea", "linea__marca", "cita", "barrio", "comprador", "inspector")
    qs = _visibles(request.user, qs)
    mias = request.GET.get("mias") == "1" and request.user.is_staff
    if mias:
        qs = qs.filter(inspector=request.user)
    hoy = timezone.localdate()
    activas = list(qs.filter(estado__in=[E.AGENDADA, E.EN_CURSO]).order_by("cita__fecha_preferida", "cita__hora"))
    for i in activas:
        i.contacto, i.fecha_cita = contacto(i), _fecha_cita(i)
        i.atrasada = bool(i.estado == E.AGENDADA and i.fecha_cita and i.fecha_cita < hoy)
    de_hoy = [i for i in activas if i.fecha_cita and i.fecha_cita <= hoy and (i.estado == E.AGENDADA or i.fecha_cita == hoy)]
    en_curso = [i for i in activas if i.estado == E.EN_CURSO and i not in de_hoy]
    proximas = {}
    for i in activas:
        if i.estado == E.AGENDADA and (not i.fecha_cita or i.fecha_cita > hoy):
            proximas.setdefault(i.fecha_cita, []).append(i)
    por_agendar = list(qs.filter(estado=E.PAGADA).order_by("fecha_preferida"))
    for i in por_agendar:
        i.contacto, i.fecha_cita = contacto(i), None
    return render(request, "inspecciones/panel.html", {
        "hoy": hoy, "de_hoy": de_hoy, "en_curso": en_curso, "proximas": sorted(proximas.items(), key=lambda x: (x[0] is None, x[0] or hoy)),
        "por_agendar": por_agendar, "por_pagar": qs.filter(estado=E.PEDIDA).count(),
        "terminadas": qs.filter(estado=E.TERMINADA).order_by("-terminada")[:5], "mias": mias,
    })


def _faltan_otros(inspeccion):
    """Lo que falta para terminar fuera de los puntos (lo de los puntos lo cuenta el formulario en vivo)."""
    return [f for f in servicios.faltantes(inspeccion) if "sin revisar" not in f and "obligatoria" not in f]


@_solo_inspector
def panel_detalle(request, pk):
    inspeccion = get_object_or_404(
        _visibles(request.user).select_related("paquete", "linea", "linea__marca", "cita", "barrio", "comprador", "inspector")
        .prefetch_related(Prefetch("resultados", queryset=Resultado.objects.order_by("seccion_orden", "orden", "id"))),
        pk=pk)
    accion = request.POST.get("accion")
    if request.method == "POST":
        ancla = ""
        if accion == "pago" and inspeccion.estado == E.PEDIDA:
            marcar_pagada(inspeccion, request.POST.get("referencia", "").strip() or "Confirmado por el inspector")
            messages.success(request, "Pago confirmado.")
        elif accion == "agendar" and inspeccion.estado in (E.PAGADA, E.AGENDADA):
            form = AgendarForm(request.POST)
            if form.is_valid():
                servicios.agendar(inspeccion, form.cleaned_data["fecha"], form.cleaned_data["hora"])
                messages.success(request, "Quedó en la agenda de TallerYa Inspecciones.")
        elif accion == "empezar" and inspeccion.estado in (E.PAGADA, E.AGENDADA, E.EN_CURSO):
            servicios.preparar(inspeccion)
            if not inspeccion.inspector_id:
                Inspeccion.objects.filter(pk=inspeccion.pk).update(inspector=request.user)
            ancla = "#llegada"
        elif accion in ("datos", "conclusion") and inspeccion.estado == E.EN_CURSO:
            form = (DatosMotoForm if accion == "datos" else ConclusionForm)(request.POST, instance=inspeccion)
            if form.is_valid():
                form.save()
                messages.success(request, "Datos guardados." if accion == "datos" else "Conclusión guardada.")
            else:
                messages.error(request, "Revisa los datos de la moto.")
            ancla = "#llegada" if accion == "datos" else "#fin"
        elif accion == "legal" and inspeccion.estado == E.EN_CURSO and hasattr(inspeccion, "legal"):
            form = LegalForm(request.POST, request.FILES, instance=inspeccion.legal)
            if form.is_valid():
                legal = form.save(commit=False)
                legal.revisado = timezone.now()
                legal.save()
                messages.success(request, "Revisión legal guardada.")
            else:
                messages.error(request, " ".join(e for errs in form.errors.values() for e in errs))
            ancla = "#legal"
        elif accion == "terminar" and inspeccion.estado == E.EN_CURSO:
            faltan = servicios.faltantes(inspeccion)
            if faltan:
                messages.error(request, "Aún no se puede terminar: " + " ".join(faltan))
                ancla = "#fin"
            else:
                servicios.terminar(inspeccion)
                messages.success(request, f"Inspección terminada con {inspeccion.puntaje}/100. El cliente ya puede ver el informe.")
        return redirect(reverse("inspecciones:panel_detalle", args=[pk]) + ancla)
    resultados = list(inspeccion.resultados.all())
    secciones = {}
    for r in resultados:
        secciones.setdefault(r.seccion_orden, {"nombre": r.seccion, "descripcion": r.seccion_descripcion, "orden": r.seccion_orden, "filas": []})["filas"].append(
            (r, ResultadoForm(instance=r, prefix=f"r{r.pk}")))
    progreso = {g["orden"]: g for g in servicios.progreso(resultados)}
    ordenadas = [secciones[k] for k in sorted(secciones)]
    for k, s in enumerate(ordenadas):
        s["progreso"] = progreso[s["orden"]]
        s["siguiente"] = ordenadas[k + 1] if k + 1 < len(ordenadas) else None
    filas, total = servicios.puntajes(inspeccion, resultados)
    fotos = {f.vista: f for f in inspeccion.fotos_llegada.all()}
    return render(request, "inspecciones/panel_detalle.html", {
        "i": inspeccion, "secciones": ordenadas, "faltan": servicios.faltantes(inspeccion),
        "faltan_otros": _faltan_otros(inspeccion), "contacto": contacto(inspeccion),
        "datos_form": DatosMotoForm(instance=inspeccion), "conclusion_form": ConclusionForm(instance=inspeccion),
        "fotos_llegada": [(clave, nombre, fotos.get(clave)) for clave, nombre in FotoLlegada.Vista.choices],
        "legal_form": LegalForm(instance=inspeccion.legal) if hasattr(inspeccion, "legal") else None,
        "agendar_form": AgendarForm(initial={"fecha": _fecha_cita(inspeccion), "hora": inspeccion.cita.hora if inspeccion.cita else None}),
        "puntajes": filas, "total": total, "specs": inspeccion.specs(), "puntaje_sello": PUNTAJE_SELLO,
        "hechos": sum(r.estado != Resultado.Estado.PENDIENTE for r in resultados), "total_puntos": len(resultados),
    })


def _quiere_json(request):
    return request.headers.get("X-Requested-With") == "fetch"


@_solo_inspector
@require_POST
def punto(request, pk, rid):
    """Guarda un punto. Con fetch (autoguardado del formulario de campo) responde JSON con el progreso."""
    get_object_or_404(_visibles(request.user), pk=pk)
    resultado = get_object_or_404(Resultado, pk=rid, inspeccion_id=pk, inspeccion__estado=E.EN_CURSO)
    form = ResultadoForm(request.POST, request.FILES, instance=resultado, prefix=f"r{rid}")
    errores = []
    if form.is_valid():
        form.save()
    else:
        errores = [e for errs in form.errors.values() for e in errs]
        resultado.refresh_from_db()
    if _quiere_json(request):
        resultados = list(Resultado.objects.filter(inspeccion_id=pk))
        return JsonResponse({
            "ok": not errores, "errores": errores, "estado": resultado.estado, "falta_foto": resultado.falta_foto,
            "foto": reverse("inspecciones:archivo_punto", args=[pk, "punto", rid]) if resultado.foto else "",
            "progreso": servicios.progreso(resultados),
        }, status=200 if not errores else 400)
    if errores:
        messages.error(request, f"«{resultado.texto}»: " + " ".join(errores))
    return redirect(reverse("inspecciones:panel_detalle", args=[pk]) + f"#r{rid}")


@_solo_inspector
@require_POST
def foto_llegada(request, pk, vista):
    inspeccion = get_object_or_404(_visibles(request.user), pk=pk, estado=E.EN_CURSO)
    if vista not in FotoLlegada.Vista.values:
        raise Http404
    form = FotoLlegadaForm(request.POST, request.FILES)
    if form.is_valid():
        foto = FotoLlegada.objects.filter(inspeccion=inspeccion, vista=vista).first() or FotoLlegada(inspeccion=inspeccion, vista=vista)
        foto.foto = form.cleaned_data["foto"]
        foto.save()
        url = reverse("inspecciones:archivo_punto", args=[pk, "llegada", foto.pk])
        if _quiere_json(request):
            return JsonResponse({"ok": True, "foto": url})
        messages.success(request, "Foto guardada.")
    else:
        errores = [e for errs in form.errors.values() for e in errs]
        if _quiere_json(request):
            return JsonResponse({"ok": False, "errores": errores}, status=400)
        messages.error(request, " ".join(errores))
    return redirect(reverse("inspecciones:panel_detalle", args=[pk]) + "#llegada")


def _pdf_protocolo(protocolo):
    from .pdf import generar_protocolo
    respuesta = HttpResponse(generar_protocolo(protocolo), content_type="application/pdf")
    respuesta["Content-Disposition"] = f'inline; filename="protocolo-peritaje-tallerya-v{protocolo.version}.pdf"'
    respuesta["Cache-Control"] = "private, max-age=300"
    respuesta["X-Robots-Tag"] = "noindex"
    return respuesta


@_solo_inspector
def protocolo_pdf(request, version=None):
    protocolo = get_object_or_404(Protocolo, version=version) if version else protocolos.vigente()
    return _pdf_protocolo(protocolo)


def protocolo_compartido(request, firma):
    """Enlace firmado para el perito (sin cuenta), vence a los 30 días."""
    version = protocolos.leer_enlace(firma)
    if version is None:
        raise Http404
    return _pdf_protocolo(get_object_or_404(Protocolo, version=version))
