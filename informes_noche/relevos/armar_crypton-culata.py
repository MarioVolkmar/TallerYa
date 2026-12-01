"""Arma motor/datos/crypton-culata.json (Crypton FI 115, fig. 1: culata, tapa de la culata y cilindro).
Parte de datos/crypton-culata.remap.json (cb125f-culata remapeada) y del .esqueleto.json; nunca de su propia salida.
El arte se arma aparte: relevos/arte_crypton-culata/ (cabeza.js + funciona.js de la CB). Correr desde cualquier carpeta."""
import json, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-culata"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.remap.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = e[k]

TALLER = "manual de taller Crypton FI 115"
PROP = "manual del propietario Crypton FI (T115FL-5)"

# ---------- piezas (orden de pintura: lo último tapa lo anterior) ----------
def com(i, tipo, p, anc, et, oculto=False, vis="arm"):
    q = {"id": i, "n": i, "comun": tipo, "p": p, "anc": anc, "et": et, "vis": vis}
    if oculto:
        q["oculto"] = True
    return q
def art(i, f, anc, et, vis="arm"):
    return {"id": i, "n": i, "arte": f, "anc": anc, "et": et, "vis": vis}

d["piezas"] = [
    art("17", "arteEmpaqueBase", [520, 574], [80, 14]),
    art("16", "arteCilindro", [540, 512], [84, 0]),
    com("14", "pasador", {"x": 380, "y": 452, "r": 5, "largo": 12, "copias": [[0, 0], [150, 0]]}, [530, 452], [52, 22], oculto=True),
    art("13", "arteEmpaque", [560, 455], [72, -4]),
    art("1", "arteCulata", [342, 396], [-74, 0]),
    com("6", "tornillo", {"x": 358, "y": 437, "cabeza": 4, "brida": 0, "largo": 22, "d": 8, "copias": [[0, 0], [54, 0]]}, [358, 437], [-62, 24]),
    art("2", "arteGuias", [410, 350], [-46, -6]),
    com("3", "seguro", {"x": 410, "y": 343, "r": 7, "copias": [[0, 0], [80, 0]]}, [490, 343], [40, 6], oculto=True),
    com("5", "arandela", {"x": 556, "y": 372, "r": 9, "ri": 4}, [556, 372], [44, 24], oculto=True),
    com("4", "tornillo", {"x": 556, "y": 372, "cabeza": 6, "brida": 7, "largo": 14, "d": 8}, [556, 372], [99, 6]),
    com("15", "tornillo", {"x": 342, "y": 336, "cabeza": 7, "brida": 8, "largo": 105, "d": 6, "tipo": "allen", "copias": [[0, 0], [236, 0]]}, [342, 336], [-62, -2]),
    com("11", "tuerca", {"x": 410, "y": 334, "r": 9, "alto": 14, "copias": [[0, 0], [110, 0], [24, -12], [134, -12]]}, [520, 334], [10, -70], oculto=True),
    art("10", "arteEmpaqueTapa", [570, 334], [66, -27]),
    art("7", "arteTapa", [540, 300], [56, -40]),
    com("9", "arandela", {"x": 410, "y": 306, "r": 8, "ri": 4, "copias": [[0, 0], [116, 0]]}, [526, 306], [36, -4], oculto=True),
    com("8", "tornillo", {"x": 410, "y": 306, "cabeza": 6, "brida": 7, "largo": 30, "d": 6, "copias": [[0, 0], [116, 0]]}, [410, 306], [-22, -46]),
    art("12", "arteBujia", [356, 262], [-44, -18]),
]
d["encuadreArmado"] = [185, 190, 540, 420]
d["contexto"] = []
d["ocultas"] = ["2", "3", "5", "9", "10", "11", "14"]

NOM = {"1": "Culata", "2": "Guía de válvula", "3": "Seguro de la guía", "4": "Tapón de la culata", "5": "Junta del tapón",
       "6": "Espárrago del escape", "7": "Tapa de la culata", "8": "Tornillo de la tapa", "9": "Arandela sello",
       "10": "Empaque de la tapa", "11": "Tuerca de la culata", "12": "Bujía", "13": "Empaque de la culata",
       "14": "Pasador guía", "15": "Tornillo allen de la culata", "16": "Cilindro", "17": "Empaque de la base del cilindro"}
d["nombres"] = dict(NOM)
d["ordenChips"] = ["12", "7", "10", "8", "9", "1", "13", "14", "11", "15", "6", "2", "3", "4", "5", "16", "17"]

# ---------- pasos del desarme ----------
d["pasos"] = [
    {"m": {"12": [-150, -40]},
     "t": "<b>Bujía.</b> Con el motor frío, quita el capuchón y saca la [[12|bujía]] con la llave de bujías. Al armar: NGK CR6HSA · 0,6–0,7 mm · rosca a mano y 12,5 N·m."},
    {"m": {"8": [120, -210], "9": [120, -180], "7": [120, -150], "10": [120, -100]},
     "t": "<b>Tapa de la culata.</b> En frío, quita los dos [[8|tornillos]] con sus [[9|arandelas sello]] y levanta la [[7|tapa]]. Al armar: [[10|empaque]] y arandelas sanos (si están duros o aplastados, nuevos) y tornillos al torque del manual de servicio."},
    {"m": {"11": [0, -120], "15": [0, -200]},
     "t": "<b>Tuercas de la culata.</b> Pon el PMS de compresión (marcas del volante y del piñón de levas alineadas), suelta el piñón y amarra la cadena con alambre (fig. 4). Afloja los 2 [[15|tornillos allen]] y luego las 4 [[11|tuercas]] en cruz, en 2-3 pasadas."},
    {"m": {"1": [0, -70], "6": [0, -70], "2": [0, -70], "3": [0, -70], "4": [0, -70], "5": [0, -70], "14": [0, -40], "13": [0, -10]},
     "t": "<b>Culata.</b> Sube la [[1|culata]] derecha, sin hacer palanca en las aletas, pasando la cadena por su túnel; tapa la boca del cilindro con un trapo. El [[13|empaque]] va nuevo siempre; guarda los dos [[14|pasadores]]."},
    {"m": {"2": [-190, 70], "3": [-190, 30], "4": [120, 10], "5": [150, 30]},
     "t": "<b>En el banco.</b> Solo en el taller: primero salen las válvulas (fig. 3); las [[2|guías]] se sacan con extractor y la culata calentada a 100 °C. El [[4|tapón]] sale solo si gotea, y lleva [[5|junta]] nueva."},
    {"m": {"16": [0, 60], "17": [0, 100]},
     "t": "<b>Cilindro.</b> Con el pistón abajo, saca el [[16|cilindro]] derecho por los espárragos, sujetando el pistón para que no golpee, y tapa el cárter con un trapo. Al armar: [[17|empaque de la base]] nuevo, puntas de los aros repartidas y aceite en la pared."},
]
d["textoArmado"] = "Armado, de tres cuartos: el cilindro abajo, la culata con aletas encima, la tapa arriba y la bujía a la izquierda. Toca un grupo para ver sus piezas."
d["sujeta"] = {"12": ["1"], "8": ["7"], "9": ["7"], "7": ["10", "11"], "10": ["11"], "11": ["1"], "15": ["1"],
               "1": ["13", "14", "16", "2", "4"], "13": ["16"], "14": ["16"], "16": ["17"], "4": ["5"]}

# ---------- grupos v2 ----------
d["v2"] = {"inicio": "Piezas de la culata y el cilindro", "con3d": ["12", "2"], "toqueExtra": [],
           "grupos": [
               {"id": "bujia", "nombre": "Bujía", "piezas": ["12"], "torn": [], "pasos": [0]},
               {"id": "tapa", "nombre": "Tapa de la culata", "corto": "Tapa", "piezas": ["7", "10"],
                "torn": [{"nombre": "Tornillos de la tapa", "corto": "Tornillos", "ids": ["8"], "cant": 2},
                         {"nombre": "Arandelas sello", "corto": "Arandelas", "ids": ["9"], "cant": 2}], "pasos": [1]},
               {"id": "culata", "nombre": "Culata", "piezas": ["1", "13", "14", "2", "3", "5"],
                "torn": [{"nombre": "Tuercas de la culata", "corto": "Tuercas", "ids": ["11"], "cant": 4},
                         {"nombre": "Tornillos allen", "corto": "Allen", "ids": ["15"], "cant": 2},
                         {"nombre": "Espárragos del escape", "corto": "Espárragos", "ids": ["6"], "cant": 2},
                         {"nombre": "Tapón de la culata", "corto": "Tapón", "ids": ["4"], "cant": 1}], "pasos": [2, 3, 4]},
               {"id": "cilindro", "nombre": "Cilindro", "piezas": ["16", "17"], "torn": [], "pasos": [5]},
           ]}

# ---------- fichas ----------
OKC = lambda n: [["ok", f"Nombre, código y cantidad: catálogo Yamaha Crypton FI 115 (BF24), fig. 1, ref. {n}."]]
def F(n, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd, extra=None):
    b = e["fichas"][n]
    f = {"nombre": NOM[n], "cat": b["cat"], "codigo": b["codigo"], "certeza": OKC(n), "que": que, "sirve": sirve,
         "sintomas": sintomas, "fallas": fallas, "decision": decision, "porque": porque, "dif": dif, "cuando": cuando,
         "arrastra": arrastra, "conecta": conecta, "certezaDe": cd}
    if extra:
        f.update(extra)
    return f
AP = {"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}
def cd(**k):
    c = dict(AP); c.update(k); return c

old = d["fichas"]
fi = {}
fi["1"] = F("1", "El bloque de aluminio con aletas que cierra el [[16|cilindro]] por arriba: abajo forma la cámara donde se quema la mezcla y adentro lleva las válvulas, el árbol de levas y los balancines.",
    "Deja entrar la mezcla, saca los gases, sostiene la [[12|bujía]] y pasa el calor al aire por sus aletas.",
    ["Pierde fuerza y le cuesta prender en caliente.", "Aceite por la unión con el cilindro.", "Golpeteo de válvulas o humo azul al acelerar."],
    [["calor", "Si el motor se recalienta, se tuerce y deja de sellar contra el [[13|empaque]]."], ["maluso", "Una bujía apretada de más o torcida le daña la rosca."], ["desgaste", "Las [[2|guías]] y los asientos de válvula se gastan con los km."]],
    "repara", "Una cara torcida se rectifica y una rosca de bujía dañada lleva inserto; si un asiento está picado o la culata rajada, va nueva (el manual pide cambiarla por asientos gastados). Abrirla es trabajo de taller.",
    "taller", "Holgura de válvulas a los 5.000 km y luego cada 4.000 km, en frío y en el taller.",
    ["Recalentamiento → culata torcida → el [[13|empaque]] deja de sellar → pierde compresión."], ["16", "13", "12", "7"],
    cd(cuando="ok", porque="ap"), {"forma3d": old["1"].get("forma3d")} if old["1"].get("forma3d") else None)
fi["2"] = F("2", "Uno de los dos tubitos metidos a presión en la [[1|culata]], uno por válvula: por dentro corre el vástago.",
    "Centra la válvula para que asiente derecha y no deja pasar aceite hacia la cámara.",
    ["Humo azul al arrancar o al soltar el acelerador.", "Bujía con aceite.", "Ruido de válvulas."],
    [["desgaste", "Con los km se agranda por dentro: la válvula baila y no asienta bien."], ["calor", "Un recalentamiento la afloja en la culata."]],
    "cambia", "Se mide la holgura con el vástago: admisión 0,010–0,037 mm (límite 0,080) y escape 0,025–0,052 mm (límite 0,100). Si pasa, guía nueva con extractor y la culata a 100 °C; después se repasa el asiento.",
    "taller", "Se revisa cuando se abre la culata por humo o por pérdida de compresión.",
    ["Guía gastada → la válvula baila → no asienta → pierde compresión."], ["1", "3"],
    cd(porque="ok"), {"forma3d": old["2"].get("forma3d")} if old["2"].get("forma3d") else None)
fi["3"] = F("3", "El anillo de presión que lleva cada [[2|guía]] por fuera.",
    "Hace de tope: la guía entra hasta el seguro y queda a la altura correcta en la [[1|culata]].",
    ["No da síntomas propios: se ve al cambiar las guías."],
    [["maluso", "Se deforma si se saca la guía sin el extractor."]],
    "cambia", "Va nuevo con cada guía nueva; es barato y un seguro abierto deja la guía mal puesta.",
    "taller", "Solo cuando se cambian las guías.", [], ["2", "1"], cd())
fi["4"] = F("4", "Un tornillo de cabeza con brida que cierra un agujero roscado de la [[1|culata]], junto a la bujía en el plano.",
    "Tapa ese agujero para que no salga aceite ni entre mugre.",
    ["Mancha de aceite en la culata, junto al tapón."],
    [["maluso", "Apretarlo de más daña la rosca de aluminio."], ["edad", "La [[5|junta]] se endurece y deja sudar aceite."]],
    "reutiliza", "El tapón se reutiliza si la rosca está sana; lo que se cambia es la junta. Apriétalo con la mano y un toque de llave, sin pasarte.",
    "media", "Solo si gotea o cuando se abre la culata.", [], ["1", "5"], cd())
fi["5"] = F("5", "La junta plana que va debajo del [[4|tapón]] de la culata.",
    "Sella el tapón contra la [[1|culata]].",
    ["Aceite alrededor del tapón."], [["edad", "Se aplasta y se endurece con el calor."]],
    "cambia", "Va nueva cada vez que se saca el tapón: una junta aplastada ya no sella.",
    "media", "Cada vez que se saca el tapón.", [], ["4"], cd())
fi["6"] = F("6", "Los dos tornillos sin cabeza enroscados en la [[1|culata]], abajo, en la boca del escape.",
    "Sostienen el tubo de escape con sus tuercas (fig. 7).",
    ["Ruido de tiros por la unión del escape.", "Escape flojo que vibra."],
    [["calor", "El calor del escape los oxida y se pegan."], ["maluso", "Apretar las tuercas de más los revienta."]],
    "reutiliza", "Se dejan puestos si están sanos. Si uno se revienta, se saca con extractor y va nuevo; con penetrante y paciencia, para no dañar la rosca de la culata.",
    "media", "Se revisan cuando se quita el escape.", ["Espárrago reventado → el escape queda flojo → tiros y ruido."], ["1"], cd())
fi["7"] = F("7", "La tapa de aluminio que cierra la [[1|culata]] por arriba, encima de los balancines; va con dos [[8|tornillos]].",
    "Guarda el aceite que lubrica las levas y los balancines y deja revisar la holgura de válvulas al quitarla.",
    ["Aceite por el borde de la tapa.", "Aceite en los tornillos."],
    [["edad", "El [[10|empaque]] se endurece y deja salir aceite."], ["maluso", "Tornillos apretados de más tuercen la tapa."]],
    "reutiliza", "La tapa dura toda la vida si no se golpea; lo que se cambia es el empaque o las arandelas sello. Al armar, superficies limpias y sin silicona de más.",
    "media", "Se quita para revisar la holgura de válvulas: a los 5.000 km y luego cada 4.000 km.",
    ["Tapa mal apretada → empaque que no sella → aceite en el motor."], ["1", "8", "10"], cd(cuando="ok"))
fi["8"] = F("8", "Los dos tornillos que sujetan la [[7|tapa]] de la culata, cada uno con su [[9|arandela sello]].",
    "Aprietan la tapa contra la culata.", ["Aceite en la cabeza de los tornillos."],
    [["maluso", "Si se aprietan de más, barren la rosca de la culata o aplastan la arandela."]],
    "reutiliza", "Se reutilizan si la rosca está sana. Al armar: torque del manual de servicio, parejo en los dos.",
    "media", "Cada vez que se quita la tapa.", [], ["7", "9"], cd())
fi["9"] = F("9", "La arandela con caucho que va debajo de cada [[8|tornillo]] de la tapa.",
    "Sella el paso del tornillo para que no salga aceite.", ["Aceite alrededor de los tornillos de la tapa."],
    [["edad", "El caucho se endurece con el calor y deja de sellar."]],
    "cambia", "Si está dura, rajada o aplastada, va nueva; son baratas y se cambian con el empaque.",
    "media", "Cuando se quita la tapa, si está dura o aplastada.", [], ["8", "7"], cd())
fi["10"] = F("10", "El cordón de caucho con la forma del borde de la [[7|tapa]].",
    "Sella la tapa contra la [[1|culata]].", ["Aceite por el borde de la tapa."],
    [["edad", "Con el calor se endurece y se encoge."], ["maluso", "Mal puesto en la ranura, queda pellizcado y gotea."]],
    "cambia", "Si está duro, roto o aplastado, va nuevo. Al armar, bien metido en su ranura.",
    "media", "Cada vez que se quita la tapa, se revisa.", [], ["7", "1"], cd())
fi["11"] = F("11", "Una de las cuatro tuercas que aprietan la [[1|culata]] contra el [[16|cilindro]], en los espárragos que salen del cárter; quedan debajo de la [[7|tapa]].",
    "Aprietan la culata, el [[13|empaque]] y el cilindro contra el cárter.",
    ["Aceite o compresión que se escapa por la unión de la culata."],
    [["maluso", "Apretarlas sin orden o en caliente tuerce la culata."]],
    "reutiliza", "Se reutilizan si la rosca está sana. Al armar: en cruz, en dos o tres pasadas, en frío y con el torque del manual de servicio.",
    "taller", "Se sueltan cuando se abre la culata.", ["Tuercas sin orden → culata torcida → el empaque no sella."], ["1", "16", "15"], cd())
fi["12"] = F("12", "La pieza que salta la chispa dentro de la cámara de la [[1|culata]].",
    "Enciende la mezcla en el momento justo.",
    ["Prende mal en frío.", "Tironea al acelerar.", "Gasta más gasolina."],
    [["desgaste", "Los electrodos se gastan y la separación pasa de 0,7 mm."], ["calor", "Una mezcla pobre la deja blanca; una rica, negra de hollín."]],
    "cambia", "Se limpia y se calibra en cada servicio desde los 3.000 km y va nueva cada 6.000 km: NGK CR6HSA, 0,6–0,7 mm, 12,5 N·m. Ponla y sácala con el motor frío.",
    "facil", "Limpiar y calibrar en cada servicio; cambiar cada 6.000 km.",
    ["Bujía gastada → chispa débil → tironea y gasta más."], ["1"], cd(porque="ok", cuando="ok"),
    {"forma3d": old["12"].get("forma3d")} if old["12"].get("forma3d") else None)
fi["13"] = F("13", "La lámina metálica que va entre la [[1|culata]] y el [[16|cilindro]].",
    "Sella la cámara de combustión y los pasos de aceite entre las dos piezas.",
    ["Pierde compresión y fuerza.", "Aceite o tiros por la unión de la culata."],
    [["calor", "Un recalentamiento la quema."], ["maluso", "Tuercas sin orden o reutilizarla la dejan sin sellar."]],
    "cambia", "Va nueva cada vez que se abre la culata: una usada ya quedó aplastada y no vuelve a sellar.",
    "taller", "Cada vez que se abre la culata.", ["Empaque quemado → pierde compresión → cuesta prender."], ["1", "16", "14"], cd())
fi["14"] = F("14", "Los dos casquillos huecos que entran a la vez en el [[16|cilindro]] y en la [[1|culata]].",
    "Centran la culata sobre el cilindro para que el [[13|empaque]] quede parejo.",
    ["No da síntomas propios: si falta uno, la culata queda corrida y el empaque se sopla."],
    [["maluso", "Se pierden al desarmar o caen al cárter."]],
    "reutiliza", "Se reutilizan; no se arma sin ellos. Si uno se pega en la culata, sale con alicate y penetrante, sin rayar la cara.",
    "taller", "Se revisan cada vez que se abre la culata.", [], ["1", "16", "13"], cd())
fi["15"] = F("15", "Los dos tornillos allen que unen la [[1|culata]] y el [[16|cilindro]] con el cárter, aparte de las cuatro tuercas.",
    "Completan el apriete del lado donde no llegan las [[11|tuercas]].",
    ["Aceite por la unión de la culata de ese lado."],
    [["maluso", "Apretarlos antes que las tuercas tuerce la culata."]],
    "reutiliza", "Se reutilizan si la rosca y el allen están sanos. Al desarmar salen antes que las tuercas; al armar van después, con el torque del manual de servicio.",
    "taller", "Se sueltan cuando se abre la culata.", [], ["1", "16", "11"], cd())
fi["16"] = F("16", "El bloque de aluminio con aletas donde sube y baja el pistón; al lado lleva el túnel de la cadena de distribución.",
    "Guía al pistón y sus aros, aguanta la presión de la explosión y pasa el calor al aire por sus aletas.",
    ["Humo azul y gasto de aceite.", "Pierde fuerza y le cuesta prender.", "Golpeteo del pistón en frío."],
    [["desgaste", "La pared se gasta con los km y queda ovalada."], ["maluso", "Sin aceite o con filtro de aire roto, se raya."], ["calor", "Un recalentamiento pega el pistón y raya la pared."]],
    "repara", "Se mide con el pistón: juego de 0,020–0,035 mm y límite de 0,15 mm. Si pasa el límite, el taller cambia el pistón o rectifica con pistón de sobremedida (otra figura del catálogo).",
    "taller", "Se abre por humo azul, gasto de aceite o pérdida de compresión.",
    ["Filtro de aire roto → polvo en la pared → humo azul y gasto de aceite."], ["1", "13", "17"], cd(porque="ok"))
fi["17"] = F("17", "El empaque de papel que va entre el [[16|cilindro]] y el cárter.",
    "Sella la base del cilindro para que no salga aceite.", ["Aceite en la base del cilindro."],
    [["edad", "Se endurece y se rompe con el calor."], ["maluso", "Reutilizarlo, o tuercas sin orden, lo dejan sin sellar."]],
    "cambia", "Va nuevo cada vez que se saca el cilindro; las caras se limpian sin rayarlas.",
    "taller", "Cada vez que se saca el cilindro.", [], ["16"], cd())
for f in fi.values():
    if f.get("forma3d") is None:
        f.pop("forma3d", None)
fi["9"]["certeza"].append(["ok", "El catálogo da dos códigos para la arandela sello, los dos con marca UR: 54P-E1173-00 y 1FC-E1173-00."])
d["fichas"] = fi

# ---------- «Cómo funciona», cadenas, cuándo ----------
fp = d["funciona"]["pasos"]
fp[0]["t"] = "<b>1 · Admisión (0–180°, ideal).</b> El pistón baja. La leva empuja su balancín y este abre la válvula de admisión: entra al [[16|cilindro]] el aire con la gasolina del inyector."
fp[4]["t"] = "<b>5 · Escape (540–720°, ideal).</b> La leva, con su balancín, abre la válvula de escape y el pistón, al subir, saca los gases quemados. Un instante quedan las dos abiertas (el cruce). En 720° el cigüeñal da dos vueltas y la leva una."
fp[5]["t"] = "<b>6 · Enfriamiento por aire.</b> Las aletas de la [[1|culata]] y del [[16|cilindro]] pasan el calor al aire que llega al andar. Con la moto quieta y prendida mucho rato, o con las aletas tapadas de barro, se recalienta."
d["cadenas"] = [
    {"t": "Bujía vieja", "p": [["12", "Los electrodos se gastan y la separación pasa de 0,7 mm: la chispa sale débil."], ["1", "La mezcla mal quemada deja hollín en la cámara: tironea y cascabelea."], ["13", "El cascabeleo sube la presión y el calor, y el empaque se puede quemar."]]},
    {"t": "Recalentamiento", "p": [["16", "Aletas tapadas de barro o aceite bajo: el motor se enfría peor."], ["1", "La culata se recalienta y se tuerce."], ["13", "El empaque deja de sellar: pierde compresión y sale aceite."]]},
    {"t": "Holgura de válvulas sin revisar", "p": [["7", "La holgura se revisa quitando la tapa; si nadie la revisa, la válvula se va quedando sin juego."], ["1", "La válvula ya no cierra del todo: el asiento se quema y pierde compresión."], ["16", "Con menos compresión el pistón empuja menos: cuesta prender y pierde fuerza."]]},
]
FB = f"{PROP}, cuadro de mantenimiento (p. 40) y bujía (p. 47, impresa 7-10)"
d["cuando"] = [
    {"que": "Bujía", "cuando": "Limpiar y calibrar en cada servicio desde los 3.000 km; cambiar cada <b>6.000 km</b>.",
     "fuente": f"{FB}: NGK CR6HSA, 0,6–0,7 mm, 12,5 N·m <span class=\"esq-s-ok\">Seguro</span>", "tarea": "bujia"},
    {"que": "Holgura de válvulas", "cuando": "A los <b>5.000 km</b> y luego cada <b>4.000 km</b>, en frío y en el taller.",
     "fuente": f"{PROP}, cuadro de mantenimiento (p. 40), fila «Comprobar holgura de las válvulas» <span class=\"esq-s-ok\">Seguro</span>", "tarea": "valvulas"},
]

# ---------- textos de la página ----------
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 1",
               "titulo": "Culata y cilindro · Yamaha Crypton FI 115",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 1 del catálogo Yamaha (BF24). Válvulas (fig. 3) y levas y cadena (fig. 4) van en otras figuras."}
d["visor"] = {"titulo": "Culata y cilindro", "sub": "Fig. 1 · 17 piezas · dibujo TallerYa"}
d["textos"].update(
    pestanasAria="Qué ver de la culata y el cilindro",
    laminaAria="Dibujo simplificado, de tres cuartos, de la culata de la Crypton FI 115 con su tapa, la bujía y el cilindro debajo. Cada grupo abre sus piezas.",
    introFunciona="En la culata se abren y cierran las válvulas y salta la chispa; en el cilindro baja el pistón con la fuerza de la explosión.",
    introCadenas="Una bujía vieja, una culata recalentada o una holgura sin revisar se notan primero al prender y al acelerar.",
    introCuando="Lo que pide el manual para la bujía y la holgura de las válvulas, y cada cuánto.")
d["pie"] = "TallerYa · piloto de esquema v2 · 28-nov-2026 · solo local"
d["fuentes"] = {
    "seguro": ["Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia), fig. 1 «Culata de cilindro».",
               f"Bujía NGK CR6HSA, 0,6–0,7 mm y 12,5 N·m; bujía cada 6.000 km y holgura de válvulas a los 5.000 y luego cada 4.000 km: {PROP} (p. 40 y 47).",
               f"Holgura vástago-guía (admisión 0,010–0,037 mm, límite 0,080; escape 0,025–0,052 mm, límite 0,100) y culata a 100 °C para cambiar guías: {TALLER}, p. 4-22. Juego pistón-cilindro 0,020–0,035 mm, límite 0,15 mm: p. 4-31."],
    "aproximado": ["Dibujo simplificado de tres cuartos, girado ~80° como va en la moto (cilindro casi acostado, culata hacia adelante); las piezas comunes se ven de frente. La tapa, las tuercas y el empaque de la tapa van encima de la culata; armadas, las tuercas no se ven.",
                   "Qué agujero cierra el tapón (4) y dónde van los tornillos allen (15): por el plano, sin confirmar en el manual.",
                   "Fallas, síntomas y decisiones: práctica de taller. Torques de la culata, los allen y la tapa: sin dato (no están en las páginas del manual de taller de la carpeta)."],
    "lista": ["Catálogo de partes Yamaha Crypton FI 115 2019 (BF24, Colombia), fig. 1.", "Manual de taller Yamaha Crypton FI 115 (traducción, cap. 4).", "Manual del propietario Yamaha Crypton FI (T115FL-5)."]}
d["pendientes"] = ["Torques de las tuercas de la culata (11), los tornillos allen (15) y los de la tapa (8): el extracto del manual de taller empieza en 4-18 y no trae «Culata».",
                   "Qué agujero cierra el tapón (4) de la culata: el catálogo no lo dice.",
                   "Holgura de válvulas en mm: no está en las páginas del manual de la carpeta.",
                   "Cadenas «arrastra» de las fichas 10 y 14 (empaque duro → aceite bajo; pasador que falta → empaque soplado)."]

# ---------- giro del conjunto: en la Crypton el cilindro va casi acostado, con la culata hacia adelante (izquierda) ----------
import math
GIRO, GC = -80, (455, 400)
_c, _s = math.cos(math.radians(GIRO)), math.sin(math.radians(GIRO))
def _v(v):  # gira un vector
    return [round(v[0] * _c - v[1] * _s, 1), round(v[0] * _s + v[1] * _c, 1)]
def _pt(q):  # gira un punto alrededor de GC
    r = _v([q[0] - GC[0], q[1] - GC[1]]); return [round(r[0] + GC[0], 1), round(r[1] + GC[1], 1)]
for pz in d["piezas"]:
    pz["anc"] = _pt(pz["anc"]); pz["et"] = _v(pz["et"])
    if "arte" in pz and "comun" not in pz:
        pz["tr"] = f"rotate({GIRO} {GC[0]} {GC[1]})"
    else:
        q = pz["p"]; q["x"], q["y"] = _pt([q["x"], q["y"]])
        if "copias" in q: q["copias"] = [_v(c) for c in q["copias"]]
for ps in d["pasos"]:
    ps["m"] = {k: _v(v) for k, v in ps["m"].items()}
d["comun"]["atras"] = _v(d["comun"]["atras"])
_x, _y, _w, _h = d["encuadreArmado"]
_es = [_pt(c) for c in ((_x, _y), (_x + _w, _y), (_x, _y + _h), (_x + _w, _y + _h))]
_x0, _x1 = min(c[0] for c in _es), max(c[0] for c in _es); _y0, _y1 = min(c[1] for c in _es), max(c[1] for c in _es)
_hh = _y1 - _y0 + 20; _ww = max(_x1 - _x0 + 20, _hh * 900 / 700); _hh = _ww * 700 / 900
d["encuadreArmado"] = [180, 165, 604, 470]  # ajustado a mano al conjunto girado (la caja girada del encuadre viejo sobraba)
for g in d["v2"]["grupos"]:
    if g.get("marca"): g["marca"] = _pt(g["marca"])
d["sistema"] = "motor"
d.pop("carcasas", None)
d.pop("kits", None)

out = M / "datos" / f"{L}.json"
out.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("escrito", out.name)
for c in ([PY, str(M / "separar_numeros.py"), str(out), "--escribir"],
          [PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L] if (M / "datos" / f"{L}.hallazgos.json").exists() else None,
          [PY, str(M / "autocontrol.py"), L, "--rapido"]):
    if c:
        r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(M))
        print(("\n".join((r.stdout + r.stderr).strip().splitlines()[-14:])))
