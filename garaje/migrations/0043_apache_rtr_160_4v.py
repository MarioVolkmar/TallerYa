"""TVS Apache RTR 160 4V (Colombia desde marzo de 2019, carburada y luego con inyección) en el catálogo de líneas, aparte de
la «Apache RTR 160» (2V, doble amortiguador). Ficha verificada en línea el 28-nov-2026: 159,7 cc, 4 válvulas, refrigeración
por aceite (motor de aire en el catálogo, que solo distingue aire o radiador), freno delantero de disco y trasero de disco
(hay versión de tambor), monoamortiguador y rines de 17 pulgadas (comunicado de TVS del lanzamiento en Colombia, 29-mar-2019,
y páginas de TVS para Latinoamérica). Años: 2019 en adelante."""
from django.db import migrations

APACHE_4V = dict(tipo="calle", cilindraje=160, transmision="cadena", refrigeracion="aire", freno_delantero="disco",
                 freno_trasero="disco", suspension_trasera="mono", rin_delantero=17, rin_trasero=17, carenado=False)


def agregar(apps, schema_editor):
    Marca = apps.get_model("talleres", "Marca")
    LineaMoto = apps.get_model("garaje", "LineaMoto")
    tvs, _ = Marca.objects.get_or_create(nombre="TVS")
    LineaMoto.objects.update_or_create(marca=tvs, nombre="Apache RTR 160 4V", defaults=APACHE_4V)


def quitar(apps, schema_editor):
    apps.get_model("garaje", "LineaMoto").objects.filter(marca__nombre="TVS", nombre="Apache RTR 160 4V", motos__isnull=True).delete()


class Migration(migrations.Migration):
    dependencies = [("garaje", "0042_alter_codigoservicio_codigo_and_more")]
    operations = [migrations.RunPython(agregar, quitar)]
