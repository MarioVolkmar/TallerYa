"""Sección «Motos usadas» de /consola/: aprobar o rechazar publicaciones (moderación previa), con bitácora."""
from django.db.models import Case, IntegerField, Value, When

from consola.acciones import ErrorAccion, accion, motivo_de
from consola.paginacion import paginar

from .models import Publicacion

E = Publicacion.Estado
ESTADOS = dict(E.choices)


def pendientes():
    return Publicacion.objects.filter(estado=E.POR_REVISAR).count()


def _avisar(obj, titulo, texto):
    try:
        from notificaciones.servicios import notificar
        notificar(obj.vendedor, f"usada-{obj.pk}-{obj.estado}-{obj.actualizado:%Y%m%d%H%M}", titulo=titulo, texto=texto,
                  url="/usadas/mis/")
    except Exception:
        pass


@accion("usadas.aprobar", modelo=Publicacion, nombre="Aprobar publicación de usada",
        campos={"estado": ("Estado", lambda o: o.get_estado_display())},
        frase="Aprobó la publicación #{obj.pk} ({obj.titulo})", exito="Listo: {obj.titulo} quedó publicada por 30 días.")
def _aprobar(request, obj):
    if obj.estado not in (E.POR_REVISAR, E.RECHAZADA):
        raise ErrorAccion("Esa publicación no está por revisar.")
    obj.aprobar()
    obj.save()
    _avisar(obj, "Tu moto ya está publicada", f"{obj.titulo} se ve en Motos usadas hasta el {obj.vence:%d/%m}.")


@accion("usadas.rechazar", modelo=Publicacion, nombre="Rechazar publicación de usada",
        campos={"estado": ("Estado", lambda o: o.get_estado_display()), "motivo_rechazo": ("Motivo", lambda o: o.motivo_rechazo)},
        frase="Rechazó la publicación #{obj.pk} ({obj.titulo}). Motivo: {obj.motivo_rechazo}",
        exito="Listo: la publicación quedó rechazada; el vendedor ve el motivo.")
def _rechazar(request, obj):
    if obj.estado in (E.RECHAZADA, E.VENDIDA, E.RETIRADA):
        raise ErrorAccion("Esa publicación ya no se puede rechazar.")
    obj.estado = E.RECHAZADA
    obj.motivo_rechazo = motivo_de(request)[:200]
    obj.save(update_fields=["estado", "motivo_rechazo", "actualizado"])
    _avisar(obj, "Tu publicación necesita cambios", obj.motivo_rechazo)


def seccion(request):
    qs = Publicacion.objects.select_related("linea", "linea__marca", "barrio", "vendedor").prefetch_related("fotos")
    estado = request.GET.get("estado", "")
    if estado in ESTADOS:
        qs = qs.filter(estado=estado)
    else:
        estado = ""
    qs = qs.annotate(prioridad=Case(When(estado=E.POR_REVISAR, then=Value(0)), default=Value(1),
                                    output_field=IntegerField())).order_by("prioridad", "-creado")
    datos = paginar(request, qs, "usadas")
    return "usadas/consola_lista.html", {"estado": estado, "estados": ESTADOS.items(), "filas": datos["pagina"], **datos}
