"""Cuerpo de la ficha de cada mantenimiento (página y ventana de /motos/<moto>/mantenimiento/<trabajo>/).

Texto general por tarea, sirve para todas las motos: por qué importa, cómo saber si toca, cómo se hace y cuándo
adelantarlo. Las cifras (plazo, aceite, holgura) NO van aquí: salen de garaje/intervalos/. Sin torques ni medidas.
Los tiempos son práctica de taller (aproximados). quien: "facil" | "media" | "taller".
"""

QUIEN = {"facil": "Lo puedes hacer tú", "media": "Con herramienta y algo de práctica", "taller": "Mejor en el taller"}

_LLUVIA_FRENOS = "Con lluvia, lomas, parrillero o carga el desgaste es mayor: revisa antes."


def _g(por_que, senales, pasos, insumos, quien, tiempo, adelantar=""):
    return {"por_que": por_que, "senales": senales, "pasos": pasos, "insumos": insumos, "quien": quien,
            "quien_texto": QUIEN[quien], "tiempo": tiempo, "adelantar": adelantar}


def _llanta(posicion):
    return _g(
        "Una llanta lisa, cuarteada o mal inflada pierde agarre, sobre todo en mojado, y puede tumbarte al frenar o girar.",
        ["La banda llegó a los testigos de desgaste (las marcas TWI).", "Tiene grietas, bultos, cortes o un objeto clavado.",
         "Pierde aire seguido o la moto vibra y se siente rara en las curvas."],
        ["Con la moto firme, gira la rueda y mira toda la banda y los costados.",
         "Revisa la presión en frío con el valor del manual o de la etiqueta de la moto.",
         f"Para cambiar la {posicion}: montaje y balanceo en montallantas o taller, con la medida que pide el manual.",
         "Estrena con suavidad: la llanta nueva resbala los primeros kilómetros."],
        "Medidor de presión; llanta de la medida de fábrica (y neumático nuevo si lleva).", "taller",
        "Revisar: 5 minutos. Cambiar: unos 30 a 45 minutos (aprox.).",
        "Con carga, parrillero, huecos o uso diario de trabajo se gasta antes: mírala cada semana.")


def _pastillas(rueda):
    return _g(
        "Las pastillas gastadas frenan menos y, al llegar al metal, rayan el disco.",
        ["Chirrido o ruido de metal al frenar.", "El material de la pastilla está en la marca de desgaste o casi no se ve.",
         "La manigueta o el pedal bajan más que antes."],
        [f"Con el motor y el disco fríos, mira el grosor del material en la mordaza {rueda}.",
         "Si están en el límite, cambia el juego completo.",
         "Bombea la manigueta o el pedal hasta que quede firme antes de rodar.",
         "Prueba a baja velocidad. Si frena mal, no ruedes la moto."],
        "Juego de pastillas de la referencia de tu moto.", "media",
        "Revisar: 5 minutos. Cambiar: unos 30 minutos (aprox.).", _LLUVIA_FRENOS)


def _bandas(rueda):
    return _g(
        "Las bandas gastadas o desajustadas alargan la frenada y pueden dañar la campana.",
        ["El indicador de desgaste del freno llegó a la marca.",
         "La manigueta o el pedal tienen mucho recorrido y ya no hay cómo ajustar.", "Chirrido, roce o frenada a tirones."],
        [f"Mira el indicador de desgaste del freno {rueda} con el freno aplicado.",
         "Ajusta el recorrido y comprueba que la rueda gire libre.",
         "Si está en la marca, pide cambio de bandas y revisión de la campana.",
         "Prueba a baja velocidad. Si frena mal, no ruedes la moto."],
        "Juego de bandas de la referencia de tu moto.", "media",
        "Revisar y ajustar: 10 minutos. Cambiar: unos 30 a 40 minutos (aprox.).", _LLUVIA_FRENOS)


GUIA = {
    "aceite": _g(
        "El aceite viejo lubrica y enfría menos: el motor se desgasta más rápido y se puede dañar por dentro.",
        ["Se cumplió el plazo en kilómetros o en tiempo.", "El nivel está bajo en la varilla o el visor.",
         "El motor suena más o los cambios entran más duros que de costumbre."],
        ["Con el motor tibio, no caliente, apoya la moto firme y pon un recipiente debajo.",
         "Saca el tapón de drenaje, deja escurrir y limpia la malla o cambia el filtro si tu moto lo pide.",
         "Pon arandela nueva y aprieta firme sin pasarte.",
         "Llena con la cantidad del manual, prende un minuto, apaga y verifica nivel y fugas."],
        "Aceite de la especificación de tu moto, arandela nueva y filtro u o-ring si aplica.", "media",
        "Unos 20 a 30 minutos (aprox.).",
        "Con trancón, lomas, calor, trocha, domicilios o mototaxi, adelanta el cambio y mira el nivel cada semana."),
    "aceite-caja": _g(
        "Ese aceite protege los piñones de la transmisión final; si se degrada o falta, la caja se desgasta y suena.",
        ["Se cumplió el plazo.", "Zumbido o ronquido en la parte trasera.", "Manchas de aceite junto a la rueda trasera."],
        ["Con la moto en el gato central y fría o tibia, pon un recipiente bajo la caja.",
         "Drena, pon arandela nueva en el tapón de drenaje y ciérralo.",
         "Llena con el aceite y la cantidad del manual y revisa que no haya fugas."],
        "Aceite de transmisión según el manual y arandela nueva.", "media", "Unos 15 a 20 minutos (aprox.).",
        "Con carga, lomas o trabajo diario, o si cruzaste agua honda, revísalo antes."),
    "cadena-lubricar": _g(
        "Una cadena seca se estira y se come el piñón y la corona; floja o dañada puede salirse o romperse andando.",
        ["Se ve seca, opaca o con óxido.", "Suena o se sienten tirones al acelerar.",
         "El juego está por fuera de la medida de tu moto.", "Acabas de lavarla o de rodar con lluvia."],
        ["Apaga el motor y apoya la moto en el gato central o en un soporte firme. Nunca limpies con el motor en marcha.",
         "Limpia con limpiador de cadena y cepillo, girando la rueda con la mano, y sécala.",
         "Aplica lubricante por el lado interior de la cadena, deja reposar y quita el exceso.",
         "Mide el juego y ajústalo si está por fuera de la medida."],
        "Limpiador y lubricante para cadena, cepillo y trapo.", "facil", "Unos 15 minutos (aprox.).",
        "Si llueve o la lavas, lubrícala ese mismo día. Con trocha, polvo o trabajo diario, hazlo más seguido."),
    "kit-arrastre": _g(
        "Con la cadena estirada o los dientes gastados la transmisión salta o se sale, y puede bloquear la rueda trasera.",
        ["Dientes en punta o en forma de gancho.", "La cadena se separa de la corona al halarla por detrás.",
         "El tensor llegó al final o la holgura cambia mucho al girar la rueda."],
        ["Pide revisar cadena, piñón y corona.", "Se cambian los tres juntos, de la referencia de tu moto.",
         "Al entregar, revisa holgura, alineación de la rueda y pasador o seguro bien puesto."],
        "Kit de arrastre completo (cadena, piñón y corona) y seguros nuevos.", "taller",
        "Unos 45 a 60 minutos (aprox.).",
        "Con lluvia, trocha, carga o poca lubricación dura menos: revísalo en cada lubricación."),
    "correa-cvt": _g(
        "La correa es la que mueve la rueda: gastada patina y, si se rompe, la moto se queda sin tracción.",
        ["Pierde fuerza en las lomas o le cuesta arrancar.", "Vibra o patina al salir.",
         "Ruidos en la tapa lateral o el aviso de correa en el tablero, si lo tiene."],
        ["Pide abrir la tapa y revisar correa (grietas, deshilachado, ancho), rodillos y embrague.",
         "Si se cambia, que sea la referencia de tu moto.",
         "Pide limpiar la caja y su filtro y reiniciar el aviso del tablero si aplica."],
        "Correa original o equivalente de tu referencia; rodillos si están planos.", "taller",
        "Unos 45 a 60 minutos (aprox.).",
        "Con lomas, parrillero, carga o trancón diario, pide revisarla antes."),
    "filtro-aire": _g(
        "Un filtro tapado ahoga el motor y gasta más gasolina; uno roto deja entrar polvo que lo desgasta.",
        ["Se ve negro, tapado, aceitoso o roto.", "La moto pierde fuerza o consume más."],
        ["Con el motor apagado, abre la caja del filtro.",
         "Haz lo que pida tu manual: unos se limpian y otros solo se cambian. No soples ni laves uno de papel sin que lo indique.",
         "Limpia la caja por dentro y ciérrala bien, sin piezas sueltas."],
        "Filtro de la referencia de tu moto.", "facil", "Unos 15 minutos (aprox.).",
        "Con polvo, trocha, obras o aguaceros fuertes, revísalo antes."),
    "bujia": _g(
        "Una bujía gastada causa tirones, mala prendida y más consumo, y puede dejarte varado.",
        ["Cuesta prender, falla o se apaga en mínima.", "Electrodo gastado, con costra negra o porcelana rota."],
        ["Con el motor frío, quita el capuchón y limpia alrededor antes de aflojar.",
         "Sácala con la llave de bujía y revisa color y desgaste.",
         "Calibra o cambia según el manual; entra primero con la mano para no dañar la rosca."],
        "Bujía de la referencia del manual, llave de bujía y calibrador.", "media", "Unos 15 a 20 minutos (aprox.)."),
    "valvulas": _g(
        "Con las válvulas descalibradas el motor pierde fuerza, prende mal y se puede dañar la culata.",
        ["Golpeteo o chasquido arriba del motor.", "Cuesta prender, mínima inestable o falta de fuerza."],
        ["Pide calibración con el motor completamente frío.",
         "Que usen las holguras del manual de tu moto y cambien el empaque de la tapa si lo necesita.",
         "Prueba al recibirla: debe prender fácil, sostener la mínima y no botar aceite."],
        "Herramienta de calibración y empaque de tapa si hace falta.", "taller", "Cerca de 1 hora (aprox.)."),
    "pastillas-del": _pastillas("delantera"),
    "pastillas-tras": _pastillas("trasera"),
    "bandas-del": _bandas("delantero"),
    "bandas-tras": _bandas("trasero"),
    "liquido-frenos": _g(
        "El líquido viejo absorbe humedad: el freno se puede ir al fondo cuando se calienta en una bajada larga.",
        ["Se cumplió el plazo.", "Color oscuro en el visor.",
         "Manigueta o pedal esponjosos: no ruedes la moto y llévala al taller."],
        ["Pide cambio completo con purga.", "Que usen el tipo (DOT) escrito en la tapa del depósito, de envase sellado.",
         "Al recibir: freno firme y sin fugas."],
        "Líquido de frenos del tipo que indica la tapa.", "taller", "Unos 30 minutos (aprox.).",
        "Con mucha bajada, lluvia o trabajo diario, no esperes más del plazo y revisa el nivel seguido."),
    "llanta-del": _llanta("delantera"),
    "llanta-tras": _llanta("trasera"),
    "suspension-del": _g(
        "Con las barras en mal estado la moto frena y gira peor, y el aceite que se escapa puede caer en el freno.",
        ["Aceite en las barras o en los retenedores.", "Golpea al fondo en los huecos o rebota.",
         "La parte de adelante se hunde mucho al frenar."],
        ["Pide cambio de aceite de barras y revisión de retenedores y guardapolvos.",
         "Ambas barras con la misma cantidad y el aceite del manual.",
         "Si hay aceite en el freno, que lo revisen antes de entregar."],
        "Aceite de barras y retenedores si están pasados.", "taller", "Cerca de 1 a 2 horas (aprox.).",
        "Con huecos, policías acostados o carga, revisa si hay fugas más seguido."),
    "suspension-tras": _g(
        "Un amortiguador vencido deja la moto inestable en curvas y huecos y alarga la frenada.",
        ["Rebota varias veces al empujar la parte de atrás.", "Golpea al fondo con parrillero.",
         "Fuga de aceite o bujes con juego."],
        ["Mira si hay fugas, golpes o bujes dañados.",
         "En el taller que revisen amortiguador, bujes y tijera, y ajusten la precarga a tu peso y carga.",
         "Si son dos, cámbialos en pareja."],
        "Amortiguador y bujes de tu referencia, si hay que cambiar.", "taller",
        "Revisión: unos 20 minutos (aprox.).", "Con parrillero, carga o huecos a diario, revísala antes."),
    "refrigerante": _g(
        "El refrigerante viejo protege menos: el motor se puede recalentar y corroer por dentro.",
        ["Se cumplió el plazo.", "Nivel bajo, color turbio u oxidado, o goteras.",
         "Aviso de temperatura: detente y no sigas rodando."],
        ["Solo con el motor frío: nunca abras la tapa en caliente.",
         "Pide drenar, llenar con el refrigerante del manual y sacar el aire.",
         "Al recibir: nivel correcto y sin fugas. No uses agua de la llave."],
        "Refrigerante para moto según el manual.", "taller", "Unos 30 a 45 minutos (aprox.).",
        "Con trancón y calor, mira el nivel cada semana."),
    "bateria": _g(
        "Una batería débil te deja sin arranque y puede afectar luces y sistema eléctrico.",
        ["El arranque gira lento o solo hace clic.", "Luces o pito débiles.", "Bornes con sulfato o flojos."],
        ["Con la llave apagada, revisa que los bornes estén limpios y apretados.",
         "Si la desconectas, primero el negativo; al conectar, el negativo va de último.",
         "Pide medir voltaje y carga en el taller."],
        "Llave para bornes y cepillo.", "facil", "Unos 10 minutos (aprox.).",
        "Si la moto pasa semanas parada o haces trayectos muy cortos, revísala antes."),
}
