"""Arma motor/datos/crypton-levas.json (Crypton FI 115, fig. 4: árbol de levas y cadena de distribución). Sin hermana.
Parte de datos/crypton-levas.esqueleto.json; nunca de su propia salida. Arte propio: datos/crypton-levas-arte.js."""
import json, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-levas"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
T_LEV = "manual de taller Crypton FI 115, «Árbol de levas» (p. 4-18 y 4-19)"
T_CIL = "manual de taller Crypton FI 115, «Cilindro» (p. 4-35)"
T_CAR = "manual de taller Crypton FI 115, «Cárter» (p. 4-62, 4-63 y 4-66)"
CAT_P = "catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 4"
CX, CY = 270, 330

def com(i, tipo, p, anc, et, vis="arm", oculto=False):
    q = {"id": i, "n": i, "comun": tipo, "p": p, "anc": anc, "et": et, "vis": vis}
    if oculto:
        q["oculto"] = True
    return q
def art(i, f, anc, et, vis="arm"):
    return {"id": i, "n": i, "arte": f, "anc": anc, "et": et, "vis": vis}

d["arte"] = L
d["contexto"] = [{"arte": "arteContexto", "alPrincipio": True}]
d["piezas"] = [
    com("7", "cadena", {"x": CX, "y": CY, "c1": [0, 0], "r1": 70, "c2": [430, 30], "r2": 32, "g": 9, "paso": 10}, [560, 404], [30, 40]),
    art("8", "arteGuia8", [420, 424], [-20, 60]),
    art("9", "arteGuia9", [600, 316], [40, -60]),
    com("14", "tornillo", {"cabeza": 11, "brida": 15, "largo": 30, "d": 10, "x": 664, "y": 322}, [664, 322], [110, -10]),
    com("3", "rodamiento", {"r": 21, "ri": 11, "ancho": 8, "x": 92, "y": 214}, [92, 214], [-50, -40]),
    com("2", "oring", {"r": 13, "g": 3, "x": 78, "y": 205}, [72, 196], [-30, -80]),
    art("1", "arteArbol", [176, 268], [-90, 40]),
    com("4", "placa", {"contorno": [[-56, -10], [16, -10], [16, 44], [44, 44], [44, 78], [-56, 78]],
                       "huecos": [[-34, 58, 7], [30, 62, 6]], "e": 3, "material": "placaOsc", "x": 230, "y": 362}, [196, 424], [-60, 50]),
    com("6", "pinon", {"r": 70, "dientes": 30, "ri": 16, "x": CX, "y": CY}, [310, 290], [-10, -140]),
    com("5", "tornillo", {"cabeza": 13, "brida": 19, "largo": 30, "d": 14, "x": CX, "y": CY}, [CX, CY], [-10, 0]),
    art("12", "arteEmpaque", [420, 236], [-40, -40]),
    art("10", "arteTensor", [472, 190], [-60, -96]),
    com("13", "tornillo", {"cabeza": 8, "brida": 11, "largo": 22, "d": 6, "eje": "vertical", "x": 426, "y": 208, "copias": [[0, 0], [92, 0]]},
        [518, 208], [70, -30]),
    art("11", "arteTapon", [472, 140], [60, -50]),
]
d["carcasas"] = []
d["ocultas"] = []
d["encuadreArmado"] = [20, 70, 820, 638]
d["comun"] = {"atras": [-0.45, -0.3], "colores": {"placaOsc": "#59636a"}}
NOM = {"1": "Árbol de levas", "2": "Anillo O del árbol", "3": "Cojinete del árbol", "4": "Placa de tope del árbol",
       "5": "Tornillo del piñón del árbol", "6": "Piñón del árbol de levas", "7": "Cadena de distribución",
       "8": "Guía del lado del escape", "9": "Guía del lado de admisión", "10": "Tensor de la cadena",
       "11": "Tapón del tensor", "12": "Empaque del tensor", "13": "Tornillos del tensor", "14": "Perno de la guía"}
d["nombres"] = dict(NOM)
d["ordenChips"] = ["11", "10", "12", "13", "6", "5", "1", "2", "3", "4", "7", "8", "9", "14"]

d["pasos"] = [
    {"m": {"11": [0, -150], "10": [0, -110], "13": [0, -130], "12": [-150, -40]},
     "t": "<b>Tensor.</b> Motor frío y en PMS de compresión: marca del rotor en su mirilla y la del [[6|piñón]] alineada. Quita el [[11|tapón]], recoge el émbolo del [[10|tensor]] y saca sus [[13|tornillos]]."},
    {"m": {"5": [-200, 300], "6": [-120, 230]},
     "t": "<b>Piñón del árbol.</b> Sujeta el rotor, afloja el [[5|tornillo]] y saca el [[6|piñón]]. Amarra la [[7|cadena]] con un alambre para que no caiga al cárter. Al armar: marcas alineadas y empaque del tensor nuevo."},
    {"m": {"4": [-130, 190], "1": [-40, -60], "3": [-40, -110], "2": [-20, -120]},
     "t": "<b>Árbol de levas (taller).</b> Con la culata fuera (fig. 1), en el banco: quita la [[4|placa]] y saca el [[1|árbol]] con un perno de 8 mm en su punta. Lóbulo gastado: árbol nuevo. Al armar: aceite de disulfuro de molibdeno."},
    {"m": {"8": [0, 120]},
     "t": "<b>Guía del escape (taller).</b> Con el cilindro fuera, saca la [[8|guía del lado del escape]]. Al armar, la cadena y esta guía pasan por el túnel del cilindro antes de bajarlo."},
    {"m": {"14": [130, 120], "9": [40, -150], "7": [0, 160]},
     "t": "<b>Guía de admisión y cadena (taller).</b> Sin el generador, quita el [[14|perno]], la [[9|guía]] y la [[7|cadena]] antes de separar el cárter (fig. 8). Al armar: perno a 10 N·m."},
]
d["textoArmado"] = "Armado, visto desde la izquierda con el cilindro casi acostado: adelante el árbol de levas con su piñón, atrás el piñón del cigüeñal; arriba el tensor empuja la guía de admisión y abajo va la guía del escape."
d["sujeta"] = {"11": ["10"], "13": ["10", "12"], "10": ["9"], "5": ["6"], "6": ["1"], "4": ["1"], "14": ["9"], "9": ["7"]}
d["v2"] = {"inicio": "Piezas del árbol de levas y la cadena", "con3d": ["1"], "toqueExtra": [],
           "grupos": [
               {"id": "tensor", "nombre": "Tensor de la cadena", "corto": "Tensor", "piezas": ["10", "11", "12"],
                "torn": [{"nombre": "Tornillos del tensor", "corto": "Tornillos", "ids": ["13"], "cant": 2}], "pasos": [0], "marca": [560, 160]},
               {"id": "pinon", "nombre": "Piñón del árbol", "corto": "Piñón", "piezas": ["6"],
                "torn": [{"nombre": "Tornillo del piñón", "corto": "Tornillo", "ids": ["5"], "cant": 1}], "pasos": [1], "marca": [360, 380]},
               {"id": "arbol", "nombre": "Árbol de levas", "corto": "Árbol", "piezas": ["1", "2", "3", "4"], "torn": [], "pasos": [2], "marca": [130, 300]},
               {"id": "cadena", "nombre": "Cadena y guías", "corto": "Cadena", "piezas": ["7", "8", "9"],
                "torn": [{"nombre": "Perno de la guía", "corto": "Perno", "ids": ["14"], "cant": 1}], "pasos": [3, 4], "marca": [560, 460]},
           ]}

OKC = lambda n: [["ok", f"Nombre, código y cantidad: {CAT_P}, ref. {n}."]]
AP = {"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}
def F(n, *v, cert=None, **cd):
    b = e["fichas"][n]; c = dict(AP); c.update(cd)
    f = {"nombre": NOM[n], "cat": b["cat"], "codigo": b["codigo"], "certeza": OKC(n) + (cert or [])}
    f.update(zip(("que", "sirve", "sintomas", "fallas", "decision", "porque", "dif", "cuando", "arrastra", "conecta"), v))
    f["certezaDe"] = c
    return f
CLE = ["ok", f"Lóbulo gastado → árbol nuevo; perno de 8 mm en la punta y aceite de disulfuro de molibdeno al montarlo: {T_LEV}."]
CCA = ["ok", f"Cadena dañada o rígida → cadena y piñón del árbol juntos (p. 4-63); guía de admisión y su perno a 10 N·m (p. 4-62 y 4-66): {T_CAR}."]
CCI = ["ok", f"La cadena y la guía del lado del escape pasan por el túnel del cilindro al montarlo: {T_CIL}."]
fi = {}
fi["1"] = F("1", "El eje de acero que va dentro de la culata, con dos levas: una para la válvula de admisión y otra para la de escape. Adelante lleva el [[6|piñón]].",
    "Abre las válvulas en el momento justo: cada leva empuja su balancín. Gira a la mitad de vueltas que el cigüeñal.",
    ["Tic-tic en la culata que no se quita al ajustar las válvulas.", "Pierde fuerza arriba.", "Holgura de válvulas que se descuadra rápido."],
    [["desgaste", "Con aceite viejo o poco aceite se gastan las levas."], ["maluso", "Acelerar duro en frío las castiga."]],
    "cambia", "Si un lóbulo está gastado, rayado o azulado, va nuevo (manual, p. 4-18): no se rectifica. Revisa también los balancines, que se gastan con él.", "taller",
    "Revísalo cuando se abra la culata; la holgura de válvulas va cada 4.000 km.",
    ["Leva gastada → la válvula abre poco → el motor pierde fuerza."], ["6", "3", "4"], cert=[CLE], porque="ok")
fi["2"] = F("2", "El anillo de caucho del extremo de atrás del [[1|árbol]].",
    "Sella ese extremo para que el aceite de la culata no salga.",
    ["Mancha de aceite junto a la culata, del lado derecho."],
    [["desgaste", "Con el calor se endurece y deja de sellar."]],
    "cambia", "Cuesta poco: va nuevo cada vez que salga el árbol.", "taller",
    "Nuevo cuando se saque el árbol.",
    ["Anillo duro → gotea aceite → se ensucia el motor."], ["1"])
fi["3"] = F("3", "El cojinete de bolas del extremo de atrás del [[1|árbol]], metido en la culata.",
    "Sostiene el árbol y lo deja girar suave.",
    ["Ronquido en la culata.", "Aspereza o juego al girarlo con la mano."],
    [["desgaste", "Se gasta con los km y con aceite sucio."]],
    "cambia", "Con aspereza o juego, va nuevo y aceitado con aceite de motor (manual, p. 4-19).", "taller",
    "Gíralo con la mano cuando salga el árbol.",
    ["Cojinete gastado → el árbol cabecea → se gastan las levas."], ["1"], cert=[CLE])
fi["4"] = F("4", "La placa de acero que tranca el [[1|árbol]] en la culata.",
    "No deja que el árbol se corra hacia los lados.",
    ["Tic-tic en la culata.", "Desgaste raro en el piñón o la cadena."],
    [["maluso", "Si queda floja, el árbol se corre."]],
    "reutiliza", "Si está plana y sin marcas, se vuelve a poner; doblada o gastada, va nueva.", "taller",
    "Revísala cuando salga el árbol.",
    ["Placa floja → el árbol se corre → la cadena trabaja torcida."], ["1"])
fi["5"] = F("5", "El tornillo con brida que sujeta el [[6|piñón]] a la punta del [[1|árbol]].",
    "Mantiene el piñón firme sobre el árbol para que no pierda el tiempo.",
    ["Tic-tic en la culata.", "Motor que pierde fuerza o se apaga si el piñón se corre."],
    [["maluso", "Mal apretado, se afloja con la vibración."]],
    "reutiliza", "Si la rosca está sana, se vuelve a poner, al torque del manual de servicio.", "taller",
    "Cada vez que se saque el piñón.",
    ["Tornillo flojo → el piñón se corre → las válvulas quedan fuera de tiempo."], ["6", "1"])
fi["6"] = F("6", "La rueda dentada grande de la punta del [[1|árbol]]; tiene una marca para poner el tiempo.",
    "Recibe el giro de la [[7|cadena]] y lo pasa al árbol. Tiene el doble de dientes que el piñón del cigüeñal: por eso el árbol da media vuelta por cada vuelta del motor.",
    ["Ruido de cadena en la culata.", "Dientes en punta o picados."],
    [["desgaste", "Se gasta con la cadena estirada."]],
    "cambia", "Si la cadena está dañada o rígida, cadena y piñón se cambian juntos (manual, p. 4-63).", "taller",
    "Cada vez que se cambie la cadena.",
    ["Piñón gastado → la cadena patina → puede saltar un diente."], ["7", "5", "1"], cert=[CCA], porque="ok")
fi["7"] = F("7", "La cadena de rodillos cerrada que va del piñón del cigüeñal al [[6|piñón del árbol]], por un túnel al lado del cilindro.",
    "Lleva el giro del cigüeñal al árbol de levas para que las válvulas abran a tiempo.",
    ["Tic-tic o cascabel metálico del lado izquierdo del cilindro, más fuerte en frío.", "Si saltó un diente: arranca mal y pierde fuerza."],
    [["desgaste", "Con los km se estira."], ["maluso", "Con aceite viejo se estira más rápido."]],
    "cambia", "Dañada o rígida, va nueva junto con el piñón del árbol (manual, p. 4-63). No se corta ni se le quitan eslabones.", "taller",
    "Revísala si suena o si el tensor ya no tiene recorrido.",
    ["Cadena estirada → el tensor llega al tope → golpea las guías → puede saltar un diente."], ["6", "10", "8", "9"], cert=[CCA], porque="ok")
fi["8"] = F("8", "La guía larga de plástico duro que va fija debajo de la [[7|cadena]], del lado del escape, metida en el cilindro.",
    "Guía el tramo tenso de la cadena para que no roce el aluminio.",
    ["Tic-tic de cadena.", "Pedazos de plástico en el colador del aceite."],
    [["desgaste", "La cadena la va comiendo con los km."]],
    "cambia", "Con surcos hondos o partida, va nueva.", "taller",
    "Revísala cuando se baje el cilindro.",
    ["Guía gastada → la cadena roza el aluminio → limaduras en el aceite."], ["7"], cert=[CCI])
fi["9"] = F("9", "La guía curva de arriba, del lado de admisión: gira en el [[14|perno]] de atrás y el [[10|tensor]] la empuja contra la cadena.",
    "Recibe el empuje del tensor y lo reparte en el tramo flojo de la cadena para que no golpee.",
    ["Tic-tic de cadena.", "Pedazos de plástico en el colador del aceite."],
    [["desgaste", "La cadena la va comiendo con los km."]],
    "cambia", "Con surcos hondos o partida, va nueva (manual, p. 4-63).", "taller",
    "Revísala cuando se abra el cárter.",
    ["Guía gastada → el tensor no alcanza → la cadena golpea."], ["7", "10", "14"], cert=[CCA], porque="ok")
fi["10"] = F("10", "El tensor automático: un cuerpo con brida que se atornilla arriba del cilindro, con un émbolo y un resorte adentro.",
    "Empuja la [[9|guía]] contra la cadena y la mantiene tensa a medida que se estira; un trinquete no deja que el émbolo se devuelva.",
    ["Tic-tic de cadena que no se quita.", "Émbolo pegado o que se devuelve con la mano."],
    [["desgaste", "Se gasta el trinquete."], ["maluso", "Montarlo sin recoger el émbolo lo deja trabado."]],
    "cambia", "Si el émbolo se devuelve o no sale suave, va nuevo: no se repara.", "taller",
    "Revísalo si la cadena suena.",
    ["Tensor pegado → la cadena queda floja → golpea y salta un diente."], ["9", "7", "11", "12"])
fi["11"] = F("11", "La tapa roscada de la parte de arriba del [[10|tensor]].",
    "Tapa el resorte del tensor y deja meter el destornillador para recoger el émbolo.",
    ["Gota de aceite en la tapa."],
    [["maluso", "Pasada de apriete, se daña la rosca."]],
    "reutiliza", "Si la rosca está sana, se vuelve a poner.", "media",
    "Cada vez que se saque el tensor.",
    ["Tapón flojo → gotea aceite."], ["10"])
fi["12"] = F("12", "El empaque plano entre la brida del [[10|tensor]] y el cilindro.",
    "Sella la unión para que el aceite no salga.",
    ["Aceite alrededor de la base del tensor."],
    [["desgaste", "Una vez apretada se aplasta y no vuelve a sellar."]],
    "cambia", "Va nueva cada vez que se saque el tensor.", "media",
    "Nueva cada vez que se saque el tensor.",
    ["Empaque viejo → gotea aceite."], ["10"])
fi["13"] = F("13", "Los dos tornillos con brida que sujetan el [[10|tensor]] al cilindro.",
    "Mantienen el tensor firme sobre su [[12|empaque]].",
    ["Aceite en la base del tensor."],
    [["maluso", "Pasados de apriete, se dañan las roscas del cilindro."]],
    "reutiliza", "Con la rosca sana se vuelven a poner, parejos y al torque del manual de servicio.", "media",
    "Cada vez que se saque el tensor.",
    ["Tornillo flojo → gotea aceite → el tensor se mueve."], ["10", "12"])
fi["14"] = F("14", "El perno de atrás, junto al cigüeñal, en el que gira la [[9|guía del lado de admisión]].",
    "Sostiene la guía y la deja girar cuando el tensor la empuja.",
    ["Tic-tic de cadena."],
    [["maluso", "Mal apretado, la guía baila."]],
    "reutiliza", "Si la rosca está sana, se vuelve a poner a 10 N·m (manual, p. 4-66).", "taller",
    "Cuando se abra el cárter.",
    ["Perno flojo → la guía baila → la cadena golpea."], ["9"], cert=[CCA], porque="ok")
d["fichas"] = fi

S = lambda ang, emb, estado, **k: dict(ang=ang, emb=emb, estado=estado, **k)
d["funciona"] = {"vbCelular": "0 0 480 880", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Media vuelta.</b> El cigüeñal gira y la [[7|cadena]] lleva el giro al [[6|piñón del árbol]], que tiene el doble de dientes: cuando el cigüeñal da una vuelta (360°), el [[1|árbol]] da media (180°).",
     "s": S(360, 3, "Tensa")},
    {"t": "<b>2 · Las marcas.</b> Con dos vueltas del cigüeñal (720°) el árbol da una y las marcas vuelven a quedar alineadas: es el PMS de compresión, el punto para soltar o montar la cadena.",
     "s": S(720, 3, "Tensa", marcas=1, marcasTxt="Alineadas")},
    {"t": "<b>3 · El tensor.</b> El tramo de arriba es el flojo. El [[10|tensor]] empuja la [[9|guía]] contra él y la cadena no golpea. El trinquete no deja que el émbolo se devuelva.",
     "s": S(1080, 3, "Tensa")},
    {"t": "<b>4 · Cadena estirada.</b> Con los km la cadena se alarga. El tensor sale más para recogerla: aguanta, pero se le acaba el recorrido.",
     "s": S(1440, 8, "Estirada", marcasTxt="Bien")},
    {"t": "<b>5 · Tensor al tope.</b> Ya no puede tensar más: la cadena golpea las [[8|guías]] (tac tac, sobre todo en frío) y las va comiendo. Toca cadena, piñón y guías.",
     "s": S(1800, 11, "Golpea", ruido=1, gastada=1)},
    {"t": "<b>6 · Salta un diente.</b> La cadena floja se brinca un diente del piñón: las válvulas abren a destiempo, el motor arranca mal y pierde fuerza. Si salta más, una válvula puede tocar el pistón.",
     "s": S(2190, 11, "Saltó", ruido=1, salto=1, gastada=1, marcasTxt="Corridas")},
]}
d["cadenas"] = [
    {"t": "Aceite vencido", "p": [["7", "La cadena se estira más rápido."], ["10", "El tensor llega al tope de su recorrido."], ["9", "La cadena golpea y come la guía."]]},
    {"t": "Tensor pegado", "p": [["10", "El émbolo no sale o se devuelve."], ["7", "La cadena queda floja y golpea."], ["6", "Salta un diente: válvulas a destiempo."]]},
    {"t": "Leva gastada", "p": [["1", "La leva pierde altura."], ["3", "El árbol trabaja disparejo y castiga su cojinete."], ["6", "Tic-tic y menos fuerza: árbol y balancines nuevos."]]},
]
c0 = dict(e["cuando"][0])
c0["que"] = "Holgura de válvulas (las mueve el árbol de levas)"
c0["cuando"] = "A los <b>5.000 km</b> y luego cada <b>4.000 km</b>, en frío y en taller."
d["cuando"] = [c0]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 4",
               "titulo": "Árbol de levas y cadena",
               "aviso": "La figura trae el árbol de levas con su cojinete, placa y piñón, la cadena de distribución, las dos guías y el tensor con su tapón y empaque. Los balancines y sus ejes van en la fig. 3 (válvulas)."}
d["visor"] = {"titulo": "Árbol de levas y cadena", "sub": "Fig. 4 · 14 piezas · dibujo TallerYa"}
d["textos"] = {"pestanasAria": "Qué ver del árbol de levas y la cadena",
    "laminaAria": "Dibujo de la distribución de la Crypton FI 115 vista desde la izquierda: el árbol de levas con su piñón, la cadena hasta el cigüeñal, las dos guías y el tensor. Cada grupo abre sus piezas.",
    "introFunciona": "Cómo la cadena lleva el giro del cigüeñal al árbol de levas, a la mitad, y por qué el tensor la mantiene tensa.",
    "introCadenas": "Una cadena estirada o un tensor pegado no fallan solos: se llevan las guías y el tiempo de las válvulas.",
    "introCuando": "El árbol y la cadena no tienen cambio por km: se cuidan con el aceite y la holgura de válvulas a tiempo."}
d["pie"] = "TallerYa · piloto de esquema v2 · 29-nov-2026 · solo local"
d["sistema"] = "Árbol de levas y cadena"
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos: {CAT_P}.",
               f"Lóbulo gastado → árbol nuevo; perno de 8 mm en la punta para montarlo; aceite de disulfuro de molibdeno en el árbol: {T_LEV}.",
               f"Cadena y guía del lado del escape por el túnel del cilindro: {T_CIL}.",
               f"Guía de admisión y cadena antes de separar el cárter, cadena dañada → cadena y piñón juntos, perno de la guía 10 N·m: {T_CAR}.",
               "Holgura de válvulas a los 5.000 km y cada 4.000: manual del propietario Crypton FI (T115FL-5), cuadro, fila 3."],
    "aproximado": ["Dibujo: vista desde la izquierda con el cilindro casi acostado; el árbol se dibuja saliendo en diagonal hacia atrás del piñón para que se vean las levas. Proporciones aproximadas.",
                   "Función de la placa 4 y del tornillo 5 (que sujeta el piñón): deducidas del plano y del perno de 8 mm que el manual enrosca en la punta del árbol.",
                   "Quitar la tapa del piñón, aflojar su tornillo con la cadena aún tensa sujetando el rotor, recoger el émbolo del tensor y soltarlo al final del armado: práctica de taller (el manual de taller disponible no trae esas páginas).",
                   "«Cómo funciona»: esquema de la distribución; recorrido del tensor en mm solo para mostrar la idea.",
                   "Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller."],
    "lista": [CAT_P + ".", T_LEV + ".", T_CIL + ".", T_CAR + ".", "Manual del propietario Crypton FI (T115FL-5)."]}
d["pendientes"] = ["Torques del tornillo del piñón, del tensor y del tapón: el manual de taller disponible no trae la sección de culata y distribución (van «manual de servicio»).",
                   "Función exacta de la placa 4 sin confirmar en el manual (se deduce del plano).",
                   "Medidas de los lóbulos del árbol: no están en las páginas disponibles."]
(M / "datos" / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
if (M / "datos" / f"{L}.hallazgos.json").exists():
    subprocess.run([PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L], cwd=M)
subprocess.run([PY, str(M / "separar_numeros.py"), f"datos/{L}.json", "--escribir"], cwd=M)
print("escrito", L)
