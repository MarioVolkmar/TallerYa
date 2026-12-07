"""Paquetes iniciales (precios de Mario, 5-dic) y la lista de chequeo base. Todo se edita luego en el admin."""
from django.db import migrations

PAQUETES = [
    dict(slug="legal-remota", nombre="Revisión legal remota", precio=49000, modalidad="remota", incluye_tecnica=False,
         incluye_legal=True, acompanamiento=False, orden=1,
         resumen="Sabes si la moto tiene problemas de papeles antes de ir a verla.",
         incluye="Consulta en el RUNT: propietario, prenda o limitaciones, SOAT y técnico-mecánica\n"
                 "Consulta en el SIMIT: multas y comparendos\n"
                 "Capturas de cada consulta en el informe\n"
                 "Informe PDF con QR verificable por 30 días"),
    dict(slug="completa", nombre="Inspección completa a domicilio", precio=149000, modalidad="domicilio",
         incluye_tecnica=True, incluye_legal=True, acompanamiento=False, orden=2,
         resumen="Vamos a donde está la moto y la revisamos de punta a punta.",
         incluye="Todo lo de la revisión legal\n"
                 "Chasis y motor: que los números no estén adulterados\n"
                 "Señales de choques escondidos y de motor maquillado\n"
                 "Lista de puntos adaptada a tu moto (cadena o CVT, disco o tambor)\n"
                 "Prueba de manejo\n"
                 "Puntaje de 0 a 100 por categoría, con fotos de cada hallazgo\n"
                 "Informe PDF y sello «Moto certificada TallerYa» si pasa"),
    dict(slug="acompanamiento", nombre="Acompañamiento en la compra", precio=219000, modalidad="domicilio",
         incluye_tecnica=True, incluye_legal=True, acompanamiento=True, orden=3,
         resumen="La inspección completa y te acompañamos hasta el traspaso.",
         incluye="Todo lo de la inspección completa\n"
                 "Te acompañamos el día de la compra\n"
                 "Revisamos los papeles contigo y te guiamos en el traspaso\n"
                 "La moto pasa a tu garaje TallerYa con su plan de mantenimiento"),
]

# (sección, peso, [(texto, ayuda, aplica, foto_obligatoria)])
LISTA = [
    ("Identificación y antirrobo", 3, [
        ("Número de chasis (VIN) legible y sin adulterar", "Sin limaduras, soldaduras, puntos de golpe ni pintura encima", "todas", True),
        ("Número de motor legible y sin regrabar", "Mismo tipo de letra y profundidad en todos los caracteres", "todas", True),
        ("VIN y motor coinciden con la tarjeta de propiedad y el RUNT", "", "todas", False),
        ("Chapa de encendido y llaves", "Sin señales de puente o chapa forzada; cuántas llaves entrega", "todas", False),
    ]),
    ("Chasis y estructura", 3, [
        ("Chasis sin soldaduras, dobleces ni pintura de retoque", "Mirar bajo el tanque, la pipa y los soportes", "todas", True),
        ("Pipa de dirección sin golpes ni juego", "Con la rueda delantera en el aire, mover la barra adelante y atrás", "todas", False),
        ("Basculante y bujes sin juego", "", "todas", False),
        ("Soportes de motor, estribos y parrilla sin fisuras", "", "todas", False),
    ]),
    ("Carrocería y señales de choque", 2, [
        ("Plásticos y carenaje sin piezas de otro tono ni grapas rotas", "Piezas nuevas sueltas delatan un choque o una caída", "todas", True),
        ("Manubrio derecho; manijas, espejos y puntas sin raspones de caída", "", "todas", False),
        ("Tanque sin abolladuras ni óxido por dentro", "", "todas", False),
        ("Tornillería sin marcas de desarme reciente", "Cabezas peladas o pintura saltada en los tornillos del chasis", "todas", False),
    ]),
    ("Motor", 3, [
        ("Arranca bien en frío", "Pedir que no la prendan antes de llegar", "todas", False),
        ("Sin ruidos anormales", "Cascabeleo, golpeteo de biela o cadenilla", "todas", False),
        ("Humo del escape normal", "Azul: quema aceite · blanco espeso: refrigerante · negro: mezcla rica", "todas", False),
        ("Sin fugas de aceite en empaques y retenes", "", "todas", True),
        ("Aceite con nivel y aspecto normal", "Lechoso: mezcla con refrigerante; con limalla: desgaste", "todas", False),
        ("Ralentí estable y buena respuesta del acelerador", "", "todas", False),
        ("Sin señales de motor maquillado", "Pintura nueva en el motor, silicona en empaques o lavado excesivo para tapar fugas", "todas", False),
        ("Radiador y refrigerante sin fugas", "", "liquido", False),
    ]),
    ("Transmisión", 2, [
        ("Kit de arrastre: cadena, piñón y corona", "Dientes en punta, cadena estirada o con puntos duros", "cadena", True),
        ("Embrague agarra bien y no patina", "", "cadena", False),
        ("Los cambios entran sin saltarse", "", "cadena", False),
        ("Correa CVT y poleas: arranca sin vibrar ni patinar", "", "cvt", False),
        ("Sin ruidos en la transmisión al acelerar y soltar", "", "cvt", False),
    ]),
    ("Frenos", 2, [
        ("Disco delantero sin rayas profundas ni alabeo", "", "disco_del", True),
        ("Pastillas delanteras con material suficiente", "", "disco_del", False),
        ("Líquido de frenos con nivel y color normal", "", "disco_del", False),
        ("Freno delantero de tambor: recorrido de la palanca normal", "", "tambor_del", False),
        ("Disco y pastillas traseras en buen estado", "", "disco_tras", False),
        ("Freno trasero de tambor: recorrido del pedal normal", "", "tambor_tras", False),
    ]),
    ("Suspensión, dirección y ruedas", 2, [
        ("Barras delanteras sin fugas, óxido ni rayas", "", "todas", True),
        ("Amortiguación trasera sin fugas y con rebote", "", "todas", False),
        ("La dirección gira libre, sin puntos duros", "", "todas", False),
        ("Llantas: labrado, fecha de fabricación y grietas", "", "todas", False),
        ("Rines sin golpes; radios sin juego", "", "todas", False),
    ]),
    ("Sistema eléctrico", 1, [
        ("Luces, direccionales y stop funcionan", "", "todas", False),
        ("Pito, tablero y testigos funcionan", "", "todas", False),
        ("Batería y carga (13 a 14,5 V con el motor encendido)", "", "todas", False),
        ("Cableado sin empalmes ni cinta aislante de más", "Empalmes pueden delatar alarmas quitadas o arreglos tras un robo", "todas", False),
    ]),
    ("Prueba de manejo", 2, [
        ("Arranca, acelera y frena derecho", "", "todas", False),
        ("Sin vibraciones ni ruidos en marcha", "", "todas", False),
        ("Kilometraje coherente con el desgaste", "Foto del tablero; pedales, mandos y llantas muy gastados con pocos km = tablero adulterado", "todas", True),
    ]),
]


def cargar(apps, schema_editor):
    Paquete = apps.get_model("inspecciones", "Paquete")
    Seccion = apps.get_model("inspecciones", "Seccion")
    Punto = apps.get_model("inspecciones", "Punto")
    for datos in PAQUETES:
        Paquete.objects.update_or_create(slug=datos["slug"], defaults=datos)
    if Seccion.objects.exists():
        return
    for orden, (nombre, peso, puntos) in enumerate(LISTA, start=1):
        seccion = Seccion.objects.create(nombre=nombre, peso=peso, orden=orden)
        Punto.objects.bulk_create([
            Punto(seccion=seccion, texto=t, ayuda=a, aplica=ap, foto_obligatoria=f, orden=n)
            for n, (t, a, ap, f) in enumerate(puntos, start=1)])


class Migration(migrations.Migration):
    dependencies = [("inspecciones", "0001_initial")]
    operations = [migrations.RunPython(cargar, migrations.RunPython.noop)]
