"""«La uso para trabajar» pasa a ser un solo dato (Moto.perfil_uso == "trabajo"): conserva lo que cada quien eligió."""
from django.db import migrations


def unificar(apps, schema_editor):
    Perfil = apps.get_model("domiciliarios", "PerfilDomiciliario")
    Moto = apps.get_model("garaje", "Moto")
    # La moto que seguía Ruta queda como «Trabajo o domicilios» (ya llevaba el plan intensivo)
    Moto.objects.filter(pk__in=Perfil.objects.filter(moto__isnull=False).values("moto_id")).update(perfil_uso="trabajo")
    # Y quien tenía Ruta sin moto, pero una moto marcada de trabajo en su ficha, queda con esa
    for perfil in Perfil.objects.filter(moto__isnull=True):
        moto = Moto.objects.filter(motociclista_id=perfil.motociclista_id, perfil_uso="trabajo").order_by("pk").first()
        if moto:
            Perfil.objects.filter(pk=perfil.pk).update(moto_id=moto.pk)


class Migration(migrations.Migration):
    dependencies = [
        ("domiciliarios", "0003_verificacion_dos_fotos_y_descuentos"),
        ("garaje", "0038_perfil_uso_y_lecturas_estimadas"),
    ]
    operations = [migrations.RunPython(unificar, migrations.RunPython.noop)]
