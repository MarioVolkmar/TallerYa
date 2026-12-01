"""Arma motor/datos/nmax-fig25.json (manubrio y cable del acelerador NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig25.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig25"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
CAT = "catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 25 «Steering handle & cable»"

d["piezas"] = [
    {"id": "9", "n": "9", "arte": "arteCable", "anc": [560, 548], "et": [40, 40], "vis": "arm"},
    {"id": "12", "n": "12", "comun": "tornillo", "p": {"x": 231, "y": 592, "cabeza": 6, "largo": 14, "d": 5, "tipo": "allen", "copias": [[0, 0], [0, 22]]}, "anc": [231, 592], "et": [30, -40], "vis": "arm"},
    {"id": "22", "n": "22", "arte": "arteCubInf", "anc": [450, 440], "et": [-96, 62], "vis": "arm"},
    {"id": "23", "n": "23", "comun": "pasador", "p": {"x": 338, "y": 410, "r": 6, "largo": 14, "copias": [[0, 0], [224, 0]]}, "anc": [338, 410], "et": [-56, -20], "vis": "arm"},
    {"id": "24", "n": "24", "comun": "tornillo", "p": {"x": 450, "y": 452, "cabeza": 7, "brida": 9, "largo": 16, "d": 5}, "anc": [450, 452], "et": [0, 50], "vis": "arm"},
    {"id": "25", "n": "25", "comun": "tornillo", "p": {"x": 386, "y": 444, "cabeza": 6, "largo": 14, "d": 5, "copias": [[0, 0], [128, 0]]}, "anc": [386, 444], "et": [-80, 0], "vis": "arm"},
    {"id": "1", "n": "1", "arte": "arteManubrio", "anc": [250, 324], "et": [-20, 70], "vis": "arm"},
    {"id": "2", "n": "2", "comun": "tornillo", "p": {"x": 412, "y": 372, "cabeza": 9, "brida": 12, "largo": 70, "d": 10, "eje": "horizontal"}, "anc": [412, 372], "et": [-50, 0], "vis": "exp", "oculto": True},
    {"id": "3", "n": "3", "comun": "tuerca", "p": {"x": 490, "y": 372, "r": 11, "alto": 9, "eje": "horizontal"}, "anc": [490, 372], "et": [50, 0], "vis": "exp", "oculto": True},
    {"id": "16", "n": "16", "arte": "arteCubSup", "anc": [560, 300], "et": [40, -70], "vis": "arm"},
    {"id": "27", "n": "27", "arte": "arteEmb27", "anc": [543, 346], "et": [20, -46], "vis": "arm"},
    {"id": "20", "n": "20", "comun": "placa", "p": {"x": 450, "y": 268, "contorno": [[-14, -5], [14, -5], [14, 5], [-14, 5]], "e": 3, "material": "caucho"}, "anc": [450, 268], "et": [0, 40], "vis": "exp", "oculto": True},
    {"id": "18", "n": "18", "comun": "placa", "p": {"x": 418, "y": 256, "contorno": [[-8, -5], [8, -5], [8, 5], [-8, 5]], "e": 3, "material": "caucho", "copias": [[0, 0], [64, 0]]}, "anc": [418, 256], "et": [-40, 30], "vis": "exp", "oculto": True},
    {"id": "17", "n": "17", "comun": "tuerca", "p": {"x": 450, "y": 248, "r": 7, "alto": 5}, "anc": [450, 248], "et": [40, 30], "vis": "exp", "oculto": True},
    {"id": "19", "n": "19", "arte": "arteEmblema", "anc": [420, 246], "et": [-60, -40], "vis": "arm"},
    {"id": "26", "n": "26", "arte": "arteEmb26", "anc": [476, 231], "et": [50, -40], "vis": "arm"},
    {"id": "21", "n": "21", "comun": "tornillo", "p": {"x": 450, "y": 234, "cabeza": 6, "largo": 16, "d": 6}, "anc": [450, 234], "et": [0, -50], "vis": "arm"},
    {"id": "5", "n": "5", "arte": "artePuno", "anc": [140, 330], "et": [0, -60], "vis": "arm"},
    {"id": "4", "n": "4", "arte": "artePunoAcel", "anc": [760, 330], "et": [0, -60], "vis": "arm"},
    {"id": "6a", "n": "6", "arte": "arteTapaIzq", "anc": [80, 330], "et": [-10, 50], "vis": "arm"},
    {"id": "6b", "n": "6", "arte": "arteTapaDer", "anc": [820, 330], "et": [10, 50], "vis": "arm"},
    {"id": "7", "n": "7", "arte": "arteEspejoIzq", "anc": [180, 120], "et": [-40, 60], "vis": "arm"},
    {"id": "8", "n": "8", "arte": "arteEspejoDer", "anc": [720, 120], "et": [40, 60], "vis": "arm"},
    {"id": "10", "n": "10", "comun": "abrazadera", "p": {"x": 672, "y": 398, "r": 7, "banda": 3, "copias": [[0, 0], [16, 12]]}, "anc": [672, 398], "et": [-40, 30], "vis": "arm"},
    {"id": "11", "n": "11", "comun": "tornillo", "p": {"x": 712, "y": 392, "cabeza": 6, "largo": 12, "d": 5}, "anc": [712, 392], "et": [46, 6], "vis": "arm"},
    {"id": "13", "n": "13", "comun": "abrazadera", "p": {"x": 610, "y": 510, "r": 10, "banda": 4}, "anc": [610, 510], "et": [46, 10], "vis": "arm"},
    {"id": "14", "n": "14", "comun": "abrazadera", "p": {"x": 520, "y": 572, "r": 10, "banda": 4, "copias": [[0, 0], [-130, 36]]}, "anc": [520, 572], "et": [10, 50], "vis": "arm"},
    {"id": "15", "n": "15", "comun": "abrazadera", "p": {"x": 320, "y": 618, "r": 8, "banda": 3}, "anc": [320, 618], "et": [0, 46], "vis": "arm"},
]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.4, -0.3], "sombra": "url(#m25Sombra)", "colores": {"acero": "url(#m25Acero)", "cromo": "url(#m25Acero)", "rosca": "url(#m25AceroOsc)", "plast": "#2a3034"}}
d["encuadreArmado"] = [40, 40, 820, 637.8]
G = d["v2"]
G["grupos"] = [
    {"id": "espejos", "nombre": "Espejos", "piezas": ["7", "8"], "torn": [], "pasos": [0], "marca": [150, 200]},
    {"id": "emblema", "nombre": "Emblema central", "corto": "Emblema", "piezas": ["19", "26", "20", "18"],
     "torn": [{"nombre": "Tornillo y tuerca del emblema", "corto": "Tornillo", "ids": ["21", "17"], "cant": 2}], "pasos": [2], "marca": [450, 186]},
    {"id": "cubinf", "nombre": "Cubierta de abajo", "corto": "Cubierta abajo", "piezas": ["22", "23"],
     "torn": [{"nombre": "Tornillos de la cubierta de abajo", "corto": "Tornillos", "ids": ["24", "25"], "cant": 3}], "pasos": [3], "marca": [600, 440]},
    {"id": "cubsup", "nombre": "Cubierta de arriba", "corto": "Cubierta", "piezas": ["16", "27"], "torn": [], "pasos": [4], "marca": [350, 290]},
    {"id": "cable", "nombre": "Cable del acelerador", "corto": "Cable", "piezas": ["9", "10", "13", "14", "15"],
     "torn": [{"nombre": "Tornillos del cable", "corto": "Tornillos", "ids": ["11", "12"], "cant": 3}], "pasos": [5], "marca": [470, 620]},
    {"id": "punos", "nombre": "Puños", "piezas": ["4", "5", "6a", "6b"], "torn": [], "pasos": [1], "marca": [760, 270]},
    {"id": "manubrio", "nombre": "Manubrio", "piezas": ["1"],
     "torn": [{"nombre": "Perno y tuerca del manubrio", "corto": "Perno", "ids": ["2", "3"], "cant": 2}], "pasos": [6], "marca": [250, 380]},
]
d["pasos"] = [
    {"m": {"7": [-40, -36], "8": [40, -36]},
     "t": "<b>Espejos.</b> Afloja la tuerca de la base del espejo [[7|izquierdo]] y del [[8|derecho]] y desenróscalos de la base de su maneta. Al armar: ajústalos sentado en la moto y aprieta la tuerca sosteniendo el espejo para que no gire."},
    {"m": {"6a": [-30, 0], "6b": [30, 0], "5": [0, 70], "4": [0, 70]},
     "t": "<b>Puños.</b> Desatornilla las [[6|tapas]]. El [[5|izquierdo]] va pegado: sácalo con aire o agua jabonosa. Abre la carcasa derecha (fig. 35), desengancha el [[9|cable]] del tambor y saca el [[4|derecho]]. Al armar: pega solo el izquierdo; engancha el cable y cierra la carcasa."},
    {"m": {"21": [0, -150], "19": [0, -104], "26": [96, -110], "17": [-90, -56], "18": [96, -50], "20": [0, -40]},
     "t": "<b>Emblema.</b> Quita el [[21|tornillo]] del centro y levanta el [[19|emblema]]; guarda la [[17|tuerca de grapa]] y las [[18|gomas]]. Al armar: las gomas en su sitio, para que no vibre, y el tornillo suave: entra en plástico."},
    {"m": {"23": [0, 80], "24": [0, 110], "25": [0, 96], "22": [0, 60]},
     "t": "<b>Cubierta de abajo.</b> Hunde el pin del centro de cada [[23|remache]] y sácalo; quita el [[24|tornillo]] y los dos [[25|autorroscantes]] y baja la [[22|cubierta]]. Al armar: remache con su pin afuera, y se hunde al final."},
    {"m": {"16": [0, -70], "27": [0, -70]},
     "t": "<b>Cubierta de arriba.</b> Con los espejos y el emblema fuera, levanta la [[16|cubierta]] sin forzar sus pestañas: si no sale, falta un tornillo. Al armar: que no roce los cables al girar el manubrio."},
    {"m": {"13": [40, 30], "14": [0, 44], "15": [0, 44], "12": [-70, 0], "11": [56, -10], "10": [44, 16], "9": [0, 50]},
     "t": "<b>Cable (taller).</b> Sin asiento, baúl ni tapas (figs. 16, 20 y 28), quita el [[11|tornillo]] y sus [[10|abrazaderas]]; abre las [[13|de adelante]], [[14|abajo]] y [[15|final]]; suelta los [[12|allen]] y el [[9|cable]] en la mariposa. Al armar: igual recorrido, juego 3,0–5,0 mm, ralentí fijo al girar."},
    {"m": {"2": [-90, 0], "3": [90, 0], "1": [0, 90]},
     "t": "<b>Manubrio (taller).</b> Suelta bombas, manetas e interruptores (figs. 26 y 35) y amárralos sin colgar de mangueras ni cables, la bomba recta. Quita la [[3|tuerca]] y el [[2|perno]]. Al armar: tuerca nueva, manubrio recto; torque: manual de servicio."},
]
d["textoArmado"] = "Armado, visto desde el asiento: el manubrio con sus dos puños y los espejos; al centro, la cubierta de arriba con el emblema y, debajo, la de abajo; el cable del acelerador baja del puño derecho hasta el cuerpo de aceleración."
d["sujeta"] = {"7": ["16"], "8": ["16"], "21": ["19"], "19": ["16"], "23": ["22"], "24": ["22"], "25": ["22"], "22": ["16"],
               "16": ["1", "9"], "13": ["9"], "14": ["9"], "15": ["9"], "12": ["9"], "11": ["9"], "6a": ["5"], "6b": ["4"], "4": ["1"], "5": ["1"], "3": ["1"], "2": ["1"]}
d["ordenChips"] = ["7", "8", "4", "5", "6", "19", "21", "17", "18", "20", "26", "22", "23", "24", "25", "16", "27", "9", "10", "11", "12", "13", "14", "15", "1", "2", "3"]
d["ocultas"] = ["2", "3", "17", "18", "20"]


def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision, porque=porque, dif=dif,
                cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))
    F[n]["certeza"] = [["ok", f"Nombre, código y cantidad: {CAT}, ref. {n}."]] + (cert or [])


ficha("1", "Manubrio", "El tubo del manubrio con su poste central, que se monta sobre la columna con un [[2|perno]] pasante y su [[3|tuerca]].",
      "Te deja girar la dirección y sostiene puños, manetas, bombas, interruptores y espejos.",
      ["Manubrio torcido: la moto va derecha y el manubrio no.", "Juego o golpeteo en el poste al frenar.", "Dirección dura o que no vuelve al centro."],
      [["golpe", "Una caída lo dobla, sobre todo en las puntas."], ["maluso", "El perno flojo deja juego en el poste."]],
      "cambia", "Doblado va nuevo: enderezarlo lo debilita y puede partirse. Sano se vuelve a usar.", "taller",
      "Míralo después de una caída: que quede recto y sin juego.", ["Manubrio doblado → manejas torcido → te cansas y frenas peor."], ["2", "3", "4", "5", "9"],
      {"que": "ap"}, [["ok", "Montaje con un perno pasante y tuerca: dibujo de la fig. 25 del catálogo."]])
ficha("2", "Perno del manubrio", "El perno largo con brida que atraviesa el poste del [[1|manubrio]] y la columna.", "Fija el manubrio a la columna.",
      ["Juego o golpeteo del manubrio al frenar."], [["maluso", "Flojo, el manubrio se mueve y gasta el agujero."]],
      "reutiliza", "Sano y sin óxido se vuelve a usar; con la rosca dañada, nuevo. Torque: manual de servicio.", "taller",
      "Cuando saques el manubrio.", ["Perno flojo → juego en el poste → manejas inseguro."], ["3", "1"])
ficha("3", "Tuerca del manubrio", "La tuerca autofrenante (con anillo de nailon) del [[2|perno]] del manubrio.", "Aprieta el perno y no se suelta con la vibración.",
      ["Juego del manubrio."], [["maluso", "Reutilizada pierde el agarre del nailon."]],
      "cambia", "Nueva cada vez que la sueltes: el nailon ya no frena igual. Torque: manual de servicio.", "taller",
      "Nueva cada vez que saques el manubrio.", ["Tuerca reutilizada → se afloja con la vibración → juego en el manubrio."], ["2", "1"], {"porque": "ap"})
ficha("4", "Puño del acelerador", "El puño derecho, de caucho sobre un tubo de plástico que gira y tira del [[9|cable]] desde la carcasa del interruptor derecho (fig. 35).",
      "Al girarlo abres el acelerador; al soltarlo vuelve solo y cierra.",
      ["El puño no vuelve solo o queda pegado.", "Puño duro o que raspa al girar.", "Caucho gastado o resbaloso."],
      [["suciedad", "Mugre o falta de grasa entre el tubo y el manubrio."], ["maluso", "Pegado al manubrio o rozando la tapa, no vuelve."]],
      "cambia", "Gastado o rajado va nuevo (viene con su tubo). Si solo está duro, límpialo y engrásalo.", "taller",
      "Cada 6.000 km o 6 meses: que gire suave y vuelva solo; engrasa la carcasa y el cable.",
      ["Puño que no vuelve → el acelerador queda abierto → peligro al frenar."], ["9", "6", "1"],
      {"cuando": "ok"}, [["ok", f"Revisar el puño y engrasar carcasa y cable cada 6.000 km o 6 meses (fila 27, pág. 9-7): {PROP}."]])
ficha("5", "Puño izquierdo", "El puño fijo de caucho del lado izquierdo, pegado al [[1|manubrio]].", "Te da agarre firme en la mano izquierda.",
      ["Puño que gira o se sale.", "Caucho gastado o rajado."], [["desgaste", "El caucho se gasta y se cuartea con el sol."], ["maluso", "Sin pegante, gira en la mano."]],
      "cambia", "Gastado o suelto va nuevo; al montarlo, pégalo.", "facil", "Míralo al lavar la moto.", ["Puño suelto → gira en la mano → manejas inseguro."], ["6", "1"])
ficha("6", "Tapa del puño", "Las dos tapas metálicas que cierran los extremos del [[1|manubrio]], por fuera de cada puño.",
      "Tapan el tubo, sujetan el puño y le quitan vibración al manubrio.",
      ["Tapa suelta o perdida.", "El puño se corre hacia afuera."], [["golpe", "Se raspan o se doblan en una caída."]],
      "reutiliza", "Sanas se vuelven a usar; raspadas o dobladas, nuevas. La del acelerador no debe rozar el puño.", "facil",
      "Cuando cambies un puño.", ["Tapa que roza el puño del acelerador → no vuelve solo."], ["4", "5"])
ficha("7", "Espejo izquierdo", "El espejo del lado izquierdo, completo: cabeza con vidrio, brazo y espiga roscada que entra en la base de la maneta.",
      "Te deja ver lo que viene por detrás y a tu izquierda.", ["Espejo que vibra o se va de lado.", "Vidrio roto o empañado."],
      [["golpe", "Una caída o un roce lo rompe."], ["maluso", "Tuerca floja: gira con el viento."]],
      "cambia", "Con el vidrio o la cabeza rotos va nuevo (se vende completo). Flojo, solo se ajusta.", "facil",
      "Ajústalo sentado antes de salir.", ["Espejo flojo → no ves atrás → riesgo al cambiar de carril."], ["16"])
ficha("8", "Espejo derecho", "El espejo del lado derecho, completo, igual al izquierdo pero de su mano.",
      "Te deja ver lo que viene por detrás y a tu derecha.", ["Espejo que vibra o se va de lado.", "Vidrio roto o empañado."],
      [["golpe", "Una caída o un roce lo rompe."], ["maluso", "Tuerca floja: gira con el viento."]],
      "cambia", "Con el vidrio o la cabeza rotos va nuevo (se vende completo). Flojo, solo se ajusta.", "facil",
      "Ajústalo sentado antes de salir.", ["Espejo flojo → no ves atrás → riesgo al cambiar de carril."], ["16"])
ficha("9", "Cable del acelerador", "El cable doble que va del puño derecho al cuerpo de aceleración (fig. 8): uno hala para abrir y el otro de retorno ayuda a cerrar.",
      "Lleva el giro del [[4|puño]] a la mariposa del cuerpo de aceleración.",
      ["El puño no vuelve solo.", "El motor sube de vueltas al girar el manubrio.", "Acelerador duro, a saltos o con mucho juego."],
      [["desgaste", "El cable se deshilacha o se oxida por dentro."], ["maluso", "Mal enrutado o muy templado: tira al girar el manubrio."]],
      "cambia", "Deshilachado, duro o doblado va nuevo (se vende como conjunto). Solo duro y sano: engrasarlo.", "taller",
      "Cada 6.000 km o 6 meses: juego del puño 3,0–5,0 mm y engrase del cable.",
      ["Cable mal enrutado → tira al girar el manubrio → el motor se acelera solo en una curva."], ["4", "10", "14", "12"],
      {"cuando": "ok", "sintomas": "ap"},
      [["ok", f"Juego libre del puño 3,0–5,0 mm (pág. 9-19) y engrase cada 6.000 km o 6 meses (fila 27, pág. 9-7): {PROP}."],
       ["ok", "Dos cables (halar y retorno): dibujo de la fig. 25 del catálogo, dos tramos paralelos con sus extremos."]])
ficha("10", "Abrazaderas del cable en el puño", "Las dos abrazaderas pequeñas que sujetan el [[9|cable]] junto a la carcasa del puño, con su [[11|tornillo]].",
      "Mantienen el cable en su sitio a la salida del puño.", ["Cable suelto que roza o tira."], [["maluso", "Se pierden al desarmar."]],
      "reutiliza", "Sanas se vuelven a usar en el mismo sitio.", "taller", "Cuando saques el cable.", ["Abrazadera perdida → el cable se mueve → cambia el juego del puño."], ["9", "11"],
      cert=[["ap", "Lugar junto a la salida del puño: sin comprobar en la moto."]])
ficha("11", "Tornillo de las abrazaderas", "El tornillo de cabeza redonda que aprieta las [[10|abrazaderas]] del cable.", "Fija las abrazaderas.",
      ["Cable suelto."], [["maluso", "Apretado de más barre la rosca."]],
      "reutiliza", "Sano se vuelve a usar, apretado suave.", "taller", "Cuando saques el cable.", ["Tornillo flojo → abrazadera suelta → cable que roza."], ["10"])
ficha("12", "Tornillos allen del cable", "Los dos tornillos allen del soporte del extremo del [[9|cable]], junto al cuerpo de aceleración (bajo el baúl).",
      "Fijan el soporte del cable.", ["Cable que se mueve en su extremo."], [["maluso", "Flojos, el juego del puño cambia."]],
      "reutiliza", "Sanos se vuelven a usar.", "taller", "Cuando saques el cable.", ["Tornillo flojo → el extremo se mueve → el acelerador no cierra bien."], ["9"],
      cert=[["ok", "Soporte del extremo del cable junto al cuerpo de aceleración: dibujo de la fig. 25 del catálogo."]])
ficha("13", "Abrazadera del cable (adelante)", "La abrazadera que amarra el [[9|cable]] en su bajada, cerca de la columna, detrás de las tapas (figs. 16 y 28).", "Lo mantiene en su recorrido.",
      ["Cable que roza o tira al girar."], [["maluso", "Abierta o puesta en otro sitio."]],
      "reutiliza", "Sana se vuelve a usar; si se parte, nueva.", "taller", "Cuando saques el cable.", ["Abrazadera fuera de sitio → el cable tira al girar."], ["9"],
      cert=[["ap", "Lugar exacto en el recorrido: sin comprobar en la moto."]])
ficha("14", "Abrazaderas del cable (abajo)", "Las dos abrazaderas que amarran el [[9|cable]] al chasis en su recorrido, detrás de las tapas (figs. 16 y 28).", "Lo mantienen en su recorrido.",
      ["Cable que roza o tira al girar."], [["maluso", "Abiertas o puestas en otro sitio."]],
      "reutiliza", "Sanas se vuelven a usar; si se parten, nuevas.", "taller", "Cuando saques el cable.", ["Abrazadera fuera de sitio → el cable tira al girar."], ["9"],
      cert=[["ap", "Lugar exacto en el recorrido: sin comprobar en la moto."]])
ficha("15", "Abrazadera del cable (final)", "La abrazadera pequeña que junta los dos tramos del [[9|cable]] antes del cuerpo de aceleración.", "Mantiene los dos cables juntos.",
      ["Cables sueltos que rozan."], [["maluso", "Se pierde al desarmar."]],
      "reutiliza", "Sana se vuelve a usar; si se parte, nueva.", "taller", "Cuando saques el cable.", ["Cables sueltos → rozan → se gastan."], ["9"],
      cert=[["ap", "Lugar exacto en el recorrido: sin comprobar en la moto."]])
ficha("16", "Cubierta de arriba", "La tapa ancha de plástico que cubre el centro del [[1|manubrio]], con huecos para los espejos y el [[19|emblema]] arriba.",
      "Tapa el poste, los cables y las mangueras del manubrio.", ["Cubierta que vibra o suena.", "Pestañas rotas."],
      [["golpe", "Se raja en una caída."], ["maluso", "Forzada sin quitar todos los tornillos, se parten las pestañas."]],
      "reutiliza", "Sana se vuelve a usar; rajada, nueva.", "facil", "Cuando desarmes el manubrio.", ["Pestaña rota → la cubierta vibra → suena y roza los cables."], ["19", "22", "7", "8"])
ficha("17", "Tuerca de grapa del emblema", "La tuerca de lámina (de grapa) donde enrosca el [[21|tornillo]] del emblema.", "Le da rosca al tornillo en el plástico.",
      ["Emblema flojo."], [["maluso", "Se pierde al desarmar."]], "reutiliza", "Sana se vuelve a usar.", "facil", "Cuando quites el emblema.",
      ["Tuerca perdida → el emblema queda suelto."], ["21", "19"], {"que": "ap"}, [["ap", "Que recibe el tornillo del emblema: tipo y lugar en el dibujo."]])
ficha("18", "Gomas del emblema", "Las dos gomas planas que van entre el [[19|emblema]] y la cubierta.", "Quitan vibración y ruido.",
      ["Emblema que vibra o suena."], [["desgaste", "Se endurecen con el tiempo."]], "reutiliza", "Sanas se vuelven a usar; duras o perdidas, nuevas.", "facil",
      "Cuando quites el emblema.", ["Goma perdida → el emblema vibra → suena."], ["19"])
ficha("19", "Emblema central", "La tapa de color del centro de la cubierta de arriba, sujeta con un [[21|tornillo]].", "Tapa el tornillo y el centro de la cubierta.",
      ["Emblema suelto o que suena."], [["golpe", "Se raya o se raja en una caída."]], "reutiliza", "Sano se vuelve a usar; roto, nuevo (viene del color de la moto).", "facil",
      "Cuando desarmes el manubrio.", ["Emblema flojo → vibra → suena."], ["21", "17", "18", "20", "16"],
      cert=[["ok", f"Código con color (BBE-F6219-00-P0, nota MNM3): {CAT}."]])
ficha("20", "Goma central del emblema", "La goma plana bajo el centro del [[19|emblema]].", "Apoya el emblema sin vibrar.",
      ["Emblema que vibra."], [["desgaste", "Se endurece."]], "reutiliza", "Sana se vuelve a usar.", "facil", "Cuando quites el emblema.", ["Goma perdida → el emblema vibra."], ["19"])
ficha("21", "Tornillo del emblema", "El tornillo del centro del [[19|emblema]], que enrosca en la [[17|tuerca de grapa]].", "Sujeta el emblema a la cubierta.",
      ["Emblema suelto."], [["maluso", "Apretado de más raja el plástico."]], "reutiliza", "Sano se vuelve a usar, apretado suave.", "facil",
      "Cuando quites el emblema.", ["Tornillo apretado de más → raja el emblema."], ["19", "17"])
ficha("22", "Cubierta de abajo", "La bandeja de plástico que cierra por debajo el centro del manubrio, con [[23|remaches]] y [[24|tornillos]].",
      "Tapa por debajo el poste y los cables.", ["Cubierta suelta o que suena."], [["maluso", "Remaches forzados que se parten."]],
      "reutiliza", "Sana se vuelve a usar; rajada, nueva.", "facil", "Cuando desarmes el manubrio.", ["Remache perdido → la cubierta vibra."], ["23", "24", "25", "16"])
ficha("23", "Remaches de la cubierta", "Los dos remaches plásticos de pin que sujetan la [[22|cubierta de abajo]].", "La sujetan sin tornillo.",
      ["Cubierta suelta."], [["maluso", "Sacados a la fuerza, se parte el pin."]], "cambia", "Si se parte el pin, va nuevo: son baratos.", "facil",
      "Cuando quites la cubierta.", ["Remache roto → la cubierta vibra."], ["22"], {"que": "ap"}, [["ap", "Que son de plástico con pin: práctica de taller."]])
ficha("24", "Tornillo de la cubierta de abajo", "El tornillo con arandela del centro de la [[22|cubierta de abajo]].", "Sujeta la cubierta.",
      ["Cubierta suelta."], [["maluso", "Apretado de más raja el plástico."]], "reutiliza", "Sano se vuelve a usar, suave.", "facil",
      "Cuando quites la cubierta.", ["Tornillo flojo → la cubierta vibra."], ["22"])
ficha("25", "Tornillos autorroscantes de la cubierta", "Los dos tornillos que entran directo en el plástico de la [[22|cubierta de abajo]].", "Sujetan la cubierta.",
      ["Cubierta suelta."], [["maluso", "Apretados de más barren la rosca del plástico."]], "reutiliza", "Sanos se vuelven a usar; apriétalos suave.", "facil",
      "Cuando quites la cubierta.", ["Rosca barrida → la cubierta queda floja."], ["22"])
ficha("26", "Emblema pequeño del centro", "El emblema adhesivo pequeño sobre el [[19|emblema central]].", "Decora.", ["Despegado."], [["desgaste", "El sol lo despega."]],
      "cambia", "Despegado o roto, nuevo.", "facil", "Cuando quieras.", ["Emblema despegado → solo estética."], ["19"], {"que": "ap"}, [["ap", "Lugar exacto: sin comprobar en la moto."]])
ficha("27", "Emblema de la cubierta", "El emblema adhesivo de la [[16|cubierta de arriba]].", "Decora.", ["Despegado."], [["desgaste", "El sol lo despega."]],
      "cambia", "Despegado o roto, nuevo.", "facil", "Cuando quieras.", ["Emblema despegado → solo estética."], ["16"], {"que": "ap"}, [["ap", "Lugar exacto: sin comprobar en la moto."]])
d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Juego libre.</b> Los primeros milímetros que giras el [[4|puño]] no mueven nada: es el juego libre, de 3,0 a 5,0 mm. Asegura que la mariposa cierre del todo.", "s": {"p": 5, "m": 0, "ct": "flojo (juego)", "mo": "ralentí"}},
    {"t": "<b>2 · Abres.</b> Al girar más, el tambor enrolla el [[9|cable]] de halar, que abre la mariposa: entra más aire, la inyección pone más gasolina y el motor sube.", "s": {"p": 40, "m": 35, "c": "hale", "ct": "hala", "mo": "sube"}},
    {"t": "<b>3 · A fondo.</b> Con el puño a fondo la mariposa queda abierta del todo: el motor da toda su fuerza.", "s": {"p": 100, "m": 100, "c": "hale", "ct": "hala", "mo": "toda la fuerza"}},
    {"t": "<b>4 · Sueltas.</b> El resorte de la mariposa la cierra y el cable de retorno ayuda a que cierre aunque el de halar se pegue. El puño debe volver solo.", "s": {"p": 0, "m": 0, "c": "ret", "ct": "retorno", "mo": "baja a ralentí"}},
    {"t": "<b>5 · Giras el manubrio.</b> Bien enrutado, el cable no se tensa al girar y el ralentí no cambia. Si sube de vueltas, el cable tira: corrígelo antes de rodar.", "s": {"p": 0, "m": 8, "c": "mal", "ct": "mal enrutado: tira", "mo": "sube solo", "gir": 1}},
]}
d["textos"] = {"pestanasAria": "Qué ver del manubrio", "laminaAria": "Dibujo simplificado, desde el asiento, del manubrio de la NMAX 155: el tubo con su poste, los dos puños, los espejos, las cubiertas de arriba y de abajo con el emblema y el cable del acelerador que baja al cuerpo de aceleración. Cada grupo abre sus piezas.",
               "introFunciona": "Cómo el puño abre el acelerador con dos cables y por qué tiene juego libre.",
               "introCadenas": "Casi todo se nota en el puño: que no vuelve solo o que el motor sube al girar.",
               "introCuando": "El puño y el cable se revisan y engrasan cada 6.000 km; las cubiertas y espejos, cuando se desarman."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 25", "titulo": "Manubrio y cable del acelerador · Yamaha NMAX 155", "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 25 del catálogo de partes (NMAX BBE4)."}
d["visor"] = {"titulo": "Manubrio y acelerador", "sub": "Lámina 25 · 27 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Cable mal enrutado", "p": [["14", "La abrazadera queda en otro sitio."], ["9", "El cable se tensa al girar el manubrio."], ["4", "El motor sube de vueltas solo en una curva o al parquear."]]},
    {"t": "Puño sin grasa", "p": [["4", "El tubo del puño se seca y se pega."], ["9", "El cable no alcanza a devolverlo."], ["1", "El acelerador queda abierto al soltar: peligro al frenar."]]},
    {"t": "Caída", "p": [["7", "El espejo se rompe."], ["1", "El manubrio se dobla."], ["16", "La cubierta se raja y vibra."]]},
]
d["cuando"] = [
    {"que": "Puño y cable del acelerador: revisar y engrasar", "cuando": "Cada <b>6.000 km o 6 meses</b>: que gire suave y vuelva solo; juego libre 3,0–5,0 mm; engrasa carcasa y cable.", "fuente": f"{PROP}, fila 27 (pág. 9-7) y pág. 9-19 {OK}"},
    {"que": "Cables: revisar", "cuando": "Antes de cada salida: que el puño vuelva solo y el motor no suba al girar el manubrio.", "fuente": f"{PROP}, pág. 9-25 {OK}"},
    {"que": "Tuerca del manubrio", "cuando": "<b>Nueva</b> cada vez que saques el manubrio.", "fuente": f"Práctica de taller {AP}"},
]
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos: {CAT}.", f"Juego libre del puño (3,0–5,0 mm), revisión y engrase cada 6.000 km o 6 meses: {PROP}."],
    "aproximado": ["Dibujo simplificado, visto desde el asiento (el plano lo muestra de tres cuartos por delante); lugar de abrazaderas, remaches y emblemas según el plano.",
                   "Orden del desarme: práctica de taller (no hay manual de servicio de la NMAX en la carpeta).",
                   "Porcentajes de «Cómo funciona»: aproximados, para mostrar la idea.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": [f"{CAT}.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torque del perno del manubrio y de los tornillos del cable: no hay manual de servicio de la NMAX.",
                   "3D: ninguno (piezas fáciles de imaginar)."]
G["con3d"] = []
G["inicio"] = "Piezas del manubrio"
d["radioToqueMin"] = 9

(D / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
for c in ([sys.executable, str(M / "separar_numeros.py"), str(D / f"{L}.json"), "--escribir"],
          [sys.executable, str(M / "aplicar_hallazgos.py"), "--reaplicar", L]):
    if c[-1] == L and not (D / f"{L}.hallazgos.json").exists():
        continue
    r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8")
    print((r.stdout + r.stderr).strip()[-300:])
for p in d["pasos"] + d["funciona"]["pasos"]:
    t = re.sub(r"\[\[[^|]+\|([^\]]+)\]\]", r"\1", re.sub("<[^>]+>", "", p["t"]))
    if len(t) > 250: print("paso largo", len(t), t[:40])
