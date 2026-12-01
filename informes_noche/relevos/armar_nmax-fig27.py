"""Arma motor/datos/nmax-fig27.json (caballetes, pisaderas, tapetes, tapas y apoyapiés NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig27.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig27"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
CAT = "catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 27 «Stand & footrest»"
RX, RY = 130, -150      # la pisadera derecha y su tornillería, corridas detrás de la izquierda
AX, AY = 110, -150      # el apoyapiés derecho, corrido detrás del izquierdo


def T(x, y, **k):  # tornillo
    return dict({"x": x, "y": y}, **k)


def mover(p, dx, dy):
    q = json.loads(json.dumps(p))
    q["p"]["x"] += dx; q["p"]["y"] += dy
    q["anc"] = [q["anc"][0] + dx, q["anc"][1] + dy]
    return q


# ---------- piezas de una pisadera (izquierda; la derecha es la misma corrida) ----------
def pisadera(n0, tr):
    """n0 = número de la pisadera (14 o 21); tr = (dx, dy)."""
    dx, dy = tr
    c, g, b, b2, s, tg, pl = [str(n0 + i) for i in (1, 2, 3, 4, 5, 6)] + [str(n0 + 6)]
    cau, per2, per, tor, tue, amo = str(n0 + 1), str(n0 + 2), str(n0 + 3), str(n0 + 4), str(n0 + 5), str(n0 + 6)
    base = [
        {"id": str(n0), "n": str(n0), "arte": "artePisadera", "args": [dx == 0], "anc": [380, 412], "et": [0, 60], "vis": "arm"},
        {"id": cau, "n": cau, "comun": "arandela", "p": {"x": 250, "y": 418, "r": 7, "ri": 3, "e": 4, "material": "caucho", "copias": [[0, 0], [90, 0], [190, 0], [280, 0]]}, "anc": [250, 418], "et": [0, 40], "vis": "exp", "oculto": True},
        {"id": amo, "n": amo, "comun": "placa", "p": {"x": 410, "y": 440, "contorno": [[-22, -6], [22, -6], [22, 6], [-22, 6]], "e": 3, "material": "caucho"}, "anc": [410, 440], "et": [0, 40], "vis": "exp", "oculto": True},
        {"id": tue, "n": tue, "comun": "tuerca", "p": {"x": 330, "y": 436, "r": 6, "alto": 4, "copias": [[0, 0], [100, 0], [180, 0]]}, "anc": [330, 436], "et": [0, 40], "vis": "exp", "oculto": True},
        {"id": per2, "n": per2, "comun": "tornillo", "p": {"x": 300, "y": 410, "cabeza": 6, "brida": 9, "largo": 18, "d": 6, "copias": [[0, 0], [180, 0]]}, "anc": [300, 410], "et": [0, -40], "vis": "exp", "oculto": True},
        {"id": per, "n": per, "comun": "tornillo", "p": {"x": 588, "y": 406, "cabeza": 7, "largo": 18, "d": 6}, "anc": [588, 406], "et": [40, -20], "vis": "arm"},
        {"id": tor, "n": tor, "comun": "tornillo", "p": {"x": 152, "y": 370, "cabeza": 6, "largo": 16, "d": 5}, "anc": [152, 370], "et": [-40, 0], "vis": "arm"},
    ]
    if dx == 0:
        return base
    out = []
    for p in base:
        if "comun" in p:
            out.append(mover(p, dx, dy))
        else:
            q = dict(p); q["tr"] = f"translate({dx} {dy})"; q["anc"] = [p["anc"][0] + dx, p["anc"][1] + dy]; out.append(q)
    return out


def apoyapies(n0, tr):
    """n0 = número del soporte (40 o 50)."""
    dx, dy = tr
    so, ap, ch, pa, re_, bo, bu, ar, to = [str(n0 + i) for i in range(9)]
    base = [
        {"id": so, "n": so, "arte": "arteSoporteAp", "anc": [686, 400], "et": [50, -30], "vis": "arm"},
        {"id": re_, "n": re_, "comun": "resorte", "p": {"x": 672, "y": 404, "r": 3.5, "largo": 14, "vueltas": 5, "alambre": 1.6, "eje": "vertical"}, "anc": [672, 410], "et": [-40, -10], "vis": "exp", "oculto": True},
        {"id": bo, "n": bo, "arte": "arteBola", "anc": [672, 424], "et": [-40, 10], "vis": "exp"},
        {"id": ap, "n": ap, "arte": "arteApoyapies", "anc": [704, 494], "et": [44, 10], "vis": "arm"},
        {"id": bu, "n": bu, "comun": "buje", "p": {"x": 696, "y": 440, "r": 5, "ri": 3, "largo": 8}, "anc": [696, 440], "et": [40, 20], "vis": "exp", "oculto": True},
        {"id": ar, "n": ar, "comun": "arandela", "p": {"x": 696, "y": 440, "r": 6, "ri": 3, "e": 2}, "anc": [696, 440], "et": [40, 40], "vis": "exp", "oculto": True},
        {"id": pa, "n": pa, "comun": "pasador", "p": {"x": 696, "y": 440, "r": 4, "largo": 12}, "anc": [696, 440], "et": [-30, 30], "vis": "arm"},
        {"id": ch, "n": ch, "comun": "pasador", "p": {"x": 712, "y": 442, "r": 2.2, "largo": 8}, "anc": [712, 442], "et": [30, 30], "vis": "exp", "oculto": True},
        {"id": to, "n": to, "comun": "tornillo", "p": {"x": 664, "y": 392, "cabeza": 6, "brida": 8, "largo": 16, "d": 6, "tipo": "allen", "copias": [[0, 0], [40, -3]]}, "anc": [664, 392], "et": [-30, -30], "vis": "arm"},
    ]
    if dx == 0:
        return base
    out = []
    for p in base:
        if "comun" in p:
            out.append(mover(p, dx, dy))
        else:
            q = dict(p); q["tr"] = f"translate({dx} {dy})"; q["anc"] = [p["anc"][0] + dx, p["anc"][1] + dy]; out.append(q)
    return out


d["piezas"] = (
    apoyapies(50, (AX, AY))
    + [{"id": "31", "n": "31", "arte": "arteMoldura31", "anc": [560, 232], "et": [0, -40], "vis": "arm"},
       {"id": "32", "n": "32", "comun": "tornillo", "p": {"x": 420, "y": 232, "cabeza": 5, "largo": 12, "d": 4, "copias": [[0, 0], [130, 0], [270, 0]]}, "anc": [420, 232], "et": [0, -36], "vis": "arm"},
       {"id": "28", "n": "28", "arte": "arteTapaDep", "anc": [510, 262], "et": [0, -50], "vis": "exp"}]
    + pisadera(21, (RX, RY))
    + [{"id": "36", "n": "36", "arte": "arteTapetePiso", "tr": f"translate({RX} {RY})", "anc": [530, 262], "et": [30, -40], "vis": "arm"},
       {"id": "38", "n": "38", "arte": "arteTapeteSube", "tr": f"translate({RX} {RY})", "anc": [302, 225], "et": [-40, -20], "vis": "arm"},
       {"id": "33", "n": "33", "arte": "arteCubBaja", "anc": [380, 500], "et": [0, 40], "vis": "arm"},
       {"id": "34", "n": "34", "comun": "pasador", "p": {"x": 222, "y": 488, "r": 4, "largo": 6, "copias": [[0, 0], [80, 0], [160, 0], [240, 0], [304, 0], [30, 18], [150, 18], [270, 18]]}, "anc": [222, 488], "et": [-40, 10], "vis": "arm"}]
    + pisadera(14, (0, 0))
    + [{"id": "37", "n": "37", "arte": "arteTapetePiso", "anc": [400, 412], "et": [30, -40], "vis": "arm"},
       {"id": "35", "n": "35", "arte": "arteTapeteSube", "anc": [172, 375], "et": [-40, -20], "vis": "arm"},
       {"id": "29", "n": "29", "arte": "arteMoldura29", "anc": [440, 461], "et": [0, 30], "vis": "arm"},
       {"id": "30", "n": "30", "comun": "tornillo", "p": {"x": 230, "y": 461, "cabeza": 5, "largo": 12, "d": 4, "copias": [[0, 0], [150, 0], [290, 0]]}, "anc": [230, 461], "et": [0, 34], "vis": "arm"},
       {"id": "13", "n": "13", "arte": "arteTope13", "anc": [384, 522], "et": [30, 20], "vis": "arm"},
       {"id": "8", "n": "8", "arte": "arteCabLat", "anc": [260, 600], "et": [-50, 0], "vis": "arm"},
       {"id": "11", "n": "11", "comun": "resorte", "p": {"x": 342, "y": 512, "r": 5, "largo": 52, "vueltas": 8, "alambre": 2.4, "eje": "vertical"}, "anc": [342, 530], "et": [40, 0], "vis": "arm"},
       {"id": "12", "n": "12", "comun": "manguera", "p": {"x": 342, "y": 560, "puntos": [[0, -8], [0, 8]], "g": 11, "extremos": False, "color": "#2a2f32"}, "anc": [342, 560], "et": [40, 10], "vis": "arm"},
       {"id": "10", "n": "10", "comun": "tuerca", "p": {"x": 302, "y": 546, "r": 9, "alto": 7}, "anc": [302, 546], "et": [40, 30], "vis": "exp", "oculto": True},
       {"id": "9", "n": "9", "comun": "tornillo", "p": {"x": 302, "y": 546, "cabeza": 9, "brida": 11, "largo": 30, "d": 10}, "anc": [302, 546], "et": [-40, -20], "vis": "arm"},
       {"id": "4", "n": "4", "arte": "arteTope4", "anc": [662, 518], "et": [36, 0], "vis": "arm"},
       {"id": "1", "n": "1", "arte": "arteCabCen", "anc": [616, 600], "et": [50, 20], "vis": "arm"},
       {"id": "2", "n": "2", "arte": "arteEjeCab", "anc": [630, 507], "et": [40, -10], "vis": "arm"},
       {"id": "3", "n": "3", "comun": "seguro", "p": {"x": 594, "y": 550, "r": 7}, "anc": [594, 550], "et": [-30, 20], "vis": "arm"},
       {"id": "5", "n": "5", "comun": "resorte", "p": {"x": 566, "y": 522, "r": 5, "largo": 70, "vueltas": 10, "alambre": 2.4, "eje": "vertical"}, "anc": [566, 550], "et": [-40, 0], "vis": "arm"},
       {"id": "6", "n": "6", "comun": "manguera", "p": {"x": 566, "y": 586, "puntos": [[0, -8], [0, 8]], "g": 11, "extremos": False, "color": "#2a2f32"}, "anc": [566, 586], "et": [-40, 10], "vis": "arm"},
       {"id": "7", "n": "7", "comun": "pasador", "p": {"x": 566, "y": 608, "r": 4, "largo": 8}, "anc": [566, 608], "et": [-36, 20], "vis": "arm"}]
    + apoyapies(40, (0, 0))
)
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.4, -0.3], "sombra": "url(#m27Sombra)",
              "colores": {"acero": "url(#m27Acero)", "cromo": "url(#m27Acero)", "rosca": "url(#m27AceroOsc)", "plast": "#2a3034", "caucho": "url(#m27Caucho)"}}
d["encuadreArmado"] = [20, 30, 860, 668.9]
d["kits"] = {"39": [str(i) for i in range(40, 48)], "49": [str(i) for i in range(50, 58)]}
for k in ("39", "49"):
    F.pop(k, None)

G = d["v2"]
G["grupos"] = [
    {"id": "molduras", "nombre": "Molduras laterales", "corto": "Molduras", "piezas": ["29", "31"],
     "torn": [{"nombre": "Tornillos de las molduras", "corto": "Tornillos", "ids": ["30", "32"], "cant": 6}], "pasos": [0], "marca": [470, 470]},
    {"id": "cubierta", "nombre": "Cubierta baja", "corto": "Cubierta", "piezas": ["33"],
     "torn": [{"nombre": "Remaches de la cubierta baja", "corto": "Remaches", "ids": ["34"], "cant": 8}], "pasos": [1], "marca": [460, 500]},
    {"id": "tapetes", "nombre": "Tapetes y tapa del depósito", "corto": "Tapetes", "piezas": ["35", "37", "38", "36", "28"], "torn": [], "pasos": [2], "marca": [420, 410]},
    {"id": "pisder", "nombre": "Pisadera derecha", "corto": "Pisadera der.", "piezas": ["21", "22", "27"],
     "torn": [{"nombre": "Pernos, tornillo y tuercas de la pisadera derecha", "corto": "Pernos", "ids": ["23", "24", "25", "26"], "cant": 7}], "pasos": [3], "marca": [620, 252]},
    {"id": "pisizq", "nombre": "Pisadera izquierda", "corto": "Pisadera izq.", "piezas": ["14", "15", "20"],
     "torn": [{"nombre": "Pernos, tornillo y tuercas de la pisadera izquierda", "corto": "Pernos", "ids": ["16", "17", "18", "19"], "cant": 7}], "pasos": [4], "marca": [250, 440]},
    {"id": "cablat", "nombre": "Caballete lateral", "corto": "Lateral", "piezas": ["8", "11", "12"],
     "torn": [{"nombre": "Perno y tuerca del caballete lateral", "corto": "Perno", "ids": ["9", "10"], "cant": 2}], "pasos": [5], "marca": [250, 620]},
    {"id": "cabcen", "nombre": "Caballete central", "corto": "Central", "piezas": ["1", "2", "4", "5", "6", "7", "13"],
     "torn": [{"nombre": "Seguro del eje", "corto": "Seguro", "ids": ["3"], "cant": 1}], "pasos": [6], "marca": [610, 630]},
    {"id": "apizq", "nombre": "Apoyapiés izquierdo del pasajero", "corto": "Apoyapiés izq.", "piezas": [str(i) for i in range(40, 48)],
     "torn": [{"nombre": "Tornillos del soporte izquierdo", "corto": "Tornillos", "ids": ["48"], "cant": 2}], "pasos": [7], "marca": [740, 470]},
    {"id": "apder", "nombre": "Apoyapiés derecho del pasajero", "corto": "Apoyapiés der.", "piezas": [str(i) for i in range(50, 58)],
     "torn": [{"nombre": "Tornillos del soporte derecho", "corto": "Tornillos", "ids": ["58"], "cant": 2}], "pasos": [8], "marca": [820, 330]},
]


def mov_ap(n0):
    s = [str(n0 + i) for i in range(9)]
    return {s[0]: [30, 30], s[1]: [40, 90], s[8]: [0, -50], s[2]: [-50, 60], s[3]: [-60, 40], s[4]: [-70, -20], s[5]: [-70, -40], s[6]: [60, 50], s[7]: [80, 60]}


d["pasos"] = [
    {"m": {"29": [-30, 50], "30": [-30, 90], "31": [30, -40], "32": [30, -80]},
     "t": "<b>Molduras.</b> Moto en el caballete central, en piso plano. Quita los tres [[30|tornillos]] de la [[29|moldura izquierda]] y los tres de la [[31|derecha]]; para sacar esta, despliega el apoyapiés del pasajero. Al armar: tornillos suaves."},
    {"m": {"33": [0, 80], "34": [0, 120]},
     "t": "<b>Cubierta baja.</b> Hunde el centro de cada uno de los ocho [[34|remaches]] y sácalo; baja la [[33|cubierta]] sin forzar sus pestañas. Al armar: remache con el centro afuera, y se hunde al final; partido, remache nuevo."},
    {"m": {"37": [0, -60], "35": [-40, -50], "36": [0, -70], "38": [-40, -60], "28": [0, -130]},
     "t": "<b>Tapetes.</b> Tira hacia arriba de los cuatro [[37|tapetes]]. Bajo el del piso derecho queda la [[28|tapa del depósito]] del refrigerante: sácala. Al armar: la tapa en su sitio y presiona los tapetes hasta que encajen."},
    {"m": {"21": [0, -100], "23": [0, -150], "24": [40, -150], "25": [-40, -150], "22": [0, -130], "26": [0, -70], "27": [0, -60]},
     "t": "<b>Pisadera derecha.</b> Sin moldura, cubierta ni tapetes, quita los dos [[23|pernos con arandela]], el [[24|perno]] y el [[25|tornillo]] y tira de la [[21|pisadera]] hacia fuera. Al armar: [[22|cauchos]] en sus huecos; torque: manual de servicio."},
    {"m": {"14": [0, 40], "16": [0, -110], "17": [40, -90], "18": [-50, -70], "15": [0, -80], "19": [0, 80], "20": [0, 70]},
     "t": "<b>Pisadera izquierda.</b> Igual que la derecha: quita los dos [[16|pernos con arandela]], el [[17|perno]] y el [[18|tornillo]] y saca la [[14|pisadera]]. Al armar: [[15|cauchos]] y [[19|tuercas de grapa]] en su sitio; torque: manual de servicio."},
    {"m": {"8": [-60, 20], "9": [-50, -40], "10": [50, -40], "11": [60, -20], "12": [60, 0]},
     "t": "<b>Caballete lateral (taller).</b> Moto en el central. Suelta su interruptor sin tirar del cable. Desengancha el [[11|resorte]] con un extractor: salta con fuerza. Quita la [[10|tuerca]] y el [[9|perno]]. Al armar: grasa de litio y tuerca nueva."},
    {"m": {"5": [-60, 0], "6": [-60, 10], "7": [-70, 30], "3": [-70, 60], "2": [-50, 50], "1": [40, 50], "4": [40, -40], "13": [0, -50]},
     "t": "<b>Caballete central (taller).</b> Apoya la moto firme en un soporte bajo el chasis, con ayuda: sin caballete se cae. Desengancha el [[5|resorte]] del [[7|gancho]] con un extractor; quita el [[3|seguro]] y saca el [[2|eje]]. Al armar: grasa de litio en el eje."},
    {"m": mov_ap(40),
     "t": "<b>Apoyapiés izquierdo del pasajero.</b> Quita los dos [[48|tornillos]] y sale el [[40|soporte]]. Para abrirlo, saca la [[42|chaveta]] y el [[43|pasador]] tapando con la mano: la [[45|bola]] y su [[44|resorte]] saltan. Al armar: chaveta nueva."},
    {"m": mov_ap(50),
     "t": "<b>Apoyapiés derecho del pasajero.</b> Igual que el izquierdo: dos [[58|tornillos]] y sale el [[50|soporte]]; [[52|chaveta]] y [[53|pasador]] con la mano encima, porque la [[55|bola]] y su [[54|resorte]] saltan. Al armar: chaveta nueva."},
]
d["textoArmado"] = ("Armado, de tres cuartos desde adelante y a la izquierda (el frente a la izquierda): la pisadera izquierda al frente con sus tapetes y su moldura, "
                    "la derecha detrás, el túnel central entre las dos, la cubierta baja debajo del piso, los dos caballetes dibujados abajo y, atrás, los apoyapiés del pasajero.")
d["sujeta"] = {"30": ["29"], "32": ["31"], "34": ["33"], "29": ["14"], "31": ["21"], "33": ["14", "21"],
               "35": ["14"], "37": ["14"], "36": ["28", "21"], "38": ["21"], "28": ["21"],
               "23": ["21"], "24": ["21"], "25": ["21"], "16": ["14"], "17": ["14"], "18": ["14"],
               "10": ["8"], "9": ["8"], "11": ["8"], "5": ["1"], "3": ["2"], "2": ["1"],
               "48": ["40"], "43": ["41"], "42": ["43"], "58": ["50"], "53": ["51"], "52": ["53"]}
d["ordenChips"] = ["29", "30", "31", "32", "33", "34", "35", "37", "38", "36", "28", "21", "22", "23", "24", "25", "26", "27",
                   "14", "15", "16", "17", "18", "19", "20", "8", "9", "10", "11", "12", "1", "2", "3", "4", "5", "6", "7", "13"] + \
                  [str(i) for i in range(40, 49)] + [str(i) for i in range(50, 59)]
d["ocultas"] = ["15", "16", "19", "20", "22", "23", "26", "27", "10", "28", "42", "44", "45", "46", "47", "52", "54", "55", "56", "57"]


def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision, porque=porque, dif=dif,
                cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))
    F[n]["certeza"] = [["ok", f"Nombre, código y cantidad: {CAT}, ref. {n}."]] + (cert or [])


ENGRASE = "Cada 6.000 km o 6 meses: que suba y baje suave; engrasa el eje con grasa de jabón de litio."
C_ENG = [["ok", f"Revisar y engrasar los ejes de los caballetes cada 6.000 km o 6 meses, con grasa de jabón de litio (fila 16, pág. 9-5; pág. 9-27): {PROP}."]]
C_LADO = [["ok", f"El caballete lateral va en el lado izquierdo del bastidor y su interruptor corta el encendido (pág. 6-21 y 6-22): {PROP}."]]

# ---------- caballete central ----------
ficha("1", "Caballete central", "El caballete en U, de acero pintado, con dos patas, una barra de apoyo abajo y el pedal a la izquierda; gira sobre su [[2|eje]].",
      "Sostiene la moto derecha con la rueda trasera en el aire: para parquear firme y para trabajar en ella.",
      ["Sube duro o se queda a medio camino.", "Baja solo al rodar y toca el piso en las curvas.", "La moto queda cojeando sobre él."],
      [["humedad", "El eje sin grasa se oxida y se pega."], ["golpe", "Un hueco o un andén con el caballete abajo lo dobla."]],
      "repara", "Casi siempre basta limpiar y engrasar el eje y cambiar el resorte; doblado o rajado va nuevo.", "taller",
      ENGRASE, ["Eje seco → el caballete no sube del todo → toca el piso en una curva → te puedes caer."], ["2", "5", "4", "13"],
      {"cuando": "ok"}, C_ENG + [["ok", f"Si no sube y baja suave, que lo revise un taller: puede tocar el suelo y hacerte perder el control (pág. 9-27): {PROP}."]])
ficha("2", "Eje del caballete central", "La barra de acero que cruza el soporte y las dos patas del [[1|caballete]]; la frena el [[3|seguro]] de la punta.",
      "Es el pivote sobre el que gira el caballete.", ["Caballete duro o que chilla.", "Juego: el caballete baila."],
      [["humedad", "Sin grasa se oxida y se pega."], ["desgaste", "Con los años se gasta y deja juego."]],
      "reutiliza", "Sano se limpia y se engrasa; gastado o picado, nuevo.", "taller", ENGRASE,
      ["Eje oxidado → caballete duro → lo bajas a medias y la moto se cae."], ["1", "3"], {"cuando": "ok"}, C_ENG)
ficha("3", "Seguro del eje", "El anillo elástico que va en la ranura de la punta del [[2|eje]].", "No deja que el eje se salga.",
      ["Eje corrido hacia un lado.", "Seguro flojo o perdido."], [["maluso", "Abierto de más con el alicate, ya no aprieta."]],
      "cambia", "Si se deforma al sacarlo, nuevo: uno flojo deja salir el eje.", "taller", "Cuando saques el eje.",
      ["Seguro flojo → el eje se corre → el caballete se suelta."], ["2"])
ficha("4", "Tope de caucho del caballete", "El taco de caucho montado en la oreja del [[1|caballete central]].", "Amortigua el golpe del caballete al recogerse y evita el ruido.",
      ["Golpeteo o traqueteo del caballete al rodar.", "Caucho partido o perdido."], [["edad", "El caucho se endurece y se parte."]],
      "cambia", "Partido o perdido, nuevo: es barato.", "facil", "Míralo cuando engrases el caballete.",
      ["Tope perdido → el caballete golpea → ruido y pintura saltada."], ["1", "13"], {"que": "ap"},
      [["ap", "Para qué sirve: práctica de taller; lugar según el plano."]])
ficha("5", "Resorte del caballete central", "El resorte de tensión que va del [[7|gancho]] del caballete al chasis.",
      "Tira del caballete: lo sostiene arriba al rodar y abajo con la moto parqueada.",
      ["El caballete cuelga o baja solo al rodar.", "Suena al pasar huecos."], [["desgaste", "Con los años pierde fuerza."], ["humedad", "Se oxida y se parte."]],
      "cambia", "Vencido o estirado va nuevo: no se repara.", "taller", ENGRASE,
      ["Resorte vencido → el caballete baja al rodar → toca el piso en una curva → caída."], ["7", "6", "1"], {"cuando": "ok"}, C_ENG)
ficha("6", "Funda del resorte del caballete central", "El tubo corto de caucho que va sobre el [[5|resorte]].", "Lo protege y evita que suene contra el chasis.",
      ["Resorte que suena al rodar.", "Funda rota o perdida."], [["edad", "El caucho se raja."]],
      "cambia", "Rota, nueva: es barata.", "facil", "Cuando cambies el resorte.", ["Funda perdida → el resorte golpea → ruido."], ["5"],
      {"que": "ap"}, [["ap", "Lugar y uso: según el plano y práctica de taller."]])
ficha("7", "Gancho del resorte del caballete central", "El pasador del [[1|caballete]] donde se engancha el [[5|resorte]].", "Ancla el resorte al caballete.",
      ["Resorte que se suelta.", "Gancho gastado o torcido."], [["desgaste", "El resorte lo gasta con los años."]],
      "cambia", "Gastado, nuevo: si no, el resorte se zafa.", "taller", "Cuando cambies el resorte.",
      ["Gancho gastado → el resorte se suelta → el caballete cuelga."], ["5", "1"], {"que": "ap"}, [["ap", "Lugar: según el plano."]])
ficha("13", "Tope de caucho del chasis", "Otro taco de caucho, igual al del caballete (mismo código), que en el plano va en un soporte del chasis.",
      "Amortigua el golpe del [[1|caballete central]] contra el chasis.", ["Golpeteo del caballete al rodar.", "Caucho partido o perdido."],
      [["edad", "El caucho se endurece y se parte."]], "cambia", "Partido o perdido, nuevo.", "facil", "Míralo cuando engrases el caballete.",
      ["Tope perdido → metal contra metal → ruido."], ["4", "1"], {"que": "ap"}, [["ap", "Lugar y uso: según el plano; sin comprobar en la moto."]])

# ---------- caballete lateral ----------
ficha("8", "Caballete lateral", "La pata del lado izquierdo, que gira sobre su [[9|perno]]; trae incorporado el interruptor que corta el encendido.",
      "Sostiene la moto inclinada al parquear. Con él abajo, el motor no arranca y se apaga si estaba encendido.",
      ["Baja solo al rodar.", "La moto queda muy inclinada o muy derecha.", "El motor no arranca, o arranca con el caballete abajo."],
      [["humedad", "El perno sin grasa se pega."], ["golpe", "Doblado por cargar peso de lado o por un golpe."], ["desgaste", "El agujero se ovala y queda flojo."]],
      "repara", "Flojo o duro: engrase, perno y tuerca. Doblado, nuevo. Si el interruptor falla, revísalo antes de rodar.", "taller",
      "Antes de cada salida: que suba con el resorte y que el motor se apague al bajarlo. " + ENGRASE,
      ["Interruptor dañado → la moto arranca con el caballete abajo → arrancas con la pata abajo → caída en la primera curva."], ["9", "10", "11"],
      {"cuando": "ok", "sirve": "ok"}, C_LADO + C_ENG + [["ok", f"Comprobar el interruptor del caballete lateral antes de cada salida (pág. 7-3): {PROP}."]])
ficha("9", "Perno del caballete lateral", "El perno con brida que atraviesa el soporte del chasis y el [[8|caballete lateral]].", "Es el pivote del caballete.",
      ["Caballete flojo o duro."], [["desgaste", "Se gasta y deja juego."], ["humedad", "Sin grasa se oxida."]],
      "reutiliza", "Sano se limpia y se engrasa; gastado, nuevo. Torque: manual de servicio.", "taller", ENGRASE,
      ["Perno gastado → caballete flojo → la moto queda mal apoyada."], ["10", "8"], {"cuando": "ok"}, C_ENG)
ficha("10", "Tuerca autofrenante del caballete lateral", "La tuerca con anillo de nailon del [[9|perno]] del caballete.", "Fija el perno sin aflojarse con la vibración.",
      ["Caballete flojo."], [["maluso", "Reutilizada pierde el agarre del nailon."]],
      "cambia", "Nueva cada vez que la sueltes: el nailon ya no frena igual. Torque: manual de servicio.", "taller", "Nueva cada vez que saques el caballete.",
      ["Tuerca reutilizada → se afloja → el perno se sale → el caballete se cae."], ["9", "8"], {"porque": "ap"})
ficha("11", "Resorte del caballete lateral", "El resorte de tensión que va de la oreja del [[8|caballete]] al soporte del chasis.",
      "Lo recoge solo al levantarlo y lo sostiene arriba al rodar.", ["El caballete baja solo al rodar.", "No sube del todo."],
      [["desgaste", "Pierde fuerza con los años."], ["humedad", "Se oxida y se parte."]],
      "cambia", "Vencido, nuevo: no se repara.", "taller", "Antes de cada salida: que el caballete suba solo y quede firme arriba.",
      ["Resorte vencido → el caballete baja al rodar → toca el piso en una curva → caída."], ["12", "8"])
ficha("12", "Funda del resorte del caballete lateral", "El tubo corto de caucho que va sobre el [[11|resorte]].", "Lo protege y evita que suene.",
      ["Resorte que suena.", "Funda rota o perdida."], [["edad", "El caucho se raja."]],
      "cambia", "Rota, nueva.", "facil", "Cuando cambies el resorte.", ["Funda perdida → ruido del resorte."], ["11"],
      {"que": "ap"}, [["ap", "Lugar y uso: según el plano y práctica de taller."]])


# ---------- pisaderas (izquierda 14-20, derecha 21-27) ----------
def fichas_pisadera(n0, lado, otro_extra):
    n = lambda i: str(n0 + i)
    ld = lado
    extra = [["ap", "Lado: deducido del plano (la tapa del depósito, ref. 28, va sobre la derecha, como dice el manual en la pág. 9-16)."]]
    proc = [["ok", f"La pisadera derecha sale quitando los tapetes, los pernos y el tornillo, y tirando del panel hacia fuera (pág. 9-9, «panel B»): {PROP}."]]
    ficha(n(0), f"Pisadera {ld}", f"El panel de plástico del piso del lado {ld}, con la subida de adelante; lo cubren los tapetes y lo sujetan dos [[{n(2)}|pernos con arandela]], un [[{n(3)}|perno]] y un [[{n(4)}|tornillo]].",
          "Es donde apoyas los pies al manejar y tapa lo de abajo del piso.",
          ["Piso que vibra o suena.", "Plástico rajado en las fijaciones."], [["golpe", "Una caída o un andén la raja."], ["maluso", "Pernos apretados de más rajan los huecos."]],
          "reutiliza", "Sana se vuelve a usar; rajada en las fijaciones, nueva (pegarla no aguanta el peso).", "taller",
          "Cuando la quites para llegar a lo de abajo.", [f"Cauchos perdidos → la pisadera vibra → se raja en los huecos."], [n(1), n(2), n(3), n(4), "33", otro_extra],
          {"que": "ok"}, extra + (proc if ld == "derecha" else [["ap", "Desarme de la izquierda: igual al de la derecha (el manual solo describe la derecha); práctica de taller."]]))
    ficha(n(1), f"Cauchos de la pisadera {ld}", f"Los cuatro cauchos que van en los huecos de la [[{n(0)}|pisadera]].", "Sostienen el panel sin que vibre ni se raje.",
          ["Piso que vibra o zumba.", "Cauchos aplastados o perdidos."], [["edad", "El caucho se endurece y se raja."]],
          "cambia", "Duros o rajados, nuevos: son baratos.", "facil", "Míralos cada vez que quites la pisadera.",
          ["Caucho vencido → la pisadera vibra → se raja."], [n(0)])
    ficha(n(2), f"Pernos con arandela de la pisadera {ld}", f"Los dos pernos con arandela incorporada que fijan la [[{n(0)}|pisadera]]; quedan bajo los tapetes.",
          "Sujetan el panel al chasis.", ["Pisadera floja."], [["maluso", "Apretados de más rajan el plástico."]],
          "reutiliza", "Sanos se vuelven a usar. Torque: manual de servicio.", "facil", "Cuando quites la pisadera.",
          ["Perno flojo → la pisadera vibra."], [n(0), n(5)], {"que": "ok"}, proc if ld == "derecha" else None)
    ficha(n(3), f"Perno de la pisadera {ld}", f"El perno suelto de la [[{n(0)}|pisadera]], en el borde de atrás.", "Sujeta esa esquina del panel.",
          ["Esquina floja o que suena."], [["maluso", "Apretado de más raja el plástico."]],
          "reutiliza", "Sano se vuelve a usar. Torque: manual de servicio.", "facil", "Cuando quites la pisadera.",
          ["Perno flojo → la esquina vibra."], [n(0)], {"que": "ap"}, [["ap", "Lugar: según el plano."]])
    ficha(n(4), f"Tornillo autorroscante de la pisadera {ld}", f"El tornillo que entra directo en el plástico, en la subida de la [[{n(0)}|pisadera]].",
          "Une la subida con el panel de al lado.", ["Subida floja."], [["maluso", "Apretado de más barre la rosca del plástico."]],
          "reutiliza", "Sano se vuelve a usar; apriétalo suave.", "facil", "Cuando quites la pisadera.",
          ["Rosca barrida → la subida queda floja."], [n(0)], {"que": "ap"}, [["ap", "Lugar: según el plano."]])
    ficha(n(5), f"Tuercas de grapa de la pisadera {ld}", f"Las tres tuercas de lámina que se encajan en el borde de un panel para recibir los [[{n(2)}|pernos]].",
          "Dan rosca de metal donde solo hay plástico.", ["Perno que gira loco y no aprieta."], [["maluso", "Apretadas de más se abren."]],
          "cambia", "Abiertas o sin agarre, nuevas: son baratas.", "facil", "Cuando quites la pisadera.",
          ["Tuerca abierta → el perno no aprieta → la pisadera vibra."], [n(2), n(0)])
    ficha(n(6), f"Caucho amortiguador de la pisadera {ld}", f"La placa de caucho que queda entre la [[{n(0)}|pisadera]] y lo de abajo.",
          "Evita que el plástico vibre o roce.", ["Zumbido en el piso."], [["edad", "El caucho se endurece."]],
          "cambia", "Duro o perdido, nuevo.", "facil", "Cuando quites la pisadera.",
          ["Caucho perdido → el piso zumba."], [n(0)], {"que": "ap"}, [["ap", "Lugar: según el plano."]])


fichas_pisadera(14, "izquierda", "29")
fichas_pisadera(21, "derecha", "31")

ficha("28", "Tapa del depósito del refrigerante", "La tapa de plástico de la [[21|pisadera derecha]] que cubre el depósito del líquido refrigerante; queda bajo el [[36|tapete del piso]].",
      "Te deja llegar al depósito para revisar y completar el refrigerante sin desarmar el piso.",
      ["Tapa perdida o rota.", "Tapa que suena."], [["maluso", "Forzada sin levantar antes el tapete, se parten sus pestañas."]],
      "cambia", "Rota, nueva.", "facil", "Cuando completes el refrigerante: levanta el tapete del piso derecho y quita la tapa.",
      ["Tapa perdida → entra mugre al depósito."], ["21", "36"], {"que": "ap", "cuando": "ok"},
      [["ok", f"Para completar el refrigerante: levantar el tapete del reposapiés derecho y retirar la tapa del depósito (pág. 9-16): {PROP}."],
       ["ap", "Que la tapa del manual sea esta ref. 28: por su lugar en el plano, sobre la pisadera derecha."]])
for n, lado, nt, pis in (("29", "izquierda", "30", "14"), ("31", "derecha", "32", "21")):
    ficha(n, f"Moldura {lado}", f"La tira de plástico de color del borde de afuera de la [[{pis}|pisadera {lado}]], con tres [[{nt}|tornillos]].",
          "Cubre la unión del piso con la carrocería y da el acabado.", ["Moldura floja o que suena.", "Rayada o rota por una caída."],
          [["golpe", "Es lo primero que toca el piso en una caída."]],
          "cambia", "Rota, nueva (viene en el color de la moto); rayada, se puede dejar.", "facil", "Cuando quites la pisadera.",
          ["Caída → la moldura se raja → vibra y suena."], [nt, pis], {"que": "ap"},
          [["ap", "Lado: deducido del plano. El catálogo anota «UR for MBL2»: código de color."]] +
          ([["ok", f"El manual (pág. 9-8, «panel A») saca el panel del lado derecho desplegando el apoyapiés del pasajero: {PROP}."]] if lado == "derecha" else []))
    ficha(nt, f"Tornillos de la moldura {lado}", f"Los tres tornillos autorroscantes de la [[{n}|moldura {lado}]].", "Sujetan la moldura.",
          ["Moldura floja."], [["maluso", "Apretados de más barren la rosca del plástico."]],
          "reutiliza", "Sanos se vuelven a usar; apriétalos suave.", "facil", "Cuando quites la moldura.", ["Rosca barrida → la moldura vibra."], [n])
ficha("33", "Cubierta baja", "La bandeja de plástico bajo el piso, sujeta con ocho [[34|remaches]] entre las dos pisaderas.",
      "Tapa por debajo lo que va bajo el piso y lo protege del agua y las piedras.",
      ["Cubierta colgando o que roza en los policías acostados.", "Rajada por un golpe."], [["golpe", "Un policía acostado o un andén la raspa y la raja."]],
      "cambia", "Rajada o sin pestañas, nueva.", "facil", "Míralo al lavar la moto: que no cuelgue.",
      ["Remache perdido → la cubierta cuelga → se engancha y se rompe."], ["34", "14", "21"])
ficha("34", "Remaches de la cubierta baja", "Los ocho remaches plásticos de presión de la [[33|cubierta baja]].", "La sujetan sin tornillos.",
      ["Cubierta floja."], [["maluso", "Sacados sin hundir el centro, se parten."]],
      "cambia", "Partidos, nuevos: son baratos.", "facil", "Cuando quites la cubierta.", ["Remache partido → la cubierta cuelga."], ["33"])
for n, nom, pis in (("35", "Tapete de la subida izquierda", "14"), ("37", "Tapete del piso izquierdo", "14"),
                    ("38", "Tapete de la subida derecha", "21"), ("36", "Tapete del piso derecho", "21")):
    ficha(n, nom, f"El tapete de caucho con estrías que se encaja a presión en la [[{pis}|pisadera]].",
          "Te da agarre en los pies, con lluvia también, y protege el plástico.", ["Tapete despegado o que se levanta.", "Liso por el uso: los pies resbalan."],
          [["desgaste", "Los zapatos lo alisan."], ["edad", "El sol lo reseca y lo raja."]],
          "cambia", "Gastado o rajado, nuevo. No le pongas silicona: queda resbaloso.", "facil", "Míralo al lavar la moto.",
          ["Tapete liso → el pie resbala al parar → te desequilibras."], [pis] + (["28"] if n == "36" else []), {"que": "ok", "porque": "ok"},
          [["ok", f"Las alfombrillas salen tirando de ellas y se fijan presionándolas (pág. 9-9); no aplicar silicona a los reposapiés de goma (pág. 10-2): {PROP}."],
           ["ap", "Lugar de cada tapete: según el plano, sin comprobar en la moto."]])


# ---------- apoyapiés del pasajero (40-48 izquierdo, 50-58 derecho) ----------
def fichas_ap(n0, lado, kit, cod):
    n = lambda i: str(n0 + i)
    lad = [["ap", "Lado: deducido del plano (cada conjunto va detrás de su pisadera)."]]
    def kitcat(i):
        F[n(i)]["cat"] = F[n(i)]["cat"] + f" · también en el kit ref. {kit} (apoyapiés {lado} completo, {cod})"
    for i in range(8):
        kitcat(i)
    ficha(n(0), f"Soporte del apoyapiés {lado}", f"La pieza de aluminio que se atornilla al chasis con dos [[{n(8)}|tornillos]] y sostiene el [[{n(1)}|apoyapiés]].",
          "Ancla el apoyapiés del pasajero al chasis.", ["Apoyapiés flojo.", "Soporte rajado tras una caída."],
          [["golpe", "Una caída de lado lo raja."]], "cambia", "Rajado, nuevo: lleva el peso del pasajero.", "facil",
          "Cuando el apoyapiés quede flojo o tras una caída.", ["Soporte rajado → el apoyapiés cede con el pasajero encima."], [n(8), n(1)], {"que": "ap"}, lad)
    ficha(n(1), f"Apoyapiés {lado} del pasajero", f"El estribo plegable con su caucho, que gira en el [[{n(3)}|pasador]] del [[{n(0)}|soporte]].",
          "Donde apoya los pies el pasajero; se pliega para que no estorbe.", ["No se queda abierto o cerrado.", "Caucho gastado."],
          [["desgaste", "Se gasta el caucho y el agujero del pasador."], ["golpe", "Una caída lo dobla."]],
          "cambia", "Doblado o con el caucho gastado, nuevo.", "facil", "Míralo al lavar la moto.",
          [f"Retén sin fuerza → el apoyapiés se abre solo → se engancha al parquear."], [n(3), n(5), n(0)], None, lad)
    ficha(n(2), f"Chaveta del apoyapiés {lado}", f"El pasador partido que frena la punta del [[{n(3)}|pasador]].", "No deja que el pasador se salga.",
          ["Pasador corrido."], [["maluso", "Reutilizada se parte."]],
          "cambia", "Nueva cada vez que la saques: doblarla dos veces la parte.", "facil", "Nueva cada vez que desarmes el apoyapiés.",
          ["Chaveta reutilizada → se parte → se sale el pasador → cae el apoyapiés."], [n(3)], {"porque": "ap"})
    ficha(n(3), f"Pasador del apoyapiés {lado}", f"El pasador con cabeza que une el [[{n(1)}|apoyapiés]] al [[{n(0)}|soporte]].", "Es el eje en que se pliega el apoyapiés.",
          ["Apoyapiés flojo o que chilla."], [["desgaste", "Se gasta con el uso."]],
          "reutiliza", "Sano se engrasa y se vuelve a usar; gastado, nuevo.", "facil", "Cuando desarmes el apoyapiés.",
          ["Pasador gastado → el apoyapiés baila."], [n(2), n(1), n(6), n(7)])
    ficha(n(4), f"Resorte del retén del apoyapiés {lado}", f"El resorte pequeño que empuja la [[{n(5)}|bola]] contra el [[{n(1)}|apoyapiés]].",
          "Le da fuerza al retén para que el apoyapiés se quede abierto o cerrado.", ["El apoyapiés no se queda en su sitio."],
          [["desgaste", "Pierde fuerza."]], "cambia", "Vencido, nuevo.", "facil", "Cuando el apoyapiés no se quede en su sitio.",
          ["Resorte vencido → la bola no empuja → el apoyapiés se abre solo."], [n(5), n(1)], None, [["ap", "Cómo trabaja el retén: práctica de taller."]])
    ficha(n(5), f"Bola del retén del apoyapiés {lado}", f"La bola de acero que el [[{n(4)}|resorte]] empuja contra una muesca del [[{n(1)}|apoyapiés]].",
          "Encaja en la muesca y lo sostiene abierto o cerrado.", ["El apoyapiés no se queda en su sitio."],
          [["desgaste", "Se gasta la bola o la muesca."], ["maluso", "Se pierde al desarmar si no tapas con la mano."]],
          "cambia", "Perdida o gastada, nueva.", "facil", "Cuando desarmes el apoyapiés.",
          ["Bola perdida → el apoyapiés queda suelto."], [n(4), n(1)], {"que": "ap"}, [["ap", "Cómo trabaja el retén: práctica de taller."]])
    ficha(n(6), f"Buje del apoyapiés {lado}", f"El buje de acero en el que gira el [[{n(3)}|pasador]].", "Le da un apoyo liso y sin juego al apoyapiés.",
          ["Juego en el apoyapiés."], [["desgaste", "Se gasta con los años."]],
          "cambia", "Gastado, nuevo.", "facil", "Cuando desarmes el apoyapiés.", ["Buje gastado → el apoyapiés baila."], [n(3)],
          {"que": "ap"}, [["ap", "Lugar exacto: según el plano."]])
    ficha(n(7), f"Arandela especial del apoyapiés {lado}", f"La arandela que va en el [[{n(3)}|pasador]], junto a la [[{n(2)}|chaveta]].",
          "Da apoyo a la chaveta y evita que roce el apoyapiés.", ["Juego lateral en el apoyapiés."], [["desgaste", "Se gasta."]],
          "reutiliza", "Sana se vuelve a usar.", "facil", "Cuando desarmes el apoyapiés.", ["Arandela perdida → la chaveta roza y se parte."], [n(3), n(2)],
          {"que": "ap"}, [["ap", "Lugar exacto: según el plano."]])
    ficha(n(8), f"Tornillos del soporte {lado}", f"Los dos tornillos con brida que fijan el [[{n(0)}|soporte]] al chasis.", "Aguantan el peso del pasajero.",
          ["Apoyapiés flojo."], [["maluso", "Flojos, el soporte se mueve y gasta los huecos."]],
          "reutiliza", "Sanos se vuelven a usar. Torque: manual de servicio.", "facil", "Cuando quites el apoyapiés.",
          ["Tornillo flojo → el soporte se mueve → se raja."], [n(0)])


fichas_ap(40, "izquierdo", "39", "BBE-F7430-00")
fichas_ap(50, "derecho", "49", "BBE-F7440-00")
d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Caballete arriba.</b> Recogido, el [[1|caballete central]] queda tirado hacia arriba por su [[5|resorte]]: no cuelga al rodar.", "s": {"a": 0, "r": "lo tiene arriba"}},
    {"t": "<b>2 · Pisas el pedal.</b> El caballete gira sobre su [[2|eje]] hasta tocar el piso. A mitad de camino el resorte pasa por su punto muerto y cambia de lado.", "s": {"a": 60, "r": "punto muerto"}},
    {"t": "<b>3 · Tiras la moto hacia atrás.</b> Las patas pasan la vertical, la rueda trasera queda en el aire y el resorte lo sostiene abajo. No aceleres mucho rato así (pág. 6-13).", "s": {"a": 95, "sube": 1, "r": "lo tiene abajo"}},
    {"t": "<b>4 · Caballete lateral abajo.</b> Su interruptor corta el encendido: con el [[8|caballete lateral]] abajo el motor no arranca o se apaga, y la parada-arranque se desactiva (págs. 4-3 y 6-21).", "s": {"a": 0, "lat": 1}},
    {"t": "<b>5 · Apoyapiés del pasajero.</b> Al abrir el [[41|apoyapiés]], la [[45|bola]] empujada por su [[44|resorte]] se encaja en una muesca y lo sostiene abierto; al cerrarlo, en otra.", "s": {"a": 0, "ap": 1}},
]}
d["textos"] = {"pestanasAria": "Qué ver de caballetes y pisaderas",
               "laminaAria": "Dibujo simplificado, de tres cuartos desde adelante y a la izquierda, de la parte baja de la NMAX 155: las dos pisaderas con sus tapetes y molduras, la cubierta baja, el caballete central, el lateral y los apoyapiés del pasajero. Cada grupo abre sus piezas.",
               "introFunciona": "Cómo los resortes sostienen los caballetes y por qué el lateral apaga el motor.",
               "introCadenas": "Casi todo empieza en un resorte vencido o un eje sin grasa.",
               "introCuando": "Los ejes de los caballetes se revisan y engrasan cada 6.000 km; el interruptor del lateral, antes de cada salida."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 27", "titulo": "Caballetes, pisaderas y apoyapiés · Yamaha NMAX 155",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 27 del catálogo de partes (NMAX BBE4)."}
d["visor"] = {"titulo": "Caballetes y pisaderas", "sub": "Lámina 27 · 58 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Resorte vencido", "p": [["11", "El resorte pierde fuerza con los años."], ["8", "El caballete lateral baja solo al rodar."], ["1", "La pata toca el piso en una curva: puedes perder el control."]]},
    {"t": "Eje sin grasa", "p": [["2", "El eje se seca y se oxida."], ["1", "El caballete sube duro y se queda a medio camino."], ["5", "El resorte no alcanza a recogerlo: toca el piso al rodar."]]},
    {"t": "Interruptor del lateral dañado", "p": [["8", "El interruptor deja de cortar el encendido."], ["8", "La moto arranca con la pata abajo."], ["1", "Sales con el caballete abajo y se clava en la primera curva."]]},
]
d["cuando"] = [
    {"que": "Ejes de los caballetes: revisar y engrasar", "cuando": "Cada <b>6.000 km o 6 meses</b>: que suban y bajen suave; grasa de jabón de litio en ejes y roces de metal.",
     "fuente": f"{PROP}, fila 16 (pág. 9-5) y pág. 9-27 {OK}"},
    {"que": "Caballetes: comprobar", "cuando": "Antes de cada salida: que suban y bajen con suavidad.", "fuente": f"{PROP}, pág. 9-27 {OK}"},
    {"que": "Interruptor del caballete lateral: comprobar", "cuando": "Antes de cada salida: con la moto en el central, arranca, baja el lateral y el motor debe apagarse.",
     "fuente": f"{PROP}, págs. 6-22 y 7-3 {OK}"},
    {"que": "Tuerca del caballete lateral y chavetas de los apoyapiés", "cuando": "<b>Nuevas</b> cada vez que las sueltes.", "fuente": f"Práctica de taller {AP}"},
]
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos: {CAT}.",
               f"Caballete lateral a la izquierda con interruptor de corte, revisión antes de cada salida, engrase de los ejes cada 6.000 km o 6 meses con grasa de jabón de litio, cómo salen la pisadera derecha y los tapetes, y la tapa del depósito bajo el tapete derecho: {PROP}."],
    "aproximado": ["Dibujo simplificado, de tres cuartos desde adelante y a la izquierda (el plano lo muestra parecido); caballetes dibujados abajo para que se vean.",
                   "Lados de pisaderas, molduras, tapetes y apoyapiés: deducidos del plano y de la tapa del depósito (pág. 9-16).",
                   "Orden del desarme: práctica de taller y manual del propietario (no hay manual de servicio de la NMAX en la carpeta).",
                   "Ángulos de «Cómo funciona»: aproximados, para mostrar la idea.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": [f"{CAT}.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques de pernos de pisaderas, caballetes y soportes de los apoyapiés: no hay manual de servicio de la NMAX.",
                   "Lugar exacto de cada tapete y de los topes de caucho: sin foto de la moto.",
                   "3D: ninguno (piezas fáciles de imaginar).",
                   "Cronómetro: la fase de catálogo pasó del doble (58 números en 3 páginas y lectura del manual para el acceso a la pisadera)."]
G["con3d"] = []
G["inicio"] = "Piezas de caballetes y pisaderas"
d["radioToqueMin"] = 9

# ---------- números del armado: colocación automática (≥ 48 unidades entre números visibles) ----------
import math
X0, Y0, X1, Y1 = 40, 50, 846, 656
puestos = []
for p in d["piezas"]:
    if p.get("vis") != "arm":
        continue
    ax, ay = p["anc"]
    mejor = None
    for r in (38, 52, 66, 82, 100, 120):
        for k in range(16):
            a = math.pi * 2 * k / 16
            x, y = ax + r * math.cos(a), ay + r * math.sin(a)
            if not (X0 <= x <= X1 and Y0 <= y <= Y1):
                continue
            dmin = min([math.hypot(x - u, y - v) for u, v in puestos] + [999])
            if mejor is None or dmin > mejor[0] + 0.01:
                mejor = (dmin, x, y)
        if mejor and mejor[0] >= 48:
            break
    _, x, y = mejor
    p["et"] = [round(x - ax), round(y - ay)]
    puestos.append((x, y))

(D / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
for c in ([sys.executable, str(M / "separar_numeros.py"), str(D / f"{L}.json"), "--escribir"],
          [sys.executable, str(M / "aplicar_hallazgos.py"), "--reaplicar", L]):
    if c[-1] == L and not (D / f"{L}.hallazgos.json").exists():
        continue
    r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8")
    print((r.stdout + r.stderr).strip()[-300:])
for p in d["pasos"] + d["funciona"]["pasos"]:
    t = re.sub(r"\[\[[^|]+\|([^\]]+)\]\]", r"\1", re.sub("<[^>]+>", "", p["t"]))
    if len(t) > 250: print("paso largo", len(t), t[:40])
