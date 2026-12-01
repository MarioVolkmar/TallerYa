"""Arma motor/datos/nmax-fig14.json (chasis, soporte del motor y tirantes del frente NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig14.py"""
import json, math, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig14"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
CAT = "catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 14 «Frame»"


def c(t, x, y, p, et=(0, -40), vis="arm", oculto=False, n=None):
    q = {"id": n or t, "n": n or t, "comun": p.pop("comun"), "p": dict({"x": x, "y": y}, **p), "anc": [x, y], "et": list(et), "vis": vis}
    if oculto:
        q["oculto"] = True
    return q


def a(n, arte, anc, vis="arm"):
    return {"id": n, "n": n, "arte": arte, "anc": list(anc), "et": [0, -40], "vis": vis}


d["piezas"] = [
    a("1", "arteChasis", (400, 300)),
    a("4", "arteSellos", (400, 379)),
    a("5", "arteSopMotor", (570, 420)),
    a("6", "arteProtector", (580, 414)),
    a("7", "arteCaucho7", (616, 462)),
    a("9", "arteCaucho9", (636, 450)),
    a("14", "arteTopes", (544, 446)),
    c("8", 616, 462, {"comun": "buje", "r": 6, "ri": 3.5, "largo": 20}, vis="exp", oculto=True),
    c("11", 600, 470, {"comun": "tuerca", "r": 9, "alto": 7}, vis="exp", oculto=True),
    c("13", 552, 416, {"comun": "tuerca", "r": 8, "alto": 6, "copias": [[0, 0], [-26, -6]]}, vis="exp", oculto=True),
    c("15", 544, 446, {"comun": "buje", "r": 5, "ri": 3, "largo": 12, "copias": [[0, 0], [42, 38]]}, vis="exp", oculto=True),
    c("17", 586, 484, {"comun": "tuerca", "r": 7, "alto": 6, "copias": [[0, 0], [-42, -38]]}, vis="exp", oculto=True),
    c("10", 616, 462, {"comun": "tornillo", "cabeza": 8, "brida": 10, "largo": 70, "d": 10}),
    c("12", 526, 410, {"comun": "tornillo", "cabeza": 8, "brida": 10, "largo": 30, "d": 10, "copias": [[0, 0], [26, 6]]}),
    c("16", 544, 446, {"comun": "tornillo", "cabeza": 5, "brida": 7, "largo": 18, "d": 8, "copias": [[0, 0], [42, 38]]}),
    a("2", "arteSopInt", (262, 208)),
    c("3", 246, 194, {"comun": "tornillo", "cabeza": 6, "brida": 8, "largo": 14, "d": 6, "copias": [[0, 0], [32, 30]]}),
    a("19", "arteTirante19", (150, 200)),
    a("20", "arteSello20", (132, 206), vis="exp"),
    a("18", "arteTirante18", (150, 90)),
    c("24", 108, 98, {"comun": "buje", "r": 4, "ri": 2.4, "largo": 10, "copias": [[0, 0], [26, 128], [68, 70]]}, vis="exp", oculto=True),
    c("22", 176, 168, {"comun": "tuerca", "r": 5, "alto": 4, "copias": [[0, 0], [-24, -94], [-68, -70], [-42, 58]]}, vis="exp", oculto=True),
    c("23", 108, 98, {"comun": "arandela", "r": 8, "ri": 3, "e": 4, "material": "caucho", "copias": [[0, 0], [26, 128], [68, 70]]}),
    c("27", 152, 74, {"comun": "arandela", "r": 10, "ri": 4, "e": 5, "material": "caucho"}),
    c("25", 108, 98, {"comun": "tornillo", "cabeza": 5, "brida": 6, "largo": 16, "d": 6, "copias": [[0, 0], [26, 128]]}),
    c("26", 152, 74, {"comun": "tornillo", "cabeza": 5, "brida": 6, "largo": 16, "d": 6}),
    c("21", 222, 118, {"comun": "tornillo", "cabeza": 7, "brida": 9, "largo": 30, "d": 8, "copias": [[0, 0], [2, 44]]}),
    c("28", 252, 136, {"comun": "placa", "contorno": [[-9, -11], [9, -11], [11, 11], [-11, 11]], "huecos": [[0, 5, 3]], "e": 3, "material": "acero"}),
    c("29", 252, 130, {"comun": "tornillo", "cabeza": 5, "brida": 6, "largo": 12, "d": 6}),
]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.4, -0.3], "sombra": "url(#m14Sombra)",
              "colores": {"acero": "url(#m14Acero)", "cromo": "url(#m14Acero)", "rosca": "url(#m14AceroOsc)", "plast": "#2a3034", "caucho": "url(#m14Caucho)"}}
d["encuadreArmado"] = [20, 30, 860, 668.9]

G = d["v2"]
G["grupos"] = [
    {"id": "manguera", "nombre": "Soporte de la manguera del freno", "corto": "Manguera", "piezas": ["28"],
     "torn": [{"nombre": "Tornillo del soporte de la manguera", "corto": "Tornillo", "ids": ["29"], "cant": 1}], "pasos": [0], "marca": [300, 290]},
    {"id": "frente", "nombre": "Tirantes del frente", "corto": "Tirantes", "piezas": ["18", "19", "20"],
     "torn": [{"nombre": "Tornillos, tuercas, cauchos y bujes de los tirantes", "corto": "Tornillería", "ids": ["21", "22", "23", "24", "25", "26", "27"], "cant": 16}],
     "pasos": [1], "marca": [80, 150]},
    {"id": "interruptor", "nombre": "Soporte del interruptor principal", "corto": "Interruptor", "piezas": ["2"],
     "torn": [{"nombre": "Tornillos del soporte del interruptor", "corto": "Tornillos", "ids": ["3"], "cant": 2}], "pasos": [2], "marca": [320, 200]},
    {"id": "topes", "nombre": "Topes del caballete central", "corto": "Topes", "piezas": ["14"],
     "torn": [{"nombre": "Tornillos, bujes y tuercas de los topes", "corto": "Tornillos", "ids": ["15", "16", "17"], "cant": 6}], "pasos": [3], "marca": [520, 520]},
    {"id": "soporte", "nombre": "Soporte del motor", "corto": "Soporte", "piezas": ["5", "6", "7", "9"],
     "torn": [{"nombre": "Pernos y tuercas del soporte del motor", "corto": "Pernos", "ids": ["10", "11", "12", "13"], "cant": 6},
              {"nombre": "Buje del soporte del motor", "corto": "Buje", "ids": ["8"], "cant": 1}], "pasos": [4, 5], "marca": [680, 420]},
    {"id": "chasis", "nombre": "Chasis", "corto": "Chasis", "piezas": ["1", "4"], "torn": [], "pasos": [6], "marca": [460, 330]},
]

SOP = {"5": [-60, 120], "6": [-60, 120], "7": [-60, 120], "9": [-60, 120], "8": [-60, 120]}
d["pasos"] = [
    {"m": {"28": [70, 30], "29": [110, 10]},
     "t": "<b>Acceso al frente (taller).</b> Moto en el caballete central, en piso plano. Quita el escudo de piernas (fig. 28). Quita el [[29|tornillo]] y suelta el [[28|soporte de la manguera]] del freno sin doblarla ni abrirla. Al armar: manguera sin torcer."},
    {"m": {"18": [150, -10], "25": [150, 10], "26": [150, 10], "27": [170, 20], "23": [190, 40], "24": [210, 50], "22": [230, 60], "19": [0, 170], "20": [0, 170], "21": [110, 30]},
     "t": "<b>Tirantes del frente.</b> Suelta lo que cuelga de ellos (tablero y faro, figs. 32 y 33). Quita los [[25|tornillos]] con sus [[23|cauchos]] y [[24|bujes]], el [[26|tornillo]], las [[22|tuercas]] y los dos [[21|tornillos]] del tubo; salen los tirantes. Al armar: cada caucho con su buje."},
    {"m": {"2": [130, 40], "3": [190, 40]},
     "t": "<b>Soporte del interruptor.</b> Desconecta la batería (negativo primero). Suelta el interruptor principal del [[2|soporte]] (fig. 36) sin tirar de los cables; quita los dos [[3|tornillos]]. Al armar: torque: manual de servicio."},
    {"m": {"14": [0, 70], "15": [30, 100], "16": [0, 130], "17": [50, 120]},
     "t": "<b>Topes del caballete (taller).</b> Apoya el chasis firme en un soporte o elevador y pon un gato bajo el motor, con ayuda: la moto no debe quedar en el caballete. Quita [[17|tuerca]], [[16|tornillo]] y [[15|buje]] de cada [[14|tope]]."},
    {"m": dict(SOP, **{"12": [-30, 180], "13": [50, 170], "10": [-130, 60], "11": [70, 70]}),
     "t": "<b>Soporte del motor (taller).</b> Sin cubierta baja ni pisaderas (fig. 27), chasis firme en elevador y gato bajo el motor, con ayuda; cables flojos. Quita [[13|tuercas]], [[12|pernos]], [[11|tuerca]] y [[10|perno largo]]. Al armar: tuercas nuevas; torque: manual de servicio."},
    {"m": dict(SOP, **{"7": [-150, 150], "9": [20, 200], "8": [80, 200], "6": [-60, 60]}),
     "t": "<b>Cauchos del soporte.</b> En el banco, saca el [[6|protector]], el [[8|buje]], los dos [[7|cauchos]] y el [[9|caucho]] de abajo. Rajados o aplastados, van nuevos. Al armar: entran con agua jabonosa, nunca con grasa ni aceite."},
    {"m": {"4": [0, -40], "1": [-10, 0]},
     "t": "<b>Chasis.</b> Sin todo lo demás queda el [[1|chasis]] con sus [[4|sellos]]. No se desarma: busca grietas en las soldaduras y tubos doblados. Torcido va nuevo, nunca se endereza en casa; el número del chasis va grabado en él (pág. 12-1)."},
]
d["textoArmado"] = ("Armado, de lado izquierdo (el frente a la izquierda, como el plano): el chasis con su tubo de dirección, el tubo que baja, los largueros del piso, "
                    "la subida y los largueros del asiento; adelante, los tirantes y el soporte del interruptor; abajo y atrás, el soporte del motor con sus cauchos y topes, "
                    "y el motor en línea punteada.")
d["sujeta"] = {"29": ["28"], "25": ["18", "19"], "26": ["18"], "22": ["18", "19"], "21": ["18", "19"], "3": ["2"],
               "16": ["14"], "17": ["14"], "13": ["5"], "12": ["5"], "11": ["5"], "10": ["5"], "8": ["9"]}
d["ordenChips"] = ["28", "29", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "2", "3", "14", "15", "16", "17",
                   "5", "6", "7", "8", "9", "10", "11", "12", "13", "1", "4"]
d["ocultas"] = ["8", "11", "13", "15", "17", "20", "22", "24"]


def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision, porque=porque, dif=dif,
                cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ap"}, **(cd or {})))
    F[n]["certeza"] = [["ok", f"Nombre, código y cantidad: {CAT}, ref. {n}."]] + (cert or [])


FIJ = "Cada 6.000 km o 6 meses: que el taller compruebe las fijaciones del chasis (fila 13, pág. 9-5)."
C_FIJ = [["ok", f"Comprobar todos los herrajes y fijaciones del chasis cada 6.000 km o 6 meses, en el concesionario (tabla de mantenimiento, fila 13, pág. 9-5): {PROP}."]]
C_LUGAR = [["ap", "Lugar y uso: deducidos del plano; sin manual de servicio de la NMAX."]]
TORQ = "Al armar: torque del manual de servicio, no a ojo."

# ---------- chasis ----------
ficha("1", "Chasis", "El armazón de tubos de acero soldados: el tubo de dirección adelante, el tubo que baja, los largueros del piso, la subida y los largueros del asiento.",
      "Carga todo: la dirección adelante, el motor por su [[5|soporte]] y los amortiguadores atrás, más el peso de los que van encima.",
      ["La moto tira hacia un lado con el manubrio derecho.", "Llantas que se gastan raro sin causa en la suspensión.", "Grieta o pintura cuarteada junto a una soldadura."],
      [["golpe", "Un choque o un hueco fuerte lo tuerce o lo raja."], ["humedad", "El óxido lo come por dentro de los tubos, sobre todo bajo el piso."]],
      "cambia", "Torcido o rajado no se endereza ni se suelda en casa: va nuevo, y como lleva grabado el número del chasis, hay que hacer el trámite de tránsito.", "taller",
      FIJ, ["Chasis torcido tras un choque → la moto tira de lado → frenas y se va de lado → caída."], ["5", "18", "19", "2"],
      {"que": "ok", "cuando": "ok"},
      C_FIJ + [["ok", f"El número de identificación del vehículo va grabado en el bastidor (pág. 12-1): {PROP}."],
               ["ap", "Trámite al cambiarlo: práctica en Colombia; confirmar con tránsito."]])
ficha("4", "Sellos del chasis", "Tres almohadillas delgadas pegadas a los tubos del [[1|chasis]], donde se apoyan las tapas.",
      "Evitan que el plástico roce y suene contra el tubo.", ["Traqueteo de tapas al pasar huecos.", "Almohadilla despegada o perdida."],
      [["edad", "El pegante se seca y se despegan."]], "cambia", "Despegadas, nuevas: son baratas.", "facil",
      "Míralas cuando quites las tapas.", ["Sello perdido → la tapa roza el tubo → ruido y pintura gastada."], ["1"], None, C_LUGAR)

# ---------- soporte del interruptor ----------
ficha("2", "Soporte del interruptor principal", "La platina de acero, delante del tubo de dirección, donde va el interruptor principal con la cerradura (fig. 36).",
      "Sostiene firme el interruptor principal, donde das y quitas el contacto.",
      ["El interruptor se mueve al girarlo.", "Platina doblada tras un golpe."], [["golpe", "Un golpe en el frente la dobla."]],
      "reutiliza", "Sana se vuelve a poner; doblada o rajada, nueva.", "taller", "Cuando cambies el interruptor principal.",
      ["Soporte flojo → el interruptor se mueve → falso contacto → la moto se apaga andando."], ["3", "1"],
      None, [["ok", f"El interruptor principal y su tapa son las refs. 2 y 6 de la fig. 36: {CAT.replace('fig. 14 «Frame»', 'fig. 36')}."]] + C_LUGAR)
ficha("3", "Tornillos del soporte del interruptor", "Los dos tornillos que unen el [[2|soporte]] al chasis.", "Lo mantienen firme.",
      ["Soporte flojo.", "Cabeza redondeada."], [["maluso", "Apretados de más se barren; flojos, el soporte vibra."]],
      "reutiliza", "Sanos se vuelven a poner; barridos, nuevos. " + TORQ, "taller", "Cuando quites el soporte. " + TORQ,
      ["Tornillo flojo → el soporte vibra → falso contacto del interruptor."], ["2"])

# ---------- soporte del motor ----------
ficha("5", "Soporte del motor", "La pieza de acero, bajo la subida del chasis, que une el motor al [[1|chasis]] con dos uniones de caucho.",
      "Cuelga el motor y el brazo trasero del chasis: los deja girar con la suspensión y, con sus cauchos, no pasa la vibración del motor a tus pies y manos.",
      ["«Clac» abajo al acelerar o soltar el acelerador.", "Vibración nueva en las pisaderas y el manubrio.", "La trasera se siente suelta en las curvas."],
      [["desgaste", "Los cauchos se gastan y dejan juego."], ["golpe", "Un golpe abajo lo dobla."]],
      "repara", "Casi siempre basta cambiar los cauchos; doblado o rajado, el soporte va nuevo.", "taller", FIJ,
      ["Cauchos gastados → el motor golpea en el soporte → «clac» y vibración → los pernos se aflojan."], ["7", "9", "10", "12", "14"],
      {"cuando": "ok"}, C_FIJ + C_LUGAR)
ficha("6", "Protector del soporte", "La funda de caucho sobre el borde de arriba del [[5|soporte]].", "Lo protege del roce con lo que pasa cerca.",
      ["Funda rajada o corrida.", "Marca de roce en el soporte."], [["edad", "El caucho se endurece y se raja."]],
      "cambia", "Rajada, nueva: es barata.", "taller", "Cuando desarmes el soporte.", ["Protector perdido → roce → el soporte se pela y se oxida."], ["5"], None, C_LUGAR)
ficha("7", "Cauchos del soporte", "Los dos bujes de caucho del ojo de arriba del [[5|soporte]], uno por lado, por donde pasa el [[10|perno largo]].",
      "Dejan que el soporte gire un poco y se comen la vibración del motor.",
      ["«Clac» al acelerar o soltar.", "Vibración en las pisaderas.", "Caucho rajado o aplastado hacia un lado."],
      [["edad", "El caucho se endurece y se raja."], ["desgaste", "Con los kilómetros se aplasta y deja juego."], ["maluso", "Grasa o aceite lo hinchan y lo ablandan."]],
      "cambia", "Gastados o rajados van nuevos, los dos a la vez: no se reparan.", "taller", FIJ,
      ["Caucho aplastado → juego en el soporte → golpe al acelerar → el perno largo se gasta."], ["5", "10", "9"], {"cuando": "ok"}, C_FIJ + C_LUGAR)
ficha("8", "Buje del soporte", "El tubo corto de acero que va dentro del [[9|caucho]] de abajo.", "Le da al perno un apoyo duro y deja trabajar al caucho sin aplastarlo.",
      ["Buje gastado o con óxido.", "El caucho se corre."], [["humedad", "Se oxida y se pega al perno."]],
      "reutiliza", "Sano se limpia y se vuelve a poner; gastado, nuevo.", "taller", "Cuando cambies los cauchos.",
      ["Buje oxidado → el perno largo se pega → no sale sin dañarlo."], ["7", "9", "10"], None, C_LUGAR)
ficha("9", "Caucho de abajo del soporte", "El buje de caucho del ojo de abajo del [[5|soporte]], con el [[8|buje]] adentro.",
      "Igual que los de arriba: se come la vibración y deja girar el motor.",
      ["«Clac» al acelerar o soltar.", "Caucho rajado o corrido."], [["edad", "El caucho se endurece y se raja."], ["desgaste", "Se aplasta y deja juego."]],
      "cambia", "Gastado o rajado, nuevo, junto con los de arriba.", "taller", FIJ,
      ["Caucho gastado → el motor golpea → vibración en las pisaderas."], ["5", "8", "7"], {"cuando": "ok"}, C_FIJ + C_LUGAR)
ficha("10", "Perno largo del soporte", "El perno con brida, el más largo de la lámina, que cruza el tubo de abajo del [[5|soporte]], sus [[7|cauchos]] y el [[8|buje]].",
      "Es el eje de esa unión: aguanta el peso del motor.", ["«Clac» abajo.", "Tuerca floja o perno con marcas de roce."],
      [["desgaste", "Con los cauchos gastados se marca y se gasta."], ["humedad", "Se oxida y se pega dentro del buje."]],
      "reutiliza", "Recto y sin marcas se vuelve a poner; doblado o gastado, nuevo. " + TORQ, "taller", "Cuando quites el soporte. " + TORQ,
      ["Perno flojo → el motor se mueve → los cauchos se rompen."], ["11", "7", "5"])
ficha("11", "Tuerca del perno largo", "La tuerca autofrenante del [[10|perno largo]].", "No deja que el perno se suelte con la vibración.",
      ["Tuerca floja.", "Gira con la mano."], [["desgaste", "Su anillo de plástico pierde agarre cada vez que se suelta."]],
      "cambia", "Es autofrenante: nueva cada vez que la sueltes. " + TORQ, "taller", "Nueva cada vez que la sueltes.",
      ["Tuerca vieja → se afloja → el perno se sale → el motor cae del soporte."], ["10"], {"porque": "ap"}, [["ap", "Tuerca nueva: práctica de taller."]])
ficha("12", "Pernos del soporte", "Los dos pernos con brida de la parte de arriba del [[5|soporte]] (qué unen exactamente: sin manual de servicio).", "Cierran esa unión del soporte.",
      ["«Clac» abajo.", "Tuerca floja."], [["maluso", "Flojos, la unión golpea y se gasta."]],
      "reutiliza", "Rectos y sanos se vuelven a poner; doblados, nuevos. " + TORQ, "taller", "Cuando quites el soporte. " + TORQ,
      ["Perno flojo → la unión golpea → el soporte se gasta."], ["13", "5"])
ficha("13", "Tuercas de los pernos del soporte", "Las dos tuercas autofrenantes de los [[12|pernos]].", "No dejan que se suelten con la vibración.",
      ["Tuerca floja."], [["desgaste", "Pierden agarre cada vez que se sueltan."]],
      "cambia", "Autofrenantes: nuevas cada vez que las sueltes. " + TORQ, "taller", "Nuevas cada vez que las sueltes.",
      ["Tuerca vieja → se afloja → la unión golpea."], ["12"], None, [["ap", "Tuercas nuevas: práctica de taller."]])

# ---------- topes ----------
ficha("14", "Topes del caballete central", "Dos tacos de caucho atornillados al borde de abajo del [[5|soporte del motor]].",
      "Reciben el golpe del caballete central y evitan metal contra metal.",
      ["Golpeteo del caballete al rodar o al subirlo.", "Taco partido o perdido."], [["edad", "El caucho se endurece y se parte."]],
      "cambia", "Partido o perdido, nuevo: es barato.", "taller", "Míralos cuando engrases el caballete (fig. 27).",
      ["Tope perdido → el caballete golpea el soporte → ruido y pintura saltada."], ["15", "16", "5"], None, C_LUGAR)
ficha("15", "Bujes de los topes", "Los tubos cortos de acero dentro de cada [[14|tope]].", "No dejan que el tornillo aplaste el caucho.",
      ["Tope aplastado o flojo."], [["humedad", "Se oxidan."]], "reutiliza", "Sanos se vuelven a poner.", "taller", "Cuando cambies los topes.",
      ["Sin buje → el tornillo aplasta el tope → se parte."], ["14", "16"], None, C_LUGAR)
ficha("16", "Tornillos de los topes", "Los dos tornillos con brida que sujetan los [[14|topes]].", "Los mantienen en su sitio.",
      ["Tope flojo."], [["maluso", "Apretados de más parten el caucho."]], "reutiliza", "Sanos se vuelven a poner.", "taller", "Cuando cambies los topes.",
      ["Tornillo flojo → el tope se cae."], ["14", "17"])
ficha("17", "Tuercas de los topes", "Las dos tuercas con brida en U de los [[16|tornillos]].", "Cierran cada tope.",
      ["Tuerca floja."], [["humedad", "El óxido las pega."]], "reutiliza", "Sanas se vuelven a poner; si giran sueltas, nuevas.", "taller",
      "Cuando cambies los topes.", ["Tuerca floja → el tope se cae."], ["16"])

# ---------- tirantes del frente ----------
ficha("18", "Tirante delantero de arriba", "La varilla con orejas que sale hacia adelante del tubo de dirección.",
      "Sostiene lo del frente que va sobre la dirección (tablero, faro y sus tapas), aprox.",
      ["Tablero o faro que vibran.", "Oreja rajada."], [["golpe", "Una caída de frente lo dobla."], ["humedad", "Se oxida en las soldaduras."]],
      "reutiliza", "Sano se vuelve a poner; doblado o rajado, nuevo.", "taller", "Cuando cambies las tapas del frente.",
      ["Tirante rajado → el faro vibra → se suelta un conector."], ["21", "23", "1"], None, C_LUGAR)
ficha("19", "Tirante delantero de abajo", "La platina recortada que sale del tubo de dirección hacia adelante y abajo.",
      "Sostiene las tapas del frente, aprox.", ["Tapas del frente que suenan.", "Platina doblada."], [["golpe", "Una caída de frente la dobla."]],
      "reutiliza", "Sano se vuelve a poner; doblado, nuevo.", "taller", "Cuando cambies las tapas del frente.",
      ["Tirante doblado → las tapas no cuadran → traquetean."], ["21", "20", "1"], None, C_LUGAR)
ficha("20", "Sello del tirante", "La almohadilla pegada al [[19|tirante de abajo]].", "Evita que la tapa roce y suene.",
      ["Traqueteo en el frente."], [["edad", "Se despega."]], "cambia", "Despegada, nueva.", "facil", "Cuando quites el tirante.",
      ["Sello perdido → la tapa roza → ruido."], ["19"], None, C_LUGAR)
ficha("21", "Tornillos de los tirantes", "Los dos tornillos con brida de cabeza hueca que unen los tirantes al tubo de dirección.",
      "Sostienen los tirantes y lo que cuelga de ellos.", ["Frente que vibra.", "Cabeza redondeada."], [["maluso", "Con la llave equivocada se redondea la cabeza."]],
      "reutiliza", "Sanos se vuelven a poner. " + TORQ, "taller", "Cuando quites los tirantes. " + TORQ, ["Tornillo flojo → el tirante vibra → se raja."], ["18", "19"])
ficha("22", "Tuercas de los tirantes", "Las cuatro tuercas pequeñas de la tornillería de los tirantes.", "Cierran los tornillos de las tapas.",
      ["Tuerca floja o perdida."], [["maluso", "Se pierden al desarmar."]], "reutiliza", "Sanas se vuelven a poner.", "facil", "Cuando quites los tirantes.",
      ["Tuerca perdida → la tapa vibra."], ["25", "18"], None, C_LUGAR)
ficha("23", "Cauchos de los tirantes", "Los tres cauchos de las orejas de los [[18|tirantes]].", "Aíslan las tapas y el faro de la vibración.",
      ["Tablero o faro que vibran.", "Caucho rajado."], [["edad", "Se endurecen y se rajan."]], "cambia", "Rajados, nuevos: son baratos.", "facil",
      "Cuando quites los tirantes.", ["Caucho rajado → el faro vibra → el bombillo dura menos."], ["24", "25", "18"], None, C_LUGAR)
ficha("24", "Bujes de los tirantes", "Los tres tubos cortos de acero dentro de los [[23|cauchos]].", "No dejan que el tornillo aplaste el caucho.",
      ["Caucho aplastado."], [["humedad", "Se oxidan."]], "reutiliza", "Sanos se vuelven a poner.", "facil", "Cuando quites los tirantes.",
      ["Sin buje → el caucho se aplasta → la tapa vibra."], ["23", "25"], None, C_LUGAR)
ficha("25", "Tornillos de los cauchos", "Los dos tornillos con brida de cabeza hueca que pasan por los [[23|cauchos]].", "Sujetan lo que va en los tirantes.",
      ["Pieza floja."], [["maluso", "Apretados de más aplastan el caucho."]], "reutiliza", "Sanos se vuelven a poner.", "facil",
      "Cuando quites los tirantes.", ["Tornillo flojo → la tapa vibra."], ["23", "24", "22"])
ficha("26", "Tornillo del caucho grande", "El tornillo con brida que pasa por el [[27|caucho grande]] del [[18|tirante de arriba]].", "Sujeta lo que va en esa oreja.",
      ["Pieza floja."], [["maluso", "Apretado de más aplasta el caucho."]], "reutiliza", "Sano se vuelve a poner.", "facil",
      "Cuando quites los tirantes.", ["Tornillo flojo → la pieza vibra."], ["27", "18"])
ficha("27", "Caucho grande del tirante", "El caucho más grande, en la oreja del [[18|tirante de arriba]].", "Aísla de la vibración lo que va en esa oreja.",
      ["Caucho rajado."], [["edad", "Se endurece y se raja."]], "cambia", "Rajado, nuevo.", "facil", "Cuando quites los tirantes.",
      ["Caucho rajado → vibración en el frente."], ["26", "18"], None, C_LUGAR)

# ---------- manguera ----------
ficha("28", "Soporte de la manguera del freno", "La grapa de acero en el tubo que baja del chasis, que sostiene la manguera del freno.",
      "Guía la manguera y no deja que roce ni que se estire al girar el manubrio.",
      ["Manguera que roza o cuelga.", "Grapa doblada."], [["golpe", "Se dobla al desarmar el frente."]],
      "reutiliza", "Sana se vuelve a poner; la manguera, sin torcer.", "facil", "Cuando quites el escudo de piernas.",
      ["Grapa suelta → la manguera roza → se pela → fuga de líquido de frenos → sin freno."], ["29", "1"], None, C_LUGAR)
ficha("29", "Tornillo del soporte de la manguera", "El tornillo con brida de cabeza hueca de la [[28|grapa]].", "La mantiene en su sitio.",
      ["Grapa floja."], [["maluso", "Se barre si se aprieta de más."]], "reutiliza", "Sano se vuelve a poner.", "facil", "Cuando quites la grapa.",
      ["Tornillo flojo → la grapa se mueve → la manguera roza."], ["28"])

d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · El chasis carga todo.</b> La moto pesa 131 kg en orden de marcha y lleva hasta 166 kg encima (pág. 11-1). El [[1|chasis]] reparte ese peso entre la dirección adelante y la suspensión atrás.", "s": {"k": 131}},
    {"t": "<b>2 · Con piloto.</b> Te subes y el peso baja por el chasis hasta el [[5|soporte del motor]] y los amortiguadores: el motor y el brazo trasero son una sola pieza que cuelga de ese soporte.", "s": {"k": 166, "a": 3}},
    {"t": "<b>3 · Pasas un hueco.</b> La rueda trasera sube: el motor entero gira unos grados sobre el soporte y el amortiguador se comprime. Los [[7|cauchos]] dejan ese giro sin golpe.", "s": {"k": 166, "a": 10, "bache": 1}},
    {"t": "<b>4 · El motor vibra.</b> Acelerando, el motor tiembla; los [[7|cauchos]] y el [[9|caucho de abajo]] se deforman y se comen la vibración: al chasis, y a tus pies, llega poca.", "s": {"k": 166, "a": 3, "tiembla": 1, "sent": "casi nada"}},
    {"t": "<b>5 · Cauchos gastados.</b> Aplastados, dejan juego: el motor golpea el soporte al acelerar o soltar («clac»), vibran pisaderas y manubrio y los pernos se aflojan. Van nuevos, en taller.", "s": {"k": 166, "a": 3, "vib": 1, "gas": 1, "sent": "«clac» y vibración"}},
]}
d["textos"] = {"pestanasAria": "Qué ver del chasis y el soporte del motor",
               "laminaAria": "Dibujo simplificado, de lado izquierdo, del chasis de la NMAX 155: tubo de dirección, tubo que baja, largueros del piso y del asiento, tirantes del frente, soporte del interruptor y, abajo, el soporte del motor con sus cauchos y topes. Cada grupo abre sus piezas.",
               "introFunciona": "Cómo el chasis carga la moto y cómo el soporte del motor cuelga el motor sin pasar su vibración.",
               "introCadenas": "Casi todo empieza en un caucho gastado, un golpe o una tuerca vieja.",
               "introCuando": "Las fijaciones del chasis se revisan cada 6.000 km o 6 meses, en el taller. Todo lo de esta lámina, salvo tirantes y grapa, es trabajo de taller."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 14", "titulo": "Chasis y soporte del motor · Yamaha NMAX 155",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 14 del catálogo de partes (NMAX BBE4). Soltar el soporte del motor es trabajo de taller: motor sostenido y chasis firme."}
d["visor"] = {"titulo": "Chasis", "sub": "Lámina 14 · 29 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Cauchos del soporte gastados", "p": [["7", "Los cauchos se aplastan con los kilómetros."], ["5", "El soporte queda con juego y el motor golpea al acelerar."], ["10", "El perno largo se marca y la tuerca se afloja."], ["1", "La vibración llega al chasis: pisaderas y manubrio tiemblan."]]},
    {"t": "Tuerca autofrenante reusada", "p": [["11", "La tuerca vieja ya no frena."], ["10", "Con la vibración el perno largo se afloja."], ["5", "El motor se mueve en el soporte: «clac» y trasera suelta en las curvas."]]},
    {"t": "Golpe de frente", "p": [["1", "Un choque tuerce el tubo de dirección."], ["18", "Los tirantes se doblan y las tapas no cuadran."], ["1", "La moto tira de lado al frenar: el chasis va nuevo, en taller."]]},
]
d["cuando"] = [
    {"que": "Fijaciones del chasis: comprobar", "cuando": "Cada <b>6.000 km o 6 meses</b>, en el concesionario: todos los herrajes y fijaciones del chasis, y corregir si hace falta.",
     "fuente": f"{PROP}, fila 13 (pág. 9-5) {OK}"},
    {"que": "Tuercas autofrenantes del soporte del motor", "cuando": "<b>Nuevas</b> cada vez que las sueltes.", "fuente": f"Práctica de taller {AP}"},
    {"que": "Cauchos del soporte del motor", "cuando": "Cuando aparezca el «clac» al acelerar o la vibración en las pisaderas; los dos de arriba y el de abajo a la vez.", "fuente": f"Práctica de taller {AP}"},
]
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos: {CAT}.",
               f"Fijaciones del chasis cada 6.000 km o 6 meses (fila 13, pág. 9-5), número del chasis grabado en el bastidor (pág. 12-1), peso en orden de marcha 131 kg y carga máxima 166 kg (pág. 11-1), suspensión trasera basculante unitaria: {PROP}."],
    "aproximado": ["Dibujo simplificado, de lado izquierdo (el plano lo muestra parecido); el larguero derecho asoma detrás.",
                   "Qué une cada perno del soporte del motor, el lugar de sellos, topes y tirantes y lo que cuelga de los tirantes: deducidos del plano (no hay manual de servicio de la NMAX en la carpeta).",
                   "Orden del desarme: práctica de taller y manual del propietario.",
                   "Grados y cifras de «Cómo funciona» (salvo pesos): aproximados, para mostrar la idea.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": [f"{CAT}.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques de los pernos del soporte del motor, de los tirantes y del soporte del interruptor: no hay manual de servicio de la NMAX.",
                   "Qué perno del soporte va al chasis y cuál al motor, y lo exacto que cuelga de cada tirante: sin manual de servicio ni foto.",
                   "3D: ninguno (el chasis y el soporte se entienden en el dibujo)."]
G["con3d"] = []
G["inicio"] = "Piezas del chasis y el soporte del motor"
d["radioToqueMin"] = 9

# ---------- números del armado: colocación automática (≥ 48 unidades entre números visibles) ----------
X0, Y0, X1, Y1 = 40, 50, 846, 656
puestos = []
for p in d["piezas"]:
    if p.get("vis") != "arm":
        continue
    ax, ay = p["anc"]
    mejor = None
    for r in (38, 52, 66, 82, 100, 120):
        for k in range(16):
            ang = math.pi * 2 * k / 16
            x, y = ax + r * math.cos(ang), ay + r * math.sin(ang)
            if not (X0 <= x <= X1 and Y0 <= y <= Y1):
                continue
            dmin = min([math.hypot(x - u, y - v) for u, v in puestos] + [999])
            if mejor is None or dmin > mejor[0] + 0.01:
                mejor = (dmin, x, y)
        if mejor and mejor[0] >= 58:
            break
    _, x, y = mejor
    p["et"] = [round(x - ax), round(y - ay)]
    puestos.append((x, y))

(D / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
for cmd in ([sys.executable, str(M / "separar_numeros.py"), str(D / f"{L}.json"), "--escribir"],
            [sys.executable, str(M / "aplicar_hallazgos.py"), "--reaplicar", L]):
    if cmd[-1] == L and not (D / f"{L}.hallazgos.json").exists():
        continue
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print((r.stdout + r.stderr).strip()[-300:])
for p in d["pasos"] + d["funciona"]["pasos"]:
    t = re.sub(r"\[\[[^|]+\|([^\]]+)\]\]", r"\1", re.sub("<[^>]+>", "", p["t"]))
    if len(t) > 250: print("paso largo", len(t), t[:40])
