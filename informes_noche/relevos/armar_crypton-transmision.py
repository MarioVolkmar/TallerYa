"""Arma motor/datos/crypton-transmision.json (Crypton FI 115, fig. 13: transmisión de 4 marchas). Sin hermana.
Parte de datos/crypton-transmision.esqueleto.json; nunca de su propia salida. Arte propio: datos/crypton-transmision-arte.js."""
import json, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-transmision"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
T_TR = "manual de taller Crypton FI 115, «Transmisión» (p. 4-67 a 4-71)"
CAT_P = "catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 13"
YD, YM = 250, 390

def com(i, tipo, p, anc, lab, vis="arm"):
    p = dict(p); p.setdefault("eje", "horizontal")
    return {"id": i, "n": i, "comun": tipo, "p": p, "anc": anc, "et": [lab[0] - anc[0], lab[1] - anc[1]], "vis": vis}
def art(i, fn, anc, lab, vis="arm"):
    return {"id": i, "n": i, "arte": fn, "anc": anc, "et": [lab[0] - anc[0], lab[1] - anc[1]], "vis": vis}

d["arte"] = L
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["piezas"] = [
    art("13", "arteEjeTrac", [450, 190], [450, 140]),
    art("1", "arteEjePrim", [200, 400], [200, 470]),
    art("18", "arteEng18", [200, 170], [234, 136]),
    art("16", "arteEng16", [280, 200], [272, 184]),
    art("17", "arteEng17", [370, 190], [372, 162]),
    art("3", "arteEng3", [280, 430], [262, 482]),
    art("2", "arteEng2", [370, 430], [372, 458]),
    art("6", "arteEng6", [450, 425], [440, 488]),
    art("22", "arteCoj22", [140, 232], [66, 132]),
    art("23", "arteCoj23", [562, 232], [560, 178]),
    art("9", "arteCoj9", [108, 410], [112, 458]),
    art("10", "arteCoj10", [524, 405], [552, 440]),
    art("11", "artePlaca11", [91, 420], [58, 452]),
    art("19", "arteCollar19", [176, 240], [192, 90]),
    art("25", "arteCorona25", [626, 215], [642, 162]),
    art("26", "arteSoporte26", [641, 268], [680, 300]),
    com("20", "arandela", {"r": 18, "ri": 12, "e": 3, "x": 162, "y": YD}, [163, 262], [150, 132]),
    com("21", "seguro", {"r": 15, "x": 155, "y": YD}, [155, 250], [108, 90]),
    com("15", "seguro", {"r": 16, "x": 306, "y": YD}, [306, 250], [295, 100]),
    com("14", "arandela", {"r": 20, "ri": 12, "e": 3, "x": 316, "y": YD}, [317, 262], [330, 130]),
    com("24", "reten", {"r": 24, "ri": 12, "ancho": 6, "x": 588, "y": YD}, [590, 250], [604, 204]),
    com("27", "tornillo", {"cabeza": 9, "d": 7, "largo": 20, "abajo": True, "x": 666, "y": YD}, [664, 250], [712, 250]),
    com("4", "arandela", {"r": 20, "ri": 11, "e": 3, "x": 310, "y": YM}, [311, 402], [300, 452]),
    com("5", "seguro", {"r": 16, "x": 322, "y": YM}, [322, 380], [330, 488]),
    com("7", "arandela", {"r": 18, "ri": 10, "e": 3, "x": 476, "y": YM}, [477, 402], [478, 452]),
    com("8", "seguro", {"r": 15, "x": 488, "y": YM}, [488, 380], [512, 488]),
    com("12", "tornillo", {"cabeza": 7, "d": 6, "largo": 14, "x": 80, "y": YM - 30, "copias": [[0, 0], [-60, 0]]}, [80, 360], [46, 340]),
]
d["carcasas"] = []
d["ocultas"] = []
d["encuadreArmado"] = [10, 60, 770, 599]
d["comun"] = {"atras": [-0.4, -0.3]}
NOM = {"1": "Eje primario", "2": "Piñón de 3.ª", "3": "Piñón de 4.ª", "4": "Arandela del piñón de 4.ª", "5": "Seguro del piñón de 4.ª",
       "6": "Piñón de 2.ª", "7": "Arandela del piñón de 2.ª", "8": "Seguro del piñón de 2.ª", "9": "Cojinete del primario (lado del embrague)",
       "10": "Cojinete del primario (lado de la cadena)", "11": "Placa del cojinete", "12": "Pernos de la placa", "13": "Eje secundario",
       "14": "Arandela de la rueda de 3.ª", "15": "Seguro de la rueda de 3.ª", "16": "Rueda de 4.ª", "17": "Rueda de 3.ª", "18": "Rueda de 1.ª",
       "19": "Collar de la rueda de 1.ª", "20": "Arandela de la rueda de 1.ª", "21": "Seguro de la rueda de 1.ª",
       "22": "Cojinete del secundario (lado del embrague)", "23": "Cojinete del secundario (lado de la cadena)", "24": "Retén del eje secundario",
       "25": "Piñón de salida", "26": "Soporte del piñón de salida", "27": "Tornillo del soporte"}
d["nombres"] = dict(NOM)
d["ordenChips"] = ["27", "26", "25", "12", "11", "13", "22", "21", "20", "19", "18", "16", "15", "14", "17", "23", "24",
                   "1", "10", "8", "7", "6", "2", "5", "4", "3", "9"]
d["pasos"] = [
    {"m": {"27": [120, 0], "26": [96, 0], "25": [70, 0]},
     "t": "<b>Piñón de salida.</b> Quita el pedal de cambios y la tapa del piñón y afloja la cadena. Saca el [[27|tornillo]], gira el [[26|soporte]] y saca el [[25|piñón]] con la cadena. Al armar: tornillo a 10 N·m."},
    {"m": {"12": [-50, 0], "11": [-40, 0]},
     "t": "<b>Ejes fuera (taller).</b> Cárter separado (fig. 8), sin horquillas ni tambor (fig. 14). Saca los dos ejes juntos; [[11|placa]] y [[12|pernos]] salen solo para cambiar el [[9|cojinete]]. Al armar: pernos a 7 N·m con traba roscas."},
    {"m": {"22": [-110, -150], "21": [-95, -150], "20": [-80, -150], "19": [-65, -150], "18": [-50, -150], "16": [-20, -150],
           "15": [10, -150], "14": [20, -150], "17": [40, -150], "23": [60, -60], "24": [90, -60], "13": [0, -110]}, 
     "t": "<b>Eje secundario (taller).</b> Saca el [[22|cojinete]], el [[21|seguro]], la [[20|arandela]], el [[19|collar]] y las ruedas de [[18|1.ª]] y [[16|4.ª]]; luego [[15|seguro]], [[14|arandela]] y rueda de [[17|3.ª]]. Al armar: seguros nuevos."},
    {"m": {"10": [110, 150], "8": [95, 150], "7": [80, 150], "6": [60, 150], "2": [30, 150], "5": [10, 150], "4": [0, 150], "3": [-20, 150], "9": [-60, 80], "1": [0, 110]},
     "t": "<b>Eje primario (taller).</b> Saca [[10|cojinete]], [[8|seguro]], [[7|arandela]] y piñones de [[6|2.ª]] y [[2|3.ª]]; luego [[5|seguro]], [[4|arandela]] y piñón de [[3|4.ª]]. Al armar: engranajes con aceite de disulfuro de molibdeno, seguros nuevos."},
]
d["textoArmado"] = "Armado, la caja vista de lado con el cárter abierto: arriba el eje secundario con sus ruedas, abajo el primario con sus piñones; cada piñón engrana con la rueda de encima. A la izquierda va el embrague y a la derecha el piñón de salida de la cadena."
d["sujeta"] = {"27": ["26"], "26": ["25"], "12": ["11"], "11": ["9"], "22": ["21"], "21": ["20"], "20": ["19"], "19": ["18"], "18": ["16"],
               "16": ["15"], "15": ["14"], "14": ["17"], "10": ["8"], "8": ["7"], "7": ["6"], "6": ["2"], "2": ["5"], "5": ["4"], "4": ["3"]}
TS = lambda ids: [{"nombre": "Arandelas y seguros", "corto": "Seguros", "ids": ids, "cant": 4}]
d["v2"] = {"inicio": "Piezas de la transmisión", "con3d": [], "toqueExtra": [],
           "grupos": [
               {"id": "salida", "nombre": "Piñón de salida", "corto": "Piñón de salida", "piezas": ["25", "26"],
                "torn": [{"nombre": "Tornillo del soporte", "corto": "Tornillo", "ids": ["27"], "cant": 1}], "pasos": [0], "marca": [690, 360]},
               {"id": "secundario", "nombre": "Eje secundario y ruedas", "corto": "Secundario", "piezas": ["13", "18", "16", "17", "19", "22", "23", "24"],
                "torn": TS(["14", "15", "20", "21"]), "pasos": [2], "marca": [470, 96]},
               {"id": "primario", "nombre": "Eje primario y piñones", "corto": "Primario", "piezas": ["1", "3", "2", "6", "9", "10", "11"],
                "torn": TS(["4", "5", "7", "8"]) + [{"nombre": "Pernos de la placa", "corto": "Pernos", "ids": ["12"], "cant": 2}],
                "pasos": [1, 3], "marca": [600, 470]},
           ]}

OKC = lambda n: [["ok", f"Nombre, código y cantidad: {CAT_P}, ref. {n}."]]
AP = {"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}
def F(n, *v, cert=None, **cd):
    b = e["fichas"][n]; c = dict(AP); c.update(cd)
    f = {"nombre": NOM[n], "cat": b["cat"], "codigo": b["codigo"], "certeza": OKC(n) + (cert or [])}
    f.update(zip(("que", "sirve", "sintomas", "fallas", "decision", "porque", "dif", "cuando", "arrastra", "conecta"), v))
    f["certezaDe"] = c
    return f
CENG = ["ok", f"Engranajes con picaduras, decoloración azul o desgaste → nuevos; revisar cómo engrana cada piñón con su rueda; engranajes con aceite de disulfuro de molibdeno al armar: {T_TR}."]
CEJE = ["ok", f"Descentramiento de los ejes primario y secundario: límite 0,08 mm, medido con reloj comparador; fuera → eje nuevo: {T_TR}."]
CSEG = ["ok", f"Seguros nuevos al armar; doblados, dañados o flojos → nuevos: {T_TR}."]
CCOJ = ["ok", f"Cojinetes con movimiento brusco → nuevos; cojinetes con aceite de motor: {T_TR}."]
CPLA = ["ok", f"Pernos de la placa a 7 N·m con traba roscas: {T_TR}, p. 4-67."]
CSAL = ["ok", f"Tornillo del soporte del piñón a 10 N·m; retén con grasa de litio: {T_TR}, p. 4-67."]
CNEU = ["ok", f"Antes de cerrar el cárter, la caja en neutro y los engranajes girando libres: {T_TR}, p. 4-71."]
G_T = "Revísalo cuando se abra el cárter."
fi = {}
def eng(n, que, sirve, extra_sint, conecta, perros=False):
    sint = ["La moto se sale de cambio" if perros else "Zumbido o chillido en una sola marcha", "Ruido de dientes en la caja"] + extra_sint
    fallas = [["desgaste", "Con aceite viejo o poco aceite se pican los dientes."], ["maluso", "Cambiar acelerado o de un pisotón golpea los dientes laterales."]] if perros \
        else [["desgaste", "Con aceite viejo o poco aceite se pican los dientes."]]
    porque = "Con picaduras, dientes desportillados, decoloración azul o desgaste, va nuevo (manual, p. 4-70)" + \
             (". Si los dientes laterales están redondeados, también: por eso se sale el cambio." if perros else ". Revisa también la rueda o el piñón con que engrana.")
    return F(n, que, sirve, sint, fallas, "cambia", porque, "taller", G_T,
             [("Dientes laterales redondeados → la marcha se suelta bajo carga → se gasta la rueda vecina." if perros
               else "Diente picado → zumbido en esa marcha → limaduras en el aceite.")], conecta, cert=[CENG], porque="ok")
fi["1"] = F("1", "El eje de abajo, el que recibe el giro del embrague. Trae el piñón de 1.ª hecho en el mismo eje y lleva los demás piñones.",
    "Lleva el giro del motor a los piñones de 2.ª, 3.ª y 4.ª, que siempre están engranados con sus ruedas del eje de arriba.",
    ["Ruido de la caja en todas las marchas.", "Vibración que crece con las vueltas."],
    [["desgaste", "Con aceite viejo se gastan las estrías y el piñón de 1.ª."], ["maluso", "Golpes de cambio fuertes lo pueden torcer."]],
    "cambia", "Si se tuerce más de 0,08 mm (reloj comparador) o el piñón de 1.ª está picado, va nuevo: el piñón no se cambia aparte (manual, p. 4-70).", "taller",
    G_T, ["Eje torcido → los piñones engranan mal → ruido y desgaste de toda la caja."], ["3", "2", "6", "9", "10"], cert=[CEJE, CENG], porque="ok")
fi["13"] = F("13", "El eje de arriba, el que sale del motor hasta el piñón de la cadena. Trae la rueda de 2.ª hecha en el mismo eje y lleva las demás ruedas.",
    "Recibe el giro de la rueda que esté trabada en cada marcha y lo lleva al [[25|piñón de salida]].",
    ["Ruido de la caja en todas las marchas.", "Aceite por el piñón de salida (retén)."],
    [["desgaste", "Con aceite viejo se gastan las estrías y la rueda de 2.ª."], ["maluso", "Tirones de cadena y golpes lo castigan."]],
    "cambia", "Si se tuerce más de 0,08 mm o la rueda de 2.ª está picada, va nuevo (manual, p. 4-70).", "taller",
    G_T, ["Eje torcido → ruido y desgaste de la caja."], ["18", "16", "17", "23", "25"], cert=[CEJE, CENG], porque="ok")
fi["2"] = eng("2", "El piñón de 3.ª del eje primario, con dientes laterales a los lados (en naranja en el dibujo); se desliza sobre las estrías del eje (flecha ↔).",
    "Gira siempre con el eje. Una horquilla del cambio (fig. 14) lo corre para que sus dientes laterales traben el piñón de al lado.",
    [], ["1", "17", "6", "3"], perros=True)
fi["3"] = eng("3", "El piñón de 4.ª del eje primario, el más grande de ese eje.", "Engrana siempre con la [[16|rueda de 4.ª]]; en 4.ª pasa el giro casi uno a uno.", [], ["1", "16", "2"])
fi["6"] = eng("6", "El piñón de 2.ª del eje primario, cerca del cojinete del lado de la cadena.", "Engrana siempre con la rueda de 2.ª, que viene hecha en el [[13|eje secundario]].", [], ["1", "13", "2"])
fi["18"] = eng("18", "La rueda más grande del eje secundario: la de 1.ª.", "Engrana con el piñón de 1.ª del [[1|eje primario]]: piñón chico y rueda grande dan la fuerza para arrancar.", ["Ruido al arrancar en 1.ª"], ["13", "1", "16", "19"])
fi["16"] = eng("16", "La rueda de 4.ª del eje secundario, con dientes laterales (en naranja en el dibujo); se desliza sobre las estrías del eje (flecha ↔).",
    "Gira siempre con el eje. Una horquilla del cambio (fig. 14) la corre para trabar la rueda de 1.ª o la de 3.ª al eje.", [], ["13", "3", "18", "17"], perros=True)
fi["17"] = eng("17", "La rueda de 3.ª del eje secundario.", "Engrana siempre con el [[2|piñón de 3.ª]]; en 3.ª queda trabada al eje.", [], ["13", "2", "16"])
def peq(n, tipo, donde, conecta):
    if tipo == "seg":
        return F(n, f"El anillo de acero abierto que se mete en la ranura del eje, {donde}.", "Tranca la arandela y el engranaje para que no se corran sobre el eje.",
                 ["La moto se sale de cambio o hace ruido si se suelta."], [["maluso", "Reusarlo o abrirlo de más lo deja flojo."]],
                 "cambia", "Va nuevo cada vez que se saque (manual, p. 4-67 y 4-70).", "taller", G_T,
                 ["Seguro flojo → el engranaje se corre → la marcha se suelta."], conecta, cert=[CSEG], porque="ok")
    return F(n, f"La arandela plana {donde}.", "Hace de tope del engranaje contra el seguro y reparte el roce.",
             ["Ruido de la caja si está gastada."], [["desgaste", "Con los km se marca donde roza el engranaje."]],
             "reutiliza", "Si está plana y sin marcas, se vuelve a poner.", "taller", G_T, ["Arandela gastada → el engranaje baila → ruido."], conecta)
fi["4"] = peq("4", "ara", "junto al [[3|piñón de 4.ª]]", ["3", "5"])
fi["5"] = peq("5", "seg", "junto al [[3|piñón de 4.ª]]", ["4", "3", "1"])
fi["7"] = peq("7", "ara", "junto al [[6|piñón de 2.ª]]", ["6", "8"])
fi["8"] = peq("8", "seg", "junto al [[6|piñón de 2.ª]]", ["7", "6", "1"])
fi["14"] = peq("14", "ara", "junto a la [[17|rueda de 3.ª]]", ["17", "15"])
fi["15"] = peq("15", "seg", "junto a la [[17|rueda de 3.ª]]", ["14", "17", "13"])
fi["20"] = peq("20", "ara", "junto al [[19|collar]] de la rueda de 1.ª", ["19", "21"])
fi["21"] = peq("21", "seg", "del extremo del eje secundario, junto a la [[20|arandela]]", ["20", "13"])
fi["19"] = F("19", "El casquillo liso en el que gira la [[18|rueda de 1.ª]] sobre el eje.", "Deja que la rueda de 1.ª gire suelta sobre el eje hasta que la traben.",
    ["Ruido en 1.ª.", "Rueda de 1.ª con juego."], [["desgaste", "Con aceite viejo se gasta."]],
    "cambia", "Rayado o con juego, va nuevo junto con la revisión de la rueda.", "taller", G_T, ["Collar gastado → la rueda de 1.ª baila → ruido y desgaste."], ["18", "20", "13"])
def coj(n, eje, lado, conecta, extra=None):
    return F(n, f"El cojinete de bolas del {eje}, del lado {lado}, metido en el cárter.", f"Sostiene el {eje} y lo deja girar suave.",
             ["Ronquido de la caja que sube con la velocidad.", "Juego del eje."], [["desgaste", "Con aceite sucio se gasta."]],
             "cambia", "Si gira áspero o con juego, va nuevo, aceitado con aceite de motor (manual, p. 4-70).", "taller", G_T,
             ["Cojinete gastado → el eje cabecea → los dientes engranan mal."], conecta, cert=[CCOJ] + (extra or []), porque="ok")
fi["9"] = coj("9", "eje primario", "del embrague", ["1", "11"], [CPLA])
fi["10"] = coj("10", "eje primario", "de la cadena", ["1"])
fi["22"] = coj("22", "eje secundario", "del embrague", ["13", "21"])
fi["23"] = coj("23", "eje secundario", "de la cadena", ["13", "24"])
fi["11"] = F("11", "La placa de acero que tapa el [[9|cojinete del primario]] del lado del embrague.", "Tranca el cojinete en el cárter para que no se salga.",
    ["Ruido de la caja si el cojinete se corre."], [["maluso", "Pernos sin traba roscas se aflojan."]],
    "reutiliza", "Si está plana se vuelve a poner, con los pernos a 7 N·m y traba roscas (manual, p. 4-67).", "taller", G_T,
    ["Placa floja → el cojinete se corre → el eje cabecea."], ["9", "12"], cert=[CPLA], porque="ok")
fi["12"] = F("12", "Los dos pernos que sujetan la [[11|placa del cojinete]].", "Mantienen la placa firme contra el cárter.",
    ["Ruido de la caja si se aflojan."], [["maluso", "Sin traba roscas se aflojan con la vibración."]],
    "reutiliza", "Con la rosca sana se vuelven a poner, a 7 N·m con traba roscas (manual, p. 4-67).", "taller", G_T,
    ["Perno flojo → la placa se suelta → el cojinete se corre."], ["11"], cert=[CPLA], porque="ok")
fi["24"] = F("24", "El retén de caucho por donde sale el [[13|eje secundario]] del cárter, detrás del piñón de salida.", "No deja salir el aceite por el eje.",
    ["Aceite alrededor del piñón de salida.", "Cadena siempre untada de aceite del motor."], [["desgaste", "Con los km se endurece y deja pasar aceite."]],
    "cambia", "Si gotea, va nuevo, con grasa de litio en el labio (manual, p. 4-67).", "taller", "Revísalo en cada cambio de aceite: aceite junto al piñón es su aviso.",
    ["Retén duro → gotea aceite → baja el nivel → sufre la caja."], ["13", "23", "25"], cert=[CSAL], porque="ok")
fi["25"] = F("25", "El piñón de 14 dientes que va en la punta del [[13|eje secundario]], por fuera del motor: el que mueve la cadena.", "Pasa el giro de la caja a la cadena y a la rueda trasera.",
    ["Cadena que salta o golpea.", "Dientes en punta o en gancho."], [["desgaste", "Se gasta con la cadena, más rápido si va seca o floja."]],
    "cambia", "Con dientes en punta o en gancho va nuevo, junto con la cadena y la corona de atrás.", "media",
    "Revísalo cada vez que lubriques o ajustes la cadena.", ["Piñón gastado → la cadena salta → se gasta la corona."], ["13", "26", "27"])
fi["26"] = F("26", "La placa con estrías que tranca el [[25|piñón de salida]] en el eje.", "Sostiene el piñón para que no se salga del eje.",
    ["Golpeteo en el piñón de salida."], [["maluso", "Si el tornillo queda flojo, el piñón baila."]],
    "reutiliza", "Si no está gastada se vuelve a poner, con el tornillo a 10 N·m (manual, p. 4-67).", "media",
    "Cada vez que se saque el piñón.", ["Soporte flojo → el piñón baila → se comen las estrías del eje."], ["25", "27"], cert=[CSAL], porque="ok")
fi["27"] = F("27", "El tornillo con brida que sujeta el [[26|soporte]] del piñón de salida.", "Mantiene firme el soporte y el piñón.",
    ["Golpeteo en el piñón de salida."], [["maluso", "Mal apretado se afloja."]],
    "reutiliza", "Con la rosca sana se vuelve a poner, a 10 N·m (manual, p. 4-67).", "media",
    "Cada vez que se saque el piñón.", ["Tornillo flojo → el piñón baila → se dañan las estrías."], ["26", "25"], cert=[CSAL], porque="ok")
d["fichas"] = fi
for n, c in (("2", "ENGRANAJE PINON DE 3RA (17T) · 1 pieza"), ("7", "ARANDELA PLANA · 1 pieza"), ("19", "ESPACIADOR · 1 pieza")):
    fi[n]["cat"] = c

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Neutro.</b> El [[1|eje primario]] gira con el embrague y sus piñones mueven todas las ruedas, pero ninguna rueda está trabada al [[13|eje secundario]]: la moto no avanza.",
     "s": {"par": None, "m": "neutro", "n1": "Los piñones giran, pero ninguna rueda", "n2": "está trabada a su eje."}},
    {"t": "<b>2 · Primera.</b> La horquilla corre la [[16|rueda de 4.ª]] y sus dientes laterales traban la [[18|rueda de 1.ª]]: piñón de 12 dientes y rueda de 34. El secundario gira casi tres veces más lento, con mucha fuerza.",
     "s": {"par": 0, "m": "1.ª", "rel": "34:12 = 2,8 a 1", "sal": "muy lento", "vel": 0.25, "fza": "la mayor: para arrancar.", "n1": "Solo esta pareja lleva el giro", "n2": "hasta la cadena."}},
    {"t": "<b>3 · Segunda y tercera.</b> En 2.ª trabaja el [[6|piñón de 2.ª]] con su rueda del eje; en 3.ª el [[2|piñón de 3.ª]] se corre y la [[17|rueda de 3.ª]] queda trabada: 23 a 17, más velocidad y menos fuerza.",
     "s": {"par": 2, "m": "3.ª", "rel": "23:17 = 1,35 a 1", "sal": "rápido", "vel": 0.65, "fza": "media.", "n1": "Cada marcha usa otra pareja;", "n2": "las demás giran sueltas."}},
    {"t": "<b>4 · Cuarta.</b> Trabaja el [[3|piñón de 4.ª]], de 22 dientes, con la [[16|rueda de 4.ª]], de 23: casi uno a uno. La moto va rápido y el motor descansa.",
     "s": {"par": 1, "m": "4.ª", "rel": "23:22 = 1,05 a 1", "sal": "casi igual al primario", "vel": 0.95, "fza": "la menor: para velocidad.", "n1": "Casi uno a uno: el motor", "n2": "va más descansado."}},
    {"t": "<b>5 · Se sale el cambio.</b> Si los dientes laterales están redondeados o el seguro quedó flojo, la rueda se suelta con la carga y la moto cae a neutro. Toca abrir el cárter (taller).",
     "s": {"par": 2, "perro": 2, "m": "3.ª (se suelta)", "rel": "23:17 = 1,35 a 1", "sal": "a tirones", "vel": 0.35, "fza": "se corta de golpe.", "n1": "Dientes laterales redondeados:", "n2": "la marcha se suelta."}},
]}
d["cadenas"] = [
    {"t": "Aceite vencido", "p": [["18", "Los dientes se pican y se gastan."], ["9", "Los cojinetes se ponen ásperos."], ["1", "La caja zumba y el eje cabecea."]]},
    {"t": "Cambiar acelerado o de un pisotón", "p": [["16", "Se redondean los dientes laterales."], ["17", "La rueda de 3.ª ya no queda bien trabada."], ["13", "La moto se sale de cambio con la carga."]]},
    {"t": "Retén del secundario duro", "p": [["24", "Gotea aceite junto al piñón."], ["25", "La cadena se unta y recoge tierra."], ["9", "Baja el nivel de aceite y sufre la caja."]]},
]
c0 = dict(e["cuando"][0])
c0["que"] = "Aceite del motor (también lubrica la caja)"
c0["cuando"] = "A los <b>1.000 km</b> y luego cada <b>2.000 km</b>."
d["cuando"] = [c0]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 13",
               "titulo": "Transmisión (caja de 4 marchas)",
               "aviso": "La figura trae los dos ejes de la caja con sus piñones y ruedas, cojinetes, arandelas y seguros, la placa del cojinete, el retén y el piñón de salida con su soporte. Las horquillas y el tambor del cambio van en la fig. 14."}
d["visor"] = {"titulo": "Transmisión", "sub": "Fig. 13 · 27 piezas · dibujo TallerYa"}
d["textos"] = {"pestanasAria": "Qué ver de la transmisión",
    "laminaAria": "Dibujo de la caja de 4 marchas de la Crypton FI 115 vista de lado: arriba el eje secundario con sus ruedas y el piñón de salida, abajo el eje primario con sus piñones. Cada grupo abre sus piezas.",
    "introFunciona": "Cómo la caja cambia la fuerza y la velocidad: los engranajes giran siempre, y en cada marcha una sola pareja queda trabada a su eje.",
    "introCadenas": "Un aceite vencido o un cambio a la brava no fallan solos: se llevan dientes, cojinetes y la marcha que se suelta.",
    "introCuando": "La caja no tiene cambio por km: se cuida con el aceite del motor a tiempo."}
d["pie"] = "TallerYa · piloto de esquema v2 · 29-nov-2026 · solo local"
d["sistema"] = "Transmisión"
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades, dientes de piñones y ruedas (12, 16, 17, 22, 23, 23, 34; piñón de salida 14) y códigos: {CAT_P}.",
               f"Orden de desarme, pernos de la placa 7 N·m con traba roscas, tornillo del soporte 10 N·m, retén con grasa de litio, seguros nuevos: {T_TR}, p. 4-67 y 4-68.",
               f"Revisión de engranajes, cojinetes y seguros; descentramiento de los ejes 0,08 mm; neutro y engranajes libres antes de cerrar el cárter: {T_TR}, p. 4-70 y 4-71.",
               "Aceite a los 1.000 km y cada 2.000: manual del propietario Crypton FI (T115FL-5), cuadro, fila 20."],
    "aproximado": ["Dibujo: caja vista de lado con los ejes en horizontal; tamaños de los engranajes proporcionales a sus dientes, sin escala.",
                   "Qué engranajes se deslizan (piñón de 3.ª y rueda de 4.ª) y cómo se traban: esquema de una caja Yamaha de 4 marchas; confirmar en el despiece de la fig. 14.",
                   "Dientes de la rueda de 2.ª (hecha en el eje secundario): no los trae el catálogo; la relación de 2.ª no se muestra.",
                   "Quitar pedal de cambios y tapa del piñón: práctica de taller.",
                   "Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller."],
    "lista": [CAT_P + ".", T_TR + ".", "Manual del propietario Crypton FI (T115FL-5)."]}
d["pendientes"] = ["Confirmar qué engranajes mueven las horquillas L y R (fig. 14) al hacer esa lámina.",
                   "Dientes de la rueda de 2.ª y relación de 2.ª: no están en el catálogo ni en las páginas disponibles.",
                   "Sin 3D: los engranajes se entienden en el dibujo."]
(M / "datos" / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
if (M / "datos" / f"{L}.hallazgos.json").exists():
    subprocess.run([PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L], cwd=M)
subprocess.run([PY, str(M / "separar_numeros.py"), f"datos/{L}.json", "--escribir"], cwd=M)
print("escrito", L)
