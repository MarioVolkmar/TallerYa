# Plan que aprende: uso de la moto en cada servicio de la hoja de vida y caché del intervalo real (garaje/intervalo_real.py).
# Los registros que ya existen toman el uso actual de su moto (lo mejor que se sabe); los nuevos lo copian al guardarse.

import django.db.models.deletion
from django.db import migrations, models


def rellenar_uso(apps, schema_editor):
    RegistroServicio = apps.get_model("garaje", "RegistroServicio")
    Moto = apps.get_model("garaje", "Moto")
    for uso in Moto.objects.exclude(perfil_uso="").values_list("perfil_uso", flat=True).distinct():
        RegistroServicio.objects.filter(perfil_uso="", moto__perfil_uso=uso).update(perfil_uso=uso)


class Migration(migrations.Migration):

    dependencies = [
        ('garaje', '0043_apache_rtr_160_4v'),
    ]

    operations = [
        migrations.AddField(
            model_name='registroservicio',
            name='perfil_uso',
            field=models.CharField(blank=True, editable=False, max_length=12),
        ),
        migrations.RunPython(rellenar_uso, migrations.RunPython.noop),
        migrations.CreateModel(
            name='IntervaloReal',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('perfil_uso', models.CharField(blank=True, max_length=12)),
                ('intervalo_km', models.PositiveIntegerField()),
                ('casos', models.PositiveIntegerField(help_text='Motos distintas que entran en la cuenta')),
                ('calculado', models.DateTimeField(auto_now=True)),
                ('linea', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='+', to='garaje.lineamoto')),
                ('tarea', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='+', to='garaje.tareamantenimiento')),
            ],
            options={
                'verbose_name': 'intervalo real',
                'verbose_name_plural': 'intervalos reales',
                'unique_together': {('linea', 'perfil_uso', 'tarea')},
            },
        ),
    ]
