"""Arma motor/datos/nmax-fig6.json (radiador, ventilador, termostato y mangueras NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig6.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig6"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"

def com(i, n, tipo, x, y, p=None, vis="exp", oculto=True, et=(0, -26)):
    q = {"id": i, "n": n, "comun": tipo, "p": dict(p or {}, x=x, y=y), "anc": [x, y], "et": list(et), "vis": vis}
    if oculto: q["oculto"] = True
    return q
def arte(i, n, fn, anc, et, vis="arm", oculto=False):
    q = {"id": i, "n": n, "arte": fn, "anc": anc, "et": et, "vis": vis}
    if oculto: q["oculto"] = True
    return q

ESQ4 = [[0, 0], [304, 0], [0, 284], [304, 284]]
d["piezas"] = [
    arte("27", "27", "arteVentilador", [530, 230], [0, -30], vis="exp"),
    com("28", "28", "tornillo", 530, 300, {"cabeza": 7, "brida": 9, "largo": 18, "d": 6, "copias": [[0, 0], [-17, 28], [17, 28]]}),
    arte("21", "21", "arteCarcasa", [655, 240], [40, 0]),
    com("24", "24", "tornillo", 650, 176, {"cabeza": 7, "brida": 10, "largo": 40, "d": 6, "copias": [[0, 0], [0, 268], [-270, -6], [-270, 274], [18, 134]]}, vis="arm", oculto=False, et=(44, -14)),
    com("22", "22", "placa", 464, 168, {"contorno": [[-110, -5], [110, -5], [110, 5], [-110, 5]], "huecos": [], "e": 6, "material": "caucho", "copias": [[0, 0], [0, 300]]}),
    com("23", "23", "placa", 334, 320, {"contorno": [[-5, -120], [5, -120], [5, 120], [-5, 120]], "huecos": [], "e": 6, "material": "caucho", "copias": [[0, 0], [262, 0]]}),
    arte("4", "4", "arteRadiador", [560, 380], [30, 40]),
    com("10", "10", "oring", 462, 482, {"r": 7, "g": 2}),
    com("9", "9", "tornillo", 462, 480, {"cabeza": 7, "brida": 9, "largo": 14, "d": 6, "eje": "vertical"}, vis="arm", oculto=False, et=(30, 22)),
    com("8", "8", "oring", 595, 150, {"r": 12, "g": 2.5}),
    com("7", "7", "oring", 595, 146, {"r": 15, "g": 2.5}),
    com("6", "6", "oring", 595, 140, {"r": 18, "g": 2.5}),
    arte("5", "5", "arteTapon", [595, 126], [44, -16]),
    com("12", "12", "arandela", 312, 178, {"r": 11, "ri": 5, "e": 6, "material": "caucho", "copias": ESQ4}),
    com("11", "11", "buje", 312, 178, {"r": 6, "ri": 3.5, "largo": 10, "copias": ESQ4}),
    arte("25", "25", "arteRejilla", [400, 300], [-10, 0]),
    com("26", "26", "tornillo", 330, 150, {"cabeza": 8, "brida": 11, "largo": 22, "d": 6, "copias": [[0, 0], [2, 300], [160, 150]]}, vis="arm", oculto=False, et=(-40, -20)),
    com("13", "13", "tornillo", 312, 178, {"cabeza": 8, "brida": 11, "largo": 30, "d": 6, "copias": ESQ4}, vis="arm", oculto=False, et=(44, 34)),
    com("2", "2", "oring", 158, 556, {"r": 22, "g": 3}),
    arte("1", "1", "arteTermostato", [210, 556], [-70, 0]),
    com("3", "3", "tornillo", 176, 534, {"cabeza": 7, "brida": 9, "largo": 26, "d": 6, "copias": [[0, 0], [0, 44]]}, vis="arm", oculto=False, et=(-40, -26)),
    # Plano (fig. 6): 18 = termostato (boca de arriba) → boca de ARRIBA del radiador; 19 = boca de ABAJO del radiador → termostato (boca del lado, retorno);
    # 17 = boca de abajo del termostato → bomba. Sin manguera de paso: la vuelta corta va por dentro de la carcasa del termostato.
    com("18", "18", "manguera", 0, 0, {"puntos": [[229, 510], [240, 440], [270, 330], [282, 220], [302, 204]], "g": 14}, vis="arm", oculto=False, et=(-40, 0)),
    com("19", "19", "manguera", 0, 0, {"puntos": [[302, 448], [318, 490], [312, 540], [270, 556]], "g": 14}, vis="arm", oculto=False, et=(30, 0)),
    com("17", "17", "manguera", 0, 0, {"puntos": [[186, 600], [200, 650], [300, 664], [552, 618]], "g": 14}, vis="arm", oculto=False, et=(0, -26)),
    {"id": "20", "n": "20", "comun": "placa", "p": {"x": 420, "y": 646, "contorno": [[-14, -18], [14, -18], [14, 18], [-14, 18]], "huecos": [[0, -8, 4]], "e": 3, "material": "acero"}, "anc": [420, 646], "et": [30, -24], "vis": "arm"},
    com("14", "14", "abrazadera", 186, 598, {"r": 9, "giro": 180}, vis="arm", oculto=False, et=(-30, 10)),
    com("15", "15", "abrazadera", 302, 204, {"r": 9, "giro": -90, "copias": [[0, 0], [-32, 352], [254, 410]]}, vis="arm", oculto=False, et=(-34, -24)),
    com("16", "16", "abrazadera", 229, 512, {"r": 9, "giro": 0, "copias": [[0, 0], [73, -64]]}, vis="arm", oculto=False, et=(30, 0)),
]
for _q in d["piezas"]:
    if _q["id"] in {"17": 1, "18": 1, "19": 1}:
        _q["anc"] = {"18": [270, 330], "19": [316, 505], "17": [300, 664]}[_q["id"]]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.5, -0.32], "sombra": "url(#r6Sombra)", "colores": {"acero": "url(#r6Acero)", "cromo": "url(#r6Acero)", "rosca": "url(#r6AlumOsc)", "plast": "url(#r6Plast)"}}
d["encuadreArmado"] = [60, 70, 800, 622.2]

d["v2"]["grupos"] = [
    {"id": "rejilla", "nombre": "Tapa de rejilla", "corto": "Rejilla", "piezas": ["25"],
     "torn": [{"nombre": "Tornillos de la rejilla", "corto": "Tornillos", "ids": ["26"], "cant": 3}], "pasos": [0], "marca": [320, 230]},
    {"id": "tapa", "nombre": "Tapa del radiador y drenaje", "corto": "Tapa y drenaje", "piezas": ["5", "6", "7", "8", "9", "10"], "torn": [], "pasos": [1], "marca": [595, 110]},
    {"id": "mangueras", "nombre": "Mangueras y abrazaderas", "corto": "Mangueras", "piezas": ["17", "18", "19", "20"],
     "torn": [{"nombre": "Abrazadera de la manguera de la bomba", "corto": "Abrazadera", "ids": ["14"], "cant": 1},
              {"nombre": "Abrazaderas (juego de tres)", "corto": "Abrazaderas", "ids": ["15"], "cant": 3},
              {"nombre": "Abrazaderas (juego de dos)", "corto": "Abrazaderas", "ids": ["16"], "cant": 2}], "pasos": [2], "marca": [470, 600]},
    {"id": "radiador", "nombre": "Radiador y sus soportes", "corto": "Radiador", "piezas": ["4", "11", "12"],
     "torn": [{"nombre": "Tornillos del radiador", "corto": "Tornillos", "ids": ["13"], "cant": 4}], "pasos": [3], "marca": [560, 330]},
    {"id": "termostato", "nombre": "Termostato", "corto": "Termostato", "piezas": ["1", "2"],
     "torn": [{"nombre": "Tornillos del termostato", "corto": "Tornillos", "ids": ["3"], "cant": 2}], "pasos": [4]},
    {"id": "ventilador", "nombre": "Ventilador y su carcasa", "corto": "Ventilador", "piezas": ["21", "22", "23", "27"],
     "torn": [{"nombre": "Tornillos de la carcasa", "corto": "Tornillos", "ids": ["24"], "cant": 5},
              {"nombre": "Tornillos del ventilador", "corto": "Tornillos", "ids": ["28"], "cant": 3}], "pasos": [5], "marca": [650, 320]},
]
d["pasos"] = [
    {"m": {"26": [-160, -40], "25": [-200, -20]},
     "t": "<b>Rejilla.</b> <b>Motor frío.</b> Quita los tres [[26|tornillos]] y saca la [[25|tapa de rejilla]] del radiador."},
    {"m": {"5": [130, -40], "6": [170, -10], "7": [200, 10], "8": [230, 30], "9": [0, 120], "10": [0, 90]},
     "t": "<b>Tapa y drenaje.</b> Solo con el <b>motor frío</b>: nunca abras la [[5|tapa]] caliente. Recipiente abajo, quítala y abre el [[9|grifo]] con su [[10|o-ring]]. Al armar: o-ring nuevo y refrigerante del manual."},
    {"m": {"15": [-60, -10], "14": [-60, 10], "16": [-40, 30], "18": [-110, 0], "17": [0, 70], "19": [0, 40], "20": [60, 30]},
     "t": "<b>Mangueras.</b> Suelta el [[20|soporte]], corre las tres [[15|abrazaderas]], las [[16|dos]] y la [[14|de la bomba]]; saca las mangueras [[18|de entrada]], [[19|de retorno]] y [[17|de la bomba]] sin palanca. Al armar: hasta el tope y abrazadera sobre la marca; busca fugas prendido y caliente, sin tocar."},
    {"m": {"13": [-150, -60], "11": [-110, -40], "12": [-80, -30], "4": [-60, 0]},
     "t": "<b>Radiador.</b> Quita los cuatro [[13|tornillos]] con sus [[11|collares]] y [[12|cauchos]] y saca el [[4|radiador]] sin doblar las aletas. Al armar: cauchos sanos en cada oreja."},
    {"m": {"3": [-80, -50], "1": [-60, -100], "2": [-120, -60]},
     "t": "<b>Termostato (taller).</b> Suelta los dos [[3|tornillos]] y saca el [[1|termostato]] con su [[2|o-ring]]. Al armar: o-ring nuevo, tornillos parejos al torque del manual de servicio."},
    {"m": {"22": [0, -60], "23": [-60, 0], "24": [120, -40], "21": [170, -90], "28": [260, 150], "27": [100, 190]},
     "t": "<b>Ventilador (taller).</b> Saca los [[22|amortiguadores]], los cinco [[24|tornillos]] y la [[21|carcasa]]; luego los tres [[28|tornillos]] y el [[27|ventilador]]. Al armar: tornillos al torque del manual de servicio."},
]
d["textoArmado"] = "Armado: el refrigerante sale caliente del motor por el termostato, se enfría en el radiador con el aire del ventilador y vuelve a la bomba de agua."
d["sujeta"] = {"26": ["25"], "25": ["4"], "15": ["17", "18", "19"], "14": ["17"], "16": ["18", "19"], "20": ["17"], "13": ["4", "11", "12"], "4": ["22", "23"], "3": ["1", "2"],
               "18": ["1", "4"], "19": ["1", "4"], "17": ["1"], "24": ["21"], "21": ["27"], "28": ["27"]}
d["ordenChips"] = ["25", "26", "5", "6", "7", "8", "9", "10", "17", "18", "19", "20", "14", "15", "16", "4", "11", "12", "13", "1", "2", "3", "21", "22", "23", "24", "27", "28"]
d["ocultas"] = ["2", "6", "7", "8", "10", "11", "12", "22", "23", "27", "28"]

def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision,
                porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))
    for c in cert or []:
        F[n]["certeza"].append(c)

REF = "Cambio del refrigerante cada 24.000 km o 24 meses; nivel del depósito antes de rodar, en frío."
RCERT = [["ok", f"Refrigerante cada 24.000 km o 24 meses, nivel antes de cada uso y nunca abrir la tapa del radiador caliente: {PROP}, págs. 9-15 a 9-17 y cuadro de mantenimiento."]]
CAL = ["Aguja o barras de temperatura altas.", "Charco verde o rosado bajo el lado derecho.", "Baja el nivel del depósito."]
ficha("1", "Termostato", "La válvula con un bulbo de cera, en su carcasa a la salida de agua de la culata: arriba manda al [[4|radiador]], de lado recibe el retorno y abajo sale a la bomba de agua.",
      "Con el motor frío cierra el paso al radiador y el refrigerante da la vuelta corta por dentro de su carcasa, para que caliente rápido; caliente, abre y manda el refrigerante a enfriarse.",
      ["Calienta de más: se quedó cerrado.", "Tarda mucho en calentar o gasta más: se quedó abierto."],
      [["edad", "La cera se cansa y el termostato abre tarde o no cierra."], ["humedad", "Agua de la llave en vez de refrigerante lo oxida y lo pega."]],
      "cambia", "Pegado va nuevo con su o-ring: no se repara. Al armar: tornillos parejos al torque del manual de servicio.", "taller", REF,
      ["Termostato pegado cerrado → no pasa al radiador → el motor se recalienta."], ["4", "18", "19", "17", "2"], {"que": "ap", "cuando": "ok"}, RCERT)
ficha("2", "O-ring del termostato", "El anillo de caucho que viene con el [[1|termostato]] y sella su unión con la culata.", "No deja salir refrigerante por esa unión.",
      ["Gotea refrigerante al lado del termostato."], [["edad", "Se endurece con el calor."], ["maluso", "Se pellizca si se monta seco o torcido."]],
      "cambia", "Cada vez que sueltes el termostato va nuevo.", "taller", "Cuando saques el termostato.", ["O-ring duro → gotea → baja el nivel."], ["1", "3"], {"cuando": "ap"})
ficha("3", "Tornillos del termostato", "Los dos tornillos con brida que aprietan el [[1|termostato]] contra la culata.", "Aprietan el termostato y su [[2|o-ring]].",
      ["Gotea al lado del termostato si se aflojan."], [["maluso", "Apretados de más rajan la tapa del termostato o dañan la rosca."]],
      "reutiliza", "Sanos se vuelven a usar. Al armar: parejos y al torque del manual de servicio.", "taller", "Cuando saques el termostato.",
      ["Tornillo flojo → el o-ring no sella → gotea."], ["1", "2"], {"cuando": "ap"})
ficha("4", "Radiador", "El panal de aluminio con tubos y aletas donde se enfría el refrigerante, con su tapa, su grifo de drenaje y las orejas de sus soportes. Va al lado derecho del motor, detrás de la [[25|rejilla]].",
      "Le pasa al aire el calor del refrigerante para que el motor trabaje a su temperatura.",
      CAL + ["Aletas aplastadas o tapadas de barro."], [["golpe", "Una piedra o una caída lo perfora o le aplasta las aletas."], ["edad", "Por dentro se tapa con óxido si se usa agua de la llave."], ["humedad", "Barro en las aletas no deja pasar el aire."]],
      "cambia", "Perforado o tapado por dentro va nuevo. Si solo tiene barro, lávalo con agua suave por detrás, sin hidrolavadora de cerca. Endereza las aletas con cuidado.", "taller", REF,
      ["Aletas tapadas → no pasa el aire → el refrigerante no se enfría → el motor se recalienta."], ["5", "9", "18", "19", "21"], {"cuando": "ok"}, RCERT)
ficha("5", "Tapa del radiador", "La tapa de presión del cuello de llenado del [[4|radiador]], con un resorte y sus empaques.",
      "Mantiene el circuito con presión para que el refrigerante hierva más alto y deja pasar el sobrante al depósito.",
      ["Pierde refrigerante sin goteo a la vista.", "El depósito se llena de más y bota."], [["edad", "El resorte se cansa y el empaque se endurece: ya no sostiene la presión."], ["maluso", "Abierta en caliente, el refrigerante sale hirviendo."]],
      "cambia", "Si no sostiene la presión va nueva: no se repara. <b>Nunca la abras con el motor caliente</b>: el refrigerante sale hirviendo.", "facil", "Revisa el nivel en el depósito, no en el radiador, con el motor frío.",
      ["Tapa cansada → no sostiene la presión → hierve antes → pierde refrigerante y calienta."], ["4", "6", "7", "8"], {"porque": "ok", "cuando": "ok"}, RCERT)
for n, cual in (("6", "grande, de arriba"), ("7", "del medio"), ("8", "chico, de abajo")):
    ficha(n, f"O-ring de la tapa ({cual.split(',')[0]})", f"Uno de los tres anillos de caucho de la [[5|tapa del radiador]] y su cuello: el {cual}.", "Sella la tapa para que el circuito guarde la presión.",
          ["Pierde refrigerante por la tapa.", "Restos secos de refrigerante en el cuello."], [["edad", "El caucho se endurece con el calor."]],
          "cambia", "Si está duro o cortado va nuevo; si la tapa no sostiene presión, cámbiala entera.", "facil", "Míralos cuando abras la tapa, siempre en frío.",
          ["O-ring duro → la tapa no sella → baja la presión y hierve antes."], ["5", "4"], {"cuando": "ap"})
ficha("9", "Grifo de drenaje", "El tornillo chico de la parte de abajo del [[4|radiador]], con su [[10|o-ring]].", "Deja vaciar el refrigerante para cambiarlo.",
      ["Gotea por debajo del radiador."], [["maluso", "Apretado de más se le daña la rosca o el o-ring."]],
      "reutiliza", "Sano se vuelve a usar con o-ring nuevo. Ábrelo solo con el motor frío y recoge el refrigerante: es tóxico, no lo botes a la calle.", "taller", REF,
      ["Grifo flojo → gotea → baja el nivel → calienta."], ["4", "10"], {"cuando": "ok"}, RCERT)
ficha("10", "O-ring del grifo", "El anillo de caucho del [[9|grifo de drenaje]].", "Sella el grifo.", ["Gotea por el grifo."], [["edad", "Se aplasta y se endurece."]],
      "cambia", "Va nuevo cada vez que drenes.", "taller", "Cada cambio de refrigerante.", ["O-ring aplastado → gotea → baja el nivel."], ["9"], {"cuando": "ap"})
ficha("11", "Collares de los soportes", "Los cuatro bujes de acero que van dentro de los [[12|cauchos]] de las orejas del [[4|radiador]].", "Dejan que el [[13|tornillo]] apriete sin aplastar el caucho.",
      ["Radiador que vibra o suena."], [["edad", "Se oxidan."], ["maluso", "Olvidados, el tornillo aplasta el caucho."]],
      "reutiliza", "Sanos se vuelven a usar; oxidados o doblados, nuevos.", "taller", "Cuando saques el radiador.", ["Collar olvidado → caucho aplastado → el radiador vibra y se raja la oreja."], ["12", "13", "4"], {"cuando": "ap"})
ficha("12", "Cauchos de los soportes", "Los cuatro cauchos de las orejas del [[4|radiador]], con su [[11|collar]] adentro.", "Aíslan el radiador de la vibración del motor.",
      ["Radiador que vibra.", "Orejas rajadas."], [["edad", "El caucho se endurece y se raja."]],
      "cambia", "Duros o rajados van nuevos: si no, la vibración raja las orejas del radiador.", "taller", "Cuando saques el radiador.", ["Caucho duro → vibración → se raja la oreja del radiador."], ["11", "13", "4"], {"cuando": "ap"})
ficha("13", "Tornillos del radiador", "Los cuatro tornillos con brida que sujetan el [[4|radiador]] por sus orejas.", "Aprietan cada oreja con su [[11|collar]] y su [[12|caucho]].",
      ["Radiador flojo o que suena."], [["maluso", "Sin collar o apretados de más aplastan el caucho."]],
      "reutiliza", "Sanos se vuelven a usar, siempre con su collar. Al armar: torque del manual de servicio.", "taller", "Cuando saques el radiador.", ["Tornillo flojo → el radiador vibra → se raja."], ["4", "11", "12"], {"cuando": "ap"})
ficha("14", "Abrazadera de la manguera de la bomba", "La abrazadera que aprieta la [[17|manguera de la bomba]] en la boca de abajo del [[1|termostato]].", "Sujeta la manguera para que no se salga ni gotee.",
      ["Gotea en la unión de la manguera."], [["edad", "Pierde fuerza con el calor."]],
      "cambia", "Si perdió fuerza o se deformó, nueva. Al armar: sobre la marca, pasando el reborde de la boca.", "taller", "Revísala con las mangueras, cada 6.000 km o 6 meses, y si gotea.", ["Abrazadera floja → gotea → baja el nivel."], ["17", "1"], {"cuando": "ok"})
ficha("15", "Abrazaderas (juego de tres)", "Tres abrazaderas iguales: en la boca de arriba del [[4|radiador]] ([[18|manguera de entrada]]), en el [[1|termostato]] ([[19|manguera de retorno]]) y en la bomba de agua ([[17|manguera de la bomba]]).", "Aprietan las mangueras para que no se salgan con la presión.",
      CAL[:2], [["edad", "Pierden fuerza con el calor."], ["maluso", "Mal puestas, sin pasar el reborde."]],
      "cambia", "Si perdieron fuerza, nuevas. Al armar: sobre la marca y pasando el reborde de la boca.", "taller", "Revísalas con las mangueras, cada 6.000 km o 6 meses, y si gotea.", ["Abrazadera floja → la manguera se sale con la presión → se vacía el circuito."], ["17", "18", "19", "4"], {"cuando": "ok"})
ficha("16", "Abrazaderas (juego de dos)", "Dos abrazaderas iguales: en el [[1|termostato]] ([[18|manguera de entrada]]) y en la boca de abajo del [[4|radiador]] ([[19|manguera de retorno]]).", "Aprietan esas puntas para que no se salgan ni goteen.",
      ["Gotea en la unión de la manguera."], [["edad", "Pierden fuerza con el calor."]],
      "cambia", "Si perdieron fuerza, nuevas. Al armar: sobre la marca y pasando el reborde de la boca.", "taller", "Revísalas con las mangueras, cada 6.000 km o 6 meses, y si gotea.", ["Abrazadera floja → gotea → baja el nivel."], ["18", "19", "1", "4"], {"cuando": "ok"})
ficha("17", "Manguera de la bomba", "La manguera que sale de la boca de abajo del [[1|termostato]] a la bomba de agua, sostenida por su [[20|soporte]].", "Lleva el refrigerante a la bomba, que lo devuelve al motor: con el motor frío y con el caliente.",
      ["Manguera inflada, blanda o rajada.", "Gotea en sus puntas."], [["edad", "El caucho se cuartea con el calor."], ["humedad", "Refrigerante viejo la daña por dentro."]],
      "cambia", "Rajada, blanda o inflada va nueva. Revísala apretándola con el motor frío.", "taller", "Revísala cada 6.000 km o 6 meses (cuadro del manual); cambio del refrigerante cada 24.000 km o 24 meses.",
      ["Manguera rajada → bota refrigerante → baja el nivel → se recalienta."], ["1", "14", "15", "20"], {"cuando": "ok"}, RCERT)
ficha("18", "Manguera de entrada del radiador", "La manguera que lleva el refrigerante caliente de la boca de arriba del [[1|termostato]] a la boca de arriba del [[4|radiador]].", "Manda el refrigerante caliente a enfriarse cuando el termostato abre.",
      ["Manguera inflada, blanda o rajada.", "Gotea en sus puntas."], [["edad", "El caucho se cuartea con el calor."], ["humedad", "Refrigerante viejo la daña por dentro."]],
      "cambia", "Rajada, blanda o inflada va nueva. Revísala con el motor frío: caliente quema.", "taller", "Revísala cada 6.000 km o 6 meses (cuadro del manual); cambio del refrigerante cada 24.000 km o 24 meses.",
      ["Manguera rajada → bota refrigerante caliente → se recalienta."], ["1", "4", "15", "16"], {"cuando": "ok"}, RCERT)
ficha("19", "Manguera de retorno del radiador", "La manguera que trae el refrigerante ya frío de la boca de abajo del [[4|radiador]] a la boca del lado del [[1|termostato]].", "Devuelve el refrigerante frío a la carcasa del termostato, de donde sigue a la bomba.",
      ["Manguera inflada, blanda o rajada.", "Gotea en sus puntas."], [["edad", "El caucho se cuartea con el calor."], ["humedad", "Refrigerante viejo la daña por dentro."]],
      "cambia", "Rajada, blanda o inflada va nueva. Revísala apretándola con el motor frío.", "taller", "Revísala cada 6.000 km o 6 meses (cuadro del manual); cambio del refrigerante cada 24.000 km o 24 meses.",
      ["Manguera rajada → bota refrigerante → baja el nivel → se recalienta."], ["4", "1", "15", "16"], {"cuando": "ok"}, RCERT)
ficha("20", "Soporte de la manguera", "La grapa metálica que sostiene la [[17|manguera de la bomba]] en su recorrido.", "Evita que la manguera roce o toque piezas calientes.",
      ["Manguera rozada o colgando."], [["golpe", "Se dobla o se suelta."]],
      "reutiliza", "Sano se vuelve a usar; doblado, nuevo. Al armar: la manguera en su sitio, sin tocar el escape.", "taller", "Cuando saques la manguera.", ["Soporte suelto → la manguera roza → se rompe."], ["17"], {"cuando": "ap"})
ficha("21", "Carcasa del ventilador", "La carcasa de plástico negro entre el [[4|radiador]] y el motor, con la boca redonda del [[27|ventilador]].", "Conduce el aire para que todo pase por el radiador.",
      ["Ruido de roce del ventilador.", "Calienta más en trancón."], [["golpe", "Se raja en una caída."], ["calor", "Se deforma cerca del motor."]],
      "cambia", "Rajada o deformada va nueva: si el ventilador la roza, se daña.", "taller", "Cuando saques el ventilador.", ["Carcasa rajada → el aire se escapa → enfría menos."], ["27", "22", "23", "24"], {"cuando": "ap"})
ficha("22", "Amortiguadores de arriba y abajo", "Las dos tiras de espuma entre el [[4|radiador]] y la [[21|carcasa]], arriba y abajo.", "Sellan el borde para que el aire pase por el radiador y no por los lados; quitan vibración.",
      ["Calienta más en trancón.", "Ruido de vibración."], [["edad", "La espuma se deshace con el calor."]],
      "cambia", "Deshechas van nuevas.", "taller", "Cuando saques el radiador.", ["Espuma deshecha → el aire se va por el borde → enfría menos."], ["4", "21", "23"], {"cuando": "ap"})
ficha("23", "Amortiguadores de los lados", "Las dos tiras de espuma de los lados, entre el [[4|radiador]] y la [[21|carcasa]].", "Sellan los lados para que el aire pase por el panal.",
      ["Calienta más en trancón."], [["edad", "La espuma se deshace con el calor."]],
      "cambia", "Deshechas van nuevas.", "taller", "Cuando saques el radiador.", ["Espuma deshecha → el aire se va por el borde → enfría menos."], ["4", "21", "22"], {"cuando": "ap"})
ficha("24", "Tornillos de la carcasa", "Los cinco tornillos con brida que sujetan la [[21|carcasa del ventilador]] al motor.", "Aprietan la carcasa en su sitio.",
      ["La carcasa vibra o roza el ventilador."], [["maluso", "Apretados de más rajan las orejas de plástico."]],
      "reutiliza", "Sanos se vuelven a usar. Al armar: suaves y parejos, al torque del manual de servicio.", "taller", "Cuando saques la carcasa.", ["Tornillo flojo → la carcasa vibra → roza el ventilador."], ["21"], {"cuando": "ap"})
ficha("25", "Tapa de rejilla del radiador", "La tapa de plástico con persianas que cubre el [[4|radiador]] por fuera.", "Protege el radiador de piedras y barro y deja entrar el aire.",
      ["Persianas rotas o tapadas de barro.", "Calienta más si está tapada."], [["golpe", "Se raja en una caída."], ["humedad", "El barro la tapa."]],
      "cambia", "Rajada va nueva; tapada, lávala.", "facil", "Mírala y límpiala cuando laves la moto.", ["Rejilla tapada → entra menos aire → enfría menos."], ["4", "26"], {"cuando": "ap"})
ficha("26", "Tornillos de la rejilla", "Los tres tornillos con brida que sujetan la [[25|tapa de rejilla]].", "Aprietan la rejilla.",
      ["Rejilla floja o que suena."], [["maluso", "Apretados de más rajan el plástico."]],
      "reutiliza", "Sanos se vuelven a usar, apretados suave.", "facil", "Cuando saques la rejilla.", ["Tornillo flojo → la rejilla vibra → se raja."], ["25"], {"cuando": "ap"})
ficha("27", "Ventilador", "Las aspas de plástico dentro de la [[21|carcasa]], sujetas con tres [[28|tornillos]]; en esta NMAX las mueve el motor, sin motor eléctrico.",
      "Hala aire por el [[4|radiador]] aunque la moto esté quieta, en trancón.",
      ["Calienta en trancón y no en carretera.", "Ruido de roce o vibración."], [["golpe", "Un aspa rota o rozada."], ["calor", "El plástico se deforma."]],
      "cambia", "Con un aspa rota o torcida va nuevo: desbalanceado vibra y roza la carcasa. Al armar: tornillos al torque del manual de servicio.", "taller", "Míralo cuando saques la carcasa.",
      ["Aspa rota → vibra → roza la carcasa y enfría menos."], ["21", "28", "4"], {"que": "ap", "cuando": "ap"}, [["ap", "Ventilador movido por el motor (sin motor eléctrico): disposición de la NMAX 155 y el plano; sin manual de servicio."]])
ficha("28", "Tornillos del ventilador", "Los tres tornillos con brida que sujetan el [[27|ventilador]].", "Aprietan el ventilador para que gire sin juego.",
      ["Vibración o golpeteo del ventilador."], [["maluso", "Flojos, el ventilador se suelta y rompe la carcasa."]],
      "reutiliza", "Sanos se vuelven a usar. Al armar: parejos y al torque del manual de servicio.", "taller", "Cuando saques el ventilador.", ["Tornillo flojo → el ventilador juega → rompe aspas y carcasa."], ["27"], {"cuando": "ap"})
d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Motor frío.</b> La bomba de agua mueve el refrigerante por el motor. El [[1|termostato]] está cerrado: el refrigerante da la vuelta corta por dentro de su carcasa y baja por la [[17|manguera de la bomba]], sin pasar por el radiador. Así calienta rápido.", "s": {"temp": .25, "termo": 0, "fan": 1}},
    {"t": "<b>2 · Ya caliente.</b> Al llegar a su temperatura, la cera del [[1|termostato]] se expande y abre: el refrigerante caliente sube por la [[18|manguera de entrada]] al [[4|radiador]].", "s": {"temp": .6, "termo": 1, "fan": 1}},
    {"t": "<b>3 · El aire enfría.</b> El aire entra por la [[25|rejilla]], pasa por las aletas del [[4|radiador]] y se lleva el calor. El [[27|ventilador]], movido por el motor, lo hala aunque estés quieto en un trancón.", "s": {"temp": .55, "termo": 1, "fan": 1}},
    {"t": "<b>4 · La tapa con presión.</b> La [[5|tapa]] guarda el circuito con presión para que hierva más alto. Por eso <b>nunca la abras caliente</b>: el refrigerante sale hirviendo. El nivel se mira en el depósito, en frío.", "s": {"temp": .6, "termo": 1, "fan": 1, "presion": 1}},
    {"t": "<b>5 · De vuelta a la bomba.</b> Ya frío, sale por abajo por la [[19|manguera de retorno]] a la carcasa del termostato y de ahí por la [[17|manguera de la bomba]] a la bomba de agua (fig. 5), que lo devuelve al motor. Refrigerante: cada 24.000 km o 24 meses.", "s": {"temp": .55, "termo": 1, "fan": 1}},
]}
d["textos"] = {"pestanasAria": "Qué ver del radiador", "laminaAria": "Dibujo simplificado, desde el lado derecho, de la tapa de rejilla, el radiador con su tapa, la carcasa del ventilador, el ventilador, el termostato y las mangueras de la NMAX 155. Cada grupo abre sus piezas.",
               "introFunciona": "El refrigerante saca el calor del motor y lo bota al aire en el radiador; el termostato decide cuándo.",
               "introCadenas": "Casi todo se nota igual: la temperatura sube y baja el nivel del depósito.",
               "introCuando": "Lo que pide el manual para el refrigerante, y cada cuánto."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 6", "titulo": "Radiador y mangueras · Yamaha NMAX 155", "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 6 del catálogo de partes (NMAX BBE4)."}
d["visor"] = {"titulo": "Radiador y mangueras", "sub": "Lámina 6 · 28 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques y medidas: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Agua de la llave", "p": [["4", "Sin refrigerante, el radiador se oxida por dentro y se tapa."], ["1", "El óxido pega el termostato."], ["19", "Con el radiador tapado y el termostato pegado vuelve poco refrigerante frío: la temperatura sube en subida y en trancón."]]},
    {"t": "Tapa cansada", "p": [["5", "La tapa ya no sostiene la presión."], ["4", "El refrigerante hierve antes y se escapa al depósito."], ["1", "Queda aire en el circuito y el motor se recalienta."]]},
    {"t": "Manguera vieja", "p": [["18", "El caucho se cuartea con el calor."], ["15", "La abrazadera ya no aprieta sobre el caucho duro."], ["4", "Gotea, baja el nivel y la temperatura sube."]]},
]
d["cuando"] = [
    {"que": "Refrigerante: cambiar", "cuando": "Cada <b>24.000 km</b> o <b>24 meses</b> (en el taller). Capacidad: depósito 0,13 L; radiador y circuito 0,46 L.", "fuente": f"Plan de la NMAX en TallerYa = {PROP}, cuadro de mantenimiento (págs. 9-2 a 9-6), págs. 9-17 y 11-1 {OK}", "tarea": "refrigerante"},
    {"que": "Nivel del depósito", "cuando": "Antes de cada uso, con el <b>motor frío</b>; nunca abras la tapa del radiador caliente.", "fuente": f"{PROP}, págs. 9-15 y 9-16 {OK}"},
    {"que": "Mangueras y abrazaderas", "cuando": "Revisa grietas y fugas con el refrigerante.", "fuente": f"Práctica de taller; no hay manual de servicio de la NMAX en la carpeta {AP}"},
]
d["fuentes"] = {
    "seguro": ["Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 6 «Radiator & hose».",
               f"Refrigerante cada 24.000 km o 24 meses, depósito 0,13 L y radiador con circuito 0,46 L, nivel antes de cada uso y nunca abrir la tapa caliente: {PROP}, págs. 9-15 a 9-17, 11-1 y cuadro de mantenimiento."],
    "aproximado": ["Dibujo simplificado desde el lado derecho: la rejilla tapa parte del radiador y la carcasa va detrás; el ventilador solo se ve desarmado.",
                   "Recorrido de las mangueras (entrada: termostato arriba → radiador arriba; retorno: radiador abajo → termostato; de la bomba: termostato abajo → bomba; vuelta corta por dentro de la carcasa del termostato): plano de la fig. 6. Ventilador movido por el motor y orden del desarme: plano y práctica de taller (no hay manual de servicio de la NMAX en la carpeta).",
                   "Torques: sin dato (manual de servicio). Temperatura de apertura del termostato: sin dato.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": ["Catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 6.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques, temperatura de apertura del termostato y presión de la tapa: no hay manual de servicio de la NMAX.",
                   "Si el ventilador va en el rotor del alternador: confirmar con el manual de servicio.",
                   "3D: ninguno por ahora (radiador y carcasa son cajas; termostato y ventilador, a evaluar)."]
d["v2"]["con3d"] = []
d["v2"]["inicio"] = "Piezas del radiador"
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
