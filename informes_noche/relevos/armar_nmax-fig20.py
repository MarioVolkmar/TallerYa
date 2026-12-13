"""Arma motor/datos/nmax-fig20.json (asiento y baúl NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig20.py"""
import json, math, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig20"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
CAT = "catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 20 «Seat»"


def c(t, x, y, p, vis="arm", oculto=False):
    q = {"id": t, "n": t, "comun": p.pop("comun"), "p": dict({"x": x, "y": y}, **p), "anc": [x, y], "et": [0, -40], "vis": vis}
    if oculto:
        q["oculto"] = True
    return q


def a(n, arte, anc, vis="arm"):
    return {"id": n, "n": n, "arte": arte, "anc": list(anc), "et": [0, -40], "vis": vis}


CABLE = "#1d2225"
d["piezas"] = [
    a("7", "arteBaul", (420, 492)),
    c("19", 300, 570, {"comun": "manguera", "g": 7, "puntos": [[0, 0], [-4, 30], [2, 60]], "copias": [[0, 0], [180, -10]]}),
    a("11", "arteTapon11", (430, 506)),
    a("35", "arteFaldon", (636, 590)),
    c("36", 600, 566, {"comun": "arandela", "r": 4, "ri": 1.5, "material": "plast", "copias": [[0, 0], [45, -8], [90, -16]]}, vis="exp"),
    c("21", 668, 470, {"comun": "manguera", "g": 4, "color": CABLE, "extremos": False,
                       "puntos": [[0, 0], [10, 60], [0, 150], [-200, 170], [-480, 160], [-608, 140]]}),
    c("13", 468, 640, {"comun": "abrazadera", "r": 6}),
    c("39", 690, 468, {"comun": "manguera", "g": 4, "color": CABLE, "extremos": False, "puntos": [[0, 0], [40, 20], [110, 60], [150, 140]]}),
    c("8", 260, 424, {"comun": "placa", "contorno": [[-9, -4], [9, -4], [9, 4], [-9, 4]], "material": "caucho", "copias": [[0, 0], [70, -3]]}, vis="exp"),
    a("18", "arteSoporteBat", (290, 394), vis="exp"),
    a("33", "arteTapaBat", (290, 395)),
    c("34", 276, 398, {"comun": "tornillo", "cabeza": 4, "largo": 8, "d": 3, "copias": [[0, 0], [40, -3]]}),
    a("37", "arteHerr", (400, 392)),
    c("38", 438, 388, {"comun": "tornillo", "tipo": "allen", "cabeza": 4, "largo": 8, "d": 3}, vis="exp"),
    a("40", "arteLlave40", (391, 386)),
    a("41", "arteMango41", (420, 396)),
    a("42", "arteEtiqueta42", (550, 371)),
    a("12", "arteBisagra", (196, 436)),
    c("15", 150, 462, {"comun": "resorte", "r": 6, "largo": 36, "vueltas": 7, "alambre": 2.4, "eje": "vertical", "copias": [[0, 0], [24, 0]]}),
    a("14", "arteGancho14", (160, 518)),
    c("16", 190, 410, {"comun": "pasador", "r": 4, "largo": 30, "cabeza": 7}),
    a("27", "arteAsidero", (700, 378)),
    c("28", 630, 380, {"comun": "tornillo", "cabeza": 6, "brida": 8, "largo": 22, "d": 6, "eje": "vertical",
                       "copias": [[0, 0], [50, -12], [105, -16], [155, -8]]}),
    c("29", 630, 380, {"comun": "arandela", "r": 8, "ri": 3.5, "copias": [[0, 0], [50, -12], [105, -16], [155, -8]]}, vis="exp"),
    c("31", 680, 384, {"comun": "buje", "r": 7, "ri": 4, "largo": 10, "copias": [[0, 0], [55, -4]]}, vis="exp"),
    c("32", 630, 418, {"comun": "arandela", "r": 9, "ri": 4, "material": "caucho", "copias": [[0, 0], [50, -12], [105, -16], [155, -8]]}, vis="exp"),
    a("22", "arteCerradura", (672, 462)),
    a("25", "arteTapaCerr", (678, 420)),
    c("26", 656, 436, {"comun": "arandela", "r": 4, "ri": 1.5, "material": "plast", "copias": [[0, 0], [44, -3]]}, vis="exp"),
    a("24", "arteTope24", (618, 393)),
    a("1", "arteAsiento", (332, 235)),
    a("2", "arteForro", (341, 197)),
    a("5", "arteEmpaque5", (430, 222)),
    a("3", "arteTacos3", (265, 359)),
    a("4", "arteTaco4", (370, 286)),
    c("9", 260, 417, {"comun": "tornillo", "cabeza": 6, "brida": 8, "largo": 16, "d": 6, "eje": "vertical",
                      "copias": [[0, 0], [70, -3], [260, -13], [310, -15]]}),
    c("6", 208, 401, {"comun": "tuerca", "r": 6, "alto": 5, "copias": [[0, 0], [20, -16], [40, -31]]}),
    c("20", 262, 414, {"comun": "tornillo", "cabeza": 4, "brida": 6, "largo": 10, "d": 4, "copias": [[0, 0], [44, -2]]}, vis="exp"),
    c("10", 260, 444, {"comun": "tuerca", "r": 5, "alto": 4, "copias": [[0, 0], [70, -3], [260, -13], [310, -15]]}, vis="exp"),
    c("30", 630, 396, {"comun": "buje", "r": 6, "ri": 3.5, "largo": 10, "copias": [[0, 0], [155, -8]]}, vis="exp"),
    c("17", 190, 410, {"comun": "seguro", "r": 7}, vis="exp"),
    c("23", 662, 418, {"comun": "tornillo", "cabeza": 5, "brida": 7, "largo": 12, "d": 5, "copias": [[0, 0], [28, -2]]}, vis="exp"),
]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.5, -0.32], "sombra": "url(#m20Sombra)",
              "colores": {"acero": "url(#m20Acero)", "cromo": "url(#m20Acero)", "rosca": "url(#m20AceroOsc)", "plast": "#2a3034", "caucho": "url(#m20Caucho)"}}
d["encuadreArmado"] = [40, 60, 840, 653.3]
d["kits"] = {}

G = d["v2"]
G["grupos"] = [
    {"id": "herramientas", "nombre": "Herramientas", "corto": "Herramientas", "piezas": ["37", "40", "41", "42"],
     "torn": [{"nombre": "Tornillo de la bandeja de las herramientas", "corto": "Tornillo", "ids": ["38"], "cant": 1}], "pasos": [0], "marca": [470, 330]},
    {"id": "bateria", "nombre": "Tapa y soporte de la batería", "corto": "Batería", "piezas": ["33", "18"],
     "torn": [{"nombre": "Tornillos de la tapa de la batería", "corto": "Tornillos tapa", "ids": ["34"], "cant": 2},
              {"nombre": "Tornillos del soporte de la batería", "corto": "Tornillos soporte", "ids": ["20"], "cant": 2}], "pasos": [1], "marca": [250, 470]},
    {"id": "asidero", "nombre": "Asidero", "corto": "Asidero", "piezas": ["27"],
     "torn": [{"nombre": "Pernos del asidero", "corto": "Pernos", "ids": ["28"], "cant": 4},
              {"nombre": "Arandelas del asidero", "corto": "Arandelas", "ids": ["29"], "cant": 4},
              {"nombre": "Collares delgados del asidero", "corto": "Collares delgados", "ids": ["30"], "cant": 2},
              {"nombre": "Collares gruesos del asidero", "corto": "Collares gruesos", "ids": ["31"], "cant": 2},
              {"nombre": "Cauchos del asidero", "corto": "Cauchos", "ids": ["32"], "cant": 4}], "pasos": [2], "marca": [780, 320]},
    {"id": "asiento", "nombre": "Asiento", "corto": "Asiento", "piezas": ["1", "2", "3", "4", "5"],
     "torn": [{"nombre": "Tuercas del asiento", "corto": "Tuercas", "ids": ["6"], "cant": 3}], "pasos": [3], "marca": [250, 140]},
    {"id": "bisagra", "nombre": "Bisagra y portacascos", "corto": "Bisagra", "piezas": ["12", "14", "15", "16"],
     "torn": [{"nombre": "Grapa del pasador", "corto": "Grapa", "ids": ["17"], "cant": 1}], "pasos": [4], "marca": [90, 420]},
    {"id": "cerradura", "nombre": "Cerradura y cables del seguro", "corto": "Cerradura", "piezas": ["22", "24", "25", "21", "39"],
     "torn": [{"nombre": "Tornillos de la cerradura", "corto": "Tornillos", "ids": ["23"], "cant": 2},
              {"nombre": "Remaches de la tapa de la cerradura", "corto": "Remaches", "ids": ["26"], "cant": 2},
              {"nombre": "Grapa del cable del botón", "corto": "Grapa", "ids": ["13"], "cant": 1}], "pasos": [5], "marca": [790, 470]},
    {"id": "baul", "nombre": "Baúl", "corto": "Baúl", "piezas": ["7", "8", "11", "19", "35"],
     "torn": [{"nombre": "Tornillos del baúl", "corto": "Tornillos", "ids": ["9"], "cant": 4},
              {"nombre": "Tuercas de resorte del baúl", "corto": "Tuercas de resorte", "ids": ["10"], "cant": 4},
              {"nombre": "Remaches del faldón", "corto": "Remaches", "ids": ["36"], "cant": 3}], "pasos": [6], "marca": [350, 540]},
]

d["pasos"] = [
    {"m": {"37": [360, -270], "38": [400, -280], "40": [380, -300], "41": [360, -236], "42": [270, -90]},
     "t": "<b>Herramientas.</b> Abre el asiento: contacto en «OPEN» y pulsa el botón del asiento (o la llave mecánica, pág. 6-17). Quita el [[38|tornillo]] de la [[37|bandeja]] y saca la [[40|llave de bujía]] y el [[41|destornillador]]. Ahí ves la [[42|calcomanía]] de las llantas."},
    {"m": {"33": [-210, -230], "34": [-210, -262], "18": [-210, -160], "20": [-210, -128]},
     "t": "<b>Batería.</b> Contacto apagado. Quita los [[34|tornillos]] y la [[33|tapa]], luego los [[20|tornillos]] y el [[18|soporte]]. Suelta primero el negativo (−), después el positivo, y saca la batería. Al armar: positivo primero y bornes firmes."},
    {"m": {"27": [40, -120], "28": [40, -180], "29": [40, -160], "30": [40, -96], "31": [40, -98], "32": [40, -80]},
     "t": "<b>Asidero.</b> Con el asiento abierto, quita los cuatro [[28|pernos]] con sus [[29|arandelas]] y saca el [[27|asidero]]; guarda en su orden los [[30|collares]], los [[31|collares gruesos]] y los [[32|cauchos]]. Al armar: 17 N·m (pág. 9-33)."},
    {"m": {"1": [-40, 20], "2": [-80, -30], "3": [0, 70], "4": [0, 70], "5": [20, 100], "6": [-40, 40]},
     "t": "<b>Asiento.</b> Sostén el [[1|asiento]] abierto y quita las tres [[6|tuercas]] de la bisagra: sale solo. Mira el [[5|empaque]] y los [[3|tacos]]. Al armar: que cierre parejo y trabe al primer empujón."},
    {"m": {"12": [-70, 70], "16": [-120, 30], "17": [-150, 30], "15": [-60, 110], "14": [-40, 120]},
     "t": "<b>Bisagra (taller).</b> Sujeta la bisagra: sin asiento, los resortes la cierran de golpe. Desengancha los [[15|resortes]] con un alicate; quita el [[14|portacascos]], la [[17|grapa]] y el [[16|pasador]], y saca la [[12|bisagra]]. Al armar: pasador con grasa."},
    {"m": {"25": [100, -10], "26": [130, -14], "22": [110, 50], "23": [150, 40], "24": [10, -60], "21": [0, 30], "39": [60, 100], "13": [0, 30]},
     "t": "<b>Cerradura (taller).</b> Empuja el centro de los [[26|remaches]] y saca la [[25|tapa]]. Suelta la [[13|grapa]], el [[21|cable del botón]] y la [[39|guaya de emergencia]]; quita los [[23|tornillos]] y saca la [[22|cerradura]] y el [[24|tope]]."},
    {"m": {"7": [0, 30], "9": [0, -70], "10": [0, 50], "8": [0, -40], "19": [0, 40], "11": [-30, 40], "35": [60, 50], "36": [60, 20]},
     "t": "<b>Baúl (taller).</b> Sin asiento, batería, asidero ni cerradura: quita los cuatro [[9|tornillos]] de sus [[10|tuercas de resorte]] y [[8|cauchos]]; saca el [[7|baúl]] sin pellizcar cables. Debajo: [[19|drenajes]], [[11|tapón]] y [[35|faldón]] con [[36|remaches]]."},
]
d["textoArmado"] = ("Armado, de lado izquierdo y un poco desde arriba (el frente a la izquierda), con el asiento abierto sobre su bisagra: "
                    "adentro del baúl, la tapa de la batería, la bandeja de las herramientas y la calcomanía de las llantas; atrás, el asidero y la "
                    "cerradura con su tapa y su tope; abajo, las mangueras de drenaje, el faldón y los dos cables del seguro: el del botón, hacia adelante, "
                    "y la guaya de emergencia, hacia atrás.")
d["sujeta"] = {"38": ["37"], "34": ["33"], "20": ["18"], "28": ["27"], "29": ["27"], "6": ["1"], "17": ["16"], "16": ["12"], "15": ["12"],
               "26": ["25"], "23": ["22"], "13": ["21"], "9": ["7"], "10": ["7"], "36": ["35"]}
d["ordenChips"] = ["37", "38", "40", "41", "42", "33", "34", "18", "20", "27", "28", "29", "30", "31", "32", "1", "2", "3", "4", "5", "6",
                   "12", "14", "15", "16", "17", "25", "26", "22", "23", "24", "21", "13", "39", "7", "8", "9", "10", "11", "19", "35", "36"]
d["ocultas"] = ["18"]


def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision, porque=porque, dif=dif,
                cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ap"}, **(cd or {})))
    F[n]["certeza"] = [["ok", f"Nombre, código y cantidad: {CAT}, ref. {n}."]] + (cert or [])


FIJ = "Cada 6.000 km o 6 meses: que el taller compruebe las fijaciones del chasis (fila 13, pág. 9-5)."
C_FIJ = [["ok", f"Comprobar todos los herrajes y fijaciones del chasis cada 6.000 km o 6 meses, en el concesionario (tabla de mantenimiento, fila 13, pág. 9-5): {PROP}."]]
C_LUGAR = [["ap", "Lugar y forma: deducidos del plano; sin manual de servicio de la NMAX."]]
C_ABRIR = [["ok", f"El asiento se abre con el interruptor principal en «OPEN» y el botón del asiento (págs. 3-9 y 6-17), o con la llave mecánica: tapa de la bocallave, llave en la cerradura, girar con el reloj y levantar la parte de atrás; se cierra empujando la parte de atrás hasta que encaje, y hay que comprobar que quedó sujeto antes de conducir (pág. 6-17): {PROP}."]]
C_BAUL = [["ok", f"Baúl (compartimento portaobjetos trasero): máximo 5 kg; acumula calor del sol y del motor, nada inflamable ni sensible al calor; puede mojarse al lavar la moto, lo húmedo en bolsa (pág. 6-19); algunos cascos no caben (pág. 6-18): {PROP}."]]
C_ASID = [["ok", f"El asidero sale con el asiento abierto quitando sus pernos; pernos del asidero a 17 N·m (págs. 9-32 y 9-33): {PROP}."]]
C_PASAJ = [["ok", f"El pasajero se sujeta al conductor, a la correa del asiento o al asidero, con las dos manos (pág. 1-2): {PROP}."]]
C_BAT = [["ok", f"La batería va debajo del asiento; es sellada (no lleva agua) y hay que comprobar que sus cables estén apretados (pág. 9-28); produce hidrógeno explosivo, sin chispas ni llamas cerca (pág. 9-29): {PROP}."]]
C_LLANTA = [["ok", f"Presión en frío, antes de cada uso: delantera 150 kPa (22 psi), trasera 250 kPa (36 psi), con una o dos personas (pág. 9-20): {PROP}."]]
C_HERR = [["ok", f"El juego de herramientas va en el lugar que muestra la pág. 9-1; bujía con 0,8–0,9 mm de luz y 13 N·m (pág. 9-11): {PROP}."]]
TORQ = "Al armar: torque del manual de servicio, no a ojo."
REM = "Sácalos empujando primero el centro; partido, uno nuevo: es barato."

# ---------- asiento ----------
ficha("1", "Asiento", "El asiento doble, con su base dura; con él vienen el [[2|forro]], los [[3|tacos]], el [[4|taco del centro]] y el [[5|empaque]].",
      "Te sienta a ti y al pasajero y tapa el [[7|baúl]]: adelante gira en la [[12|bisagra]] y atrás lo traba la [[22|cerradura]].",
      ["Asiento flojo que suena en los huecos.", "No traba al cerrarlo.", "Entra agua al baúl."],
      [["golpe", "Cerrarlo de un golpe con algo atravesado tuerce la base o su gancho."], ["edad", "El sol cuartea el forro y el agua llega a la espuma."]],
      "cambia", "Base partida o gancho torcido: asiento nuevo (trae forro, tacos y empaque). Si solo se rajó el forro, cambia el forro.", "taller",
      "Antes de andar: comprueba que quedó bien trabado (pág. 6-17).",
      ["Asiento sin trabar → se abre andando → lo del baúl se cae o te desequilibra."], ["2", "3", "5", "6", "12", "22"], {"cuando": "ok"},
      C_ABRIR + [["ok", f"Ref. 1 trae las refs. 2 a 5: {CAT}."]] + C_LUGAR)
ficha("2", "Forro del asiento", "El tapizado que cubre la espuma del [[1|asiento]].", "Protege la espuma del agua y del sol.",
      ["Forro rajado o descosido.", "Espuma mojada que tarda en secar."], [["edad", "El sol lo cuartea."], ["maluso", "Lo que llevas en el bolsillo de atrás lo raja."]],
      "cambia", "Rajado, cámbialo pronto, antes de que el agua pudra la espuma.", "taller", "Lávalo con agua y jabón suave; si puedes, parquea a la sombra.",
      ["Forro rajado → entra agua a la espuma → se pudre y huele."], ["1"], None, C_LUGAR)
ficha("3", "Tacos del asiento", "Los dos tacos de caucho bajo la base del [[1|asiento]].", "Apoyan el asiento cerrado sobre el borde del [[7|baúl]] sin ruido.",
      ["El asiento suena o vibra cerrado."], [["edad", "Se endurecen o se caen."]], "cambia", "Perdido, nuevo: es barato.", "facil",
      "Cuando el asiento suene al pasar huecos.", ["Taco perdido → la base golpea el baúl → suena y se raja."], ["1", "7"], None, C_LUGAR)
ficha("4", "Taco del centro del asiento", "El taco de caucho del centro, bajo la base del [[1|asiento]] (otro código que los [[3|tacos]] de los lados).",
      "Apoya el centro del asiento sobre el [[7|baúl]] para que no se hunda.", ["El asiento se hunde o suena en el centro."], [["edad", "Se aplasta o se cae."]],
      "cambia", "Perdido, nuevo: es barato.", "facil", "Cuando el asiento suene al pasar huecos.",
      ["Taco perdido → la base se apoya en el baúl → suena y se raja."], ["1", "3"], None, C_LUGAR)
ficha("5", "Empaque del asiento", "El caucho que rodea por debajo la base del [[1|asiento]] y cierra contra el borde del [[7|baúl]].",
      "No deja entrar agua ni polvo al baúl.", ["Agua en el baúl después de llover o lavar.", "Polvo adentro."],
      [["edad", "Se reseca y se despega."], ["maluso", "El chorro a presión al lavar lo levanta."]],
      "cambia", "Despegado o cortado, nuevo.", "facil",
      "Cuando encuentres agua en el baúl; al lavar, no le apuntes con presión: el baúl puede mojarse (pág. 6-19).",
      ["Empaque despegado → entra agua → se moja lo guardado."], ["1", "7"], {"cuando": "ok"}, C_BAUL + C_LUGAR)
ficha("6", "Tuercas del asiento", "Las tres tuercas con brida que unen la base del [[1|asiento]] a la [[12|bisagra]].", "Sujetan el asiento a la bisagra.",
      ["Asiento flojo adelante.", "Golpeteo al pasar huecos."], [["maluso", "Apretadas de más rajan la base plástica."]],
      "reutiliza", "Sanas se vuelven a poner. " + TORQ, "taller", FIJ, ["Tuerca floja → el asiento baila → la bisagra se raja."], ["1", "12"], {"cuando": "ok"}, C_FIJ)

# ---------- bisagra ----------
ficha("12", "Bisagra del asiento", "La bisagra de adelante del [[7|baúl]] donde gira el [[1|asiento]]; la cruza el [[16|pasador]] y la tiran los [[15|resortes]].",
      "Deja girar el asiento y, con los resortes, lo sostiene abierto.", ["El asiento no se queda abierto y se te cae encima.", "Juego o ruido adelante."],
      [["maluso", "Apoyarse en el asiento abierto la tuerce."], ["edad", "El hueco del pasador se gasta."]],
      "cambia", "Torcida o rajada, nueva: el asiento ya no cierra parejo.", "taller", "Cuando el asiento no se quede abierto o tenga juego adelante.",
      ["Bisagra torcida → el asiento no cierra parejo → la cerradura no traba."], ["1", "6", "14", "15", "16"], None, C_LUGAR)
ficha("14", "Gancho del portacascos", "El gancho bajo el [[1|asiento]], junto a la [[12|bisagra]], donde cuelgas la correa del casco (el catálogo lo llama «gancho de cuerda»).",
      "Deja el casco asegurado: cuelgas la correa en el gancho y cierras bien el asiento (pág. 6-17).", ["El casco se suelta al cerrar el asiento.", "Gancho doblado o flojo."],
      [["maluso", "Andar con el casco colgado lo dobla y es peligroso."]],
      "cambia", "Doblado, nuevo. Nunca andes con el casco colgado del portacascos: puede golpear algo y hacerte perder el control (pág. 6-17).", "taller",
      "Para dejar el casco: abre el asiento, cuelga la correa y cierra bien; quítalo antes de andar (pág. 6-17).",
      ["Casco colgado andando → golpea la llanta o el piso → pierdes el control."], ["12", "1"], {"sirve": "ok", "cuando": "ok", "porque": "ok"},
      [["ok", f"Los portacascos van debajo del asiento: se abre el asiento, se sujeta el casco y se cierra bien; nunca conducir con un casco sujeto al portacascos (pág. 6-17): {PROP}."],
       ["ap", "Que la ref. 14 sea el portacascos es deducción: el manual lo pone bajo el asiento y la fig. 20 no trae otra pieza que lo sea; lugar exacto deducido del plano."]])
ficha("15", "Resortes de la bisagra", "Los dos resortes de tensión de la [[12|bisagra]].",
      "Te ayudan a levantar el asiento y lo sostienen abierto.", ["El asiento no se queda abierto y se cae.", "Cuesta levantarlo."],
      [["edad", "Pierden fuerza."], ["maluso", "Estirados de más al desengancharlos."]],
      "cambia", "Flojos o estirados, los dos nuevos a la vez.", "taller", "Cuando el asiento no se quede abierto.",
      ["Resorte flojo → el asiento se cierra solo → te golpea la mano o la cabeza."], ["12", "16"], None, C_LUGAR)
ficha("16", "Pasador de la bisagra", "El pasador que cruza la [[12|bisagra]]: el eje donde gira el asiento.", "Une la bisagra al baúl y la deja girar.",
      ["Juego o chillido al abrir el asiento."], [["edad", "Se gasta y queda con juego."], ["suciedad", "Seco y con polvo, chilla."]],
      "reutiliza", "Sano se vuelve a poner con un poco de grasa; gastado, nuevo.", "taller", "Cuando saques la bisagra.",
      ["Pasador gastado → la bisagra baila → el asiento cierra torcido."], ["12", "17"], None, C_LUGAR)
ficha("17", "Grapa del pasador", "El seguro que traba el [[16|pasador]] en la [[12|bisagra]].", "Impide que el pasador se salga.",
      ["Pasador que se corre de lado."], [["maluso", "Se abre al sacarla."]], "cambia", "Deformada, nueva: es barata.", "taller", "Cuando saques la bisagra.",
      ["Grapa perdida → el pasador se sale → el asiento queda suelto adelante."], ["16"], None, C_LUGAR)

# ---------- herramientas y calcomanía ----------
ficha("37", "Bandeja de las herramientas", "La bandeja plástica dentro del [[7|baúl]] (el catálogo dice «tapa 2») donde van la [[40|llave de bujía]] y el [[41|destornillador]], con un [[38|tornillo]].",
      "Guarda el juego de herramientas de la moto en su sitio (pág. 9-1).", ["Herramientas sueltas que suenan en el baúl."], [["maluso", "Perder el tornillo deja la bandeja suelta."]],
      "reutiliza", "Sana se vuelve a poner; partida, nueva.", "facil", "Comprueba que las herramientas estén en su lugar antes de un viaje.",
      ["Sin bandeja → las herramientas ruedan → rayan el baúl y se pierden."], ["38", "40", "41"], {"sirve": "ok"}, C_HERR + C_LUGAR)
ficha("38", "Tornillo de la bandeja de las herramientas", "El tornillo Allen de cabeza redonda de la [[37|bandeja]].", "La sujeta al baúl.",
      ["Bandeja suelta."], [["maluso", "Apretado de más barre el plástico."]], "reutiliza", "Sano se vuelve a poner, sin forzar.", "facil",
      "Cuando saques las herramientas.", ["Tornillo perdido → la bandeja se suelta → las herramientas se pierden."], ["37"], None, C_LUGAR)
ficha("40", "Llave de bujía", "La llave de tubo del juego de herramientas (el catálogo dice «caja de bujía»).",
      "Saca y pone la bujía; la giras con el [[41|destornillador]] metido de través.", ["El tubo resbala en la bujía."],
      [["maluso", "Girar torcido redondea el tubo o parte la porcelana de la bujía."]], "cambia", "Redondeada, nueva.", "facil",
      "Bujía: luz de 0,8–0,9 mm y 13 N·m al ponerla (pág. 9-11).", ["Tubo torcido → se parte la porcelana → la bujía falla."], ["41", "37"], {"cuando": "ok"}, C_HERR)
ficha("41", "Destornillador del juego de herramientas", "El destornillador del juego de herramientas (el catálogo dice «driver»).",
      "Para tornillos de la moto y, metido en la [[40|llave de bujía]], de palanca para girarla.", ["Punta gastada que resbala."],
      [["maluso", "Usarlo de palanca en otras cosas lo dobla."]], "cambia", "Gastado o doblado, nuevo.", "facil", "Antes de un viaje: que esté en la bandeja.",
      ["Punta gastada → barre las cabezas de los tornillos → no salen."], ["40", "37"], None, C_HERR)
ficha("42", "Calcomanía de las llantas", "La calcomanía con la presión de las llantas, bajo el [[1|asiento]], en el [[7|baúl]].",
      "Te recuerda la presión en frío: 150 kPa (22 psi) adelante y 250 kPa (36 psi) atrás.", ["Calcomanía borrada o despegada."],
      [["edad", "El calor del baúl la despega."]], "cambia", "Borrada, nueva: es barata.", "facil",
      "Antes de cada uso: revisa la presión con las llantas frías (pág. 9-20).", ["Calcomanía borrada → presión a ojo → la llanta se gasta y la moto se va de lado."],
      ["7"], {"sirve": "ok", "cuando": "ok"}, C_LLANTA + C_LUGAR)

# ---------- batería ----------
ficha("33", "Tapa de la batería", "La tapa plástica adelante en el [[7|baúl]], con dos [[34|tornillos]], que cubre la batería.",
      "Protege la batería y sus bornes de lo que guardes y del agua.", ["Tapa suelta.", "Agua o sucio sobre los bornes."],
      [["maluso", "Sin la tapa, algo de metal en el baúl puede tocar los bornes y hacer corto."]],
      "reutiliza", "Sana se vuelve a poner; partida, nueva.", "facil", "Al revisar la batería: comprueba que sus cables estén apretados (pág. 9-28).",
      ["Tapa suelta → algo metálico toca los bornes → corto y chispa."], ["34", "18", "7"], {"que": "ok", "cuando": "ok"}, C_BAT + C_LUGAR)
ficha("34", "Tornillos de la tapa de la batería", "Los dos tornillos de rosca para plástico de la [[33|tapa de la batería]].", "La sujetan al baúl.",
      ["Tapa suelta."], [["maluso", "Apretados de más barren el plástico."]], "reutiliza", "Sanos se vuelven a poner, sin forzar.", "facil",
      "Cuando revises la batería.", ["Tornillo barrido → la tapa vibra → se suelta."], ["33"], None, C_LUGAR)
ficha("18", "Soporte de la batería", "La platina que sujeta la batería en su espacio, bajo la [[33|tapa]].", "No deja que la batería salte en los huecos.",
      ["Batería que suena.", "La moto se apaga en un hueco (borne flojo)."], [["maluso", "No volver a ponerlo al cambiar la batería."]],
      "reutiliza", "Sano se vuelve a poner siempre.", "taller", "Cada vez que saques la batería.",
      ["Sin soporte → la batería salta → el borne se afloja → la moto se apaga andando."], ["20", "33"], None, C_BAT + C_LUGAR)
ficha("20", "Tornillos del soporte de la batería", "Los dos tornillos con arandela del [[18|soporte de la batería]].", "Aprietan el soporte.",
      ["Batería suelta."], [["maluso", "Perdidos al cambiar la batería."]], "reutiliza", "Sanos se vuelven a poner.", "taller",
      "Cada vez que saques la batería.", ["Tornillo perdido → el soporte se suelta → la batería salta."], ["18"], None, C_LUGAR)

# ---------- asidero ----------
ficha("27", "Asidero", "El asidero de atrás del asiento, donde se agarra el pasajero.",
      "Le sirve al pasajero para sujetarse con las dos manos y a ti para mover la moto a mano.", ["Asidero flojo o que suena.", "Grietas junto a los pernos."],
      [["maluso", "Levantar la moto de él para subirla a un andén lo afloja."], ["golpe", "Una caída lo raya o lo parte."]],
      "reutiliza", "Sano se vuelve a poner; rajado, nuevo. Pernos a 17 N·m.", "facil", "Al armar: pernos a 17 N·m (pág. 9-33). " + FIJ,
      ["Pernos flojos → el asidero se mueve → el pasajero pierde de dónde agarrarse."], ["28", "29", "30", "31", "32"],
      {"sirve": "ok", "cuando": "ok"}, C_ASID + C_PASAJ + C_FIJ)
ficha("28", "Pernos del asidero", "Los cuatro pernos con brida y cabeza hueca del [[27|asidero]].", "Unen el asidero al chasis.",
      ["Asidero flojo."], [["maluso", "Sin torque, se aflojan; de más, se barre la rosca."]],
      "reutiliza", "Sanos se vuelven a poner a 17 N·m (pág. 9-33).", "facil", "Al armar: 17 N·m (pág. 9-33).",
      ["Perno flojo → el asidero se mueve → raja el plástico de alrededor."], ["27", "29"], {"porque": "ok", "cuando": "ok"}, C_ASID)
ficha("29", "Arandelas del asidero", "Las cuatro arandelas planas bajo los [[28|pernos del asidero]].", "Reparten el apriete sobre el [[27|asidero]].",
      ["Marcas o grietas bajo la cabeza del perno."], [["maluso", "Olvidarlas al armar."]], "reutiliza", "Sanas se vuelven a poner.", "facil",
      "Cuando saques el asidero.", ["Sin arandela → el perno se clava → raja el asidero."], ["28", "27"], None, C_LUGAR)
ficha("30", "Collares delgados del asidero", "Los dos collares de acero más delgados que van con los [[28|pernos del asidero]].",
      "Fijan la altura del asidero para que el apriete no aplaste los [[32|cauchos]].", ["Asidero que se hunde o baila."], [["maluso", "Cambiados de lugar con los gruesos."]],
      "reutiliza", "Sanos se vuelven a poner en el mismo lugar.", "facil", "Cuando saques el asidero: no los cambies con los [[31|gruesos]].",
      ["Collar en otro lugar → el caucho se aplasta → el asidero vibra."], ["28", "31", "32"], None, C_LUGAR)
ficha("31", "Collares gruesos del asidero", "Los dos collares de acero más gruesos que van con los [[28|pernos del asidero]].",
      "Fijan la altura del asidero para que el apriete no aplaste los [[32|cauchos]].", ["Asidero que se hunde o baila."], [["maluso", "Cambiados de lugar con los delgados."]],
      "reutiliza", "Sanos se vuelven a poner en el mismo lugar.", "facil", "Cuando saques el asidero: no los cambies con los [[30|delgados]].",
      ["Collar en otro lugar → el caucho se aplasta → el asidero vibra."], ["28", "30", "32"], None, C_LUGAR)
ficha("32", "Cauchos del asidero", "Los cuatro cauchos donde se apoya el [[27|asidero]].", "Lo aíslan del chasis y quitan la vibración.",
      ["Asidero que vibra o suena."], [["edad", "Se endurecen y se rajan."]], "cambia", "Rajados, nuevos: son baratos.", "facil",
      "Cuando saques el asidero.", ["Caucho rajado → el asidero vibra → se aflojan los pernos."], ["27", "30", "31"], None, C_LUGAR)

# ---------- cerradura y cables ----------
ficha("22", "Cerradura del asiento", "El seguro atrás del [[7|baúl]], bajo su [[25|tapa]], que agarra el gancho de la cola del [[1|asiento]].",
      "Traba el asiento cerrado; la sueltan el [[21|cable del botón]] o la [[39|guaya de emergencia]].",
      ["El asiento no traba y salta en los huecos.", "No abre ni con el botón ni con la llave mecánica."],
      [["suciedad", "Polvo y óxido la traban."], ["maluso", "Cerrar de un golpe con algo atravesado la tuerce."]],
      "cambia", "Trabada, se limpia y lleva un poco de lubricante seco; torcida, nueva.", "taller",
      "Antes de andar: comprueba que el asiento quedó trabado (pág. 6-17).",
      ["Cerradura sucia → no agarra el gancho → el asiento se abre andando."], ["1", "21", "39", "23", "25"], {"cuando": "ok"}, C_ABRIR + C_LUGAR)
ficha("23", "Tornillos de la cerradura", "Los dos tornillos con brida y cabeza hueca de la [[22|cerradura]].", "La sujetan firme.",
      ["Cerradura floja: el asiento cierra torcido."], [["maluso", "Sin torque se aflojan con la vibración."]], "reutiliza", "Sanos se vuelven a poner. " + TORQ, "taller",
      FIJ, ["Tornillo flojo → la cerradura se corre → no traba."], ["22"], {"cuando": "ok"}, C_FIJ)
ficha("24", "Tope del asiento", "El tope de caucho junto a la [[22|cerradura]].", "Apoya la cola del asiento cerrado para que no golpee ni suene.",
      ["La cola del asiento suena en los huecos."], [["edad", "Se endurece o se cae."]], "cambia", "Perdido, nuevo: es barato.", "facil",
      "Cuando el asiento suene atrás.", ["Tope perdido → el asiento golpea → la cerradura se gasta."], ["22", "1"], None, C_LUGAR)
ficha("25", "Tapa de la cerradura", "La tapa plástica que cubre la [[22|cerradura]], sujeta con dos [[26|remaches]].", "La protege de golpes y de lo que guardes en el baúl.",
      ["Tapa suelta.", "Cosas que traban la cerradura."], [["maluso", "Remaches arrancados sin empujar el centro."]],
      "reutiliza", "Sana se vuelve a poner con remaches nuevos.", "taller", "Cuando saques la cerradura.",
      ["Tapa suelta → algo del baúl se mete en la cerradura → no abre."], ["26", "22"], None, C_LUGAR)
ficha("26", "Remaches de la tapa de la cerradura", "Los dos remaches de presión de la [[25|tapa de la cerradura]].", "La sujetan sin tornillos.",
      ["Tapa suelta."], [["maluso", "Sacados sin empujar el centro, se parten."]], "cambia", REM, "taller", "Cuando saques la tapa.",
      ["Remache partido → la tapa se suelta → algo traba la cerradura."], ["25"], None, C_LUGAR)
ficha("21", "Cable del botón del asiento", "El cable que va del interruptor principal (el botón del asiento) a la [[22|cerradura del asiento]], sujeto por una [[13|grapa]].",
      "Con el interruptor en «OPEN», al pulsar el botón del asiento tira del seguro de la cerradura y suelta el asiento.",
      ["Pulsas el botón del asiento y el asiento no se suelta.", "Hay que pulsar varias veces."],
      [["edad", "Se estira o se oxida por dentro."], ["maluso", "Pellizcado al poner el baúl."]],
      "cambia", "Estirado o trabado, nuevo; mientras, ábrelo con la llave mecánica (pág. 6-17).", "taller", "Cuando el botón no suelte el asiento.",
      ["Cable estirado → la cerradura no suelta → no llegas a la batería ni al baúl."], ["22", "13"], {"sirve": "ok"}, C_ABRIR + C_LUGAR)
ficha("13", "Grapa del cable del botón", "La grapa que sujeta el [[21|cable del botón]] en su recorrido.", "Lo guía sin que roce ni se enrede.",
      ["Cable suelto que roza."], [["edad", "El plástico se quiebra."]], "cambia", "Partida, nueva: es barata.", "taller", "Cuando saques la cerradura.",
      ["Grapa partida → el cable roza → se pela y se traba."], ["21"], None, C_LUGAR)
ficha("39", "Guaya de emergencia del asiento", "La guaya que va de la cerradura de emergencia (fig. 15), bajo el guardabarros, a la [[22|cerradura del asiento]].",
      "Con la batería descargada, la llave mecánica tira de ella y abre el asiento para llegar a la batería.",
      ["La llave mecánica gira y el asiento no abre."], [["edad", "El barro la oxida y se traba."], ["maluso", "Desconectada al trabajar atrás."]],
      "cambia", "Trabada o rota, nueva: sin ella no hay cómo abrir con la batería descargada.", "taller",
      "De vez en cuando, prueba abrir con la llave mecánica y vuelve a poner la tapa de la bocallave (pág. 6-17).",
      ["Guaya oxidada → la llave no abre → con la batería descargada no llegas a ella."], ["22"], {"sirve": "ok", "cuando": "ok"}, C_ABRIR + C_LUGAR)

# ---------- baúl ----------
ficha("7", "Baúl", "El baúl plástico bajo el [[1|asiento]], con el espacio de la batería adelante. Algunos cascos no caben (pág. 6-18).",
      "Guarda tus cosas, hasta 5 kg, y lleva la [[33|tapa de la batería]], las [[37|herramientas]] y la [[22|cerradura]].",
      ["Agua en el fondo.", "Baúl rajado o que suena.", "Lo guardado sale caliente."],
      [["maluso", "Más de 5 kg o cosas pesadas sueltas rajan el fondo."], ["golpe", "Una caída lo raja por los tornillos."]],
      "cambia", "Rajado, nuevo: el agua llega a la batería y al arnés.", "taller",
      "No pases de 5 kg; no guardes nada inflamable ni sensible al calor: se calienta con el sol y el motor (pág. 6-19).",
      ["Más de 5 kg → el fondo se raja → entra agua y polvo."], ["1", "9", "19", "33", "37", "35"], {"que": "ok", "sirve": "ok", "cuando": "ok"}, C_BAUL + C_LUGAR)
ficha("8", "Cauchos de los tornillos del baúl", "Las dos placas de caucho bajo los [[9|tornillos]] de adelante del [[7|baúl]].", "Aíslan el baúl para que no vibre.",
      ["Baúl que suena adelante."], [["edad", "Se aplastan."]], "reutiliza", "Sanas se vuelven a poner; aplastadas, nuevas.", "taller",
      "Cuando saques el baúl.", ["Caucho aplastado → el baúl vibra → se raja por el tornillo."], ["9", "7"], None, C_LUGAR)
ficha("9", "Tornillos del baúl", "Los cuatro tornillos del borde del [[7|baúl]].", "Lo sujetan al chasis.",
      ["Baúl que suena o se mueve."], [["maluso", "Apretados de más rajan el plástico."]], "reutiliza", "Sanos se vuelven a poner. " + TORQ, "taller",
      FIJ, ["Tornillo flojo → el baúl vibra → se raja."], ["7", "10", "8"], {"cuando": "ok"}, C_FIJ)
ficha("10", "Tuercas de resorte del baúl", "Las cuatro grapas metálicas con rosca donde entran los [[9|tornillos del baúl]].",
      "Reciben la rosca del tornillo sin una tuerca suelta.", ["Tornillo que gira loco."], [["maluso", "Apretadas de más, se abren."]],
      "cambia", "Abierta, nueva: es barata.", "taller", "Cuando saques el baúl.", ["Grapa abierta → el tornillo no aprieta → el baúl vibra."], ["9"], None, C_LUGAR)
ficha("11", "Tapón del baúl", "El tapón de caucho que cierra un hueco del [[7|baúl]].", "Tapa el hueco para que no entre agua ni polvo.",
      ["Polvo o agua por ese hueco."], [["edad", "Se reseca y se cae."]], "cambia", "Perdido, nuevo: es barato.", "facil", "Cuando limpies el baúl.",
      ["Tapón perdido → entra barro → se ensucia lo guardado."], ["7"], None, C_LUGAR)
ficha("19", "Mangueras de drenaje del baúl", "Las dos mangueras que salen del fondo del [[7|baúl]].",
      "Sacan el agua que entra al baúl al lavar la moto o con lluvia.", ["Agua estancada en el fondo del baúl."],
      [["suciedad", "Barro o insectos las tapan."]], "cambia", "Tapadas, se soplan; rajadas, nuevas. Nunca las tapes.", "taller",
      "Cuando haya agua en el baúl: sóplalas.", ["Drenaje tapado → el agua se queda → se moja lo guardado."], ["7"], None, C_BAUL + C_LUGAR)
ficha("35", "Faldón", "La lámina de caucho bajo la cola del [[7|baúl]], con tres [[36|remaches]].",
      "Ataja el barro y el agua que lanza la llanta trasera hacia el baúl.", ["Barro bajo el baúl y en la cola."], [["golpe", "Un andén o un hueco lo rasga."]],
      "cambia", "Rasgado, nuevo.", "taller", "Cuando laves la moto: míralo.", ["Faldón roto → el barro sube → ensucia el baúl y la cerradura."], ["36", "7"], None, C_LUGAR)
ficha("36", "Remaches del faldón", "Los tres remaches de presión del [[35|faldón]].", "Lo sujetan al baúl sin tornillos.",
      ["Faldón suelto que golpea."], [["maluso", "Sacados sin empujar el centro, se parten."]], "cambia", REM, "taller", "Cuando saques el faldón.",
      ["Remache partido → el faldón golpea la llanta → se rasga."], ["35"], None, C_LUGAR)

d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Cerrado.</b> La [[22|cerradura]] agarra el gancho de la cola del [[1|asiento]] y el [[5|empaque]] cierra el [[7|baúl]]: no entra agua y nadie lo abre sin la llave.", "s": {"t": "cerrado y trabado", "kg": 2}},
    {"t": "<b>2 · Botón del asiento.</b> Con el interruptor en «OPEN», pulsas el botón del asiento: el [[21|cable del botón]] tira del seguro y la cerradura suelta el gancho (págs. 3-9 y 6-17).", "s": {"suelto": 1, "cable": 1, "kg": 2, "t": "el cable suelta el seguro"}},
    {"t": "<b>3 · Abrir.</b> Levantas la cola del asiento: gira en la [[12|bisagra]] y los [[15|resortes]] lo sostienen abierto. No te apoyes en él: la bisagra se tuerce.", "s": {"abierto": 1, "suelto": 1, "kg": 2, "t": "abierto: los resortes lo sostienen"}},
    {"t": "<b>4 · Sin batería.</b> Con la batería descargada el botón no sirve: la llave mecánica en la cerradura de emergencia tira de la [[39|guaya]] y abre igual (pág. 6-17).", "s": {"suelto": 1, "guaya": 1, "kg": 2, "t": "la guaya suelta el seguro"}},
    {"t": "<b>5 · Cerrar.</b> Hasta 5 kg en el baúl y nada inflamable (pág. 6-19). Empuja la cola hacia abajo hasta que encaje y comprueba que quedó trabado antes de andar.", "s": {"kg": 5, "t": "5 kg: el máximo"}},
]}
d["textos"] = {"pestanasAria": "Qué ver del asiento y el baúl",
               "laminaAria": "Dibujo simplificado, de lado izquierdo, del asiento abierto y el baúl de la NMAX 155: la bisagra con sus resortes adelante, la tapa de la batería y las herramientas adentro, el asidero y la cerradura atrás, y los cables del seguro abajo. Cada grupo abre sus piezas.",
               "introFunciona": "Cómo se suelta el asiento con el botón o con la llave mecánica, cómo se sostiene abierto y cuánto aguanta el baúl.",
               "introCadenas": "Casi todo empieza en un empaque reseco, un cable estirado o un asiento que no quedó trabado.",
               "introCuando": "Antes de andar, el asiento trabado; en el baúl, hasta 5 kg; los pernos del asidero, a 17 N·m; las fijaciones, cada 6.000 km o 6 meses."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 20", "titulo": "Asiento y baúl · Yamaha NMAX 155",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 20 del catálogo de partes (NMAX BBE4). Bajo el asiento va la batería: contacto apagado y nada metálico sobre sus bornes."}
d["visor"] = {"titulo": "Asiento y baúl", "sub": "Lámina 20 · 42 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques: manual del propietario (asidero) y manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Empaque reseco", "p": [["5", "El caucho del asiento se reseca y se despega del borde."], ["7", "Al lavar o con lluvia entra agua al baúl y se moja lo guardado."], ["33", "El agua llega a la tapa de la batería y sulfata los bornes: la moto prende mal."]]},
    {"t": "Cable del botón estirado", "p": [["21", "El cable se estira o se oxida por dentro."], ["22", "Pulsas el botón del asiento y la cerradura no suelta el asiento."], ["39", "Toca abrir con la llave mecánica; si la guaya también está trabada, no llegas a la batería."]]},
    {"t": "Asiento sin trabar", "p": [["24", "Falta el tope o algo quedó atravesado y el asiento no baja del todo."], ["22", "La cerradura no agarra el gancho de la cola."], ["1", "El asiento se abre andando: lo guardado se cae y te distrae."]]},
]
d["cuando"] = [
    {"que": "Asiento trabado", "cuando": "<b>Antes de andar</b>: empuja la cola hasta que encaje y comprueba que quedó sujeto.", "fuente": f"{PROP}, pág. 6-17 {OK}"},
    {"que": "Carga del baúl", "cuando": "Hasta <b>5 kg</b>; nada inflamable ni sensible al calor; lo húmedo, en bolsa.", "fuente": f"{PROP}, pág. 6-19 {OK}"},
    {"que": "Pernos del asidero", "cuando": "Al armar: <b>17 N·m</b>.", "fuente": f"{PROP}, pág. 9-33 {OK}"},
    {"que": "Presión de las llantas (calcomanía)", "cuando": "Antes de cada uso, en frío: <b>150 kPa</b> adelante y <b>250 kPa</b> atrás.", "fuente": f"{PROP}, pág. 9-20 {OK}"},
    {"que": "Cables de la batería", "cuando": "Comprobar que estén apretados cuando abras la tapa.", "fuente": f"{PROP}, pág. 9-28 {OK}"},
    {"que": "Fijaciones del chasis: comprobar", "cuando": "Cada <b>6.000 km o 6 meses</b>, en el concesionario: baúl, asidero y cerradura incluidos.", "fuente": f"{PROP}, fila 13 (pág. 9-5) {OK}"},
]
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos: {CAT}.",
               f"Apertura con «OPEN» y el botón del asiento o con la llave mecánica, cierre y comprobación antes de andar (págs. 3-9 y 6-17); baúl de 5 kg máximo, calor y humedad (págs. 6-18 y 6-19); asidero y sus pernos a 17 N·m (págs. 9-32 y 9-33); agarre del pasajero (pág. 1-2); herramientas (pág. 9-1) y bujía (pág. 9-11); presión de las llantas (pág. 9-20); batería bajo el asiento (págs. 9-28 y 9-29); fijaciones cada 6.000 km o 6 meses (fila 13, pág. 9-5): {PROP}."],
    "aproximado": ["Dibujo simplificado, de lado izquierdo y un poco desde arriba, con el asiento abierto (el plano lo muestra desarmado de tres cuartos).",
                   "Recorrido de los dos cables del seguro, lugar de la cerradura, del tope, de la calcomanía y de la bandeja de las herramientas: deducidos del plano.",
                   "Que el gancho 14 («gancho de cuerda») sea el portacascos; función de las mangueras 19 (drenaje), la tapa 37 (bandeja de las herramientas), los collares 30/31 y el faldón 35: deducida del plano y del nombre.",
                   "Orden del desarme (batería, asidero, asiento, bisagra, cerradura y baúl): práctica de taller; no hay manual de servicio de la NMAX en la carpeta.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": [f"{CAT}.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques del asiento, la bisagra, la cerradura y los tornillos del baúl: no hay manual de servicio de la NMAX (el del asidero, 17 N·m, sí está).",
                   "Confirmar con una foto el lugar del portacascos 14 y dónde van los tacos 3/4 y si las mangueras 19 son drenajes del baúl.",
                   "Recorrido del cable del botón 21 hasta el interruptor principal y qué hay que quitar adelante para cambiarlo.",
                   "«Cuándo» sin tarea en garaje/intervalos (asiento, baúl, asidero): filas tomadas del manual del propietario.",
                   "3D: ninguno (las piezas se entienden en el dibujo)."]
G["con3d"] = []
G["inicio"] = "Piezas del asiento y el baúl"
d["radioToqueMin"] = 9

# ---------- números del armado: colocación automática ----------
X0, Y0, X1, Y1 = 60, 80, 860, 690
puestos = []
for p in d["piezas"]:
    if p.get("vis") != "arm":
        continue
    ax, ay = p["anc"]
    mejor = None
    for r in (38, 52, 66, 82, 100, 120, 140, 160):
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
