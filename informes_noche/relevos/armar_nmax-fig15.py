"""Arma motor/datos/nmax-fig15.json (guardabarros y cerradura de emergencia del asiento NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig15.py"""
import json, math, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig15"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
CAT = "catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 15 «Fender»"


def c(t, x, y, p, et=(0, -40), vis="arm", oculto=False):
    q = {"id": t, "n": t, "comun": p.pop("comun"), "p": dict({"x": x, "y": y}, **p), "anc": [x, y], "et": list(et), "vis": vis}
    if oculto:
        q["oculto"] = True
    return q


def a(n, arte, anc, vis="arm"):
    return {"id": n, "n": n, "arte": arte, "anc": list(anc), "et": [0, -40], "vis": vis}


d["piezas"] = [
    a("1", "arteDelantero", (226, 410)),
    a("16", "arteGraficas", (150, 426)),
    a("2", "arteSello2", (254, 425)),
    c("3", 196, 414, {"comun": "tornillo", "cabeza": 5, "brida": 7, "largo": 14, "d": 6, "copias": [[0, 0], [18, 4]]}),
    a("4", "arteInterior", (336, 420)),
    a("5", "arteRemaches", (336, 484)),
    a("6", "arteTrasero", (720, 340)),
    c("7", 456, 336, {"comun": "tornillo", "cabeza": 6, "brida": 8, "largo": 16, "d": 6, "copias": [[0, 0], [232, 66]]}),
    c("8", 724, 292, {"comun": "tornillo", "cabeza": 6, "brida": 8, "largo": 16, "d": 6, "copias": [[0, 0], [26, 14]]}),
    a("9", "artePlancha", (610, 462)),
    c("10", 578, 486, {"comun": "tornillo", "cabeza": 4, "brida": 5, "largo": 12, "d": 5, "copias": [[0, 0], [62, -26], [124, -60]]}),
    a("11", "arteTapa11", (520, 392)),
    a("12", "arteCerradura", (520, 270)),
    a("13", "arteSoporte13", (500, 226)),
    c("14", 540, 226, {"comun": "tornillo", "cabeza": 5, "brida": 6, "largo": 12, "d": 6}),
    c("15", 548, 238, {"comun": "tuerca", "r": 6, "alto": 4}, vis="exp", oculto=True),
]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.4, -0.3], "sombra": "url(#m15Sombra)",
              "colores": {"acero": "url(#m15Acero)", "cromo": "url(#m15Acero)", "rosca": "url(#m15AceroOsc)", "plast": "#2a3034", "caucho": "url(#m15Caucho)"}}
d["encuadreArmado"] = [20, 30, 860, 668.9]

G = d["v2"]
G["grupos"] = [
    {"id": "delantero", "nombre": "Guardabarros delantero", "corto": "Delantero", "piezas": ["1", "2", "16"],
     "torn": [{"nombre": "Tornillos del guardabarros delantero", "corto": "Tornillos", "ids": ["3"], "cant": 4}], "pasos": [0], "marca": [150, 360]},
    {"id": "interior", "nombre": "Guardabarros interior", "corto": "Interior", "piezas": ["4"],
     "torn": [{"nombre": "Remaches del guardabarros interior", "corto": "Remaches", "ids": ["5"], "cant": 8}], "pasos": [1], "marca": [390, 520]},
    {"id": "plancha", "nombre": "Plancha de abajo", "corto": "Plancha", "piezas": ["9"],
     "torn": [{"nombre": "Tornillos de la plancha", "corto": "Tornillos", "ids": ["10"], "cant": 3}], "pasos": [2], "marca": [600, 530]},
    {"id": "cerradura", "nombre": "Cerradura de emergencia del asiento", "corto": "Cerradura", "piezas": ["11", "12", "13"],
     "torn": [{"nombre": "Tornillo y tuerca del soporte de la cerradura", "corto": "Tornillo", "ids": ["14", "15"], "cant": 2}], "pasos": [3], "marca": [440, 250]},
    {"id": "trasero", "nombre": "Guardabarros trasero", "corto": "Trasero", "piezas": ["6"],
     "torn": [{"nombre": "Tornillos del guardabarros trasero", "corto": "Tornillos", "ids": ["7", "8"], "cant": 4}], "pasos": [4], "marca": [800, 300]},
]

d["pasos"] = [
    {"m": {"1": [0, -170], "2": [70, -250], "16": [-60, -250], "3": [-40, -60]},
     "t": "<b>Guardabarros delantero.</b> Moto en el caballete central, en piso plano. Quita los cuatro [[3|tornillos]], dos por barra de la horquilla, y baja el [[1|guardabarros]] hacia adelante sin rayarlo. Al armar: tornillos parejos, sin apretar de más."},
    {"m": {"4": [70, 60], "5": [20, 60]},
     "t": "<b>Guardabarros interior.</b> Sin el delantero (paso 1) llegas mejor; gira el manubrio para alcanzar cada uno. Saca los ocho [[5|remaches]]: hunde el pasador del centro y tira de la cabeza. Sale el [[4|interior]]. Al armar: remache partido, nuevo."},
    {"m": {"9": [0, 110], "10": [0, 150]},
     "t": "<b>Plancha de abajo.</b> Por debajo del [[6|guardabarros trasero]], quita los tres [[10|tornillos]] y saca la [[9|plancha]]. Al armar: son tornillos de rosca para plástico; apriétalos suave para no barrer el hueco."},
    {"m": {"11": [0, 60], "12": [0, -40], "13": [-70, -70], "14": [-40, -130], "15": [60, -20]},
     "t": "<b>Cerradura de emergencia (taller).</b> Contacto apagado; abre y quita asiento y baúl (fig. 20). Saca la [[11|tapa]], suelta la guaya (fig. 20), quita el [[14|tornillo]] (con su [[15|tuerca]] de resorte) y salen el [[13|soporte]] y la [[12|cerradura]]. Al armar: prueba la llave mecánica."},
    {"m": {"6": [0, -80], "7": [-50, -20], "8": [40, -100]},
     "t": "<b>Guardabarros trasero (taller).</b> Sin baúl ni tapas laterales, del stop y del guardabarros (fig. 16), desconecta la luz de la placa (fig. 37). Quita los [[7|tornillos]] y los [[8|de atrás]]; saca el [[6|guardabarros]] hacia arriba sin forzar cables."},
]
d["textoArmado"] = ("Armado, de lado izquierdo (el frente a la izquierda, como el plano): adelante, el guardabarros delantero sobre la rueda, con sus calcomanías "
                    "y su sello, y detrás de la rueda el guardabarros interior con su rejilla y sus remaches; atrás, bajo el asiento, la bandeja del guardabarros trasero "
                    "con su cola sobre la rueda, la plancha de abajo y, arriba adelante, la cerradura de emergencia del asiento con su soporte. Ruedas, carrocería y motor en línea punteada.")
d["sujeta"] = {"3": ["1"], "5": ["4"], "10": ["9"], "14": ["13", "12"], "15": ["13"], "7": ["6"], "8": ["6"]}
d["ordenChips"] = ["1", "2", "16", "3", "4", "5", "9", "10", "11", "12", "13", "14", "15", "6", "7", "8"]
d["ocultas"] = ["15"]


def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision, porque=porque, dif=dif,
                cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ap"}, **(cd or {})))
    F[n]["certeza"] = [["ok", f"Nombre, código y cantidad: {CAT}, ref. {n}."]] + (cert or [])


FIJ = "Cada 6.000 km o 6 meses: que el taller compruebe las fijaciones del chasis (fila 13, pág. 9-5)."
C_FIJ = [["ok", f"Comprobar todos los herrajes y fijaciones del chasis cada 6.000 km o 6 meses, en el concesionario (tabla de mantenimiento, fila 13, pág. 9-5): {PROP}."]]
C_LUGAR = [["ap", "Lugar y forma: deducidos del plano; sin manual de servicio de la NMAX."]]
C_LLAVE = [["ok", f"Con la batería descargada, el asiento se abre con la llave mecánica: se abre la tapa de la bocallave, se mete la llave en la cerradura del asiento y se gira (págs. 3-3 y 6-17): {PROP}."],
           ["ok", f"La «tapa de la bocallave» y la «cerradura del asiento» que se abre con la llave mecánica (pág. 6-17): {PROP}; refs. 11 y 12 por su nombre en el catálogo («cap, rotor», «rotor»)."], ["ap", "Lugar exacto de la bocallave: deducido del plano; confirmar con una foto."]]
TORQ = "Al armar: torque del manual de servicio, no a ojo."

# ---------- delantero ----------
ficha("1", "Guardabarros delantero", "La tapa pintada, del color de la moto, que va sobre la rueda delantera, atornillada a las dos barras de la horquilla.",
      "Ataja el agua, el barro y las piedras que levanta la llanta y no deja que lleguen a la horquilla, al escudo y a ti.",
      ["Barro en las barras de la horquilla después de lluvia.", "Traqueteo adelante al pasar huecos.", "Grieta junto a un tornillo."],
      [["golpe", "Una caída o un andén lo rajan."], ["maluso", "Tornillos apretados de más rajan el plástico alrededor del hueco."]],
      "cambia", "Rajado se puede pegar por dentro si la grieta es corta; partido o con un hueco roto, nuevo (viene pintado; el código cambia con el color).", "facil",
      "Míralo al lavar la moto: grietas junto a los tornillos.", ["Guardabarros flojo → vibra → toca la llanta en un hueco."], ["3", "2", "16"],
      {"que": "ap"}, [["ok", f"Viene en varios colores (códigos BK3-F1511-00-P4, -3E, -P8, -P7 y -P9): {CAT}."]] + C_LUGAR)
ficha("2", "Sello del guardabarros delantero", "La tira delgada pegada al [[1|guardabarros]], junto a una barra de la horquilla (el catálogo solo dice «seal»).",
      "Rellena la luz entre el plástico y la barra para que no rocen ni suenen, aprox.",
      ["Traqueteo adelante.", "Tira despegada o perdida."], [["edad", "El pegante se seca y se despega."]],
      "cambia", "Despegada, nueva: es barata.", "facil", "Mírala cuando quites el guardabarros.",
      ["Sello perdido → el plástico roza la barra → ruido y marca en el plástico."], ["1"], None, C_LUGAR)
ficha("16", "Calcomanías del guardabarros", "Las dos calcomanías, una por lado, sobre el [[1|guardabarros delantero]].",
      "Son la decoración de fábrica del guardabarros.", ["Calcomanía levantada o pelada."], [["edad", "El sol y el lavado a presión las levantan."]],
      "cambia", "Pelada, nueva: se pega sobre el plástico limpio y seco.", "facil", "Cuando cambies el guardabarros o se pelen.",
      ["Lavado a presión de cerca → la calcomanía se levanta → se despega."], ["1"], None, C_LUGAR)
ficha("3", "Tornillos del guardabarros delantero", "Los cuatro tornillos que unen el [[1|guardabarros]] a la horquilla, dos por barra.",
      "Lo sostienen firme sobre la rueda.", ["Guardabarros que vibra.", "Tornillo flojo o perdido."],
      [["maluso", "Apretados de más rajan el plástico; flojos, se pierden con la vibración."]],
      "reutiliza", "Sanos se vuelven a poner; con la rosca dañada, nuevos. " + TORQ, "facil", FIJ + " " + TORQ,
      ["Tornillo perdido → el guardabarros vibra → se raja en el hueco."], ["1"], {"cuando": "ok"}, C_FIJ)

# ---------- interior ----------
ficha("4", "Guardabarros interior", "La pieza de plástico negro detrás de la rueda delantera, bajo el escudo de piernas, con una rejilla.",
      "Ataja lo que la llanta lanza hacia atrás y protege lo que va dentro del escudo y adelante del motor.",
      ["Barro dentro del escudo y en el piso.", "Ruido de plástico suelto adelante.", "Pieza rajada o caída de un lado."],
      [["golpe", "Una piedra o un hueco fuerte lo rajan."], ["maluso", "Remaches partidos que no se cambian lo dejan flojo."]],
      "cambia", "Rajado o sin orejas, nuevo; no se pega bien porque trabaja con vibración.", "facil",
      "Míralo al lavar la moto o al quitar el guardabarros delantero.", ["Interior flojo → suena y se mueve → se raja en las orejas."], ["5"], None, C_LUGAR)
ficha("5", "Remaches del guardabarros interior", "Los ocho remaches de plástico, de pasador central, que sujetan el [[4|guardabarros interior]].",
      "Lo sujetan sin tornillos: salen y entran a mano.", ["Interior flojo.", "Remache sin cabeza o perdido."],
      [["maluso", "Se parten si se hace palanca sin hundir el pasador."], ["edad", "El plástico se reseca y se quiebra."]],
      "cambia", "Partido, nuevo: es barato y se pone a mano.", "facil", "Cada vez que quites el guardabarros interior.",
      ["Remache perdido → el interior se suelta de un lado → vibra y se raja."], ["4"], None, C_LUGAR)

# ---------- trasero ----------
ficha("6", "Guardabarros trasero", "La bandeja grande de plástico negro bajo el asiento y el baúl, con la cola que baja sobre la rueda trasera.",
      "Ataja el agua y el barro de la rueda trasera, sostiene la [[12|cerradura de emergencia]] y la [[9|plancha]] y cierra por debajo lo que va bajo el asiento.",
      ["Barro dentro del baúl o bajo el asiento.", "Traqueteo atrás.", "Grieta en la cola o junto a un tornillo."],
      [["golpe", "Una caída de lado la raja."], ["maluso", "Exceso de carga sobre la cola la parte."]],
      "cambia", "Rajado de verdad, nuevo; una grieta corta lejos de los tornillos se puede pegar por dentro.", "taller", FIJ,
      ["Guardabarros rajado → entra agua bajo el asiento → se moja el baúl y la cerradura se oxida."], ["7", "8", "9", "12", "15"],
      {"cuando": "ok"}, C_FIJ + C_LUGAR)
ficha("7", "Tornillos del guardabarros trasero", "Los dos tornillos de la bandeja: uno adelante y otro abajo, junto a la cola.",
      "Unen el [[6|guardabarros trasero]] al chasis, aprox.", ["Guardabarros flojo.", "Tornillo perdido."],
      [["maluso", "Apretados de más rajan el plástico."]], "reutiliza", "Sanos se vuelven a poner. " + TORQ, "taller", FIJ + " " + TORQ,
      ["Tornillo flojo → la bandeja vibra → se raja en el hueco."], ["6"], {"cuando": "ok"}, C_FIJ + C_LUGAR)
ficha("8", "Tornillos de atrás del guardabarros", "Los dos tornillos de la parte de atrás, arriba, del [[6|guardabarros trasero]].",
      "Sostienen la cola del guardabarros.", ["Cola que vibra.", "Tornillo perdido."], [["maluso", "Apretados de más rajan el plástico."]],
      "reutiliza", "Sanos se vuelven a poner. " + TORQ, "taller", FIJ + " " + TORQ,
      ["Tornillo perdido → la cola vibra → se raja."], ["6"], {"cuando": "ok"}, C_FIJ + C_LUGAR)
ficha("9", "Plancha de abajo del guardabarros", "La plancha de plástico atornillada por debajo del [[6|guardabarros trasero]] (el catálogo la llama «fender 2»).",
      "Cierra por debajo la bandeja: el agua de la rueda trasera no sube a la [[12|cerradura]] ni bajo el asiento.",
      ["Barro en la cerradura o bajo el asiento.", "Plancha que suena o cuelga."], [["golpe", "Una piedra la raja."], ["maluso", "Tornillos barridos la dejan colgando."]],
      "cambia", "Rajada o perdida, nueva.", "facil", "Mírala al lavar la moto.",
      ["Plancha perdida → el agua sube → la cerradura se oxida."], ["10", "6"], None, C_LUGAR)
ficha("10", "Tornillos de la plancha", "Los tres tornillos de rosca para plástico de la [[9|plancha de abajo]].",
      "La sujetan al guardabarros trasero.", ["Plancha floja.", "Tornillo que gira sin apretar."],
      [["maluso", "Apretados de más barren el hueco del plástico."]], "reutiliza",
      "Sanos se vuelven a poner; si el hueco está barrido, un tornillo un poco más grueso o la pieza nueva.", "facil",
      "Cuando quites la plancha.", ["Hueco barrido → la plancha cuelga → se pierde."], ["9"], None, C_LUGAR)

# ---------- cerradura ----------
ficha("12", "Cerradura de emergencia del asiento", "El cilindro con bocallave, arriba adelante del [[6|guardabarros trasero]], que tira del seguro del asiento por una guaya (fig. 20).",
      "Abre el asiento con la llave mecánica cuando la llave inteligente no puede, por ejemplo con la batería descargada.",
      ["La llave mecánica entra dura o no gira.", "El asiento no abre con la llave mecánica."],
      [["humedad", "El agua y el barro la oxidan si falta la plancha de abajo."], ["edad", "Sin uso por años se pega."]],
      "cambia", "Pegada, primero lubricante para cerraduras; si no gira, nueva. Nunca la fuerces con otra llave.", "taller",
      "Pruébala con la llave mecánica de vez en cuando, para que no te falle el día que la batería se descargue.",
      ["Cerradura oxidada → no gira → con la batería descargada no puedes abrir el asiento."], ["11", "13", "14", "6"],
      {"sirve": "ok"}, C_LLAVE + C_LUGAR)
ficha("11", "Tapa de la bocallave", "La tapa redonda de caucho que cierra la bocallave de la [[12|cerradura de emergencia]], por debajo del guardabarros.",
      "No deja entrar agua ni barro a la cerradura.", ["Tapa perdida.", "Bocallave con barro."], [["edad", "El caucho se reseca y se pierde."]],
      "cambia", "Perdida o rajada, nueva: protege la cerradura.", "facil", "Mírala cuando uses la llave mecánica.",
      ["Tapa perdida → entra barro → la cerradura se traba."], ["12"], {"sirve": "ok"}, C_LLAVE)
ficha("13", "Soporte de la cerradura", "La platina de acero que sostiene la [[12|cerradura de emergencia]] sobre el guardabarros.",
      "La mantiene firme en su sitio mientras giras la llave.", ["La cerradura se mueve al girar la llave.", "Platina doblada."],
      [["maluso", "Forzar la llave lo dobla."]], "reutiliza", "Sano se vuelve a poner; doblado, nuevo.", "taller", "Cuando cambies la cerradura.",
      ["Soporte doblado → la cerradura se mueve → la llave no alcanza a soltar el seguro."], ["12", "14", "15"], None, C_LUGAR)
ficha("14", "Tornillo del soporte de la cerradura", "El tornillo con brida que une el [[13|soporte]] al guardabarros.", "Mantiene firme la cerradura.",
      ["Cerradura floja."], [["maluso", "Apretado de más barre la tuerca de resorte."]], "reutiliza", "Sano se vuelve a poner. " + TORQ, "taller",
      "Cuando cambies la cerradura. " + TORQ, ["Tornillo flojo → la cerradura se mueve → no abre el asiento."], ["13", "15"])
ficha("15", "Tuerca de resorte del soporte", "La tuerca de lámina, en U, que se mete a presión en una oreja del [[6|guardabarros trasero]] y recibe el [[14|tornillo]].",
      "Le da rosca de acero al tornillo sobre el plástico.", ["El tornillo gira sin apretar."], [["maluso", "Apretar de más la abre y pierde agarre."]],
      "cambia", "Abierta u oxidada, nueva: es barata.", "taller", "Cuando cambies la cerradura.",
      ["Tuerca abierta → el tornillo no aprieta → la cerradura queda floja."], ["14", "13"], None, C_LUGAR)

d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Moto quieta.</b> Los [[1|guardabarros]] no hacen nada hasta que la rueda gira: son tapas de plástico que cubren la llanta por arriba y por detrás.", "s": {"v": 0}},
    {"t": "<b>2 · Lluvia adelante.</b> Con la rueda girando, la llanta lanza el agua por la tangente, arriba y adelante. El [[1|delantero]] la ataja y la devuelve al piso, lejos de la horquilla; lo que sale hacia atrás lo ataja el interior.", "s": {"v": 40, "agua": 1, "llega": "poca", "t": "el agua cae al piso"}},
    {"t": "<b>3 · Sin guardabarros delantero.</b> El chorro sube libre: te moja las piernas y llena de barro la horquilla y el escudo. Por eso no se anda sin él.", "s": {"v": 40, "agua": 1, "sinD": 1, "llega": "mucha adelante", "t": "barro en piernas y horquilla"}},
    {"t": "<b>4 · Atrás.</b> La rueda trasera lanza el agua hacia arriba y adelante; el [[6|trasero]] y la [[9|plancha]] la atajan. Rotos o sin plancha, el agua sube: bajo el asiento se moja todo y la [[12|cerradura]] se oxida.", "s": {"v": 40, "agua": 1, "sinT": 1, "oxido": 1, "llega": "mucha atrás", "t": "agua bajo el asiento"}},
    {"t": "<b>5 · Batería descargada.</b> La llave inteligente no abre el asiento. Abre la [[11|tapa]], mete la llave mecánica en la [[12|cerradura]] y gírala: suelta el seguro del asiento (pág. 6-17).", "s": {"v": 0, "llave": 1, "t": "el asiento se abre"}},
]}
d["textos"] = {"pestanasAria": "Qué ver de los guardabarros",
               "laminaAria": "Dibujo simplificado, de lado izquierdo, de los guardabarros de la NMAX 155: el delantero sobre la rueda, el interior detrás de ella, el trasero bajo el asiento con su plancha de abajo y la cerradura de emergencia del asiento. Cada grupo abre sus piezas.",
               "introFunciona": "Qué atajan los guardabarros cuando la rueda lanza agua y cómo se abre el asiento con la llave mecánica.",
               "introCadenas": "Casi todo empieza en un tornillo apretado de más, un remache partido o una pieza que falta.",
               "introCuando": "Las fijaciones del chasis, tornillos de los guardabarros incluidos, se revisan cada 6.000 km o 6 meses. Los guardabarros se miran al lavar la moto."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 15", "titulo": "Guardabarros · Yamaha NMAX 155",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 15 del catálogo de partes (NMAX BBE4). El guardabarros delantero viene en varios colores: cambia el código, no la pieza."}
d["visor"] = {"titulo": "Guardabarros", "sub": "Lámina 15 · 16 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Plancha de abajo perdida", "p": [["9", "La plancha se cae porque sus tornillos barrieron el plástico."], ["6", "El agua de la rueda trasera sube por la bandeja abierta."], ["12", "La cerradura de emergencia se oxida: el día que la batería se descarga, no abre el asiento."]]},
    {"t": "Remache partido", "p": [["5", "Uno de los remaches se parte al desarmar y se vuelve a armar sin él."], ["4", "El interior queda flojo de un lado: suena en cada hueco."], ["4", "Con la vibración se raja en las orejas y hay que cambiarlo."]]},
    {"t": "Tornillo apretado de más", "p": [["3", "El tornillo se aprieta de más sobre el plástico."], ["1", "El guardabarros se raja alrededor del hueco y queda flojo."], ["1", "Vibra y, en un hueco, toca la llanta."]]},
]
d["cuando"] = [
    {"que": "Fijaciones del chasis: comprobar", "cuando": "Cada <b>6.000 km o 6 meses</b>, en el concesionario: todos los herrajes y fijaciones, tornillos de los guardabarros incluidos.",
     "fuente": f"{PROP}, fila 13 (pág. 9-5) {OK}"},
    {"que": "Cerradura de emergencia del asiento", "cuando": "Pruébala de vez en cuando con la llave mecánica, para que no falle el día que la batería se descargue.", "fuente": f"Práctica de taller {AP}"},
    {"que": "Remaches del guardabarros interior", "cuando": "<b>Nuevos</b> los que se partan al desarmar.", "fuente": f"Práctica de taller {AP}"},
]
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos (el delantero en cinco colores): {CAT}.",
               f"Fijaciones del chasis cada 6.000 km o 6 meses (fila 13, pág. 9-5); el asiento se abre con la llave mecánica tras abrir la tapa de la bocallave (págs. 3-3 y 6-17); botón «SEAT» de la llave inteligente (pág. 3-9): {PROP}."],
    "aproximado": ["Dibujo simplificado, de lado izquierdo (el plano lo muestra de tres cuartos).",
                   "Lugar exacto de la bocallave de la cerradura de emergencia: deducido del plano; confirmar con una foto.",
                   "Lugar de cada tornillo, la luz de la placa en la cola del guardabarros y qué es el sello 2: deducidos del plano (no hay manual de servicio de la NMAX en la carpeta).",
                   "Orden del desarme: práctica de taller y manual del propietario.",
                   "Cifras de «Cómo funciona»: aproximadas, para mostrar la idea.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": [f"{CAT}.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques de los tornillos de los guardabarros y del soporte de la cerradura: no hay manual de servicio de la NMAX.",
                   "Confirmar con una foto dónde queda la bocallave de la cerradura de emergencia.",
                   "Qué es exactamente el sello 2 y si la luz de la placa y el reflector (fig. 37) van en la cola del guardabarros trasero.",
                   "3D: ninguno (las piezas se entienden en el dibujo)."]
G["con3d"] = []
G["inicio"] = "Piezas de los guardabarros"
d["radioToqueMin"] = 9

# ---------- números del armado: colocación automática ----------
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
