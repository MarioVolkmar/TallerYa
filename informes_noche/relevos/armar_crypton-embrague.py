"""Arma motor/datos/crypton-embrague.json (Crypton FI 115, fig. 12: centrífugo en el cigüeñal + multidisco en el eje de la caja).

Parte de datos/crypton-embrague.remap.json (remapeo de cb125f-clutch; nunca de su propia salida) y del .esqueleto.json.
El arte se rehace con el scratchpad arte_embrague.py (copia en informes_noche/relevos/arte_crypton-embrague/ si hace falta).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_crypton-embrague.py
"""
import copy, json, pathlib, subprocess, sys

R = pathlib.Path(__file__).resolve().parents[2]
M = R / "informes_noche" / "piloto-esquema" / "motor"
PY = str(R / "venv" / "Scripts" / "python.exe")
D = json.loads((M / "datos" / "crypton-embrague.remap.json").read_text(encoding="utf-8"))
E = json.loads((M / "datos" / "crypton-embrague.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    D[k] = E[k]
D.pop("hermana", None)
D["v2"].pop("deriva", None)
D["arte"] = "crypton-embrague"

CAT = "catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 12 «Embrague» (p. 13)"
MAN = "manual de taller Crypton FI 115, «Embrague» (PDF p. {p}, impresa 4-{i})"
B = (-0.5, -0.32)
atras = lambda x, y, d: [round(x + B[0] * d, 1), round(y + B[1] * d, 1)]

# ---------------- piezas ----------------
quitar = {"x5", "x15", "16"}
P = {p["id"]: p for p in D["piezas"] if p["id"] not in quitar}
P["13"]["args"] = [440, 340]
# 16: disco de acero con resortes de cojín (18), como los separadores
p15 = P["15"]
P["16"] = {"id": "16", "n": "16", "comun": "placa", "anc": [394, 404], "et": [-34, 44], "vis": "exp",
           "p": dict(copy.deepcopy(p15["p"]), x=436, y=337)}
P["18"] = {"id": "18", "n": "18", "comun": "resorte", "anc": [470, 340], "et": [40, 30], "vis": "exp", "oculto": True,
           "p": {"r": 3.5, "largo": 9, "vueltas": 3, "alambre": 1.3, "x": 476, "y": 337, "copias": [[-60, 34.6], [-60, -34.6]]}}
# varillas: 25 larga (sin cabeza) y 26 corta con cabeza; 27 esfera entre las dos
D["perfiles"]["varilla2"] = [[0, -120], [2.6, -120], [2.6, 0], [0, 0]]
D["perfiles"]["varilla1"] = [[0, -26], [3, -26], [3, -5], [7.5, -4], [7.5, 3], [0, 3]]
P["25"].update({"p": {"perfil": "@varilla2", "x": 448, "y": 345}, "anc": [448, 345], "et": [-40, 92], "vis": "exp"})
P["26"] = {"id": "26", "n": "26", "comun": "revolucion", "p": {"perfil": "@varilla1", "x": 455, "y": 349.6}, "anc": [455, 349.6], "et": [-36, 70], "vis": "arm"}
P["27"] = {"id": "27", "n": "27", "arte": "arteEsfera", "args": [451, 347], "anc": [451, 347], "et": [30, 60], "vis": "exp"}

# centrífugo: cara del tambor en (355,452); lo de adentro, hacia atrás
TX, TY = 355, 452
P["2"] = {"id": "2", "n": "2", "arte": "arteTambor", "args": [TX, TY], "anc": [318, 488], "et": [-62, -14], "vis": "arm"}
s3 = atras(TX, TY, 34); s6 = atras(TX, TY, 16); s5 = atras(TX, TY, 6)
P["3"] = {"id": "3", "n": "3", "arte": "arteSoporte", "args": s3, "anc": [s3[0] - 30, s3[1] + 30], "et": [-40, 30], "vis": "exp"}
P["4"] = {"id": "4", "n": "4", "comun": "resorte", "oculto": True, "anc": [s3[0] + 26, s3[1] - 14], "et": [44, -26], "vis": "exp",
          "p": {"r": 3, "largo": 14, "vueltas": 4, "alambre": 1.4, "eje": "horizontal", "x": s3[0] + 20, "y": s3[1] - 30, "copias": [[-36, 30], [8, 46]]}}
P["6"] = {"id": "6", "n": "6", "arte": "arteCopa", "args": s6, "anc": [s6[0] - 18, s6[1] + 18], "et": [-40, 26], "vis": "exp"}
P["7"] = {"id": "7", "n": "7", "arte": "arteJaula", "args": [s6[0] + 2, s6[1] + 1], "anc": [s6[0] + 18, s6[1] - 10], "et": [36, -24], "vis": "exp"}
P["8"] = {"id": "8", "n": "8", "comun": "pasador", "oculto": True, "anc": [s6[0] + 14, s6[1] + 12], "et": [34, 20], "vis": "exp",
          "p": {"r": 2.6, "largo": 8, "x": s6[0] + 14, "y": s6[1] + 12, "copias": [[-26, -2], [-6, -26]]}}
P["9"] = {"id": "9", "n": "9", "comun": "resorte", "oculto": True, "anc": [s6[0] - 6, s6[1] - 16], "et": [-30, -30], "vis": "exp",
          "p": {"r": 2, "largo": 7, "vueltas": 3, "alambre": 1, "x": s6[0] - 6, "y": s6[1] - 16, "copias": [[16, 30]]}}
P["5"] = {"id": "5", "n": "5", "comun": "arandela", "oculto": True, "anc": [s5[0] + 18, s5[1] + 6], "et": [40, 10], "vis": "exp",
          "p": {"r": 21, "ri": 12, "e": 1.5, "x": s5[0], "y": s5[1]}}
P["1"] = {"id": "1", "n": "1", "comun": "buje", "anc": [TX + 8, TY + 6], "et": [44, 34], "vis": "exp", "p": {"r": 11, "ri": 7, "largo": 18, "x": TX, "y": TY}}
P["10"] = {"id": "10", "n": "10", "comun": "arandela", "anc": [TX + 10, TY - 4], "et": [48, -6], "vis": "exp", "p": {"r": 15, "ri": 7, "e": 2, "x": TX, "y": TY}}
P["11"] = {"id": "11", "n": "11", "comun": "tuerca", "anc": [TX - 4, TY - 8], "et": [-64, -14], "vis": "arm", "p": {"r": 11, "alto": 8, "x": TX, "y": TY}}

orden = ["3", "4", "6", "7", "8", "9", "5", "2", "1", "10", "11",
         "13", "22", "12", "16", "18", "17", "15", "14", "23", "24", "20", "19", "21", "25", "27", "26"]
D["piezas"] = [P[i] for i in orden]
D["encuadreArmado"] = [214, 166, 460, 357.8]

# ---------------- pasos ----------------
def m(pid, destino):
    p = P[pid]; x, y = (p["p"]["x"], p["p"]["y"]) if "p" in p else p["args"]
    return [round(destino[0] - x, 1), round(destino[1] - y, 1)]

D["pasos"] = [
    {"t": "<b>Tapa y plato de presión.</b> Motor frío: drena el aceite y quita la tapa derecha (otra figura). Afloja en cruz, poco a poco, los [[21|tornillos]]; saca los [[20|resortes]] y el [[19|plato de presión]]. Al armar: tornillos a 6 N·m en cruz y empaque nuevo.",
     "m": {"21": [223, -165], "19": [133, -204], "20": [54, -252]}},
    {"t": "<b>Varilla corta y esfera.</b> Saca la [[26|varilla corta]] y la [[27|esfera]] del centro del eje; guárdalas juntas, la esfera se pierde fácil. La [[25|varilla larga]] sale después, con la campana.",
     "m": {"26": [330, -70], "27": [270, -110]}},
    {"t": "<b>Discos.</b> Saca los [[17|discos de fricción]], los [[15|discos de acero]] y el [[16|disco con resortes]]. Mide: fricción de 2,30–2,50 mm (límite 2,20) y alabeo hasta 0,10 mm. Al armar: discos untados de aceite de motor.",
     "m": {"17": [70, 90], "15": [150, 145], "16": [-10, 35], "18": [-10, 35]}},
    {"t": "<b>Tuerca del cubo.</b> Endereza la lengüeta de la [[23|arandela de seguridad]], traba el [[14|cubo]] con el soporte universal de embrague y afloja la [[24|tuerca]]. Al armar: arandela de seguridad nueva, tuerca a 50 N·m y dobla la lengüeta.",
     "m": {"24": [305, 60], "23": [348, -17]}},
    {"t": "<b>Cubo y campana.</b> Saca el [[14|cubo]], la [[22|arandela]], la [[13|campana]], el [[12|espaciador]] y la [[25|varilla larga]]. Mira las garras de la campana y las estrías del cubo: con escalones, el embrague trabaja a saltos.",
     "m": {"14": [265, 250], "22": [-140, -101], "13": [-178, -130], "12": [-225, -162], "25": [402, -24]}},
    {"t": "<b>Tuerca del centrífugo.</b> Sujeta el volante (lado izquierdo, otra figura) con su herramienta y afloja la [[11|tuerca]]; saca la [[10|arandela]] y el [[1|collarín]]. Al armar: tuerca a 70 N·m.",
     "m": {"11": m("11", (628, 668)), "10": m("10", (582, 650)), "1": m("1", (530, 640))}},
    {"t": "<b>Tambor.</b> Saca el [[2|tambor]] con su piñón y la [[5|arandela]]. Mide el diámetro interior del tambor: 105 mm nuevo, límite 106 mm; rayado o pasado, va nuevo.",
     "m": {"2": m("2", (440, 606)), "5": m("5", (365, 575))}},
    {"t": "<b>Embrague unidireccional.</b> Saca los [[8|rodillos]], la [[7|jaula]], los [[9|resortes]] y la [[6|copa]]. Rodillos planos o picados y resortes vencidos se cambian. Al armar: cada rodillo con su resorte, untados de aceite.",
     "m": {"8": m("8", (300, 640)), "7": m("7", (262, 600)), "9": m("9", (318, 590)), "6": m("6", (205, 566))}},
    {"t": "<b>Zapatas.</b> Saca el [[3|soporte de zapatas]] con sus [[4|resortes]]. Mide la ranura del forro: 1,0 mm nueva, límite 0,1 mm. Al armar: en ralentí y con cambio metido, la moto no debe avanzar; pruébalo antes de rodar.",
     "m": {"3": m("3", (150, 480)), "4": m("4", (170, 412))}},
]
D["sujeta"] = {"21": ["19", "20"], "26": ["27"], "24": ["14"], "23": ["14"], "14": ["13"], "22": ["13"], "11": ["10", "1", "2"]}
D["ordenChips"] = ["2", "11", "10", "1", "5", "6", "7", "8", "9", "3", "4", "19", "20", "21", "26", "27", "25", "17", "15", "16", "18", "14", "23", "24", "22", "13", "12"]
D["carcasas"] = [{"id": "19", "transparente": 0.3, "rayosx": 0.22, "brillo": True}, {"id": "14", "transparente": 0.4, "rayosx": 0.22},
                 {"id": "2", "transparente": 0.35, "rayosx": 0.22}]
D["ocultas"] = []

D["v2"]["grupos"] = [   # auditoría 29-nov: sin grupos cuyas piezas no se ven armadas (discos, unidireccional y zapatas van con lo que los tapa)
    {"id": "plato", "nombre": "Plato de presión, resortes y varillas", "corto": "Plato", "piezas": ["19", "20", "26", "27", "25"],
     "torn": [{"nombre": "Tornillos del plato", "corto": "Tornillos", "ids": ["21"], "cant": 4}], "pasos": [0, 1, 4], "marca": [520, 392]},
    {"id": "cubo", "nombre": "Discos, cubo y su tuerca", "corto": "Discos y cubo", "piezas": ["17", "15", "16", "18", "14"],
     "torn": [{"nombre": "Tuerca y arandela de seguridad", "corto": "Tuerca", "ids": ["24", "23"], "cant": 2}], "pasos": [2, 3, 4], "marca": [470, 300]},
    {"id": "campana", "nombre": "Campana y espaciador", "corto": "Campana", "piezas": ["13", "12", "22"], "torn": [], "pasos": [4], "marca": [330, 250]},
    {"id": "tambor", "nombre": "Centrífugo: tambor, unidireccional y zapatas", "corto": "Centrífugo", "piezas": ["2", "1", "5", "6", "7", "8", "9", "3", "4"],
     "torn": [{"nombre": "Tuerca y arandela del tambor", "corto": "Tuerca", "ids": ["11", "10"], "cant": 2}], "pasos": [5, 6, 7, 8], "marca": [306, 424]},
]
D["v2"]["con3d"] = ["13", "2"]
D["v2"]["inicio"] = "Piezas del embrague"
D["v2"].pop("toqueExtra", None)

# ---------------- textos de página ----------------
D["cabeza"] = {"cinta": "TallerYa · esquema piloto · fig. 12", "titulo": "Embrague · Yamaha Crypton FI 115",
               "aviso": "Prototipo local. Dibujos propios. Figura 12 del catálogo (BF24): el centrífugo del cigüeñal y el multidisco del eje de la caja; el mecanismo de desembrague y su ajuste van en otra figura."}
D["visor"] = {"titulo": "Embrague", "sub": "Fig. 12 · 27 números"}
D["textos"] = {"pestanasAria": "Qué ver del embrague",
               "laminaAria": "Dibujo del embrague del Crypton FI 115: abajo, el centrífugo del cigüeñal (tambor, zapatas y embrague unidireccional); arriba, el multidisco del eje de la caja (campana, cubo, discos, plato de presión, resortes y varillas). Cada número abre la ficha de su pieza.",
               "introFunciona": "Del ralentí al cambio de marcha en seis pasos. A la izquierda, el multidisco cortado; a la derecha, el centrífugo de frente con las rpm.",
               "introCadenas": "En el embrague una pieza mal cuidada carga a las demás. Toca un número para ver la pieza en el dibujo.",
               "introCuando": "Lo que pide el manual del propietario del Crypton y las medidas del manual de taller."}
D["textoArmado"] = "El embrague va detrás de la tapa derecha, bañado en aceite: el centrífugo en el cigüeñal y el multidisco en el eje de la caja. Toca un grupo para ver sus piezas."
D["pie"] = "Dibujo propio de TallerYa a partir del catálogo de partes Yamaha Crypton FI 115 BF24 (fig. 12) y su manual de taller. Prototipo local."

# ---------------- «Cómo funciona» ----------------
def st(pedal, zap, rpm, txt, cig, tam, estado):
    return {"pedal": pedal, "zapatas": zap, "rpm": rpm, "rpmTxt": txt, "cig": cig, "tambor": tam, "estado": estado}
D["funciona"]["pasos"] = [
    {"t": "<b>1 · Ralentí.</b> El cigüeñal gira el soporte, pero sus resortes recogen las zapatas: no tocan el tambor. Aunque tengas un cambio metido, la moto no avanza.",
     "s": st(0, 0, 1500, "≈ 1.500", "lento", "quieto", "Ralentí: el tambor no gira")},
    {"t": "<b>2 · Aceleras.</b> Con más rpm, la fuerza centrífuga abre las zapatas contra el tambor: primero rozan y la moto sale suave; con más gas ya no patinan .",
     "s": st(0, 1, 3000, "≈ 3.000", "lento", "lento", "Zapatas contra el tambor: sale")},
    {"t": "<b>3 · La fuerza pasa al multidisco.</b> El piñón del tambor mueve la campana; los resortes aprietan los discos contra el cubo y el eje de la caja gira con ella: la moto anda.",
     "s": st(0, 1, 5000, "≈ 5.000", "", "", "Todo pegado: la moto anda")},
    {"t": "<b>4 · Pisas el pedal de cambio.</b> El mismo pedal mueve el mecanismo de desembrague, que empuja las varillas: el plato de presión se aleja, los discos se sueltan y el cambio entra sin golpe.",
     "s": st(1, 1, 3000, "≈ 3.000", "lento", "lento", "Discos sueltos: entra el cambio")},
    {"t": "<b>5 · Sueltas el pedal.</b> Los resortes vuelven a apretar los discos en la marcha nueva. Si sueltas el pedal de golpe con mucho acelerador, la moto da un tirón y los discos sufren.",
     "s": st(0, 1, 4000, "≈ 4.000", "", "", "Pegado en la marcha nueva")},
    {"t": "<b>6 · Cierras el acelerador en bajada.</b> Las rpm caen y las zapatas se recogen, pero el embrague unidireccional deja que la rueda mueva el motor: así tienes freno de motor (aprox.).",
     "s": st(0, 0, 2000, "≈ 2.000", "", "", "Unidireccional: freno de motor")},
]

# ---------------- fichas ----------------
def F(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, ok=(), man=None, extra=None):
    e = E["fichas"][n]
    cd = {k: ("ok" if k in ok else "ap") for k in ("que", "sirve", "sintomas", "fallas", "porque", "cuando")}
    cd["que"] = "ok" if "que" in ok else cd["que"]
    cert = [["ok", f"Nombre, código y cantidad: {CAT}."]]
    if man: cert.append(["ok", man])
    cert.append(["ap", "Cómo trabaja y cómo falla: práctica de taller en embragues centrífugos y multidisco de este tipo."])
    f = {"nombre": nombre, "cat": e["cat"], "codigo": e["codigo"], "que": que, "sirve": sirve, "sintomas": sintomas, "fallas": fallas,
         "decision": decision, "porque": porque, "dif": dif, "cuando": cuando, "arrastra": arrastra, "conecta": conecta,
         "certeza": cert, "certezaDe": cd}
    if extra: f.update(extra)
    return f

m30 = MAN.format(p=30, i="47"); m32 = MAN.format(p=32, i="49"); m33 = MAN.format(p=33, i="50"); m34 = MAN.format(p=34, i="51"); m35 = MAN.format(p=35, i="52"); m31 = MAN.format(p=31, i="48")
fichas = {
 "1": F("1", "Collarín del tambor", "Un buje liso que va en el cigüeñal, por dentro del cubo del [[2|tambor]].", "El tambor gira sobre él cuando las zapatas no lo agarran.",
        ["Tambor con juego o que zumba en ralentí."], [["desgaste", "Se gasta si el aceite está viejo o le falta."]], "reutiliza",
        "Sin rayas ni escalón se vuelve a poner.", "taller", "Revísalo cada vez que saques el tambor.", ["Collarín gastado → el [[2|tambor]] cabecea y roza las [[3|zapatas]] en ralentí."], ["2", "11"]),
 "2": F("2", "Tambor centrífugo", "Una olla de acero con el piñón primario atrás; adentro trabajan las [[3|zapatas]].", "Cuando las zapatas lo agarran, gira y su piñón mueve la [[13|campana]].",
        ["La moto patina al acelerar en subida.", "Olor a quemado y vibración al arrancar."], [["desgaste", "Las zapatas lo rayan y lo agrandan por dentro."], ["calor", "Patinar mucho lo azula y lo deforma."]],
        "reutiliza", "Si mide menos de 106 mm por dentro y no tiene rayas hondas, se vuelve a poner; pasado, va nuevo.", "taller",
        "Mídelo cada vez que abras el centrífugo: 105 mm nuevo, límite 106 mm.", ["Tambor agrandado → las [[3|zapatas]] llegan tarde y la moto patina."], ["1", "3", "6", "13"],
        ok=("que", "porque", "cuando"), man=f"Diámetro interior 105 mm, límite 106 mm: {m32}.",
        extra={"forma3d": {"partes": [{"tipo": "cilindro", "r": 56, "z": [-24, 0], "color": "campana"}, {"tipo": "prisma", "color": "acero", "contorno": {"n": 18, "r": 32}, "z": [-34, -26], "huecos": [{"r": 10}]}]}}),
 "3": F("3", "Soporte de zapatas", "El plato que va en el cigüeñal con tres zapatas de forro y sus [[4|resortes]], por dentro del [[2|tambor]].", "Con las rpm, las zapatas se abren y agarran el tambor: es lo que arranca la moto.",
        ["La moto se arrastra en ralentí con cambio metido.", "Patina o tarda en salir aunque aceleres."], [["desgaste", "El forro se gasta hasta borrar sus ranuras."], ["aceite", "Con aceite equivocado el forro se vidria y resbala."]],
        "cambia", "Se vende completo con las zapatas: si la ranura del forro llega al límite, va el conjunto nuevo.", "taller",
        "Mide la ranura del forro al abrir el centrífugo: 1,0 mm nueva, límite 0,1 mm.", ["Forro vidriado → patina y calienta el [[2|tambor]] y el aceite."], ["2", "4", "6"],
        ok=("porque", "cuando"), man=f"Ranura del forro 1,0 mm, límite 0,1 mm: {m33}."),
 "4": F("4", "Resortes de las zapatas", "Tres resortes chicos del [[3|soporte]] que tiran de las zapatas hacia adentro.", "Las mantienen recogidas en ralentí y deciden a qué rpm agarran.",
        ["La moto avanza en ralentí con cambio metido.", "Arranca a tirones."], [["fatiga", "El calor los estira: las zapatas agarran antes de tiempo."]], "cambia",
        "Vienen con el soporte; uno estirado o roto se nota en ralentí.", "taller", "Revísalos con el soporte de zapatas.", ["Resorte estirado → las [[3|zapatas]] rozan el [[2|tambor]] en ralentí."], ["3"]),
 "5": F("5", "Arandela del tambor", "Un aro plano entre el [[2|tambor]] y el embrague unidireccional.", "Evita que el tambor roce contra la [[6|copa]].",
        ["Ruido de roce al girar en ralentí."], [["desgaste", "Se marca si falta aceite."]], "reutiliza", "Plana y sin marcas se vuelve a poner.", "taller", "Revísala al sacar el tambor.", [], ["2", "6"]),
 "6": F("6", "Copa del embrague unidireccional", "Un anillo pegado al cubo del [[2|tambor]] con rampas por dentro donde corren los [[8|rodillos]].", "Con la [[7|jaula]] y los rodillos, deja que la rueda arrastre el motor en una sola dirección.",
        ["No hay freno de motor al soltar el acelerador.", "Golpe al cerrar el acelerador."], [["desgaste", "Los rodillos le marcan escalones en las rampas."]], "reutiliza",
        "Sin escalones en las rampas se vuelve a poner.", "taller", "Revísala cada vez que abras el centrífugo.", ["Rampas marcadas → los [[8|rodillos]] se traban o resbalan."], ["2", "7", "8"]),
 "7": F("7", "Jaula de los rodillos", "Un aro con ventanas donde van los [[8|rodillos]] y sus [[9|resortes]].", "Mantiene los rodillos en su puesto dentro de la [[6|copa]].",
        ["Freno de motor que va y viene."], [["golpe", "Se raja si un rodillo se traba."]], "reutiliza", "Sin grietas se vuelve a poner.", "taller", "Revísala con la copa.", [], ["6", "8", "9"]),
 "8": F("8", "Rodillos del unidireccional", "Tres rodillos de acero que van en la [[7|jaula]], entre la [[6|copa]] y el soporte.", "Se encajan en las rampas en un sentido y se sueltan en el otro.",
        ["Sin freno de motor.", "Clac al cerrar el acelerador."], [["desgaste", "Se aplanan o se pican."]], "cambia", "Gastados o picados, van nuevos los tres.", "taller", "Revísalos al abrir el centrífugo.",
        ["Rodillo plano → la [[6|copa]] patina y no hay freno de motor."], ["6", "7", "9"]),
 "9": F("9", "Resortes de los rodillos", "Resortes chicos de la [[7|jaula]] que empujan los [[8|rodillos]] contra las rampas.", "Hacen que los rodillos agarren al instante.",
        ["El freno de motor tarda en entrar."], [["fatiga", "Se vencen con el calor."]], "cambia", "Baratos: si están cortos o torcidos, nuevos.", "taller", "Revísalos con los rodillos.", [], ["7", "8"]),
 "10": F("10", "Arandela de la tuerca del tambor", "Un aro plano bajo la [[11|tuerca]] del centrífugo.", "Reparte el apriete de la tuerca.",
         ["Ruido de la tuerca del tambor."], [["golpe", "Se marca si la tuerca se aprieta sin sujetar el volante."]], "reutiliza", "Plana se vuelve a poner.", "taller", "Revísala al soltar la tuerca.", [], ["11", "1"]),
 "11": F("11", "Tuerca del tambor", "La tuerca que sujeta el [[1|collarín]] y el [[2|tambor]] en la punta del cigüeñal.", "Mantiene todo el centrífugo en su sitio.",
         ["Ruido metálico a la derecha del motor."], [["apriete", "Floja, el tambor cabecea; pasada, daña la rosca del cigüeñal."]], "reutiliza",
         "Con la rosca sana se vuelve a poner, a su torque.", "taller", "Al armar: 70 N·m sujetando el volante.", ["Tuerca floja → el [[2|tambor]] cabecea y se gasta el [[1|collarín]]."], ["10", "1", "2"],
         ok=("cuando",), man=f"Tuerca del tambor 70 N·m y herramienta de sujeción del rotor: {m34}."),
 "12": F("12", "Espaciador de la campana", "Un buje que va en el eje de la caja, por dentro de la [[13|campana]].", "La campana gira libre sobre él.",
         ["Zumbido de la campana con el embrague suelto."], [["desgaste", "Se raya si el aceite está viejo."]], "reutiliza", "Liso se vuelve a poner.", "taller", "Revísalo al sacar la campana.", [], ["13"]),
 "13": F("13", "Campana del embrague", "La canasta con el engranaje primario atrás: la mueve el piñón del [[2|tambor]] y en sus garras entran las orejas de los [[17|discos de fricción]].",
         "Recibe la fuerza del centrífugo y se la pasa a los discos.", ["Golpeteo al soltar el pedal de cambio.", "Zumbido con la moto andando."],
         [["desgaste", "Las orejas de los discos marcan escalones en las garras."], ["desgaste", "Juego entre su engranaje y el piñón del tambor."]], "reutiliza",
         "Las rebabas leves se quitan; con escalones hondos o juego entre engranajes, se cambian el piñón y la campana juntos.", "taller",
         "Revísala cada vez que cambies los discos.", ["Garras con escalones → los [[17|discos]] se traban y el embrague arrastra."], ["12", "17", "22", "2"],
         man=f"Garras y juego entre engranajes primarios: {m31} y {m32}.", extra={"forma3d": json.loads(json.dumps(D["fichas"]["13"].get("forma3d")).replace('"n": 67', '"n": 60'))}),
 "14": F("14", "Cubo del embrague", "La pieza con estrías por fuera, en el eje de la caja: en ellas entran los [[15|discos de acero]].", "Le pasa la fuerza de los discos al eje de la caja.",
         ["El embrague agarra a saltos."], [["desgaste", "Los discos de acero marcan las estrías."]], "reutiliza", "Sin escalones en las estrías se vuelve a poner.", "taller",
         "Revisa sus estrías al cambiar los discos.", ["Estrías marcadas → los [[15|discos de acero]] se pegan y el embrague arrastra."], ["15", "16", "24", "22"], man=f"Estrías del cubo: {m31}."),
 "15": F("15", "Discos de acero", "Dos discos lisos de acero que van entre los [[17|discos de fricción]], enganchados al [[14|cubo]].", "Son la cara contra la que aprietan los discos de fricción.",
         ["Embrague que arrastra al cambiar.", "Discos azulados."], [["calor", "Patinar los tuerce y los azula."]], "reutiliza", "Planos y sin azul se vuelven a poner; torcidos, van nuevos.",
         "taller", "Mide su alabeo al cambiar los de fricción: hasta 0,10 mm.", ["Disco torcido → el embrague arrastra y el cambio entra duro."], ["17", "14", "16"], ok=("cuando",), man=f"Alabeo hasta 0,10 mm: {m30}."),
 "16": F("16", "Disco con resortes", "Un disco de acero como los otros, con tres [[18|resortes]] de cojín; va primero, junto al [[14|cubo]].", "Hace que el embrague agarre suave, sin tirón.",
         ["Tirón al soltar el pedal de cambio."], [["fatiga", "Los resortes de cojín se aplastan."]], "reutiliza", "Plano y con sus resortes enteros se vuelve a poner.", "taller",
         "Revísalo con los demás discos.", [], ["18", "17", "14"], man=f"Disco con resortes primero al armar: {m35}."),
 "17": F("17", "Discos de fricción", "Cuatro discos con forro y orejas por fuera que entran en las garras de la [[13|campana]].", "Al apretarse contra los de acero, pasan la fuerza de la campana al cubo.",
         ["La moto se acelera y no avanza igual en subida.", "Olor a quemado."], [["desgaste", "El forro se adelgaza con los kilómetros."], ["aceite", "Con aceite de carro resbalan y se vidrian."]],
         "cambia", "Se cambian los cuatro juntos cuando llegan a 2,20 mm o están quemados.", "taller", "Mídelos al abrir el embrague: 2,30–2,50 mm, límite 2,20 mm.",
         ["Discos gastados → patinan y calientan los [[15|discos de acero]]."], ["13", "15", "16", "19"], ok=("cuando", "porque"), man=f"Grosor 2,30–2,50 mm, límite 2,20 mm: {m30}."),
 "18": F("18", "Resortes de cojín", "Tres resortes chicos del [[16|disco con resortes]].", "Amortiguan el primer contacto de los discos.",
         ["Tirón al soltar el pedal."], [["fatiga", "Se aplastan con el calor."]], "cambia", "Vienen con el disco; si faltan o están planos, disco nuevo.", "taller", "Revísalos con el disco.", [], ["16"]),
 "19": F("19", "Plato de presión", "El plato de afuera, con cuatro huecos para los [[21|tornillos]] y los [[20|resortes]].", "Los resortes lo empujan y aprieta todos los discos contra el [[14|cubo]].",
         ["Patina aunque los discos sean nuevos."], [["calor", "Se azula o se raja."]], "reutiliza", "Sin grietas se vuelve a poner.", "taller", "Revísalo al cambiar los discos.",
         ["Plato rajado → aprieta disparejo y los [[17|discos]] patinan."], ["20", "21", "17", "26"], man=f"Revisión del plato: {m32}."),
 "20": F("20", "Resortes del embrague", "Cuatro resortes entre los [[21|tornillos]] y el [[19|plato de presión]].", "Su fuerza es la que mantiene los discos pegados.",
         ["Patina en subida o con pasajero."], [["fatiga", "Se acortan con el calor."]], "cambia", "Si alguno mide menos de 31,50 mm, se cambian los cuatro.", "taller",
         "Mídelos al cambiar los discos: 33,50 mm libres, mínimo 31,50 mm.", ["Resortes cortos → los [[17|discos]] patinan."], ["19", "21"], ok=("cuando", "porque"), man=f"Largo libre 33,50 mm, mínimo 31,50 mm: {m31}."),
 "21": F("21", "Tornillos del plato", "Cuatro tornillos con arandela que roscan en el [[14|cubo]] a través de los [[20|resortes]].", "Comprimen los resortes contra el [[19|plato]].",
         ["Un resorte del embrague suelto en el aceite."], [["apriete", "Pasados de torque, rompen la rosca del cubo."]], "reutiliza", "Con la rosca sana se vuelven a poner.", "taller", "Al armar: 6 N·m, en cruz y parejo.", [], ["19", "20", "14"],
         ok=("cuando",), man=f"Tornillos del plato 6 N·m: {m35}."),
 "22": F("22", "Arandela de la campana", "Un aro plano entre la [[13|campana]] y el [[14|cubo]].", "Evita que la campana roce contra el cubo.",
         ["Roce de la campana contra el cubo."], [["desgaste", "Se marca si falta aceite."]], "reutiliza", "Plana se vuelve a poner.", "taller", "Revísala al sacar el cubo.", [], ["13", "14"]),
 "23": F("23", "Arandela de seguridad del cubo", "Una arandela con lengüeta que se dobla contra la [[24|tuerca]].", "Impide que la tuerca se afloje.",
         ["La tuerca del cubo se afloja."], [["uso", "La lengüeta se rompe al doblarla otra vez."]], "cambia", "Va nueva cada vez que se suelta la tuerca.", "taller", "Al armar: nueva, con su saliente en la ranura del cubo.", [], ["24", "14"],
         ok=("porque", "cuando"), man=f"Arandela de seguridad nueva y alineada: {m34}."),
 "24": F("24", "Tuerca del cubo", "La tuerca que sujeta el [[14|cubo]] en el eje de la caja.", "Mantiene el multidisco en su sitio.",
         ["Ruido metálico del embrague."], [["apriete", "Floja, el cubo golpea en el eje."]], "reutiliza", "Con la rosca sana se vuelve a poner, a su torque.", "taller",
         "Al armar: 50 N·m trabando el cubo con el soporte universal.", ["Tuerca floja → el [[14|cubo]] golpea y daña sus estrías."], ["23", "14"], ok=("cuando",), man=f"Tuerca del cubo 50 N·m: {m34}."),
 "25": F("25", "Varilla larga", "Una varilla delgada que va por dentro del eje de la caja.", "Lleva el empuje del brazo de desembrague hasta la [[27|esfera]] y la [[26|varilla corta]].",
         ["El embrague no suelta del todo al cambiar."], [["golpe", "Se dobla si se fuerza al armar."]], "reutiliza", "Recta (hasta 0,30 mm de flexión) se vuelve a poner.", "taller",
         "Mide su flexión al sacarla: límite 0,30 mm.", ["Varilla doblada → el [[19|plato]] no se aleja parejo y el embrague arrastra."], ["27", "26"], ok=("cuando", "porque"), man=f"Flexión límite 0,30 mm: {m32}."),
 "26": F("26", "Varilla corta", "Una varilla corta con cabeza que va en el centro del [[19|plato de presión]].", "Recibe el empuje de la [[27|esfera]] y aleja el plato.",
         ["El embrague no suelta del todo."], [["desgaste", "La cabeza se gasta con el roce."]], "reutiliza", "Sin desgaste en la cabeza se vuelve a poner.", "taller", "Revísala al quitar el plato.", [], ["27", "19", "25"]),
 "27": F("27", "Esfera", "Una bola de acero entre la [[25|varilla larga]] y la [[26|varilla corta]].", "Deja que las varillas giren distinto sin gastarse.",
         ["El embrague no suelta al cambiar."], [["perdida", "Se pierde fácil al desarmar; sin ella el embrague no suelta."]], "reutiliza", "Lisa se vuelve a poner.", "taller", "Cuídala al sacar las varillas.", [], ["25", "26"]),
}
D["fichas"] = fichas
D["nombres"] = {n: f["nombre"] for n, f in fichas.items()}

D["cadenas"] = [
    {"t": "Aceite viejo o para carro", "p": [["17", "Los discos de fricción resbalan y se vidrian."], ["3", "El forro de las zapatas también se vidria: la moto patina al salir."], ["2", "El tambor se recalienta y se azula."], ["20", "El calor de patinar cansa los resortes."]]},
    {"t": "Desembrague mal ajustado", "p": [["26", "La varilla corta queda empujando el plato aunque sueltes el pedal."], ["19", "El plato de presión no aprieta del todo."], ["17", "Los discos patinan y se queman."], ["15", "Los discos de acero se azulan y se tuercen."]]},
    {"t": "Forro de las zapatas al límite", "p": [["3", "La ranura del forro desaparece y las zapatas patinan."], ["2", "El metal raya el tambor y lo agranda por dentro."], ["13", "Los tirones del arranque golpean el engranaje de la campana."]]},
]
D["cuando"] = [
    dict(E["cuando"][0], que="Aceite del motor (baña el embrague)", cuando="El primero a los <b>1.000 km</b> y después cada <b>2.000 km</b>: SAE 10W-40, 0,80 L en el cambio. Que sea para moto con embrague en aceite."),
    {"que": "Discos y resortes", "cuando": "Cuando patine: fricción 2,30–2,50 mm (límite 2,20) y resortes de 33,50 mm (mínimo 31,50).",
     "fuente": f"{m30} y {m31} <span class=\"esq-s-ok\">Seguro</span>"},
    {"que": "Zapatas y tambor", "cuando": "Cuando la moto patine al salir o se arrastre en ralentí: ranura del forro hasta 0,1 mm y tambor hasta 106 mm.",
     "fuente": f"{m32} y {m33} <span class=\"esq-s-ok\">Seguro</span>"},
]
D["fuentes"] = {
    "seguro": [f"Números, nombres, códigos y cantidades: {CAT}.",
               "Orden de desarme, herramientas, torques (6, 50 y 70 N·m) y medidas: manual de taller Crypton FI 115, «Embrague» (PDF p. 28-35, impresas 4-45 a 4-52).",
               "Aceite SAE 10W-40, 0,80 L y cambio cada 2.000 km: manual del propietario Crypton FI (cuadro de mantenimiento)."],
    "aproximado": ["Proporciones y vista del dibujo: deducidas del plano del catálogo, en vista caballera con los ejes hacia ti; el centrífugo va abajo a la izquierda del multidisco, como en el motor.",
                   "Cómo trabajan el centrífugo y el unidireccional, y las rpm de «Cómo funciona»: práctica de taller, no del manual.",
                   "Qué tuerca lleva 70 N·m y cuál 50 N·m: por el dibujo de la página 4-51 del manual (50 junto a la tuerca del centrífugo, 70 junto a la del cubo)."],
    "lista": [f"{CAT[0].upper()}{CAT[1:]}.", "Manual de taller Yamaha Crypton FI 115 (traducción), cap. 4 «Embrague».", "Manual del propietario Yamaha Crypton FI (T115FL-5)."],
}
D["pendientes"] = [
    "El mecanismo de desembrague y su tornillo de ajuste van en otra figura (ajuste: cap. 3 del manual de taller). De qué lado empuja (la varilla larga cruza el eje y lleva retén) queda por confirmar: los textos no lo nombran.",
    "Torques según el dibujo de la p. 4-51 (revisora del 28-nov): tuerca del centrífugo 50 N·m y del cubo 70 N·m; la 3.ª sesión los tenía al revés.",
    "El manual lista 3 resortes de los rodillos y el catálogo 2 (ref. 9): se dibujan 2, como el catálogo.",
]

(M / "datos" / "crypton-embrague.json").write_text(json.dumps(D, ensure_ascii=False, indent=1), encoding="utf-8")
print("escrito crypton-embrague.json")
for c in ([PY, str(M / "separar_numeros.py"), str(M / "datos" / "crypton-embrague.json"), "--escribir"],
          [PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", "crypton-embrague"] if (M / "datos" / "crypton-embrague.hallazgos.json").exists() else None,
          [PY, str(M / "autocontrol.py"), "crypton-embrague", "--rapido"]):
    if c:
        r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=R)
        print((r.stdout + r.stderr).strip()[-1800:])
