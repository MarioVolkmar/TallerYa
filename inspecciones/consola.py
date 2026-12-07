"""Sección «Inspecciones» de /consola/: pestañas «Inspecciones» (contadores por estado, perito, PDF) y «Protocolo»
(editor del borrador, versiones, PDF y enlace para el perito). El trabajo de campo va en /inspecciones/panel/."""
from urllib.parse import quote

from django.contrib.auth import get_user_model
from django.db.models import Count, Q

from consola.acciones import ErrorAccion, accion
from consola.paginacion import paginar

from . import protocolo as protocolos
from .forms import PuntoForm, SeccionForm
from .models import PESOS, AplicaPunto, Inspeccion, Protocolo, Punto, Seccion

E = Inspeccion.Estado
ESTADOS = dict(E.choices)
# Contadores (y filtro) de la lista, en el orden del trabajo
CONTADORES = [(E.PEDIDA, "Esperando el pago"), (E.PAGADA, "Por agendar"), (E.AGENDADA, "Agendadas"),
              (E.EN_CURSO, "En revisión"), (E.TERMINADA, "Terminadas"), (E.CANCELADA, "Canceladas")]


def pendientes():
    return Inspeccion.objects.filter(estado=E.PEDIDA).count()


def peritos():
    """Quienes pueden hacer peritajes: el equipo (staff) y los inspectores activos de TallerYa (sin taller aliado)."""
    User = get_user_model()
    return (User.objects.filter(is_active=True).filter(Q(is_staff=True) | Q(inspector__activo=True, inspector__taller__isnull=True))
            .order_by("first_name", "username").distinct())


def _nombre(usuario):
    return (usuario.get_full_name() or usuario.username) if usuario else ""


@accion("inspecciones.confirmar_pago", modelo=Inspeccion, nombre="Confirmar pago de inspección",
        campos={"estado": ("Estado", lambda o: o.get_estado_display()), "referencia_pago": ("Referencia", lambda o: o.referencia_pago)},
        frase="Confirmó el pago de la inspección #{obj.pk}", exito="Pago confirmado: la inspección #{obj.pk} quedó para agendar.")
def _confirmar(request, obj):
    if obj.estado != E.PEDIDA:
        raise ErrorAccion("Esa inspección no está esperando el pago.")
    from .views import marcar_pagada
    marcar_pagada(obj, request.POST.get("motivo", "").strip() or "Confirmado en la consola")


@accion("inspecciones.asignar_perito", modelo=Inspeccion, nombre="Asignar perito",
        campos={"inspector": ("Perito", lambda o: _nombre(o.inspector))},
        frase="Asignó el perito de la inspección #{obj.pk}", exito="Perito asignado a la inspección #{obj.pk}.")
def _asignar(request, obj):
    if obj.estado in (E.TERMINADA, E.CANCELADA):
        raise ErrorAccion("Esa inspección ya está cerrada.")
    valor = request.POST.get("perito", "")
    if not valor:
        obj.inspector = None
    else:
        obj.inspector = peritos().filter(pk=valor).first() if valor.isdigit() else None
        if not obj.inspector:
            raise ErrorAccion("Elige un perito de la lista.")
    obj.save(update_fields=["inspector", "actualizado"])


# --- Editor del protocolo (borrador) ------------------------------------------------------------------------------

def _errores(form):
    return " ".join(e for errs in form.errors.values() for e in errs)


CAMPOS_SECCION = {"nombre": ("Nombre", lambda o: o.nombre), "descripcion": ("Aviso", lambda o: o.descripcion),
                  "en_remota": ("En la remota", lambda o: o.en_remota), "orden": ("Orden", lambda o: o.orden),
                  "activo": ("Activa", lambda o: o.activo)}
CAMPOS_PUNTO = {"texto": ("Punto", lambda o: o.texto), "ayuda": ("Qué se mira", lambda o: o.ayuda),
                "peso": ("Peso", lambda o: o.peso), "critico": ("Crítico", lambda o: o.critico),
                "foto_obligatoria": ("Foto obligatoria", lambda o: o.foto_obligatoria),
                "aplica": ("Aplica", lambda o: o.get_aplica_display()), "orden": ("Orden", lambda o: o.orden),
                "activo": ("Activo", lambda o: o.activo)}


@accion("inspecciones.editar_seccion", modelo=Seccion, nombre="Editar sección del protocolo", campos=CAMPOS_SECCION,
        frase="Editó la sección «{obj.nombre}» del protocolo", exito="Sección guardada (borrador: publica una versión para usarla).")
def _editar_seccion(request, obj):
    form = SeccionForm(request.POST, instance=obj)
    if not form.is_valid():
        raise ErrorAccion(_errores(form))
    form.save()


@accion("inspecciones.agregar_seccion", modelo=Protocolo, nombre="Agregar sección al protocolo",
        campos={"secciones": ("Secciones en el borrador", lambda o: Seccion.objects.count())},
        frase="Agregó una sección al protocolo", exito="Sección agregada al borrador.")
def _agregar_seccion(request, obj):
    form = SeccionForm(request.POST)
    if not form.is_valid():
        raise ErrorAccion(_errores(form))
    seccion = form.save(commit=False)
    seccion.orden, seccion.activo = protocolos.siguiente_orden(), True
    seccion.save()


@accion("inspecciones.mover_seccion", modelo=Seccion, nombre="Ordenar secciones del protocolo", campos=CAMPOS_SECCION,
        frase="Movió la sección «{obj.nombre}» del protocolo", exito="Orden guardado.")
def _mover_seccion(request, obj):
    protocolos.mover(obj, -1 if request.POST.get("valor") == "-1" else 1)


@accion("inspecciones.agregar_punto", modelo=Seccion, nombre="Agregar punto al protocolo",
        campos={"puntos": ("Puntos de la sección", lambda o: o.puntos.count())},
        frase="Agregó un punto a la sección «{obj.nombre}» del protocolo", exito="Punto agregado al borrador.")
def _agregar_punto(request, obj):
    form = PuntoForm(request.POST)
    if not form.is_valid():
        raise ErrorAccion(_errores(form))
    punto = form.save(commit=False)
    punto.seccion, punto.orden, punto.activo = obj, protocolos.siguiente_orden(obj), True
    punto.save()


@accion("inspecciones.editar_punto", modelo=Punto, nombre="Editar punto del protocolo", campos=CAMPOS_PUNTO,
        frase="Editó el punto «{obj.texto}» del protocolo", exito="Punto guardado (borrador: publica una versión para usarlo).")
def _editar_punto(request, obj):
    form = PuntoForm(request.POST, instance=obj)
    if not form.is_valid():
        raise ErrorAccion(_errores(form))
    form.save()


@accion("inspecciones.mover_punto", modelo=Punto, nombre="Ordenar puntos del protocolo", campos=CAMPOS_PUNTO,
        frase="Movió el punto «{obj.texto}» del protocolo", exito="Orden guardado.")
def _mover_punto(request, obj):
    protocolos.mover(obj, -1 if request.POST.get("valor") == "-1" else 1)


@accion("inspecciones.publicar_protocolo", modelo=Protocolo, nombre="Publicar versión del protocolo",
        campos={"version": ("Versión vigente", lambda o: Protocolo.objects.first().version)},
        frase="Publicó una versión nueva del protocolo de peritaje", exito="Versión publicada: las inspecciones nuevas ya la usan.")
def _publicar(request, obj):
    if obj.pk != protocolos.vigente().pk:
        raise ErrorAccion("Ya hay una versión más nueva: recarga la página.")
    if not protocolos.hay_cambios(obj):
        raise ErrorAccion("El borrador es igual a la versión publicada.")
    if not protocolos.armar_contenido():
        raise ErrorAccion("El protocolo no puede quedar vacío.")
    protocolos.publicar(request.user, request.POST.get("motivo", "").strip())


# --- Vistas de la sección -----------------------------------------------------------------------------------------

def seccion(request):
    vista = request.GET.get("vista", "")
    if vista == "protocolo":
        return _protocolo(request)
    conteos = dict(Inspeccion.objects.values_list("estado").annotate(n=Count("pk")))
    qs = Inspeccion.objects.select_related("paquete", "linea", "linea__marca", "comprador", "cita", "inspector")
    estado = request.GET.get("estado", "")
    if estado in ESTADOS:
        qs = qs.filter(estado=estado)
    else:
        estado = ""
    datos = paginar(request, qs, "inspecciones")
    return "inspecciones/consola_lista.html", {
        "vista": "lista", "estado": estado, "estado_nombre": dict(CONTADORES).get(estado, ""), "filas": datos["pagina"], "peritos": list(peritos()),
        "contadores": [(clave, nombre, conteos.get(clave, 0)) for clave, nombre in CONTADORES],
        "total_todas": sum(conteos.values()), **datos}


def _protocolo(request):
    vigente = protocolos.vigente()
    secciones = list(Seccion.objects.prefetch_related("puntos"))
    for s in secciones:
        s.lista = sorted(s.puntos.all(), key=lambda p: (p.orden, p.pk))
        activos = [p for p in s.lista if p.activo]
        s.n_activos, s.n_criticos, s.n_fotos = len(activos), sum(p.critico for p in activos), sum(p.foto_obligatoria for p in activos)
    enlace = protocolos.enlace_compartir(request, vigente)
    texto = (f"Protocolo de peritaje TallerYa (versión {vigente.version}). Léelo antes de cada inspección: {enlace}")
    return "inspecciones/consola_protocolo.html", {
        "vista": "protocolo", "vigente": vigente, "hay_cambios": protocolos.hay_cambios(vigente), "proto_secciones": secciones,
        "enlace": enlace, "whatsapp": f"https://wa.me/?text={quote(texto)}", "dias_enlace": protocolos.DIAS_ENLACE,
        "versiones": Protocolo.objects.select_related("publicado_por")[:6], "pesos": PESOS, "aplica": AplicaPunto.choices,
        "nuevo_punto": PuntoForm(), "nueva_seccion": SeccionForm()}
