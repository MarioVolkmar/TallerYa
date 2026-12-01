"""«La uso para trabajar» es un solo dato: Moto.perfil_uso == "trabajo" («¿Cómo la usas?»). PerfilDomiciliario.moto solo
dice cuál de esas motos sigue TallerYa Ruta, y aquí se mantiene de acuerdo con el uso, se cambie donde se cambie.

Quien se registró como domiciliario (sin moto aún) queda además con su primera moto marcada para trabajar, si al
agregarla no dijo otro uso."""
from django.db.models.signals import post_save
from django.dispatch import receiver

from garaje.models import Moto

from .models import PerfilDomiciliario

TRABAJO = "trabajo"


@receiver(post_save, sender=Moto, dispatch_uid="domiciliarios_moto_de_trabajo")
def uso_de_la_moto(sender, instance, created, raw=False, update_fields=None, **kwargs):
    if raw or (update_fields is not None and "perfil_uso" not in update_fields):
        return
    perfil = PerfilDomiciliario.objects.filter(motociclista_id=instance.motociclista_id).select_related("moto").first()
    if not perfil:
        return
    # Solo con la primera moto: si después apagó el interruptor y agrega otra, no se marca sola
    if (created and not instance.perfil_uso and not perfil.moto_id
            and not Moto.objects.filter(motociclista_id=instance.motociclista_id).exclude(pk=instance.pk).exists()):
        instance.perfil_uso = TRABAJO
        Moto.objects.filter(pk=instance.pk).update(perfil_uso=TRABAJO)
    if instance.perfil_uso == TRABAJO:
        if perfil.moto_id == instance.pk or (perfil.moto and perfil.moto.perfil_uso == TRABAJO):
            return
        nueva = instance.pk
    elif perfil.moto_id == instance.pk:
        # Dejó de ser de trabajo: Ruta pasa a otra moto de trabajo suya, si la hay
        nueva = (Moto.objects.filter(motociclista_id=instance.motociclista_id, perfil_uso=TRABAJO)
                 .exclude(pk=instance.pk).values_list("pk", flat=True).first())
    else:
        return
    PerfilDomiciliario.objects.filter(pk=perfil.pk).update(moto_id=nueva)
    instance._perfil_trabajo = False  # calcular_plan vuelve a consultarlo


@receiver(post_save, sender=PerfilDomiciliario, dispatch_uid="domiciliarios_perfil_marca_la_moto")
def moto_elegida_en_ruta(sender, instance, raw=False, **kwargs):
    """Elegir la moto en el registro de Ruta (o en el admin) la deja como «Trabajo o domicilios»."""
    if raw or not instance.moto_id:
        return
    Moto.objects.filter(pk=instance.moto_id).exclude(perfil_uso=TRABAJO).update(perfil_uso=TRABAJO)
    if "moto" in instance._state.fields_cache:
        instance.moto.perfil_uso = TRABAJO  # que un guardado posterior de este objeto no lo borre
