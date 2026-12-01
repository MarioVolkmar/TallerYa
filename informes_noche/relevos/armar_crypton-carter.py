"""Arma motor/datos/crypton-carter.json (Crypton FI 115, fig. 8: cárter).
Parte de datos/crypton-carter.remap.json (nmax-fig10 remapeada, solo la estructura) y del .esqueleto.json; nunca de su propia salida.
Arte propio: datos/crypton-carter-arte.js (cárter de dos mitades visto desde la derecha, respiradero, boquilla, espárragos y guías)."""
import json, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-carter"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.remap.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = e[k]
TALLER = "manual de taller Crypton FI 115, «Separando el cárter» y «Montaje del cárter» (p. 4-61, 4-62 y 4-66; orden numerado de los pernos en la ilustración de la p. 4-66)"
PROP = "manual del propietario Crypton FI (T115FL-5)"

def com(i, tipo, p, anc, et, vis="exp", oculto=False):
    q = {"id": i, "n": i, "comun": tipo, "p": p, "anc": anc, "et": et, "vis": vis}
    if oculto:
        q["oculto"] = True
    return q
def art(i, f, anc, et, vis="exp"):
    return {"id": i, "n": i, "arte": f, "anc": anc, "et": et, "vis": vis}

T8 = {"cabeza": 9, "brida": 12, "largo": 40, "d": 6}
T7 = {"cabeza": 9, "brida": 12, "largo": 55, "d": 6}
d["piezas"] = [
    art("1", "arteCarter", [330, 420], [-150, 40], "arm"),
    com("6", "pasador", {"r": 6, "largo": 14, "x": 400, "y": 300, "copias": [[60, 150]]}, [400, 300], [-40, 30], oculto=True),
    art("5", "arteBoquilla", [425, 552], [-46, 20], "arm"),
    com("8", "tornillo", dict(T8, x=206, y=304, copias=[[56, -40], [160, -50], [266, -46], [384, -10], [394, 150], [244, 210], [56, 196]]), [206, 304], [-40, -26], "arm"),
    com("7", "tornillo", dict(T7, x=420, y=320, copias=[[176, 110]]), [420, 320], [0, -40], "arm"),
    art("9", "arteGuiasCil", [667, 432], [10, 44], "arm"),
    art("10", "arteEsparragos", [740, 376], [70, 0], "arm"),
    art("2", "arteRespiradero", [505, 220], [52, -10], "arm"),
    com("3", "manguera", {"g": 10, "puntos": [[0, 0], [-30, -30], [-120, -44], [-220, -36]], "x": 528, "y": 202}, [420, 162], [-10, 30], "arm"),
    com("4", "abrazadera", {"r": 8, "giro": -90, "x": 516, "y": 202}, [516, 202], [24, -38], "arm"),
]
d["contexto"] = []
d["carcasas"] = [{"id": "1", "transparente": 0.4, "rayosx": 0.2}]
d["ocultas"] = ["6"]
d["encuadreArmado"] = [130, 120, 720, 560]
d.pop("kits", None)
NOM = {"1": "Cárter", "2": "Respiradero del cárter", "3": "Tubo del respiradero", "4": "Presilla del tubo",
       "5": "Boquilla del cárter", "6": "Pasadores de las mitades", "7": "Pernos largos del cárter",
       "8": "Pernos del cárter", "9": "Pasadores guía del cilindro", "10": "Espárragos del cilindro"}
d["nombres"] = dict(NOM)
d["ordenChips"] = ["4", "3", "2", "9", "10", "8", "7", "6", "1", "5"]

d["pasos"] = [
    {"m": {"4": [30, -50], "3": [-10, -90], "2": [70, -70]},
     "t": "<b>Respiradero.</b> Abre la [[4|presilla]] y saca el [[3|tubo]] del [[2|respiradero]]. Mira que el tubo no esté tapado, doblado ni rajado. Al armar: tubo bien metido y presilla firme."},
    {"m": {"9": [110, 30], "10": [150, 0]},
     "t": "<b>Boca del cilindro (taller).</b> Con el motor fuera y la culata y el cilindro quitados (fig. 1), saca los [[9|pasadores guía]]. Los [[10|espárragos]] solo salen si la rosca está dañada: con dos tuercas trabadas."},
    {"m": {"8": [-40, 60], "7": [-40, 60]},
     "t": "<b>Pernos (taller).</b> Antes: embrague (fig. 12), bomba (fig. 5), generador y cambios. Afloja los [[8|pernos]] y los [[7|largos]] ¼ de vuelta cada uno, en cruz y del número más alto al 1 (van grabados en el cárter)."},
    {"m": {"6": [-120, 180], "1": [-20, 10]},
     "t": "<b>Separar las mitades (taller).</b> Con la herramienta 90890-01135 centrada, separa el cárter derecho parejo. Golpea solo en las partes reforzadas, con mazo de cara blanda. Saca los [[6|pasadores]]."},
    {"m": {"5": [0, 70]},
     "t": "<b>Cárter.</b> Revisa grietas y roscas y limpia la [[5|boquilla]]. Al armar: caras limpias, sellador Yamaha Bond 1215 sin tocar la galería de aceite, pasadores, pernos a 10 N·m por etapas en cruz; que cigüeñal y caja giren suave."},
]
d["textoArmado"] = "Armado, desde el lado derecho del motor: el cárter derecho al frente con sus pernos, la boca del cilindro adelante con los cuatro espárragos y, arriba, el respiradero con su tubo hacia la caja del filtro."
d["sujeta"] = {"4": ["3"], "3": ["2"], "8": ["1"], "7": ["1"], "9": ["1"]}
d["v2"] = {"inicio": "Piezas del cárter", "con3d": [], "toqueExtra": [],
           "grupos": [
               {"id": "respiradero", "nombre": "Respiradero y su tubo", "corto": "Respiradero", "piezas": ["2", "3"],
                "torn": [{"nombre": "Presilla del tubo", "corto": "Presilla", "ids": ["4"], "cant": 1}], "pasos": [0], "marca": [470, 150]},
               {"id": "boca", "nombre": "Boca del cilindro", "corto": "Boca", "piezas": ["10"],
                "torn": [{"nombre": "Pasadores guía", "corto": "Pasadores", "ids": ["9"], "cant": 2}], "pasos": [1], "marca": [800, 330]},
               {"id": "carter", "nombre": "Cárter y sus pernos", "corto": "Cárter", "piezas": ["1", "5"],
                "torn": [{"nombre": "Pernos del cárter", "corto": "Pernos", "ids": ["8", "7"], "cant": 12},
                         {"nombre": "Pasadores de las mitades", "corto": "Pasadores", "ids": ["6"], "cant": 2}], "pasos": [2, 3, 4], "marca": [400, 470]},
           ]}

OKC = lambda n: [["ok", f"Nombre, código y cantidad: catálogo Yamaha Crypton FI 115 (BF24), fig. 8, ref. {n}."]]
AP = {"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}
CAT = {"1": "CARTER COMPLETO · 1 pieza", "2": "RESPIRADERO · 1 pieza", "3": "TUBO RESPIRADERO 1 · 1 pieza", "4": "PRESILLA · 1 pieza",
       "5": "BOQUILLA 3 · 1 pieza", "6": "PASADOR DE CLAVIJA · 2 piezas", "7": "CERROJO, REBORDE HUECO PROFUND · 4 piezas",
       "8": "CERROJO, REBORDE HUECO PROFUND · 8 piezas", "9": "PASADOR DE CLAVIJA · 2 piezas", "10": "ESPARRAGO · 4 piezas"}
def F(n, *v, cert=None, **cd):
    b = e["fichas"][n]; c = dict(AP); c.update(cd)
    f = {"nombre": NOM[n], "cat": CAT[n], "codigo": b["codigo"], "certeza": OKC(n) + (cert or [])}
    f.update(zip(("que", "sirve", "sintomas", "fallas", "decision", "porque", "dif", "cuando", "arrastra", "conecta"), v))
    f["certezaDe"] = c
    return f
CT = ["ok", f"Orden de aflojado, herramienta, sellador, pasadores y 10 N·m: {TALLER}."]
fi = {}
fi["1"] = F("1", "La caja de aluminio del motor, partida en dos mitades (izquierda y derecha) que se unen con pernos y sellador.",
    "Sostiene el cigüeñal, la caja de cambios y la bomba, guarda el aceite del motor y recibe el cilindro en su boca de adelante.",
    ["Aceite en la unión de las dos mitades.", "Una rosca que no aprieta.", "Golpeteo de rodamientos que no se van del cárter."],
    [["golpe", "Se raja en una caída o al pegar el fondo contra un andén."], ["maluso", "Un perno apretado de más le barre la rosca."]],
    "repara", "Una rosca barrida se repara con un inserto; un cárter rajado casi siempre va nuevo. Las mitades se piden juntas: vienen pareadas.", "taller",
    "No tiene mantenimiento propio: mira si hay aceite en la unión en cada cambio de aceite.",
    ["Unión mal sellada → gotea aceite → baja el nivel → el motor se lubrica mal."], ["8", "7", "6", "10", "2"], cert=[CT], porque="ap")
fi["1"]["rodar"] = "no"
fi["2"] = F("2", "El codo de metal que sale por arriba del cárter izquierdo; de ahí parte el [[3|tubo]].",
    "Deja salir los vapores y la presión del cárter hacia la caja del filtro, para que el aceite no se salga por retenes y empaques.",
    ["Aceite en la caja del filtro de aire.", "Goteras en retenes y empaques sin causa a la vista."],
    [["edad", "Se tapa con barro de aceite."], ["golpe", "Se dobla o se parte al mover el motor."]],
    "repara", "Si está tapado se limpia; si está partido o flojo en el cárter, que lo cambie el taller.", "media",
    "Míralo junto con el [[3|tubo]] cuando cambies el aceite (aprox.).",
    ["Respiradero tapado → sube la presión del cárter → gotea aceite por retenes."], ["3", "4", "1"])
fi["3"] = F("3", "La manguera de caucho que va del [[2|respiradero]] a la caja del filtro de aire.",
    "Lleva los vapores del cárter a la caja del filtro, donde el motor los vuelve a quemar en vez de soltarlos al aire.",
    ["Tubo rajado, aplastado o suelto.", "Aceite en la caja del filtro."],
    [["edad", "El caucho se endurece y se raja con el calor."], ["maluso", "Mal pasado queda doblado y se tapa."]],
    "cambia", "Rajado o duro va nuevo; no lo selles con cinta.", "facil",
    "Míralo cuando cambies el aceite o limpies el filtro de aire (aprox.).",
    ["Tubo doblado → el cárter no respira → el aceite busca salida por los retenes."], ["2", "4"])
fi["4"] = F("4", "La presilla de resorte que aprieta el [[3|tubo]] sobre el [[2|respiradero]].",
    "Sujeta el tubo para que no se suelte con la vibración.",
    ["El tubo se zafa del respiradero."],
    [["edad", "Pierde fuerza con el calor y los años."]],
    "cambia", "Si ya no aprieta, va nueva: es barata.", "facil",
    "Revísala cuando muevas el tubo.",
    ["Presilla floja → el tubo se suelta → los vapores salen al aire."], ["3", "2"])
fi["5"] = F("5", "Una boquilla pequeña metida en el cárter izquierdo; en el plano va abajo.",
    "Calibra el paso del aceite en un ducto del cárter (aprox.: el manual no explica su función).",
    ["Al desarmar, sale tapada con mugre."],
    [["desgaste", "Con aceite viejo se tapa su orificio."]],
    "repara", "Se limpia con disolvente y aire, sin agrandar el orificio; dañada, va nueva.", "taller",
    "Revísala cuando se abra el cárter.",
    ["Boquilla tapada → no pasa aceite por ese ducto → la pieza que lubrica se gasta."], ["1"])
fi["6"] = F("6", "Los dos pasadores huecos que quedan entre las dos mitades del [[1|cárter]].",
    "Centran una mitad sobre la otra para que los ejes queden alineados.",
    ["Las mitades no cierran parejo al armar."],
    [["maluso", "Se pierden o se aplastan al separar el cárter."]],
    "reutiliza", "Se vuelven a poner si no están aplastados; sin ellos no se arma (manual, p. 4-66).", "taller",
    "Solo cuando se separa el cárter.",
    ["Pasador perdido → las mitades quedan corridas → los ejes se frenan."], ["1", "8"], cert=[CT], porque="ok")
fi["7"] = F("7", "Los cuatro pernos largos con brida que unen las dos mitades del [[1|cárter]].",
    "Aprietan las mitades junto con los [[8|pernos cortos]].",
    ["Aceite en la unión cerca del perno."],
    [["maluso", "Puestos en el hueco de uno corto no aprietan o rompen la rosca."]],
    "reutiliza", "Se vuelven a poner en su mismo hueco, a 10 N·m, por etapas y en cruz (manual, p. 4-66).", "taller",
    "Solo cuando se separa el cárter.",
    ["Perno en el hueco equivocado → la unión queda floja → gotea aceite."], ["1", "8"], cert=[CT], porque="ok")
fi["8"] = F("8", "Los ocho pernos con brida que unen las dos mitades del [[1|cárter]]; cada hueco lleva un número grabado.",
    "Aprietan parejo las mitades sobre el sellador.",
    ["Aceite en la unión de las mitades."],
    [["maluso", "Apretados de golpe o sin orden, tuercen la unión."]],
    "reutiliza", "Se vuelven a poner a 10 N·m, por etapas y en cruz. Se aflojan ¼ de vuelta cada uno, del número más alto al 1 (manual, p. 4-62 y 4-66).", "taller",
    "Solo cuando se separa el cárter.",
    ["Pernos sin orden → la unión se tuerce → gotea aceite."], ["1", "7"], cert=[CT], porque="ok")
fi["9"] = F("9", "Los dos pasadores huecos que van en la boca del cilindro, en la base de dos [[10|espárragos]].",
    "Centran el cilindro sobre el cárter.",
    ["El cilindro no asienta parejo."],
    [["maluso", "Se quedan pegados al cilindro y se pierden al desarmar."]],
    "reutiliza", "Se vuelven a poner si no están aplastados.", "taller",
    "Cuando se quita el cilindro.",
    ["Pasador perdido → el cilindro asienta corrido → fuga por el empaque."], ["10", "1"])
fi["10"] = F("10", "Las cuatro varillas roscadas que salen de la boca del [[1|cárter]], adelante.",
    "Sujetan el cilindro y la culata contra el cárter con sus tuercas.",
    ["Una tuerca de la culata no aprieta.", "Fuga de compresión por el empaque."],
    [["maluso", "Apretadas de más se estiran o barren la rosca del cárter."]],
    "reutiliza", "No se sacan si están sanos. Estirados o con la rosca dañada, van nuevos, con dos tuercas trabadas para sacarlos.", "taller",
    "Revísalos cuando se quite la culata.",
    ["Espárrago estirado → la culata queda floja → se sopla el empaque."], ["9", "1"])
for n in ("3", "4"):
    fi[n]["hazlo"] = {"herr": "Alicate y trapo", "min": 10}
d["fichas"] = fi

d["funciona"]["pasos"] = [
    {"t": "<b>1 · Motor apagado.</b> El aire del [[1|cárter]] está a la misma presión que afuera. El aceite reposa abajo y por el [[2|respiradero]] no pasa nada.",
     "s": {"pist": 0, "gas": 0, "pres": 0, "lect": "Igual a afuera"}},
    {"t": "<b>2 · El pistón baja.</b> Al bajar, achica el espacio de abajo y empuja el aire y los vapores del cárter: salen por el [[2|respiradero]] y el [[3|tubo]] a la caja del filtro.",
     "s": {"pist": 1, "gas": 1, "pres": 0.3, "lect": "Sube un poco"}},
    {"t": "<b>3 · El pistón sube.</b> Ahora el espacio de abajo crece y el cárter respira hacia adentro por el mismo tubo, con aire ya filtrado. Así la presión se queda cerca de la de afuera.",
     "s": {"pist": 0, "gas": -1, "pres": -0.2, "lect": "Baja un poco"}},
    {"t": "<b>4 · Anillos gastados.</b> Pasan gases de la combustión al cárter (soplado). Sale más vapor por el respiradero y deja aceite en la caja del filtro: señal de que el motor pide revisión.",
     "s": {"pist": 1, "gas": 1, "sopla": 1, "charco": 1, "pres": 0.5, "lect": "Alta"}},
    {"t": "<b>5 · Tubo tapado o doblado.</b> Los vapores no tienen salida: la presión sube y empuja el aceite por los retenes y los empaques. Aparecen goteras.",
     "s": {"pist": 1, "gas": 1, "tapado": 1, "pres": 1, "fuga": 1, "lect": "Muy alta"}},
    {"t": "<b>6 · Unión mal sellada.</b> Si las mitades se armaron sin sellador o con los pernos sin orden, el aceite sale por la unión aunque el respiradero esté bien. Va con sellador y pernos a 10 N·m en cruz.",
     "s": {"pist": 0, "gas": -1, "pres": 0, "fugaU": 1, "lect": "Normal"}},
]
d["cadenas"] = [
    {"t": "Tubo del respiradero tapado", "p": [["3", "Doblado o lleno de barro de aceite, ya no deja pasar los vapores."], ["2", "El respiradero ya no deja salir la presión."], ["1", "La presión sube con cada bajada del pistón y empuja el aceite por retenes y empaques: el nivel baja."]]},
    {"t": "Pernos apretados sin orden", "p": [["8", "Apretados de golpe y sin cruz."], ["7", "Los largos quedan desparejos con los cortos."], ["1", "La unión se tuerce y gotea aceite aunque tenga sellador."]]},
    {"t": "Presilla floja", "p": [["4", "Ya no aprieta el tubo."], ["3", "El tubo se zafa del respiradero."], ["2", "Los vapores salen al aire y entra polvo al cárter."]]},
]
c0 = dict(e["cuando"][0])
c0["que"] = "Aceite del motor"
c0["cuando"] = "A los <b>1.000 km</b> y cada <b>2.000 km</b>. <b>0,80 L</b> de SAE 10W-40."
d["cuando"] = [c0,
    {"que": "Tubo del respiradero", "cuando": "Míralo en cada cambio de aceite: que no esté rajado, doblado ni suelto.",
     "fuente": "Práctica de taller; el cuadro del manual no lo trae <span class=\"esq-s-ap\">Práctica de taller</span>"}]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 8",
               "titulo": "Cárter",
               "aviso": "La figura trae el cárter completo (las dos mitades van juntas), sus pernos y pasadores, los espárragos del cilindro y el respiradero con su tubo. Lo de adentro (cigüeñal, caja) va en otras figuras."}
d["visor"] = {"titulo": "Cárter", "sub": "Fig. 8 · 10 piezas · dibujo TallerYa"}
d["textos"] = {"pestanasAria": "Qué ver del cárter",
    "laminaAria": "Dibujo del cárter de la Crypton FI 115 desde el lado derecho: las dos mitades con sus pernos, la boca del cilindro con los espárragos y el respiradero con su tubo. Cada grupo abre sus piezas.",
    "introFunciona": "Por qué el cárter tiene que respirar y qué pasa cuando no puede.",
    "introCadenas": "Un tubo tapado o unos pernos mal apretados no fallan solos: terminan en goteras de aceite.",
    "introCuando": "Lo que pide el manual para el aceite y lo que conviene mirar del respiradero."}
d["pie"] = "TallerYa · piloto de esquema v2 · 29-nov-2026 · solo local"
d["sistema"] = "Cárter"
d["fuentes"] = {
    "seguro": ["Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia), fig. 8 «Cárter».",
               f"Separar el cárter (herramienta 90890-01135, ¼ de vuelta en cruz y en orden decreciente, mazo de cara blanda en partes reforzadas) y armarlo (caras limpias, Yamaha Bond n.º 1215 fuera de la galería de aceite, pasadores, pernos a 10 N·m por etapas y en cruz, cigüeñal y caja que giren suave): {TALLER}.",
               f"Aceite SAE 10W-40, 0,80 L, a los 1.000 km y cada 2.000 km: {PROP}."],
    "aproximado": ["Dibujo: vista desde el lado derecho, simplificada; la posición de cada perno es aproximada. Según el plano, dos de los pernos largos entran por el lado izquierdo (el del respiradero) y no se ven en esta vista.",
                   "Pasadores 9 en la boca del cilindro: ubicados por el plano.",
                   "Función de la boquilla 5: aproximada; el manual no la explica.",
                   "Presiones del «Cómo funciona»: cualitativas, para mostrar la idea.",
                   "Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller."],
    "lista": ["Catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 8.", TALLER + ".", PROP + "."]}
d["pendientes"] = ["Función exacta de la boquilla 5 (el manual no la nombra).",
                   "Las píldoras de «Cómo funciona» miden 25 px de alto (< 44): es del motor del esquema, no de la lámina.",
                   "El tubo del respiradero no tiene tarea en garaje/intervalos (va solo en «Cuándo», como práctica de taller)."]
(M / "datos" / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
if (M / "datos" / f"{L}.hallazgos.json").exists():
    subprocess.run([PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L], cwd=M)
subprocess.run([PY, str(M / "separar_numeros.py"), f"datos/{L}.json", "--escribir"], cwd=M)
print("escrito", L)
