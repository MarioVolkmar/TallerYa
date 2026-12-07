"""Protocolo de peritaje v1 aprobado por Mario (6-dic): 11 secciones, 82 puntos, 13 críticos y 20 con foto obligatoria.
Reemplaza la lista base de la migración 0002 y publica la versión 1. Luego se edita en la consola (Inspecciones › Protocolo)."""
from django.db import migrations
from django.utils import timezone

# (sección, aviso para el perito, va en la remota, [(texto, qué se mira, peso, foto, crítico, aplica)])
F, C = True, True
LISTA = [
    ("Documentos y legal", "", True, [
        ("Tarjeta de propiedad", "Original; placa, chasis (VIN), motor, color y cilindraje coinciden con la moto", 3, F, C, "todas"),
        ("Vendedor = propietario", "La cédula del vendedor coincide con el RUNT, o trae poder autenticado", 3, False, C, "todas"),
        ("RUNT: estado del vehículo", "Matrícula activa; sin reporte de hurto; sin limitaciones a la propiedad (embargo, prenda). Foto: captura de la consulta", 3, F, C, "todas"),
        ("Prenda o garantía mobiliaria", "Consulta en el registro de garantías mobiliarias por el VIN; si hay, carta de levantamiento o paz y salvo de la entidad. Foto: captura", 3, F, C, "todas"),
        ("SIMIT", "Multas y comparendos pendientes; el traspaso exige que vendedor y comprador estén a paz y salvo. Foto: captura", 2, F, False, "todas"),
        ("SOAT", "Vigente; fecha de vencimiento", 1, False, False, "todas"),
        ("Técnico-mecánica", "Vigente, si por la edad de la moto ya la exige (desde los 2 años de matriculada)", 1, False, False, "todas"),
        ("Impuesto vehicular", "Al día con el departamento", 2, False, False, "mas_125"),
        ("Improntas de chasis y motor", "Tomadas, completas y legibles para el traspaso", 2, F, False, "todas"),
        ("Historial", "Factura de compra, manual y registros de mantenimiento (si no los tiene: No aplica)", 1, False, False, "todas"),
    ]),
    ("Identificación física (chasis y motor)", "", False, [
        ("Número de chasis (VIN)", "Legible; sin limaduras, soldadura, regrabado ni pintura encima; caracteres parejos", 3, F, C, "todas"),
        ("Número de motor", "Mismo tipo de letra y profundidad en todos los caracteres; sin limar ni regrabar", 3, F, C, "todas"),
        ("Plaqueta o calcomanía de identificación", "Presente y sin despegar (si la línea la trae)", 1, False, False, "todas"),
        ("Placa", "Coincide con los papeles, sin adulterar, bien sujeta", 1, False, False, "todas"),
        ("Chapa y llaves", "Sin chapa forzada ni puente; cuántas llaves entrega", 2, False, False, "todas"),
    ]),
    ("Motor", "", False, [
        ("Arranque en frío", "Pedir que no la prendan antes de llegar; arranca sin insistir", 2, False, False, "todas"),
        ("Ruidos", "Golpeteo hondo (biela), cascabeleo de la cadenilla, ruido de válvulas fuera de lo normal", 3, False, False, "todas"),
        ("Humo del escape", "Azul: quema aceite · blanco espeso que no se va: refrigerante · negro: mezcla rica", 3, False, False, "todas"),
        ("Fugas de aceite", "Culata, cilindro, cárter, retenedores y tapón de drenaje", 2, F, False, "todas"),
        ("Aceite", "Nivel en la varilla o mirilla; aspecto (lechoso, con limalla, olor a quemado)", 2, False, False, "todas"),
        ("Ralentí y acelerador", "Ralentí estable; responde sin tirones ni ahogos; la guaya vuelve sola", 2, False, False, "todas"),
        ("Luz de inyección", "Prende al dar llave y se apaga al arrancar; si queda encendida, Mal (escáner = taller). Carburador: No aplica", 2, False, False, "todas"),
        ("Motor maquillado", "Pintura nueva, silicona en los empaques o lavado excesivo para tapar fugas", 2, F, False, "todas"),
        ("Refrigeración", "Radiador sin fugas ni golpes; refrigerante con nivel y color; el ventilador prende", 2, False, False, "liquido"),
        ("Combustible", "Sin fugas ni olor a gasolina; tanque sin óxido por dentro; tapa sella", 3, False, False, "todas"),
        ("Escape", "Sin fisuras, fugas en el empalme ni soportes rotos; mofle original o cambiado", 1, False, False, "todas"),
        ("Filtro de aire y caja", "Presente, sin cortes ni modificaciones", 1, False, False, "todas"),
        ("Compresión", "Solo si se lleva compresómetro; valor según el manual de servicio. Sin medir: No aplica", 2, False, False, "todas"),
    ]),
    ("Transmisión", "", False, [
        ("Kit de arrastre", "Cadena sin puntos duros, óxido ni estiramiento; piñón y corona sin dientes en punta o en gancho", 2, F, False, "cadena"),
        ("Tensión y tensores", "Tensión de la cadena; marcas de los tensores iguales a ambos lados (si no, rueda torcida o tijera golpeada)", 1, False, False, "cadena"),
        ("Clutch", "Juego de la manigueta; agarra sin patinar (en cambio alto y acelerando, sube revoluciones sin avanzar = patina)", 2, False, False, "cadena"),
        ("Cambios", "Entran todos sin saltarse; el neutro se encuentra; no se sale de cambio", 2, False, False, "cadena"),
        ("Salida desde detenido", "Arranca sin vibrar (trepidación) ni patinar", 2, False, False, "cvt"),
        ("Ruidos de la CVT", "Al acelerar y soltar: rodillos, campana o balineras", 2, False, False, "cvt"),
        ("Transmisión final", "Sin fugas de aceite de caja por el tapón o el retenedor del eje", 1, False, False, "cvt"),
    ]),
    ("Chasis y estructura", "Señales de choque.", False, [
        ("Chasis", "Sin soldaduras, dobleces, fisuras ni pintura de retoque (bajo el tanque, uniones a la pipa y a los soportes)", 3, F, C, "todas"),
        ("Pipa de dirección", "Sin golpes; pintura cuarteada alrededor delata un golpe de frente", 3, F, C, "todas"),
        ("Alineación", "Mirando desde atrás con la moto derecha, la rueda trasera sigue a la delantera (regla o cuerda a lo largo de las llantas)", 3, False, C, "todas"),
        ("Barras y manubrio", "Con la rueda recta, el manubrio queda derecho y las barras paralelas entre sí", 3, False, C, "todas"),
        ("Tijera", "Derecha, sin golpes ni soldaduras", 2, False, False, "todas"),
        ("Subchasis, soportes y parrilla", "Soportes del motor, de los estribos y del sillín sin fisuras ni soldaduras", 2, False, False, "todas"),
        ("Tornillería", "Cabezas peladas o pintura saltada en los tornillos del chasis (desarme por choque)", 1, False, False, "todas"),
        ("Gatos", "Central y lateral firmes, sin soldaduras; el lateral vuelve solo", 1, False, False, "todas"),
    ]),
    ("Suspensión y dirección", "", False, [
        ("Barras: retenedores", "Sin aceite en las barras; sin óxido ni picaduras en la zona donde corre el retenedor", 2, F, False, "todas"),
        ("Barras: funcionamiento", "Con el freno delantero apretado, comprimir: bajan y suben suave, sin golpe ni ruido", 2, False, False, "todas"),
        ("Balineras de la dirección", "Rueda delantera en el aire: gira libre de lado a lado, sin punto duro en el centro ni juego adelante-atrás", 3, False, False, "todas"),
        ("Amortiguadores traseros", "Sin fugas; al soltar, rebota una vez y se queda (no sigue rebotando)", 2, False, False, "doble"),
        ("Monoamortiguador y bieletas", "Sin fuga; sin juego en las bieletas; rebote controlado", 2, False, False, "mono"),
        ("Bujes de la tijera", "Sin juego al mover la rueda trasera de lado a lado", 2, False, False, "todas"),
    ]),
    ("Frenos", "", False, [
        ("Manigueta y pedal", "Firmes; la manigueta no llega al puño; el pedal no se va al fondo", 3, False, C, "todas"),
        ("Disco delantero", "Sin rayas hondas ni escalón marcado en el borde; sin alabeo (la manigueta no pulsa)", 2, F, False, "disco_del"),
        ("Pastillas delanteras", "Con material; no frenan metal con metal", 2, False, False, "disco_del"),
        ("Líquido y mangueras (adelante)", "Nivel en la mirilla; color (oscuro = viejo); sin fugas en la manguera ni en el caliper", 2, False, False, "disco_del"),
        ("Tambor delantero", "Recorrido de la manigueta; indicador de desgaste de las bandas (si lo trae)", 2, False, False, "tambor_del"),
        ("Freno trasero de disco", "Disco, pastillas y líquido como adelante", 2, False, False, "disco_tras"),
        ("Tambor trasero", "Recorrido del pedal; indicador de desgaste de las bandas (si lo trae)", 2, False, False, "tambor_tras"),
        ("ABS o frenado combinado", "El testigo de ABS se apaga al rodar; el combinado frena las dos ruedas. Sin ABS ni combinado: No aplica", 2, False, False, "todas"),
    ]),
    ("Ruedas", "", False, [
        ("Labrado de las llantas", "Por encima de los testigos de desgaste; gasto parejo (en el centro o a un lado delata uso o presión)", 2, F, False, "todas"),
        ("Estado de las llantas", "Fecha de fabricación (código DOT); sin grietas, chichones ni parches en el costado", 2, False, False, "todas"),
        ("Medida de las llantas", "La de la ficha de la línea; más anchas o de otro rin delatan cambios", 1, False, False, "todas"),
        ("Rines", "Sin golpes, fisuras ni soldaduras; giran sin bailar", 2, F, False, "todas"),
        ("Radios", "Ninguno suelto ni roto. Rin de aleación: No aplica", 1, False, False, "todas"),
        ("Balineras de las ruedas", "Sin juego lateral ni ruido al girar", 2, False, False, "todas"),
    ]),
    ("Sistema eléctrico", "", False, [
        ("Luces", "Farola alta y baja, cola, stop (con manigueta y con pedal), direccionales y luz de placa", 2, False, False, "todas"),
        ("Tablero y pito", "Pito, testigos, velocímetro y odómetro funcionan", 2, False, False, "todas"),
        ("Arranque eléctrico", "El motor de arranque gira con fuerza, sin ruidos. Solo patada: No aplica", 1, False, False, "todas"),
        ("Batería y carga", "Bornes sin sulfato, bien sujeta; voltaje con el motor encendido dentro de lo que dice el manual (multímetro)", 2, False, False, "todas"),
        ("Cableado", "Sin empalmes, cinta de más ni cables quemados; alarmas o accesorios bien instalados (empalmes pueden delatar una alarma quitada)", 2, F, False, "todas"),
        ("Interruptores", "Mandos del manubrio, apagado y sensor del gato lateral (si lo trae)", 1, False, False, "todas"),
    ]),
    ("Carrocería y señales de caída", "", False, [
        ("Plásticos y carenaje", "Piezas de otro tono, grapas rotas o fisuras pegadas (una pieza nueva suelta delata una caída)", 2, F, False, "todas"),
        ("Raspones de caída", "Maniguetas, espejos, puntas del manubrio, estribos, pedal, palanca y tapas del motor, a los dos lados", 2, F, False, "todas"),
        ("Tanque", "Sin abolladuras; la tapa cierra", 1, False, False, "todas"),
        ("Pintura", "Diferencias de tono o sobrepintura", 1, False, False, "todas"),
        ("Sillín y chapa", "Sin rotos; la chapa del sillín abre", 1, False, False, "todas"),
        ("Piezas completas", "Espejos, puños, guardabarros y tapas en su sitio", 1, False, False, "todas"),
        ("Modificaciones", "Exhosto, luces o cortes; las que no son de fábrica pueden complicar la técnico-mecánica", 1, False, False, "todas"),
    ]),
    ("Prueba de manejo", "Solo con la moto al día en papeles y frenos (manigueta y pedal: Bien), casco puesto y en una vía sin tráfico, despacio.", False, [
        ("Aceleración", "Sale sin tirones; acelera parejo en todo el recorrido", 2, False, False, "todas"),
        ("Frenado en marcha", "Frena derecho, sin vibrar ni jalar a un lado", 3, False, C, "todas"),
        ("Va derecha", "En recta y a baja velocidad, aflojando el agarre sin soltar el manubrio, no jala a un lado", 3, False, C, "todas"),
        ("Vibraciones y ruidos", "En marcha, en huecos y policías acostados", 2, False, False, "todas"),
        ("Después de la prueba", "Sin fugas nuevas, olor a quemado ni temperatura alta", 2, False, False, "todas"),
        ("Kilometraje coherente", "Pedales, puños, mandos y llantas muy gastados con pocos km = tablero adulterado", 2, F, False, "todas"),
    ]),
]


def cargar(apps, schema_editor):
    Seccion = apps.get_model("inspecciones", "Seccion")
    Punto = apps.get_model("inspecciones", "Punto")
    Protocolo = apps.get_model("inspecciones", "Protocolo")
    Seccion.objects.all().delete()  # la lista base de la 0002 (los informes guardan su copia del texto)
    contenido = []
    for n, (nombre, descripcion, remota, puntos) in enumerate(LISTA, start=1):
        seccion = Seccion.objects.create(nombre=nombre, descripcion=descripcion, en_remota=remota, orden=n)
        filas = []
        for m, (texto, ayuda, peso, foto, critico, aplica) in enumerate(puntos, start=1):
            p = Punto.objects.create(seccion=seccion, texto=texto, ayuda=ayuda, peso=peso, foto_obligatoria=foto,
                                     critico=critico, aplica=aplica, orden=m)
            filas.append(dict(id=p.pk, codigo=f"{n}.{m}", texto=texto, ayuda=ayuda, peso=peso, critico=critico,
                              foto_obligatoria=foto, aplica=aplica))
        contenido.append(dict(nombre=nombre, descripcion=descripcion, en_remota=remota, puntos=filas))
    Protocolo.objects.update_or_create(version=1, defaults=dict(contenido=contenido, publicado=timezone.now(),
                                                                nota="Protocolo inicial aprobado por Mario"))


class Migration(migrations.Migration):
    dependencies = [("inspecciones", "0004_protocolo_versiones")]
    operations = [migrations.RunPython(cargar, migrations.RunPython.noop)]
