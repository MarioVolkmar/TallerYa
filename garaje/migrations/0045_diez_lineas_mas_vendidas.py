"""Diez líneas más vendidas que faltaban (las ★ de informes_noche/motos-candidatas.md). Fichas consultadas el 29-nov-2026.

Años = presencia aproximada en Colombia (el modelo LineaMoto no guarda años). «Sin confirmar» queda en el informe
informes_noche/catalogo-10-motos.md.

- AKT Special 110: manual Special 110 (copia en SlideShare): 110 cc, disco / tambor, llantas 2.50-17 y 2.75-17, doble amortiguador.
- TVS Sport 100: manual de Auteco «Sport 100 ELS» (V3, 15-ago-2025): 99,7 cc, tambor 130 y 110 mm, 2.75-17 y 3.00-17,
  dos amortiguadores.
- Victory One: manual ONE MP de Auteco (sep-2025), p. 40: 97 cc, disco 220 mm / campana 110 mm, 2.50-17 y 2.75-17,
  semiautomática, dos amortiguadores. Desde 2017 (El Carro Colombiano).
- Honda CB 110: ficha de distribuidor colombiano (Digimotos, CB 110 STD): 109 cc, tambor / tambor (hay versiones con disco
  delantero), brazo oscilante; rines de 17. Doble amortiguador sin fuente directa. En Colombia desde 2009 (Wikipedia).
- Auteco Bajaj Pulsar NS 160: Owner's Manual Bajaj NS160 BS VI (jul-2025): 160,4 cc, aceite (el catálogo solo distingue
  aire o radiador), disco / disco, 100/80-17 y 130/70-17. Monoamortiguador: chasis de la familia NS.
- Yamaha BWS 125: manual del propietario YW125 (1CE-F8199-S0): 125 cc, aire, CVT, disco / tambor, 120/70-12 y 130/70-12.
- Hero Hunk 160R 4V: manual Hero Motos Colombia: 163,2 cc, disco 276 / 220 mm, 100/80-17 y 130/70-17, monoamortiguador.
- Yamaha FZ 3.0: manual FZ-S FI V3.0 (Yamaha Argentina) y ficha Galgo Colombia: 149 cc, aire, disco / disco,
  100/80-17 y 140/60-17, basculante con monoamortiguador. En Colombia desde 2019 aprox.
- Yamaha Libero 125: manual YBR125ED (51D, 2010): 123,7 cc, disco / tambor, 2.75-18 y 90/90-18; doble amortiguador (YBR).
- Auteco Bajaj Pulsar 180: Owner's Manual Pulsar 180 DTS-i de exportación (globalbajaj): 178,6 cc, disco delantero y tambor
  trasero (la 180 Neon FI colombiana trae disco atrás), 90/90-17 y 120/80-17.
"""
from django.db import migrations

BASE = dict(tipo="calle", transmision="cadena", refrigeracion="aire", freno_delantero="disco", freno_trasero="tambor",
            suspension_trasera="doble", rin_delantero=17, rin_trasero=17, carenado=False)

LINEAS = [
    ("AKT", "Special 110", dict(tipo="semi", cilindraje=110)),
    ("TVS", "Sport 100", dict(cilindraje=100, freno_delantero="tambor")),
    ("Victory", "One", dict(tipo="semi", cilindraje=97)),
    ("Honda", "CB 110", dict(cilindraje=110, freno_delantero="tambor")),
    ("Auteco Bajaj", "Pulsar NS 160", dict(cilindraje=160, freno_trasero="disco", suspension_trasera="mono")),
    ("Yamaha", "BWS 125", dict(tipo="scooter", cilindraje=125, transmision="cvt", suspension_trasera="mono",
                               rin_delantero=12, rin_trasero=12)),
    ("Hero", "Hunk 160R 4V", dict(cilindraje=163, freno_trasero="disco", suspension_trasera="mono")),
    ("Yamaha", "FZ 3.0", dict(cilindraje=149, freno_trasero="disco", suspension_trasera="mono")),
    ("Yamaha", "Libero 125", dict(cilindraje=124, rin_delantero=18, rin_trasero=18)),
    ("Auteco Bajaj", "Pulsar 180", dict(cilindraje=178)),
]


def agregar(apps, schema_editor):
    Marca = apps.get_model("talleres", "Marca")
    LineaMoto = apps.get_model("garaje", "LineaMoto")
    for nombre_marca, nombre, ficha in LINEAS:
        marca, _ = Marca.objects.get_or_create(nombre=nombre_marca)
        LineaMoto.objects.update_or_create(marca=marca, nombre=nombre, defaults={**BASE, **ficha})


def quitar(apps, schema_editor):
    LineaMoto = apps.get_model("garaje", "LineaMoto")
    for nombre_marca, nombre, _ in LINEAS:
        LineaMoto.objects.filter(marca__nombre=nombre_marca, nombre=nombre, motos__isnull=True).delete()


class Migration(migrations.Migration):
    dependencies = [("garaje", "0044_plan_que_aprende")]
    operations = [migrations.RunPython(agregar, quitar)]
