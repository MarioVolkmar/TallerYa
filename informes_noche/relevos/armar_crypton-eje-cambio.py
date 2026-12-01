"""Arma motor/datos/crypton-eje-cambio.json (Crypton FI 115, fig. 15: eje de cambio y pedal). Sin hermana.
Parte de datos/crypton-eje-cambio.esqueleto.json; nunca de su propia salida. Arte propio: datos/crypton-eje-cambio-arte.js."""
import json, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-eje-cambio"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
tr = json.loads((M / "datos" / "crypton-transmision.json").read_text(encoding="utf-8"))
T_EC = "manual de taller Crypton FI 115, «Eje de cambio» (p. 4-56 a 4-60)"
T_EMB = "manual de taller Crypton FI 115, «Embrague» (p. 4-50 y 4-52)"
T_PRO = "manual del propietario Crypton FI (T115FL-5), «Pedal de cambio» (p. 4-5)"
CAT_P = "catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 15"
YA, YE = 230, 420

def com(i, tipo, p, anc, lab, vis="exp", **kw):
    p = dict(p); p.setdefault("eje", "horizontal")
    r = {"id": i, "n": i, "comun": tipo, "p": p, "anc": anc, "et": [lab[0] - anc[0], lab[1] - anc[1]], "vis": vis}; r.update(kw); return r
def art(i, fn, anc, lab, vis="arm"):
    return {"id": i, "n": i, "arte": fn, "anc": anc, "et": [lab[0] - anc[0], lab[1] - anc[1]], "vis": vis}

d["arte"] = L
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["piezas"] = [
    art("1", "arteEje", [420, YE], [420, YE + 44]),
    art("3", "arteGuiaCambio", [207, 182], [207, 150]),
    art("4", "arteTrinquete", [246, YA + 40], [262, YA + 76]),
    art("2", "arteGuia", [284, 190], [300, 160]),
    art("16", "arteBrazo", [136, 116], [168, 104]),
    art("7", "arteTope", [418, 290], [380, 300]),
    art("22", "arteSoporte", [466, 324], [470, 286]),
    art("23", "artePedal", [700, 470], [650, 500]),
    art("24", "arteFunda", [740, 534], [740, 580]),
    com("14", "arandela", {"r": 14, "ri": 7, "x": 156, "y": YA}, [156, YA + 12], [150, YA + 48]),
    com("13", "resorte", {"r": 9, "largo": 24, "vueltas": 5, "alambre": 2, "x": 168, "y": YA}, [180, YA - 8], [178, YA - 44]),
    com("15", "pasador", {"r": 4, "largo": 64, "x": 196, "y": 268}, [226, 268], [214, 306]),
    com("6", "pasador", {"r": 4, "largo": 20, "x": 296, "y": 280}, [304, 280], [318, 312]),
    com("10", "arandela", {"r": 16, "ri": 8, "x": 312, "y": YA, "copias": [[0, 0], [30, 0]]}, [312, YA - 14], [318, 180]),
    com("11", "rodamiento", {"r": 16, "ri": 8, "x": 327, "y": YA}, [328, YA + 14], [344, 286]),
    com("17", "tornillo", {"cabeza": 10, "d": 7, "largo": 46, "x": 74, "y": 152}, [96, 152], [92, 190]),
    com("18", "oring", {"r": 9, "g": 2.5, "x": 108, "y": 152}, [108, 146], [104, 120]),
    com("19", "tuerca", {"r": 11, "x": 48, "y": 152}, [48, 146], [50, 120]),
    com("12", "pasador", {"r": 3.5, "largo": 18, "eje": "vertical", "x": 190, "y": 284}, [190, 282], [150, 270]),
    com("9", "tornillo", {"cabeza": 9, "d": 6, "largo": 22, "eje": "vertical", "x": 246, "y": 470}, [246, 466], [206, 476]),
    com("5", "reten", {"r": 18, "ri": 9, "x": 600, "y": YE}, [600, YE - 14], [600, YE - 52]),
    com("8", "resorte", {"r": 7, "largo": 30, "vueltas": 5, "alambre": 2.2, "eje": "vertical", "x": 430, "y": 360}, [430, 360], [396, 372]),
    com("21", "arandela", {"r": 13, "ri": 7, "x": 500, "y": 324}, [500, 312], [500, 278]),
    com("20", "seguro", {"r": 13, "x": 522, "y": 324}, [522, 336], [528, 366]),
    com("25", "tornillo", {"cabeza": 9, "d": 7, "largo": 24, "eje": "vertical", "x": 682, "y": 452}, [682, 456], [640, 466]),
]
d["carcasas"] = []
d["ocultas"] = []
d["encuadreArmado"] = [10, 90, 760, 590]
d["comun"] = {"atras": [-0.4, -0.3]}
NOM = {"1": "Eje de cambio", "2": "Guía del trinquete", "3": "Guía de cambio", "4": "Soporte del trinquete", "5": "Sello del eje de cambio",
       "6": "Pasador de la guía", "7": "Palanca de tope", "8": "Resorte de la palanca de tope", "9": "Tope del resorte del eje",
       "10": "Arandelas del cojinete", "11": "Cojinete de empuje", "12": "Pasador del eje de cambio", "13": "Resorte de la guía de cambio",
       "14": "Arandela de la guía de cambio", "15": "Pasador de cambio", "16": "Brazo de desembrague", "17": "Tornillo de ajuste del desembrague",
       "18": "Anillo O del tornillo de ajuste", "19": "Contratuerca del tornillo de ajuste", "20": "Seguro de la palanca de tope",
       "21": "Arandela de la palanca de tope", "22": "Soporte de la palanca de tope", "23": "Pedal de cambio", "24": "Funda del pedal", "25": "Perno del pedal"}
d["nombres"] = dict(NOM)
d["ordenChips"] = ["25", "23", "24", "19", "18", "17", "16", "14", "13", "3", "15", "4", "6", "2", "10", "11", "20", "21", "22", "7", "8", "1", "12", "9", "5"]
d["pasos"] = [
    {"m": {"23": [60, 30], "24": [60, 30], "25": [60, 70]},
     "t": "<b>Pedal.</b> Marca la posición del [[23|pedal]] en el estriado, saca el [[25|perno]] y retíralo con su [[24|funda]]. Al armar: en la misma marca; apriete según el manual de servicio."},
    {"m": {"19": [-20, 40], "18": [0, -34], "17": [0, 40], "16": [40, -10]},
     "t": "<b>Desembrague (taller).</b> Con el aceite drenado, la tapa derecha y el embrague fuera (fig. 12), afloja la [[19|contratuerca]] y saca el [[17|tornillo de ajuste]], su [[18|anillo O]] y el [[16|brazo de desembrague]]. Al armar: anillo O nuevo y ajustar el desembrague."},
    {"m": {"14": [-60, 70], "13": [-50, 70], "3": [-40, 120], "15": [-40, 120], "4": [-20, 120], "6": [0, 120], "2": [0, 120]},
     "t": "<b>Guía de cambio.</b> Saca la [[14|arandela]], el [[13|resorte]], la [[3|guía de cambio]] con el [[15|pasador de cambio]], el [[4|soporte del trinquete]], el [[6|pasador]] y la [[2|guía]]. Al armar: trinquetes en su ventana."},
    {"m": {"10": [20, -60], "11": [-10, -110]},
     "t": "<b>Cojinete.</b> Retira las [[10|arandelas]] y el [[11|cojinete de empuje]] de la punta del tambor. Al armar: el cojinete entre sus dos arandelas, con aceite de motor."},
    {"m": {"20": [80, 0], "21": [64, 0], "22": [48, 0], "7": [30, 40], "8": [30, 60]},
     "t": "<b>Palanca de tope.</b> Saca el [[20|seguro]], la [[21|arandela]], el [[22|soporte]] y la [[7|palanca de tope]] con su [[8|resorte]]. Al armar: seguro nuevo, puntas del resorte en la palanca y en el saliente del cárter."},
    {"m": {"1": [-60, 90], "12": [-60, 90], "9": [0, 70], "5": [50, 0]},
     "t": "<b>Eje de cambio.</b> Saca el [[1|eje]] por el lado del embrague y luego el [[9|tope de su resorte]]; revisa el [[12|pasador]] y el [[5|sello]]. Al armar: punta del resorte en su tope; sello que gotea, nuevo."},
]
d["textoArmado"] = "Armado, visto desde arriba con el cárter abierto: el eje de cambio atraviesa el motor. A la izquierda, del lado del embrague, el brazo del eje sube hasta la guía de cambio y el trinquete, en la punta del tambor; junto a ellos el brazo de desembrague con su tornillo de ajuste y la palanca de tope. A la derecha, el sello y el pedal de punta y talón."
d["sujeta"] = {"25": ["23"], "23": ["24", "1"], "19": ["17"], "17": ["16"], "14": ["13"], "13": ["3"], "3": ["15", "4"], "4": ["6", "2"],
               "2": ["10", "11"], "20": ["21"], "21": ["22"], "22": ["7"], "7": ["8"], "1": ["12", "9", "5"]}
d["v2"] = {"inicio": "Piezas del eje de cambio", "con3d": [], "toqueExtra": [],
           "grupos": [
               {"id": "pedal", "nombre": "Pedal de cambio", "corto": "Pedal", "piezas": ["23", "24"],
                "torn": [{"nombre": "Perno del pedal", "corto": "Perno", "ids": ["25"], "cant": 1}], "pasos": [0], "marca": [756, 420]},
               {"id": "desembrague", "nombre": "Brazo y tornillo de desembrague", "corto": "Desembrague", "piezas": ["16", "17"],
                "torn": [{"nombre": "Anillo O y contratuerca", "corto": "Anillo y tuerca", "ids": ["18", "19"], "cant": 2, "marca": [26, 186]}], "pasos": [1], "marca": [40, 250]},
               {"id": "guia", "nombre": "Guía de cambio", "corto": "Guía", "piezas": ["3", "15", "13"],
                "torn": [{"nombre": "Arandela de la guía", "corto": "Arandela", "ids": ["14"], "cant": 1}], "pasos": [2], "marca": [236, 120]},
               {"id": "trinquete", "nombre": "Trinquete y cojinete", "corto": "Trinquete", "piezas": ["4", "2", "11"],
                "torn": [{"nombre": "Arandelas y pasador", "corto": "Arandelas", "ids": ["10", "6"], "cant": 3}], "pasos": [2, 3], "marca": [300, 330]},
               {"id": "tope", "nombre": "Palanca de tope", "corto": "Tope", "piezas": ["7", "8", "22"],
                "torn": [{"nombre": "Seguro y arandela", "corto": "Seguro", "ids": ["20", "21"], "cant": 2}], "pasos": [4], "marca": [560, 300]},
               {"id": "eje", "nombre": "Eje de cambio y sello", "corto": "Eje", "piezas": ["1", "5", "9"],
                "torn": [{"nombre": "Pasador del eje", "corto": "Pasador", "ids": ["12"], "cant": 1}], "pasos": [5], "marca": [330, 470]},
           ]}

OKC = lambda n: [["ok", f"Nombre, código y cantidad: {CAT_P}, ref. {n}."]]
AP = {"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}
def F(n, *v, cert=None, **cd):
    b = e["fichas"][n]; c = dict(AP); c.update(cd)
    f = {"nombre": NOM[n], "cat": b["cat"], "codigo": b["codigo"], "certeza": OKC(n) + (cert or [])}
    f.update(zip(("que", "sirve", "sintomas", "fallas", "decision", "porque", "dif", "cuando", "arrastra", "conecta"), v))
    f["certezaDe"] = c
    return f
CORD = ["ok", f"Orden de desarme: embrague, perno y pedal, arandela, resorte, guía de cambio, pasador de cambio, soporte del trinquete, pasador, guía, arandelas, cojinete, palanca de tope con su resorte y eje de cambio: {T_EC}, p. 4-56 a 4-59."]
CEJE = ["ok", f"Eje y palanca del cambio con dobleces, daños o desgaste → nuevos; resortes dañados o gastados → nuevos: {T_EC}, p. 4-59."]
CGUI = ["ok", f"Guía de cambio, soporte del trinquete y guía con dobleces o daños → nuevos; resorte de la guía de cambio dañado o gastado → nuevo: {T_EC}, p. 4-60."]
CTOP = ["ok", f"Palanca de tope doblada o dañada, o rodillo que gira áspero → nueva; resorte dañado o gastado → nuevo; al armar, puntas del resorte en la palanca y en el saliente del cárter: {T_EC}, p. 4-59 y 4-60."]
CSEL = ["ok", f"Sello de aceite dañado o gastado → nuevo: {T_EC}, p. 4-60."]
CTRS = ["ok", f"Al armar, la punta del resorte del eje en su tope: {T_EC}, p. 4-60."]
CDES = ["ok", f"Brazo de desembrague y tornillo de ajuste de la liberación del embrague con daños o desgaste → nuevos; tras armar el embrague, ajustar el sistema de desembrague (cap. 3): {T_EMB}."]
CPED = ["ok", f"Pedal al lado izquierdo; con la punta se sube de marcha y con el talón se baja; caja de 4 marchas: {T_PRO}."]
G_E = "Revísalo cuando saques el embrague."
fi = {}
fi["1"] = F("1", "La barra de acero que atraviesa el motor: en una punta lleva el estriado del [[23|pedal]] y en la otra el brazo que mueve la [[3|guía de cambio]], con su resorte de regreso.",
    "Lleva el movimiento de tu pie hasta el tambor del cambio y, al soltar, su resorte devuelve el pedal al centro.",
    ["Pedal que no regresa.", "Pedal flojo o con juego.", "Cambios que no entran."],
    [["maluso", "Un golpe en el pedal (caída) dobla el eje."], ["desgaste", "Con los años se vence el resorte de regreso."]],
    "cambia", "Doblado, dañado o gastado, va nuevo, igual que su resorte (manual de taller); no se endereza.", "taller", G_E,
    ["Eje doblado → roza en el cárter → el pedal queda abajo y no entra el siguiente cambio."], ["23", "3", "9", "5"], cert=[CEJE, CORD, CTRS], porque="ok")
fi["2"] = F("2", "La placa curva que va sobre el [[4|soporte del trinquete]], contra la punta del tambor.",
    "Abre y cierra los trinquetes en el momento justo para que empujen el segmento un solo paso.",
    ["Se salta marchas.", "Cambios que no entran."], [["desgaste", "Se gasta donde rozan los trinquetes."]],
    "cambia", "Doblada o dañada, va nueva (manual de taller).", "taller", G_E,
    ["Guía gastada → el trinquete empuja de más → se salta una marcha."], ["4", "3", "6"], cert=[CGUI, CORD], porque="ok")
fi["3"] = F("3", "La placa con una ventana por donde trabajan los trinquetes; la mueve el brazo del [[1|eje de cambio]].",
    "Al pisar el pedal se corre y arrastra el [[4|soporte del trinquete]] para que gire el tambor.",
    ["Cambios duros o que no entran.", "Pedal que no regresa."], [["desgaste", "Con aceite viejo se gasta la ventana."], ["maluso", "Cambios a la brava la doblan."]],
    "cambia", "Doblada o dañada, va nueva; su [[13|resorte]] gastado, también (manual de taller).", "taller", G_E,
    ["Guía doblada → el trinquete no engancha → no entra la marcha."], ["1", "4", "13", "15"], cert=[CGUI, CORD], porque="ok")
fi["4"] = F("4", "El disco que va en la punta del tambor con los dos trinquetes (uñas) que muerden el segmento.",
    "Cada vez que pisas, sus trinquetes empujan el tambor un paso, hacia arriba o hacia abajo.",
    ["Se salta marchas.", "Pedal que baja sin cambiar."], [["desgaste", "Se redondean las uñas de los trinquetes."]],
    "cambia", "Doblado o dañado, va nuevo (manual de taller).", "taller", G_E,
    ["Trinquete redondeado → resbala en el segmento → el pedal baja y la marcha no cambia."], ["3", "2", "15"], cert=[CGUI, CORD], porque="ok")
fi["5"] = F("5", "El sello de caucho del cárter por donde sale el [[1|eje de cambio]] hacia el pedal, del lado izquierdo.",
    "Deja girar el eje sin que se salga el aceite del motor.",
    ["Goteo de aceite detrás del pedal.", "Mancha de aceite en el piso, lado izquierdo."], [["desgaste", "El caucho se endurece con los años."], ["maluso", "Un eje doblado lo rompe."]],
    "cambia", "Dañado o gastado, va nuevo (manual de taller); si gotea, revisa también que el eje no esté doblado.", "taller",
    "Revísalo cuando veas aceite detrás del pedal.", ["Sello gastado → se sale el aceite → baja el nivel y sufre el motor."], ["1"], cert=[CSEL], porque="ok")
fi["6"] = F("6", "El pasador corto que ubica la [[2|guía del trinquete]] en su sitio.", "Mantiene la guía quieta y en la posición justa.",
    ["Cambios descuadrados."], [["maluso", "Se pierde al desarmar."]],
    "reutiliza", "Sano se vuelve a poner; si se pierde, nuevo.", "taller", G_E, ["Pasador perdido → la guía se corre → los cambios se descuadran."], ["2", "4"], cert=[CORD])
fi["7"] = F("7", "La palanca con un rodillo en la punta que se apoya en el segmento del tambor; gira en su [[22|soporte]] empujada por un [[8|resorte]].",
    "Cae en el hueco de cada marcha y deja quieto el tambor, para que el cambio no se mueva solo.",
    ["La moto se sale de cambio.", "Cambios sin el «clic» de siempre.", "Se salta marchas."],
    [["desgaste", "El rodillo se pone áspero."], ["maluso", "Golpes de cambio la doblan."]],
    "cambia", "Doblada, dañada o con el rodillo áspero, va nueva (manual, p. 4-60).", "taller", G_E,
    ["Tope sin fuerza → el tambor queda entre dos marchas → se sale el cambio."], ["8", "22", "4"], cert=[CTOP, CORD], porque="ok")
fi["8"] = F("8", "El resorte que aprieta la [[7|palanca de tope]] contra el segmento; una punta va en la palanca y la otra en un saliente del cárter.",
    "Le da la fuerza para que el tope sostenga cada marcha.",
    ["Cambios flojos, sin «clic».", "Se sale de cambio."], [["desgaste", "Pierde fuerza con los años."]],
    "cambia", "Dañado o gastado, va nuevo (manual, p. 4-60).", "taller", G_E,
    ["Resorte vencido → el tope no sostiene → la marcha se suelta."], ["7"], cert=[CTOP], porque="ok")
fi["9"] = F("9", "El tope fijo en el cárter donde se apoya la punta del resorte del [[1|eje de cambio]].",
    "Da el punto de apoyo para que el resorte devuelva el pedal al centro.",
    ["Pedal que no regresa o queda flojo."], [["maluso", "Se olvida enganchar el resorte al armar."], ["desgaste", "Se afloja con la vibración."]],
    "reutiliza", "Firme y sano se vuelve a poner; flojo, apriétalo según el manual de servicio.", "taller", G_E,
    ["Resorte fuera de su tope → el eje no regresa → el pedal queda abajo."], ["1"], cert=[CTRS])
fi["10"] = F("10", "Las dos arandelas planas que van a cada lado del [[11|cojinete de empuje]].", "Dan una cara lisa y dura para que el cojinete ruede.",
    ["Ruido en el lado del embrague."], [["desgaste", "Se marcan con los años."]],
    "reutiliza", "Lisas y sin marcas se vuelven a poner; marcadas, nuevas con el cojinete.", "taller", G_E, ["Arandela marcada → el cojinete se traba → el mecanismo se pone duro."], ["11"], cert=[CORD])
fi["11"] = F("11", "El cojinete plano de agujas que va entre sus dos [[10|arandelas]], en la punta del tambor.", "Deja que el mecanismo del cambio gire suave aunque lo empujen de lado.",
    ["Cambios duros.", "Ruido en el lado del embrague."], [["desgaste", "Con aceite viejo se pican las agujas."]],
    "cambia", "Con agujas picadas, flojas o que giran áspero, va nuevo junto con sus arandelas.", "taller", G_E,
    ["Cojinete picado → el mecanismo frena → los cambios se ponen duros."], ["10", "2"], cert=[CORD])
fi["12"] = F("12", "El pasador corto del brazo del [[1|eje de cambio]].", "Ubica el brazo y su resorte en la posición justa sobre el eje.",
    ["Pedal con juego.", "Cambios descuadrados."], [["maluso", "Se pierde al desarmar."]],
    "reutiliza", "Sano se vuelve a poner; si se pierde, nuevo.", "taller", G_E, ["Pasador perdido → el brazo queda corrido → el cambio no completa el paso."], ["1"], cert=[CORD])
fi["13"] = F("13", "El resorte pequeño que va entre la [[14|arandela]] y la [[3|guía de cambio]].", "Aprieta la guía contra el trinquete para que trabaje sin juego.",
    ["Cambios imprecisos.", "Se salta marchas."], [["desgaste", "Pierde fuerza con los años."]],
    "cambia", "Dañado o gastado, va nuevo (manual, p. 4-60).", "taller", G_E, ["Resorte vencido → la guía baila → el trinquete empuja mal."], ["3", "14"], cert=[CGUI, CORD], porque="ok")
fi["14"] = F("14", "La arandela plana de afuera, sobre el [[13|resorte de la guía de cambio]].", "Le da apoyo al resorte.",
    ["Ninguno propio: se nota en el resorte."], [["maluso", "Se pierde al desarmar."]],
    "reutiliza", "Sana se vuelve a poner.", "taller", G_E, ["Arandela perdida → el resorte no apoya → la guía queda floja."], ["13"], cert=[CORD])
fi["15"] = F("15", "El pasador largo que une la [[3|guía de cambio]] con el [[4|soporte del trinquete]].", "Hace que la guía arrastre el trinquete cuando pisas.",
    ["Cambios que no entran."], [["desgaste", "Se marca donde roza."]],
    "reutiliza", "Recto y sin marcas se vuelve a poner; gastado, nuevo.", "taller", G_E, ["Pasador gastado → la guía no arrastra el trinquete → la marcha no entra."], ["3", "4"], cert=[CORD])
fi["16"] = F("16", "La palanca del lado derecho que empuja el embrague cuando pisas el pedal.",
    "Suelta el embrague mientras cambias, para que la marcha entre sin manigueta (el embrague es centrífugo).",
    ["Cambios que entran con golpe.", "La moto se arrastra o se apaga al cambiar."], [["desgaste", "Se gasta donde empuja."]],
    "cambia", "Dañado o gastado, va nuevo (manual de taller).", "taller", G_E,
    ["Brazo gastado → el embrague no se suelta del todo → cambios con golpe."], ["17", "1"], cert=[CDES], porque="ok", sirve="ok")
fi["17"] = F("17", "El tornillo con su [[19|contratuerca]] en la tapa derecha que gradúa cuánto empuja el [[16|brazo de desembrague]].",
    "Con él se ajusta el desembrague: muy apretado, el embrague patina; muy flojo, los cambios entran con golpe.",
    ["Embrague que patina.", "Cambios con golpe o que arrastran."], [["maluso", "Moverlo sin el procedimiento descuadra el desembrague."], ["desgaste", "Se gasta la punta."]],
    "reutiliza", "Sano se vuelve a poner y se ajusta según el manual de taller (cap. 3); gastado, nuevo.", "taller", G_E,
    ["Tornillo muy apretado → el embrague queda medio suelto → patina y se quema."], ["16", "18", "19"], cert=[CDES], porque="ok")
fi["18"] = F("18", "El anillo de caucho del [[17|tornillo de ajuste]].", "Sella el tornillo para que no salga aceite por la tapa.",
    ["Goteo de aceite en el tornillo de la tapa derecha."], [["desgaste", "Se endurece con los años."]],
    "cambia", "Cada vez que se saque el tornillo, va nuevo.", "taller", G_E, ["Anillo duro → gotea aceite → baja el nivel."], ["17"], cert=[CORD])
fi["19"] = F("19", "La tuerca con pestaña que traba el [[17|tornillo de ajuste]].", "Deja el ajuste fijo para que no se corra con la vibración.",
    ["Desembrague que se desajusta solo."], [["maluso", "Se olvida apretarla tras ajustar."]],
    "reutiliza", "Con la rosca sana se vuelve a poner; apriete según el manual de servicio.", "taller", G_E, ["Tuerca floja → el tornillo gira → el embrague patina o arrastra."], ["17"], cert=[CORD])
fi["20"] = F("20", "El anillo elástico que sujeta la [[21|arandela]] y el [[22|soporte de la palanca de tope]].", "Evita que la palanca se salga de su soporte.",
    ["Cambios que se salen."], [["maluso", "Se abre al sacarlo."]],
    "cambia", "Al desarmar, va nuevo.", "taller", G_E, ["Seguro abierto → la palanca se sale → el tambor queda suelto."], ["21", "22"], cert=[CTOP])
fi["21"] = F("21", "La arandela plana entre el [[20|seguro]] y el [[22|soporte]].", "Da apoyo al seguro.",
    ["Ninguno propio."], [["maluso", "Se pierde al desarmar."]],
    "reutiliza", "Sana se vuelve a poner.", "taller", G_E, ["Arandela perdida → el seguro no apoya → la palanca baila."], ["20", "22"], cert=[CTOP])
fi["22"] = F("22", "El buje corto sobre el que gira la [[7|palanca de tope]].", "Deja girar la palanca suave y en su sitio.",
    ["Cambios sin «clic».", "Tope que se traba."], [["desgaste", "Se ovala con los años."]],
    "cambia", "Ovalado o con juego, va nuevo con la palanca.", "taller", G_E, ["Soporte ovalado → la palanca se ladea → el tope no cae en su hueco."], ["7", "20"], cert=[CTOP])
fi["23"] = F("23", "El pedal de punta y talón del lado izquierdo, apretado al estriado del [[1|eje de cambio]] con un [[25|perno]].",
    "Con la punta subes de marcha y con el talón bajas; la caja tiene 4 marchas.",
    ["Pedal flojo o que baja de lado.", "Pedal doblado que roza el motor."], [["maluso", "Caídas o subir el pie al pedal lo doblan."], ["desgaste", "Perno flojo gasta el estriado."]],
    "reutiliza", "Derecho y con el estriado sano se vuelve a poner en su marca; doblado, nuevo.", "casa",
    "Revísalo si sientes juego o tras una caída.", ["Perno flojo → el pedal baila en el estriado → se gasta y se suelta."], ["1", "24", "25"], cert=[CPED], sirve="ok")
fi["24"] = F("24", "El caucho estriado en la punta del [[23|pedal]].", "Agarra el zapato para que no resbale al subir de marcha.",
    ["Pie que resbala del pedal.", "Caucho roto o suelto."], [["desgaste", "El sol y el uso lo rompen."]],
    "cambia", "Roto o liso, va nuevo.", "casa", "Revísalo cuando lo veas roto.", ["Caucho liso → el pie resbala → cambio a medias."], ["23"])
fi["25"] = F("25", "El perno que aprieta el [[23|pedal]] al estriado del eje.", "Mantiene el pedal firme sobre el eje.",
    ["Pedal flojo."], [["desgaste", "Se afloja con la vibración."]],
    "reutiliza", "Con la rosca sana se vuelve a poner; apriete según el manual de servicio.", "casa",
    "Revísalo si sientes el pedal flojo.", ["Perno flojo → el pedal baila → se gasta el estriado."], ["23", "1"], cert=[CORD])
d["fichas"] = fi

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · En reposo.</b> El resorte del [[1|eje de cambio]] tiene el [[23|pedal]] en el centro y la [[7|palanca de tope]] sostiene el tambor en neutro.",
     "s": {"a": 0, "k": 0, "m": "neutro", "n1": "Pedal al centro;", "n2": "el tope sostiene el neutro."}},
    {"t": "<b>2 · Pisas la punta.</b> El eje gira y el [[16|brazo de desembrague]] suelta el embrague. A la vez la [[3|guía de cambio]] corre el [[4|trinquete]], que empuja el segmento.",
     "s": {"a": 16, "k": 0.5, "alza": True, "emp": True, "emb": "suelto", "m": "cambiando", "n1": "El trinquete empuja el segmento;", "n2": "el tope se levanta."}},
    {"t": "<b>3 · Entra la 1.ª.</b> El segmento gira un paso y la [[7|palanca de tope]] cae en el hueco siguiente: el tambor queda quieto en la nueva marcha.",
     "s": {"a": 16, "k": 1, "emb": "suelto", "m": "1.ª", "n1": "El tope cae en su hueco:", "n2": "1.ª trabada."}},
    {"t": "<b>4 · Sueltas el pedal.</b> El resorte devuelve el eje y el pedal al centro; el trinquete vuelve sin mover el tambor y el embrague pega otra vez.",
     "s": {"a": 0, "k": 1, "m": "1.ª", "n1": "El pedal vuelve al centro;", "n2": "la marcha se queda."}},
    {"t": "<b>5 · El pedal no regresa.</b> Con el resorte del eje vencido o el eje doblado por una caída, el pedal se queda abajo y el siguiente cambio no entra (taller).",
     "s": {"a": 9, "k": 1, "emb": "a medias", "m": "1.ª (no sube)", "n1": "El pedal se queda abajo:", "n2": "no entra la 2.ª."}},
]}
d["cadenas"] = [
    {"t": "Caída sobre el lado izquierdo", "p": [["23", "El pedal se dobla y le pega al eje."], ["1", "El eje se dobla y roza en el cárter."], ["5", "El sello se rompe y gotea aceite."]]},
    {"t": "Contratuerca floja", "p": [["19", "La vibración afloja la contratuerca."], ["17", "El tornillo gira y se corre el ajuste."], ["16", "El brazo empuja de más: el embrague queda medio suelto, patina en las subidas y se quema."]]},
    {"t": "Aceite vencido", "p": [["3", "Con aceite vencido se gasta la ventana de la guía de cambio."], ["4", "El trinquete engancha a medias y se redondean sus uñas."], ["7", "El tambor queda entre dos marchas y el tope no lo sostiene: se sale el cambio."]]},
]
c0 = dict(tr["cuando"][0])
c0["que"] = "Aceite del motor (también lubrica el mecanismo del cambio)"
d["cuando"] = [c0]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 15",
               "titulo": "Eje de cambio y pedal",
               "aviso": "Pedal, eje de cambio, guía y trinquete, palanca de tope y desembrague. El tambor va en la fig. 14 y el embrague en la fig. 12."}
d["visor"] = {"titulo": "Eje de cambio y pedal", "sub": "Fig. 15 · 25 piezas · dibujo TallerYa"}
d["textos"] = {"pestanasAria": "Qué ver del eje de cambio",
    "laminaAria": "Dibujo del eje de cambio de la Crypton FI 115 visto desde arriba con el cárter abierto: el eje atraviesa el motor; a la izquierda la guía de cambio, el trinquete, el brazo de desembrague y la palanca de tope; a la derecha el sello y el pedal. Cada grupo abre sus piezas.",
    "introFunciona": "Cómo tu pie cambia la marcha: el eje gira, el trinquete empuja el tambor un paso y el tope lo deja quieto; de paso, el brazo suelta el embrague.",
    "introCadenas": "Una caída o un ajuste mal hecho no fallan solos: terminan en pedales que no regresan o embragues que patinan.",
    "introCuando": "El eje de cambio no tiene revisión por km: se cuida con el aceite del motor a tiempo y revisando el pedal tras una caída."}
d["pie"] = "TallerYa · piloto de esquema v2 · 30-nov-2026 · solo local"
d["sistema"] = "Cambio"
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos: {CAT_P}.",
               f"Orden de desarme, revisión del eje, la palanca del cambio, los resortes, la guía de cambio, el soporte del trinquete, la guía, la palanca de tope y el sello; puntas de los resortes al armar: {T_EC}.",
               f"Brazo de desembrague y tornillo de ajuste de la liberación del embrague; ajuste del desembrague tras armar: {T_EMB}.",
               f"Pedal al lado izquierdo, punta para subir y talón para bajar, 4 marchas: {T_PRO}.",
               "Aceite a los 1.000 km y cada 2.000: manual del propietario Crypton FI (T115FL-5), cuadro, fila 20."],
    "aproximado": ["Dibujo: vista desde arriba con el eje atravesado, sin escala; forma de las guías, del trinquete y del pedal de un cambio Yamaha de 4 marchas.",
                   "Orden de desarme: el manual trae dos; la lámina sigue la tabla (p. 4-56/4-57), que saca la palanca de tope antes que el eje; los pasos escritos (p. 4-58/4-59) sacan el eje primero. Los dos sirven.",
                   "Dónde va cada pasador (ref. 6 en la guía y ref. 12 en el brazo del eje) y el soporte de la palanca de tope: deducido del plano y del orden del manual.",
                   "«Cómo funciona»: el segmento con 5 lóbulos y un paso de 72° es un esquema.",
                   "Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller."],
    "lista": [CAT_P + ".", T_EC + ".", T_EMB + ".", T_PRO + "."]}
d["pendientes"] = [
    "Torques: el de 23 N·m se asignó al perno del pedal siguiendo su línea en el dibujo del manual (p. 4-56); tope del resorte y contratuerca quedan «según el manual de servicio».",
    "Ajuste del desembrague (manual de taller, cap. 3): la copia disponible empieza en la p. 4-18; falta el procedimiento.",
    "La fig. 14 llama «palanca de tope» a su ref. 7, que el catálogo lista como SHIFT LEVER ASSY; la palanca de tope del catálogo es la ref. 7 de esta figura: revisar la fig. 14.",
    "Catálogo: 9 min (meta 1,5) por leer el manual traducido a máquina para ubicar el desembrague.",
    "Sin 3D: las piezas se entienden en el dibujo."]
(M / "datos" / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
if (M / "datos" / f"{L}.hallazgos.json").exists():
    subprocess.run([PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L], cwd=M)
subprocess.run([PY, str(M / "separar_numeros.py"), f"datos/{L}.json", "--escribir"], cwd=M)
print("escrito", L)
