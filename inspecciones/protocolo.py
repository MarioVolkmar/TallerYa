"""Protocolo de peritaje: el borrador (secciones y puntos vivos, editables en la consola) y sus versiones publicadas.

Cada inspección se prepara con la última versión publicada y guarda su número; editar el borrador no cambia nada hasta
publicar. El enlace para compartir con el perito va firmado y vence (no hace falta cuenta para leer el protocolo)."""
from django.core import signing
from django.db import transaction
from django.db.models import Max
from django.urls import reverse
from django.utils import timezone

from .models import Protocolo, Punto, Seccion

SAL_ENLACE = "inspecciones.protocolo"
DIAS_ENLACE = 30


def armar_contenido():
    """Copia del borrador en el formato de Protocolo.contenido (solo secciones y puntos activos, numerados)."""
    contenido = []
    secciones = Seccion.objects.filter(activo=True).prefetch_related("puntos")
    for n, s in enumerate(secciones, start=1):
        puntos = sorted((p for p in s.puntos.all() if p.activo), key=lambda p: (p.orden, p.pk))
        contenido.append(dict(nombre=s.nombre, descripcion=s.descripcion, en_remota=s.en_remota, puntos=[
            dict(id=p.pk, codigo=f"{n}.{m}", texto=p.texto, ayuda=p.ayuda, peso=p.peso, critico=p.critico,
                 foto_obligatoria=p.foto_obligatoria, aplica=p.aplica)
            for m, p in enumerate(puntos, start=1)]))
    return contenido


def vigente():
    """Última versión publicada (la crea desde el borrador si aún no hay ninguna)."""
    protocolo = Protocolo.objects.first()
    return protocolo or publicar(None, "Primera versión")


def hay_cambios(protocolo=None):
    protocolo = protocolo or Protocolo.objects.first()
    return protocolo is None or armar_contenido() != protocolo.contenido


@transaction.atomic
def publicar(usuario, nota=""):
    ultima = Protocolo.objects.aggregate(m=Max("version"))["m"] or 0
    return Protocolo.objects.create(version=ultima + 1, contenido=armar_contenido(), nota=nota[:200],
                                    publicado=timezone.now(), publicado_por=usuario)


def mover(obj, paso):
    """Sube (-1) o baja (+1) una sección o un punto entre sus hermanos, renumerando el orden 1..n."""
    hermanos = list(Seccion.objects.all() if isinstance(obj, Seccion) else obj.seccion.puntos.order_by("orden", "pk"))
    i = next(k for k, h in enumerate(hermanos) if h.pk == obj.pk)
    j = i + paso
    if 0 <= j < len(hermanos):
        hermanos[i], hermanos[j] = hermanos[j], hermanos[i]
    for n, h in enumerate(hermanos, start=1):
        if h.orden != n:
            type(h).objects.filter(pk=h.pk).update(orden=n)


def siguiente_orden(seccion=None):
    qs = seccion.puntos.all() if seccion else Seccion.objects.all()
    return (qs.aggregate(m=Max("orden"))["m"] or 0) + 1


def enlace_compartir(request, protocolo):
    firma = signing.dumps({"v": protocolo.version}, salt=SAL_ENLACE)
    return request.build_absolute_uri(reverse("inspecciones:protocolo_compartido", args=[firma]))


def leer_enlace(firma):
    """Versión del protocolo del enlace firmado, o None si es falso o venció."""
    try:
        return signing.loads(firma, salt=SAL_ENLACE, max_age=DIAS_ENLACE * 86400)["v"]
    except (signing.BadSignature, KeyError, TypeError):
        return None


def secciones_para(protocolo, specs, solo_remota=False):
    """[(seccion, [puntos])] que aplican a la ficha; en la remota, solo las secciones marcadas para ella."""
    from .models import aplica_a
    salida = []
    for n, s in enumerate(protocolo.contenido, start=1):
        if solo_remota and not s["en_remota"]:
            continue
        puntos = [p for p in s["puntos"] if aplica_a(p["aplica"], specs)]
        if puntos:
            salida.append((n, s, puntos))
    return salida
