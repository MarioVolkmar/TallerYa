"""La Wave 110S que se vende en Colombia trae freno delantero de disco con CBS (catálogo de partes Honda AFS110:
el código de mercado CO solo está en la versión de disco; fichas colombianas de Revista Turbo y Galgo)."""
from django.db import migrations


def a_disco(apps, schema_editor):
    apps.get_model("garaje", "LineaMoto").objects.filter(marca__nombre="Honda", nombre="Wave 110S").update(freno_delantero="disco")


def a_tambor(apps, schema_editor):
    apps.get_model("garaje", "LineaMoto").objects.filter(marca__nombre="Honda", nombre="Wave 110S").update(freno_delantero="tambor")


class Migration(migrations.Migration):
    dependencies = [("garaje", "0045_diez_lineas_mas_vendidas")]
    operations = [migrations.RunPython(a_disco, a_tambor)]
