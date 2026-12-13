"""Arma motor/datos/nmax-fig16.json (tapas laterales y depósito del refrigerante NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig16.py"""
import json, math, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig16"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
CAT = "catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 16 «Side cover»"
LEJ = (28, -24)


def c(t, x, y, p, vis="arm", oculto=False, lejos=False):
    if lejos:
        x, y = x + LEJ[0], y + LEJ[1]
    q = {"id": t, "n": t, "comun": p.pop("comun"), "p": dict({"x": x, "y": y}, **p), "anc": [x, y], "et": [0, -40], "vis": vis}
    if oculto:
        q["oculto"] = True
    return q


def a(n, arte, anc, vis="arm"):
    return {"id": n, "n": n, "arte": arte, "anc": list(anc), "et": [0, -40], "vis": vis}


TOR = {"comun": "tornillo", "cabeza": 5, "brida": 6, "largo": 12, "d": 5}
d["piezas"] = [
    # lado derecho (atrás, más oscuro)
    a("5", "arteLat5", (742, 252)),
    a("11", "artePunta11", (870, 262)),
    a("7", "arteRemaches7", (548, 292), vis="exp"),
    c("6", 482, 330, {"comun": "tuerca", "r": 6, "alto": 4}, vis="exp", oculto=True, lejos=True),
    c("8", 700, 300, {"comun": "arandela", "r": 7, "ri": 3, "e": 5, "material": "caucho", "copias": [[0, 0], [-120, 70]]}, vis="exp", oculto=True, lejos=True),
    c("12", 846, 288, {"comun": "tuerca", "r": 5, "alto": 4}, vis="exp", oculto=True, lejos=True),
    a("21", "arteBaja21", (600, 440)),
    c("22", 300, 488, dict(TOR, copias=[[0, 0], [160, -6], [320, -14]]), vis="exp", oculto=True, lejos=True),
    c("23", 460, 486, {"comun": "placa", "contorno": [[-14, -6], [14, -6], [14, 6], [-14, 6]], "huecos": []}, vis="exp", oculto=True, lejos=True),
    # depósito del refrigerante (lado derecho, bajo la pisadera)
    c("31", 252, 444, {"comun": "manguera", "g": 8, "puntos": [[0, 0], [30, 40], [130, 90], [290, 110]]}),
    c("32", 300, 496, {"comun": "abrazadera", "r": 6, "copias": [[0, 0], [140, 50]]}),
    c("33", 252, 444, {"comun": "abrazadera", "r": 7, "copias": [[0, 0], [290, 110]]}),
    a("25", "arteBase25", (214, 466), vis="exp"),
    a("24", "arteDeposito", (214, 424)),
    c("29", 240, 376, {"comun": "manguera", "g": 7, "puntos": [[0, 0], [8, -40], [-14, -96]]}),
    c("30", 241, 368, {"comun": "abrazadera", "r": 6}),
    a("28", "arteTapon", (212, 371)),
    c("27", 262, 390, {"comun": "arandela", "r": 7, "ri": 3, "e": 5, "material": "caucho"}, vis="exp", oculto=True),
    c("26", 262, 390, {"comun": "tornillo", "cabeza": 5, "brida": 7, "largo": 14, "d": 6}),
    # lado izquierdo (adelante)
    a("18", "arteBaja18", (460, 484)),
    c("20", 380, 486, {"comun": "placa", "contorno": [[-14, -6], [14, -6], [14, 6], [-14, 6]], "huecos": [], "copias": [[0, 0], [160, -8]]}, vis="exp", oculto=True),
    c("19", 300, 488, dict(TOR, copias=[[0, 0], [160, -6], [320, -14]])),
    a("1", "arteLat1", (600, 340)),
    c("4", 700, 300, {"comun": "arandela", "r": 7, "ri": 3, "e": 5, "material": "caucho", "copias": [[0, 0], [-120, 70]]}, vis="exp", oculto=True),
    c("2", 482, 330, {"comun": "tuerca", "r": 6, "alto": 4}),
    a("3", "arteRemaches3", (520, 316)),
    a("35", "arteCalca", (590, 344)),
    a("34", "arteEmblema", (666, 298)),
    a("9", "artePunta9", (836, 284)),
    c("10", 846, 288, {"comun": "tuerca", "r": 5, "alto": 4}, vis="exp", oculto=True),
    a("13", "arteTapaStop", (810, 246)),
    c("14", 770, 248, dict(TOR, copias=[[0, 0], [80, -4]])),
    a("15", "arteTapaGuard", (836, 330)),
    c("16", 835, 343, {"comun": "abrazadera", "r": 6}),
    c("17", 822, 312, dict(TOR, copias=[[0, 0], [30, 0]])),
]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.5, -0.32], "sombra": "url(#m16Sombra)",
              "colores": {"acero": "url(#m16Acero)", "cromo": "url(#m16Acero)", "rosca": "url(#m16AceroOsc)", "plast": "#2a3034", "caucho": "url(#m16Caucho)"}}
d["encuadreArmado"] = [16, 24, 874, 679.8]

G = d["v2"]
G["grupos"] = [
    {"id": "stop", "nombre": "Tapa del stop", "corto": "Stop", "piezas": ["13"],
     "torn": [{"nombre": "Tornillos de la tapa del stop", "corto": "Tornillos", "ids": ["14"], "cant": 2}], "pasos": [0], "marca": [800, 196]},
    {"id": "guard", "nombre": "Tapa del guardabarros", "corto": "Guardabarros", "piezas": ["15", "16"],
     "torn": [{"nombre": "Tornillos de la tapa del guardabarros", "corto": "Tornillos", "ids": ["17"], "cant": 2}], "pasos": [1], "marca": [850, 420]},
    {"id": "izq", "nombre": "Tapa lateral izquierda", "corto": "Izquierda", "piezas": ["1", "9", "34", "35"],
     "torn": [{"nombre": "Tuercas de resorte del lado izquierdo", "corto": "Tuercas", "ids": ["2", "10"], "cant": 2},
              {"nombre": "Remaches de la tapa izquierda", "corto": "Remaches", "ids": ["3"], "cant": 2},
              {"nombre": "Cauchos de la tapa izquierda", "corto": "Cauchos", "ids": ["4"], "cant": 2}], "pasos": [2], "marca": [520, 420]},
    {"id": "der", "nombre": "Tapa lateral derecha", "corto": "Derecha", "piezas": ["5", "11"],
     "torn": [{"nombre": "Tuercas de resorte del lado derecho", "corto": "Tuercas", "ids": ["6", "12"], "cant": 2},
              {"nombre": "Remaches de la tapa derecha", "corto": "Remaches", "ids": ["7"], "cant": 2},
              {"nombre": "Cauchos de la tapa derecha", "corto": "Cauchos", "ids": ["8"], "cant": 2}], "pasos": [3], "marca": [650, 220]},
    {"id": "bajas", "nombre": "Tapas bajas", "corto": "Bajas", "piezas": ["18", "21", "20", "23"],
     "torn": [{"nombre": "Tornillos de la tapa baja izquierda", "corto": "Izquierda", "ids": ["19"], "cant": 3},
              {"nombre": "Tornillos de la tapa baja derecha", "corto": "Derecha", "ids": ["22"], "cant": 3}], "pasos": [4], "marca": [420, 540]},
    {"id": "deposito", "nombre": "Depósito del refrigerante", "corto": "Depósito", "piezas": ["24", "25", "28", "29", "30", "31", "32", "33"],
     "torn": [{"nombre": "Tornillo y caucho del depósito", "corto": "Tornillo", "ids": ["26", "27"], "cant": 2}], "pasos": [5], "marca": [120, 440]},
]

d["pasos"] = [
    {"m": {"13": [40, -90], "14": [40, -150]},
     "t": "<b>Tapa del stop (taller).</b> Moto en el caballete central, contacto apagado. Abre y quita asiento y baúl (fig. 20). Quita los dos [[14|tornillos]] y saca la [[13|tapa]] hacia atrás sin forzar el stop. Al armar: tornillos suaves, es plástico."},
    {"m": {"15": [20, 90], "16": [60, 110], "17": [20, 40]},
     "t": "<b>Tapa del guardabarros.</b> Por debajo de la cola, quita los dos [[17|tornillos]] y la [[16|grapa]] y baja la [[15|tapa]] sin tirar de los cables de las luces (fig. 37). Al armar: que ningún cable quede pisado."},
    {"m": {"1": [-60, 80], "9": [-10, 70], "10": [20, 60], "34": [-10, 20], "35": [-120, 160], "3": [-230, 20], "2": [-130, 50], "4": [60, 170]},
     "t": "<b>Lado izquierdo (taller).</b> Sin asiento, baúl ni tapa del stop: quita los tornillos de las tuercas [[10|de la punta]] y [[2|de la tapa]], saca la [[9|punta]] y los dos [[3|remaches]]; tira parejo de la [[1|tapa]] para soltar sus pines de los [[4|cauchos]], sin palanca."},
    {"m": {"5": [60, -80], "11": [60, -60], "12": [80, -60], "6": [80, -90], "7": [90, -110], "8": [60, -80]},
     "t": "<b>Lado derecho (taller).</b> Igual que el izquierdo: tornillos de las tuercas [[12|de la punta]] y [[6|de la tapa]], la [[11|punta]], dos [[7|remaches]] y la [[5|tapa]] fuera de sus [[8|cauchos]]. Al armar: remache partido, nuevo; cada pin en su caucho."},
    {"m": {"18": [-40, 90], "19": [-40, 140], "20": [-40, 60], "21": [40, -70], "22": [50, -110], "23": [40, -50]},
     "t": "<b>Tapas bajas (taller).</b> Quita los tres [[19|tornillos]] de la [[18|tapa izquierda]] y los tres [[22|de la derecha]] y bájalas. Por dentro van las [[20|almohadillas]] y la [[23|de la derecha]]: no las olvides al armar, quitan el ruido."},
    {"m": {"24": [-60, 40], "25": [-60, 80], "28": [-60, -30], "29": [-50, -50], "30": [-50, -50], "26": [-10, -40], "27": [50, 10], "31": [-40, 60], "32": [-20, 90], "33": [-40, 70]},
     "t": "<b>Depósito del refrigerante (taller).</b> Motor frío. Quita tapete y pisadera derecha (fig. 27). Con un balde debajo, afloja las abrazaderas [[30|de la corta]] y [[33|la larga]], quita la [[29|corta]], la [[31|larga]], el [[26|tornillo]] y saca el [[24|depósito]]. Al armar: rellena hasta MAX."},
]
d["textoArmado"] = ("Armado, de lado izquierdo (el frente a la izquierda, como el plano): bajo el asiento, la tapa lateral izquierda con su punta, su emblema y su "
                    "calcomanía; detrás y más arriba, más oscura, la derecha; en la cola, la tapa del stop por arriba y la tapa del guardabarros por debajo; abajo, "
                    "las tapas bajas de cada lado; y adelante, bajo la pisadera derecha, el depósito del refrigerante con su tapón y sus mangueras. Ruedas y carrocería en línea punteada.")
d["sujeta"] = {"14": ["13"], "17": ["15"], "16": ["15"], "2": ["1"], "3": ["1"], "10": ["9"], "6": ["5"], "7": ["5"], "12": ["11"],
               "19": ["18"], "22": ["21"], "26": ["24"], "33": ["31"], "30": ["29"], "32": ["31"]}
d["ordenChips"] = ["13", "14", "15", "16", "17", "1", "9", "34", "35", "2", "10", "3", "4", "5", "11", "6", "12", "7", "8",
                   "18", "21", "20", "23", "19", "22", "24", "25", "28", "29", "30", "31", "32", "33", "26", "27"]
d["ocultas"] = ["4", "6", "7", "8", "10", "12", "20", "22", "23", "25", "27"]


def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision, porque=porque, dif=dif,
                cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ap"}, **(cd or {})))
    F[n]["certeza"] = [["ok", f"Nombre, código y cantidad: {CAT}, ref. {n}."]] + (cert or [])


FIJ = "Cada 6.000 km o 6 meses: que el taller compruebe las fijaciones del chasis (fila 13, pág. 9-5)."
C_FIJ = [["ok", f"Comprobar todos los herrajes y fijaciones del chasis cada 6.000 km o 6 meses, en el concesionario (tabla de mantenimiento, fila 13, pág. 9-5): {PROP}."]]
C_LUGAR = [["ap", "Lugar y forma: deducidos del plano; sin manual de servicio de la NMAX."]]
C_LADO = [["ap", "Lado: el plano está de frente-izquierda; la pieza que muestra la cara de afuera es la izquierda y la que muestra las nervaduras de adentro, la derecha."]]
C_REF = [["ok", f"Nivel con el motor frío y la moto derecha en el caballete central, entre MIN y MAX (pág. 9-15); se rellena levantando el tapete derecho, quitando la tapa y el tapón del depósito; nunca el tapón del radiador caliente (pág. 9-16): {PROP}."]]
C_CAP = [["ok", "Depósito 0,13 L; radiador y circuito 0,46 L; cambio cada 24.000 km o 24 meses: garaje/intervalos/yamaha_nmax_155.json (manual del propietario, págs. 9-2 a 9-6)."]]
TORQ = "Al armar: torque del manual de servicio, no a ojo."
COLOR = "viene pintada; el código cambia con el color"

# ---------- tapa del stop y del guardabarros ----------
ficha("13", "Tapa del stop", "La tapa negra de plástico que cierra la cola por arriba, sobre el stop.",
      "Cubre la parte de arriba de la cola y el stop, y une las dos tapas laterales atrás, aprox.",
      ["Traqueteo en la cola.", "Tapa rajada junto a un tornillo."], [["golpe", "Una caída de la moto hacia atrás la raja."], ["maluso", "Tornillos apretados de más rajan el plástico."]],
      "cambia", "Rajada en un hueco, nueva; una raya se deja.", "taller", "Mírala cuando quites asiento y baúl.",
      ["Tornillo apretado de más → la tapa se raja → vibra y suena."], ["14", "1", "5"], None, C_LUGAR)
ficha("14", "Tornillos de la tapa del stop", "Los dos tornillos de rosca para plástico de la [[13|tapa del stop]].",
      "La sujetan a la cola.", ["Tapa floja.", "Tornillo que gira sin apretar."], [["maluso", "Apretados de más barren el hueco del plástico."]],
      "reutiliza", "Sanos se vuelven a poner; con el hueco barrido, la pieza nueva. " + TORQ, "taller", FIJ,
      ["Hueco barrido → la tapa queda floja → se raja."], ["13"], {"cuando": "ok"}, C_FIJ)
ficha("15", "Tapa del guardabarros", "La tapa del color de la moto, debajo de la cola, que tapa el guardabarros trasero por detrás.",
      "Cierra la cola por debajo y ataja parte del barro de la rueda trasera, aprox.", ["Traqueteo atrás.", "Tapa caída de un lado."],
      [["golpe", "Una piedra o un andén la rajan."], ["maluso", "Tornillos barridos la dejan colgando."]],
      "cambia", f"Rajada, nueva ({COLOR}).", "facil", "Mírala al lavar la moto.",
      ["Tornillo perdido → la tapa cuelga → roza la llanta o se pierde."], ["16", "17"], None, C_LUGAR + [["ok", f"Viene en cinco colores (BBE-F1651-00-P1, -3E, -P4, -P3 y -P5): {CAT}."]])
ficha("16", "Grapa de la tapa del guardabarros", "La grapa de plástico de la [[15|tapa del guardabarros]] (el catálogo solo dice «clamp»).",
      "Sujeta un cable o el borde de la tapa para que no vibre, aprox.", ["Cable suelto bajo la cola."], [["edad", "El plástico se quiebra."]],
      "cambia", "Partida, nueva: es barata.", "facil", "Cuando quites la tapa.", ["Grapa partida → el cable cuelga → roza la llanta."], ["15"], None, C_LUGAR)
ficha("17", "Tornillos de la tapa del guardabarros", "Los dos tornillos de rosca para plástico de la [[15|tapa del guardabarros]].",
      "La sujetan a la cola.", ["Tapa floja."], [["maluso", "Apretados de más barren el hueco."]],
      "reutiliza", "Sanos se vuelven a poner. " + TORQ, "facil", FIJ, ["Tornillo flojo → la tapa vibra → se raja."], ["15"], {"cuando": "ok"}, C_FIJ)

# ---------- tapas laterales ----------
for n, lado, punta, tu, rem, cau, otro in (("1", "izquierda", "9", "2", "3", "4", "5"), ("5", "derecha", "11", "6", "7", "8", "1")):
    ficha(n, f"Tapa lateral {lado}", f"La tapa grande pintada del lado {lado[:-1]}o, bajo el asiento, de la pisadera a la cola.",
          "Cubre el baúl, el chasis y lo que va bajo el asiento, y le da la forma a la moto.",
          ["Traqueteo bajo el asiento.", "Luz entre la tapa y el asiento.", "Pin partido o tapa rajada en una esquina."],
          [["golpe", "Una caída de lado la raya o la raja."], ["maluso", "Hacer palanca para soltarla parte los pines."]],
          "cambia", f"Rayada se pule o se pinta; partida o sin pines, nueva ({COLOR}).", "taller", "Mírala al lavar la moto y en cada caída.",
          [f"Pin partido → la tapa queda floja → vibra y se raja en el [[{rem}|remache]]."], [punta, tu, rem, cau, "13", "18" if n == "1" else "21"], None,
          C_LUGAR + C_LADO + [["ok", f"Viene en cinco colores (códigos -P1, -3E, -P4, -P3 y -P5): {CAT}."]])
    ficha(punta, f"Punta {lado} de la cola", f"La pieza negra corta al final de la [[{n}|tapa lateral {lado}]], en la cola.",
          "Remata la tapa lateral junto al stop.", ["Punta suelta o rajada."], [["golpe", "Un golpe atrás la parte."]],
          "cambia", "Rajada, nueva: es pequeña.", "taller", "Cuando quites la tapa lateral.", ["Tuerca de resorte abierta → la punta queda floja → se pierde."],
          [n, "12" if punta == "11" else "10"], None, C_LUGAR + C_LADO)
    ficha(tu, f"Tuerca de resorte de la tapa {lado}", f"La tuerca de lámina, en U, metida a presión en una oreja de la [[{n}|tapa lateral {lado}]].",
          "Le da rosca de acero al tornillo que entra en el plástico.", ["El tornillo gira sin apretar."], [["maluso", "Apretar de más la abre."]],
          "cambia", "Abierta u oxidada, nueva: es barata.", "taller", "Cuando quites la tapa.", ["Tuerca abierta → el tornillo no aprieta → la tapa vibra."], [n], None, C_LUGAR)
    ficha(rem, f"Remaches de la tapa {lado}", f"Los dos remaches de plástico, de pasador central, de la [[{n}|tapa lateral {lado}]].",
          "La sujetan sin tornillos: salen y entran a mano.", ["Tapa floja en una esquina.", "Remache sin cabeza o perdido."],
          [["maluso", "Se parten si se hace palanca sin hundir el pasador."], ["edad", "El plástico se reseca y se quiebra."]],
          "cambia", "Partido, nuevo: es barato. Para sacarlo, hunde el pasador del centro y tira de la cabeza.", "taller", "Cada vez que quites la tapa.",
          ["Remache perdido → la tapa vibra → se raja."], [n], None, C_LUGAR)
    ficha(cau, f"Cauchos de la tapa {lado}", f"Los dos cauchos donde entran a presión los pines de la [[{n}|tapa lateral {lado}]].",
          "La sujetan sin tornillos y quitan la vibración.", ["Tapa que se zafa sola.", "Pin que no entra o queda flojo."],
          [["edad", "El caucho se reseca y se agranda."]], "cambia", "Reseco o partido, nuevo: si no, la tapa se suelta.", "taller", "Cuando quites la tapa.",
          ["Caucho reseco → el pin se zafa → la tapa se suelta en un hueco."], [n], None, C_LUGAR)
F["10"]["nombre"] = "Tuerca de resorte de la punta izquierda"
F["10"]["que"] = "La tuerca de lámina, en U, metida a presión en la [[9|punta izquierda]]."
F["12"]["nombre"] = "Tuerca de resorte de la punta derecha"
F["12"]["que"] = "La tuerca de lámina, en U, metida a presión en la [[11|punta derecha]]."
for n in ("10", "12"):
    ficha(n, F[n]["nombre"], F[n]["que"], "Le da rosca de acero al tornillo de la punta.", ["Punta floja."], [["maluso", "Apretar de más la abre."]],
          "cambia", "Abierta u oxidada, nueva: es barata.", "taller", "Cuando quites la punta.", ["Tuerca abierta → la punta vibra → se pierde."],
          ["9" if n == "10" else "11"], None, C_LUGAR)
ficha("34", "Emblema en relieve", "El emblema de plástico cromado en relieve, uno en cada tapa lateral.", "Es la marca de fábrica sobre la [[1|tapa]].",
      ["Emblema despegado o pelado."], [["edad", "El sol y el lavado a presión lo despegan."]],
      "cambia", "Despegado, nuevo: se pega sobre la tapa limpia y seca.", "facil", "Cuando cambies la tapa.", ["Lavado a presión de cerca → el emblema se despega → se pierde."], ["1", "5"], None, C_LUGAR)
ficha("35", "Calcomanía de la tapa lateral", "La calcomanía de cada tapa lateral (no la trae la versión gris, PGD).", "Es la decoración de fábrica de la [[1|tapa]].",
      ["Calcomanía levantada o pelada."], [["edad", "El sol y el lavado a presión la levantan."]],
      "cambia", "Pelada, nueva: se pega sobre el plástico limpio y seco.", "facil", "Cuando se pele o cambies la tapa.",
      ["Lavado a presión de cerca → la calcomanía se levanta → se pela."], ["1", "5"], None, C_LUGAR + [["ok", f"Nota «except for PGD»: {CAT}."]])

# ---------- tapas bajas ----------
for n, lado, tor, alm in (("18", "izquierda", "19", "20"), ("21", "derecha", "22", "23")):
    ficha(n, f"Tapa baja {lado}", f"La tapa larga de abajo, del lado {lado[:-1]}o, bajo la pisadera.",
          "Cierra el costado de abajo, entre la pisadera y el chasis, y protege lo que va adentro.", ["Traqueteo abajo.", "Tapa raspada o rajada."],
          [["golpe", "Los andenes y los resaltos la raspan."], ["maluso", "Tornillos apretados de más la rajan."]],
          "cambia", "Raspada se deja; rajada en un hueco, nueva (mate, por color).", "taller", FIJ,
          ["Resalto alto → la tapa se raspa → se raja en un tornillo."], [tor, alm], {"cuando": "ok"}, C_FIJ + C_LUGAR + C_LADO)
    ficha(tor, f"Tornillos de la tapa baja {lado}", f"Los tres tornillos de cabeza redonda, de rosca para plástico, de la [[{n}|tapa baja {lado}]].",
          "La sujetan al chasis y a la pisadera, aprox.", ["Tapa floja."], [["maluso", "Apretados de más barren el hueco."]],
          "reutiliza", "Sanos se vuelven a poner. " + TORQ, "taller", FIJ, ["Hueco barrido → la tapa vibra → se raja."], [n], {"cuando": "ok"}, C_FIJ)
ficha("20", "Almohadillas de la tapa baja izquierda", "Las dos almohadillas de caucho, por dentro de la [[18|tapa baja izquierda]].",
      "Apoyan la tapa contra el chasis sin ruido.", ["Zumbido o traqueteo abajo."], [["edad", "Se despegan o se aplastan."]],
      "cambia", "Perdida, nueva: es barata.", "taller", "Cuando quites la tapa baja.", ["Almohadilla perdida → la tapa toca el chasis → zumba."], ["18"], None, C_LUGAR)
ficha("23", "Almohadilla de la tapa baja derecha", "La almohadilla de caucho, por dentro de la [[21|tapa baja derecha]].",
      "Apoya la tapa contra el chasis sin ruido.", ["Zumbido o traqueteo abajo."], [["edad", "Se despega o se aplasta."]],
      "cambia", "Perdida, nueva: es barata.", "taller", "Cuando quites la tapa baja.", ["Almohadilla perdida → la tapa toca el chasis → zumba."], ["21"], None, C_LUGAR)

# ---------- depósito del refrigerante ----------
ficha("24", "Depósito del refrigerante", "El tanque de plástico translúcido con marcas MIN y MAX, bajo la pisadera derecha.",
      "Recibe el refrigerante que crece al calentarse y se lo devuelve al radiador al enfriarse: el circuito queda lleno y sin aire.",
      ["Nivel bajo MIN cada semana.", "Gotas de refrigerante bajo la pisadera derecha.", "El motor se calienta más de lo normal."],
      [["edad", "El plástico se cristaliza y se raja."], ["fuga", "Mangueras resecas o abrazaderas flojas lo dejan vacío."]],
      "cambia", "Rajado, nuevo: no se pega bien. Si baja el nivel, busca primero la fuga en las mangueras.", "taller",
      "Revisa el nivel antes de cada uso, con el motor frío y la moto derecha en el caballete central (pág. 9-15).",
      ["Depósito rajado → se vacía → el radiador chupa aire → el motor se recalienta."], ["28", "29", "31", "26", "25"], {"cuando": "ok", "sirve": "ok"}, C_REF + C_CAP + C_LADO)
ficha("28", "Tapón del depósito", "El tapón de rosca del [[24|depósito del refrigerante]]; se llega a él levantando el tapete derecho y quitando la tapa del depósito.",
      "Cierra el depósito; por aquí se rellena.", ["Refrigerante alrededor del tapón.", "Tapón perdido."], [["maluso", "Mal cerrado deja salir el refrigerante."]],
      "reutiliza", "Sano se vuelve a poner; partido, nuevo. Este es el que se abre, nunca el del radiador caliente.", "facil",
      "Cuando rellenes: hasta MAX, con el motor frío (pág. 9-16).", ["Tapón mal cerrado → sale refrigerante → el nivel baja."], ["24"], {"que": "ok", "cuando": "ok", "porque": "ok"}, C_REF)
ficha("25", "Base de caucho del depósito", "El caucho sobre el que se apoya el [[24|depósito]].", "Lo apoya sin que vibre contra el chasis.",
      ["Depósito que suena."], [["edad", "El caucho se aplasta o se pierde."]], "cambia", "Perdido o aplastado, nuevo.", "taller",
      "Cuando saques el depósito.", ["Base perdida → el depósito vibra → se raja en el apoyo."], ["24"], None, C_LUGAR)
ficha("26", "Tornillo del depósito", "El tornillo que sujeta la oreja del [[24|depósito]] al chasis, con su [[27|caucho]].",
      "Mantiene el depósito en su sitio.", ["Depósito flojo."], [["maluso", "Apretado de más raja la oreja."]],
      "reutiliza", "Sano se vuelve a poner; apriétalo suave: la oreja es de plástico.", "taller", "Cuando saques el depósito.",
      ["Tornillo apretado de más → la oreja se raja → el depósito queda flojo."], ["24", "27"], None, C_LUGAR)
ficha("27", "Caucho del tornillo del depósito", "El caucho que va en la oreja del [[24|depósito]], por donde pasa el [[26|tornillo]].",
      "Aísla el depósito de la vibración del chasis.", ["Depósito que zumba."], [["edad", "Se reseca y se parte."]],
      "cambia", "Partido, nuevo: es barato.", "taller", "Cuando saques el depósito.", ["Caucho partido → vibra → la oreja se raja."], ["26", "24"], None, C_LUGAR)
ficha("29", "Manguera corta del depósito", "La manguera corta que sale de la boca del [[24|depósito]], junto al [[28|tapón]].",
      "Deja respirar el depósito: por ella sale el aire o el sobrante cuando se llena de más, aprox. (no hay manual de servicio).",
      ["Refrigerante en la pisadera derecha.", "Manguera dura o rajada."], [["edad", "El calor la reseca y la raja."]],
      "cambia", "Dura o rajada, nueva, con abrazadera nueva.", "taller", "Mírala cuando rellenes el depósito.",
      ["Manguera rajada → sale refrigerante al calentar → el nivel baja y moja la pisadera."], ["24", "30"], None, C_LUGAR)
ficha("30", "Abrazadera de la manguera corta", "La abrazadera de resorte de la [[29|manguera corta]].", "La aprieta contra la boca del depósito.",
      ["Gota en la unión."], [["edad", "El resorte pierde fuerza."]], "cambia", "Floja, nueva.", "taller", "Cuando cambies la manguera.",
      ["Abrazadera floja → gotea → baja el nivel."], ["29"], None, C_LUGAR)
ficha("31", "Manguera larga del depósito", "La manguera larga que va del [[24|depósito]] hacia el motor y el radiador.",
      "Une el depósito con el radiador: por ella sale y vuelve el refrigerante, aprox. (no hay manual de servicio).",
      ["Refrigerante bajo la moto.", "El nivel baja y el motor se calienta."], [["edad", "El calor la reseca."], ["golpe", "Roce con el chasis la pela."]],
      "cambia", "Dura o rajada, nueva, con sus abrazaderas.", "taller", "Mírala cuando quites las tapas bajas.",
      ["Manguera rajada → el radiador chupa aire al enfriar → el motor se recalienta."], ["24", "32", "33"], None, C_LUGAR)
ficha("32", "Grapas de la manguera larga", "Las dos grapas que sostienen la [[31|manguera larga]] contra el chasis.", "La guían sin que roce ni se doble.",
      ["Manguera suelta que roza."], [["edad", "El plástico se quiebra."]], "cambia", "Partida, nueva.", "taller", "Cuando quites las tapas bajas.",
      ["Grapa partida → la manguera roza → se pela y gotea."], ["31"], None, C_LUGAR)
ficha("33", "Abrazaderas de la manguera larga", "Las dos abrazaderas de resorte de los extremos de la [[31|manguera larga]].",
      "La aprietan en el depósito y en el otro extremo.", ["Gota en una unión."], [["edad", "El resorte pierde fuerza."]],
      "cambia", "Floja, nueva.", "taller", "Cuando cambies la manguera.", ["Abrazadera floja → gotea → baja el nivel."], ["31"], None, C_LUGAR)

d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Motor frío.</b> El circuito está lleno y el [[24|depósito]] marca entre MIN y MAX. Así se revisa: motor frío y la moto derecha, en el caballete central (pág. 9-15).", "s": {"c": 25, "n": 0.5}},
    {"t": "<b>2 · Se calienta.</b> El refrigerante crece al calentarse. La presión abre la válvula del tapón del radiador y el sobrante pasa por la [[31|manguera]] al [[24|depósito]]: el nivel sube hacia MAX.", "s": {"c": 90, "n": 0.85, "flujo": 1, "t": "el sobrante va al depósito"}},
    {"t": "<b>3 · Se enfría.</b> Al apagar, el refrigerante se encoge y el radiador chupa de vuelta lo que mandó al depósito: queda lleno y sin aire. Por eso el nivel baja con el motor frío.", "s": {"c": 40, "n": 0.5, "flujo": 1, "t": "vuelve al radiador"}},
    {"t": "<b>4 · Depósito vacío.</b> Si la [[31|manguera]] larga gotea o nunca se rellena, al enfriarse el radiador chupa aire en vez de refrigerante: el motor se recalienta.", "s": {"c": 115, "n": 0, "aire": 1, "t": "aire: el motor se recalienta"}},
    {"t": "<b>5 · Rellenar.</b> Motor frío: levanta el tapete derecho, quita la tapa y el [[28|tapón]] del depósito y rellena hasta MAX. Nunca abras el tapón del radiador caliente (pág. 9-16).", "s": {"c": 25, "n": 0.9, "mano": 1, "t": "rellenado hasta MAX"}},
]}
d["textos"] = {"pestanasAria": "Qué ver de las tapas laterales",
               "laminaAria": "Dibujo simplificado, de lado izquierdo, de las tapas laterales de la NMAX 155: las de cada lado bajo el asiento, la tapa del stop, la del guardabarros, las tapas bajas y el depósito del refrigerante bajo la pisadera derecha. Cada grupo abre sus piezas.",
               "introFunciona": "Cómo el depósito recibe y devuelve el refrigerante cuando el motor se calienta y se enfría.",
               "introCadenas": "Casi todo empieza en un pin forzado, un remache partido o un nivel que nadie revisó.",
               "introCuando": "El nivel del refrigerante se mira antes de cada uso, con el motor frío; las fijaciones de las tapas, cada 6.000 km o 6 meses."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 16", "titulo": "Tapas laterales · Yamaha NMAX 155",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 16 del catálogo de partes (NMAX BBE4). Las tapas pintadas vienen en varios colores: cambia el código, no la pieza."}
d["visor"] = {"titulo": "Tapas laterales", "sub": "Lámina 16 · 35 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Tapa sacada a la fuerza", "p": [["1", "Se hace palanca para soltar la tapa y se parte un pin."], ["3", "El remache se parte y se vuelve a armar sin él."], ["1", "La tapa queda floja, vibra y se raja en la esquina."]]},
    {"t": "Nivel que nadie revisó", "p": [["31", "La manguera larga se reseca y gotea poco a poco."], ["24", "El depósito baja de MIN y nadie lo mira."], ["24", "Al enfriarse, el radiador chupa aire: el motor se recalienta."]]},
    {"t": "Tornillo apretado de más", "p": [["19", "Se aprieta de más un tornillo de la tapa baja."], ["18", "Se barre el hueco del plástico y la tapa queda floja."], ["18", "En los resaltos vibra y se raja."]]},
]
d["cuando"] = [
    {"que": "Nivel del refrigerante", "cuando": "Antes de cada uso, con el <b>motor frío</b> y la moto derecha en el caballete central: entre MIN y MAX.",
     "fuente": f"{PROP}, pág. 9-15 {OK}"},
    {"que": "Refrigerante: cambiar", "tarea": "refrigerante", "cuando": "Cada <b>24.000 km o 24 meses</b>, en el taller (depósito 0,13 L; radiador y circuito 0,46 L).",
     "fuente": f"{PROP}, cuadro de mantenimiento (págs. 9-2 a 9-6) {OK}"},
    {"que": "Fijaciones del chasis: comprobar", "cuando": "Cada <b>6.000 km o 6 meses</b>, en el concesionario: tornillos de las tapas incluidos.",
     "fuente": f"{PROP}, fila 13 (pág. 9-5) {OK}"},
    {"que": "Remaches de las tapas", "cuando": "<b>Nuevos</b> los que se partan al desarmar.", "fuente": f"Práctica de taller {AP}"},
]
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos (tapas en cinco colores): {CAT}.",
               f"Nivel del refrigerante con el motor frío, entre MIN y MAX, y relleno bajo el tapete derecho (págs. 9-15 y 9-16); fijaciones del chasis cada 6.000 km o 6 meses (fila 13, pág. 9-5): {PROP}.",
               "Capacidades y cambio del refrigerante: garaje/intervalos/yamaha_nmax_155.json."],
    "aproximado": ["Dibujo simplificado, de lado izquierdo (el plano lo muestra de frente-izquierda). Lo del lado derecho va más oscuro y corrido hacia atrás.",
                   "Lados: la tapa que en el plano muestra la cara de afuera es la izquierda (1, 9, 18) y la que muestra las nervaduras, la derecha (5, 11, 21); el depósito, a la derecha por el manual.",
                   "Recorrido de las mangueras 29 y 31 y qué une cada una: deducidos del plano (no hay manual de servicio de la NMAX en la carpeta).",
                   "Orden del desarme y acceso a las tapas bajas y al depósito: práctica de taller.",
                   "Cifras de «Cómo funciona»: aproximadas, para mostrar la idea.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": [f"{CAT}.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques de los tornillos de las tapas y del depósito: no hay manual de servicio de la NMAX.",
                   "Recorrido exacto de las mangueras 29 y 31 (cuál va al radiador y cuál es el respiro) y qué sujeta la grapa 16: confirmar con el manual de servicio o una foto.",
                   "Si las tapas bajas salen sin quitar las pisaderas (fig. 27).",
                   "3D: ninguno (las tapas se entienden en el dibujo)."]
G["con3d"] = []
G["inicio"] = "Piezas de las tapas laterales"
d["radioToqueMin"] = 9

# ---------- números del armado: colocación automática ----------
X0, Y0, X1, Y1 = 40, 60, 870, 680
puestos = []
for p in d["piezas"]:
    if p.get("vis") != "arm":
        continue
    ax, ay = p["anc"]
    mejor = None
    for r in (38, 52, 66, 82, 100, 120, 140):
        for k in range(24):
            ang = math.pi * 2 * k / 24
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
