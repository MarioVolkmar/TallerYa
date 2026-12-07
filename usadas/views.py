"""Marketplace de motos usadas. Todo /usadas/ da 404 con el interruptor apagado (config/piloto.py). Sello y puntaje
salen solo si inspecciones también está prendido."""
from urllib.parse import quote

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import Case, IntegerField, Q, Value, When
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from consola.ajustes import ajuste
from garaje.models import LineaMoto
from talleres.models import Barrio, Marca

from .forms import FiltrosForm, PublicacionForm
from .models import MAX_FOTOS, FotoPublicacion, Publicacion
from .video_archivo import MAX_MB, MAX_SEGUNDOS
from .zonas import mapa as mapa_zona
from .zonas import zona

E = Publicacion.Estado
POR_PAGINA = 24


def _certificada_q():
    from inspecciones.models import PUNTAJE_SELLO
    hoy = timezone.localdate()
    return (Q(inspeccion__estado="terminada", inspeccion__vence__gte=hoy, inspeccion__puntaje__gte=PUNTAJE_SELLO,
              inspeccion__paquete__incluye_tecnica=True)
            & ~Q(inspeccion__legal__runt_estado="problema") & ~Q(inspeccion__legal__simit_estado="problema"))


def lista(request):
    filtros = FiltrosForm(request.GET or None)
    qs = (Publicacion.objects.visibles()
          .select_related("linea", "linea__marca", "barrio", "inspeccion", "inspeccion__paquete", "inspeccion__legal")
          .prefetch_related("fotos"))
    con_sello = ajuste("inspecciones_activo")
    f = filtros.cleaned_data if filtros.is_valid() else {}
    if f.get("marca"):
        qs = qs.filter(Q(linea__marca__nombre__iexact=f["marca"]) | Q(linea__isnull=True, marca_texto__iexact=f["marca"]))
    if f.get("linea"):
        qs = qs.filter(linea_id=f["linea"])
    if f.get("precio_min"):
        qs = qs.filter(precio__gte=f["precio_min"])
    if f.get("precio_max"):
        qs = qs.filter(precio__lte=f["precio_max"])
    if f.get("anio_min"):
        qs = qs.filter(modelo__gte=f["anio_min"])
    if f.get("anio_max"):
        qs = qs.filter(modelo__lte=f["anio_max"])
    zona = f.get("zona") or (str(f["barrio"]) if f.get("barrio") else "")
    if zona.startswith("m:"):
        qs = qs.filter(barrio__ciudad=zona[2:])
    elif zona.isdigit():
        qs = qs.filter(barrio_id=int(zona))
    if con_sello:
        if f.get("certificadas"):
            qs = qs.filter(_certificada_q())
        qs = qs.annotate(destacada=Case(When(_certificada_q(), then=Value(1)), default=Value(0),
                                        output_field=IntegerField())).order_by("-destacada", "-publicada")
    pagina = Paginator(qs, POR_PAGINA).get_page(request.GET.get("pagina"))
    sin_pagina = request.GET.copy()
    sin_pagina.pop("pagina", None)
    sin_cert = sin_pagina.copy()
    sin_cert.pop("certificadas", None)
    marcas = Marca.objects.filter(lineas__publicaciones__in=Publicacion.objects.visibles()).distinct().order_by("nombre")
    lineas = (LineaMoto.objects.filter(publicaciones__in=Publicacion.objects.visibles()).select_related("marca").distinct()
              .order_by("marca__nombre", "nombre"))
    barrios = Barrio.objects.filter(publicaciones_usadas__in=Publicacion.objects.visibles()).distinct()
    zonas = {}  # municipio → barrios con motos publicadas, para el filtro agrupado
    for b in barrios:
        zonas.setdefault(b.ciudad, []).append(b)
    return render(request, "usadas/lista.html", {
        "publicaciones": pagina, "pagina": pagina, "total": pagina.paginator.count, "consulta": sin_pagina.urlencode(), "consulta_sin_cert": sin_cert.urlencode(), "filtros": f, "marcas": marcas, "lineas": lineas,
        "barrios": barrios, "zonas": zonas, "zona": zona, "con_sello": con_sello, "hay_filtros": any(f.values()) if f else False})


def detalle(request, pk):
    p = get_object_or_404(Publicacion.objects.select_related("linea", "linea__marca", "barrio", "inspeccion",
                                                             "inspeccion__paquete", "inspeccion__legal"), pk=pk)
    propia = request.user.is_authenticated and (p.vendedor_id == request.user.pk or request.user.is_staff)
    if not p.visible and not propia:
        raise Http404
    con_sello = ajuste("inspecciones_activo")
    texto = f"Hola, vi tu {p.titulo} en TallerYa ({request.build_absolute_uri(p.get_absolute_url())}). ¿Sigue disponible?"
    return render(request, "usadas/detalle.html", {
        "p": p, "propia": propia, "con_sello": con_sello, "fotos": list(p.fotos.all()),
        "tiene_video": 1 if p.tiene_video else 0,
        "inspeccion": p.inspeccion_vigente if con_sello else None, "mapa": mapa_zona(p.barrio), "pin": p.pin,
        "whatsapp": f"https://wa.me/{p.whatsapp}?text={quote(texto)}"})


# Sugerencias tocables de la descripción: (texto del botón, línea que se agrega; el cursor queda al final)
SUGERENCIAS = [
    ("SOAT", "SOAT vence: "), ("Técnico-mecánica", "Técnico-mecánica vence: "),
    ("Único dueño", "Único dueño."), ("Papeles al día", "Papeles al día."), ("Impuestos al día", "Impuestos al día."),
    ("Concesionario", "Mantenimientos en concesionario: "),
    ("Llantas nuevas", "Llantas nuevas."), ("Motivo de venta", "Motivo de venta: "),
]


def _precio_certificacion():
    """(slug, precio) del paquete activo más barato que incluye la revisión técnica; None si no hay."""
    from inspecciones.models import Paquete
    p = Paquete.objects.filter(activo=True, incluye_tecnica=True).order_by("precio").first()
    return (p.slug, p.precio) if p else None


def _contexto_formulario(**extra):
    certificar = _precio_certificacion() if ajuste("inspecciones_activo") else None
    return {"certificar": certificar, "zonas_centros": {str(b.pk): zona(b)[:2] for b in Barrio.objects.all() if zona(b)},
            "centro_valle": (6.2442, -75.5812), "max_fotos": MAX_FOTOS, "sugerencias": SUGERENCIAS, "video_segundos": MAX_SEGUNDOS, "video_mb": MAX_MB, **extra}


def _guardar_video(form, p, anterior):
    """Si llegó un video nuevo o se pidió quitarlo, borra del disco el archivo anterior (`anterior`: su nombre)."""
    nuevo = "video_archivo" in form.changed_data and form.cleaned_data.get("video_archivo")
    if form.cleaned_data.get("quitar_video") and not nuevo:
        p.video_archivo = ""
    if anterior and anterior != (p.video_archivo.name or ""):
        p.video_archivo.storage.delete(anterior)


def _guardar_fotos(publicacion, fotos):
    inicio = publicacion.fotos.count()
    for n, foto in enumerate(fotos):
        FotoPublicacion.objects.create(publicacion=publicacion, imagen=foto, orden=inicio + n)


@login_required
def publicar(request):
    perfil = getattr(request.user, "motociclista", None)
    form = PublicacionForm(request.POST or None, request.FILES or None,
                           initial={"whatsapp": perfil.celular[2:] if perfil else ""})
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            p = form.save(commit=False)
            p.vendedor = request.user
            p.save()
            _guardar_fotos(p, form.cleaned_data["fotos"])
        messages.success(request, "Recibimos tu publicación. La revisamos y la publicamos en menos de 24 horas.")
        return redirect("usadas:mis")
    return render(request, "usadas/publicar.html", _contexto_formulario(form=form))


def _propia(request, pk):
    return get_object_or_404(Publicacion, pk=pk, vendedor=request.user)


@login_required
def editar(request, pk):
    p = _propia(request, pk)
    if p.estado in (E.VENDIDA, E.RETIRADA):
        raise Http404
    form = PublicacionForm(request.POST or None, request.FILES or None, instance=p, fotos_actuales=p.fotos.count())
    anterior = p.video_archivo.name or ""
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            p = form.save(commit=False)
            _guardar_video(form, p, anterior)
            p.estado = E.POR_REVISAR  # todo cambio vuelve a moderación
            p.save()
            _guardar_fotos(p, form.cleaned_data["fotos"])
        messages.success(request, "Guardamos los cambios. La revisamos de nuevo antes de mostrarla.")
        return redirect("usadas:mis")
    return render(request, "usadas/publicar.html", _contexto_formulario(form=form, p=p, fotos=p.fotos.all()))


@login_required
@require_POST
def borrar_foto(request, pk, foto):
    p = _propia(request, pk)
    obj = get_object_or_404(FotoPublicacion, pk=foto, publicacion=p)
    if p.fotos.count() <= 1:
        messages.error(request, "La publicación necesita al menos una foto.")
    else:
        obj.imagen.delete(save=False)
        obj.delete()
    return redirect("usadas:editar", pk=p.pk)


@login_required
@require_POST
def cerrar(request, pk):
    """El vendedor la marca vendida o la retira."""
    p = _propia(request, pk)
    nuevo = request.POST.get("estado")
    if nuevo not in (E.VENDIDA, E.RETIRADA):
        raise Http404
    p.estado = nuevo
    p.save(update_fields=["estado", "actualizado"])
    messages.success(request, "¡Felicitaciones por la venta!" if nuevo == E.VENDIDA else "Retiraste la publicación.")
    return redirect("usadas:mis")


@login_required
def mis(request):
    publicaciones = request.user.publicaciones.select_related("linea", "linea__marca", "inspeccion", "inspeccion__paquete",
                                                             "inspeccion__legal").prefetch_related("fotos")
    return render(request, "usadas/mis.html", {"publicaciones": publicaciones, "con_sello": ajuste("inspecciones_activo"),
                                               "hoy": timezone.localdate()})
