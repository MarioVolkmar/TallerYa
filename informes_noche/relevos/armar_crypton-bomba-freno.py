"""Arma motor/datos/crypton-bomba-freno.json (Crypton FI 115, fig. 28: bomba del freno delantero).
Parte de datos/crypton-bomba-freno.remap.json (nmax-fig26 remapeada) y del .esqueleto.json; nunca de su propia salida.
El arte parte de relevos/arte_crypton-bomba-freno.base.js (copia de la NMAX). Correr desde cualquier carpeta."""
import json, re, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-bomba-freno"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.remap.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = e[k]
d.pop("remapeo", None)  # el validador lo vuelve a pedir si hace falta; los números ya son los de la fig. 28
d["remapeo"] = json.loads((M / "datos" / f"{L}.remap.json").read_text(encoding="utf-8"))["remapeo"]

x = lambda i: str(i).startswith("x") or i == "abs"
MAN = "manual de taller Crypton FI 115, «Bomba de freno delantero» (PDF p. 112-117, impresas 6-33 a 6-38)"
PROP = "manual del propietario Crypton FI (cuadro de mantenimiento, p. 41, y p. 43 y 57)"

# ---------- piezas y listas ----------
d["piezas"] = [p for p in d["piezas"] if not x(p["id"])]
for p in d["piezas"]:
    if p["id"] in ("2b", "3b"):
        p["p"]["x"], p["p"]["y"] = 668, 430
        p["anc"] = [668, 430]
    if p["id"] == "9":
        p["p"].pop("tipo", None)
d["nombres"] = {k: v for k, v in d["nombres"].items() if not x(k)}
d["ocultas"] = [i for i in d["ocultas"] if not x(i)]
d["ordenChips"] = [i for i in d["ordenChips"] if not x(i)]
d["carcasas"] = [c for c in d["carcasas"] if not x(c["id"])]
d["sujeta"] = {k: [i for i in v if not x(i)] for k, v in d["sujeta"].items() if not x(k)}
d["contexto"] = [c for c in d["contexto"] if c.get("arte") != "arteABS"]
d["fichas"] = {k: v for k, v in d["fichas"].items() if not x(k)}
d["encuadreArmado"] = [460, -20, 640, 497.8]
d["kits"] = {"4": [str(i) for i in range(5, 18)]}

# ---------- nombres ----------
NOM = {"5": "Bomba del freno", "6": "Kit de reparación de la bomba", "8": "Tapa del depósito", "10": "Soporte del diafragma",
       "7": "Diafragma del depósito", "9": "Tornillos de la tapa", "12": "Manigueta del freno", "13": "Perno de la manigueta",
       "14": "Tuerca de la manigueta", "11": "Abrazadera de la bomba", "16": "Tornillos de la abrazadera",
       "15": "Interruptor de la luz de freno", "17": "Tornillo del interruptor", "1": "Manguera del freno",
       "2": "Pernos de unión", "3": "Arandelas de cobre", "liquido": "Líquido de frenos DOT 4"}
for k, n in NOM.items():
    d["fichas"][k]["nombre"] = n
    if k in d["nombres"]:
        d["nombres"][k] = n

# ---------- textos de las fichas: lo heredado de la NMAX ----------
REP = [("la bomba delantera", "la bomba"), ("La bomba delantera", "La bomba"), ("bomba delantera", "bomba"),
       ("la unidad ABS", "el cáliper"), ("unidad ABS", "cáliper"), ("con ABS, en el taller", "en el taller o en casa con cuidado"),
       ("bombas, mangueras, cáliper y cálipers", "la bomba, la manguera y el cáliper"), (" y en el cáliper", " y en el cáliper"),
       ("las dos bombas", "la bomba"), ("los dos depósitos", "el depósito"), ("NMAX", "Crypton")]
def limpiar(s):
    for a, b in REP:
        s = s.replace(a, b)
    return s
def recorrer(o):
    if isinstance(o, str):
        return limpiar(o)
    if isinstance(o, list):
        return [recorrer(i) for i in o]
    if isinstance(o, dict):
        return {k: recorrer(v) for k, v in o.items()}
    return o
CATCERT = ["ok", "Nombre, código y cantidad: catálogo Crypton FI 115 (BF24), fig. 28."]
MALO = re.compile(r"NMAX|BBE4|trase|adelante|Delantero y|Interruptores con|Códigos distintos|LEVER 2|sin dato|Cambio cada 4|fig\. 26", re.I)
for k, f in d["fichas"].items():
    if k in ("nombre", "cat", "codigo", "certeza"):
        continue
    for c in list(f):
        if c not in ("nombre", "cat", "codigo", "certeza", "certezaDe", "forma3d", "rodar"):
            f[c] = recorrer(f[c])
    f["certeza"] = ([CATCERT] if k != "liquido" else []) + [c for c in f.get("certeza", []) if not MALO.search(c[1])]
    f["conecta"] = [i for i in f.get("conecta", []) if not x(i)]
    if k in e["fichas"]:
        f["codigo"] = e["fichas"][k]["codigo"]
        f["cat"] = e["fichas"][k]["cat"] + (" · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00)" if k in d["kits"]["4"] else "")

F = d["fichas"]
def cert(k, nivel, txt):
    F[k]["certeza"].append([nivel, txt])
F["1"].update(que="La manguera de caucho reforzado que lleva el líquido de la bomba al cáliper delantero.",
              porque="Si está agrietada, hinchada o con una gota en el casquillo, se cambia. Después hay que purgar el freno.",
              cuando="Cámbiala cada 4 años. Revísala en cada servicio, girando el manubrio de lado a lado.",
              conecta=["2", "3", "5"])
cert("1", "ok", f"Cambio cada 4 años: {PROP}.")
F["2"].update(que="El perno hueco que fija cada punta de la [[1|manguera]]: uno en la bomba y otro en el cáliper.",
              cuando="Al armar: arandelas de cobre nuevas y 26 N·m.", conecta=["3", "1", "5"])
cert("2", "ok", f"26 N·m: {MAN}.")
F["3"].update(que="Las arandelas de cobre que sellan los [[2|pernos de unión]]: dos en cada perno, cuatro en total.",
              cuando="Nuevas cada vez que sueltes un perno de unión.")
cert("3", "ok", f"Arandelas nuevas al armar: {MAN}.")
F["11"]["sirve"] = "Fija la bomba al manubrio. Al montarla, la marca «UP» va hacia arriba y sus [[16|tornillos]] a 11 N·m."
F["16"]["cuando"] = "Al armar: la marca «UP» de la abrazadera hacia arriba y 11 N·m."
cert("16", "ok", f"11 N·m y marca «UP»: {MAN}.")
F["9"]["cuando"] = "Revísalos cada vez que abras el depósito. Al armar: 2 N·m, suaves."
cert("9", "ok", f"2 N·m en el tornillo de la tapa: dibujo de la p. 6-33 del {MAN}.")
F["14"]["cuando"] = "Cámbiala cada vez que desarmes la manigueta. Al armar: 7 N·m."
cert("14", "ok", f"7 N·m en la tuerca de la manigueta: dibujo de la p. 6-33 del {MAN}.")
F["liquido"].update(nombre="Líquido de frenos DOT 4", que="El líquido que llena la bomba, la manguera y el cáliper.")
F["liquido"]["certeza"] = [["ok", f"DOT 4 (si no hay, DOT 3), cambio cada 2 años y nivel antes de salir: {PROP}."]]
cert("6", "ok", f"Componentes internos de la bomba cada 2 años: {PROP}; lubricarlos con líquido nuevo al armar: {MAN}.")

# ---------- grupos ----------
G = {g["id"]: g for g in d["v2"]["grupos"]}
g1, g2, g3 = G["bomba-del"], G["manigueta-del"], G["mabs-del"]
g1.update(id="bomba", nombre="Bomba", pasos=[0, 4, 5])
g1["torn"][0]["nombre"] = "Tornillos de la tapa"
g1["torn"][1]["nombre"] = "Tornillos de la abrazadera"
g2.update(id="manigueta", nombre="Manigueta e interruptor", pasos=[2, 3])
g3.update(id="manguera", nombre="Manguera al cáliper", corto="Manguera", piezas=["1"], pasos=[1, 6])
g3["torn"][1].update(nombre="Unión en el cáliper", ancla=[668, 430])
for g in (g1, g2, g3):
    g.pop("lado", None)
d["v2"]["grupos"] = [g1, g2, g3]
for k in ("lados", "lado", "ladoTxt", "ladoAria", "deriva"):
    d["v2"].pop(k, None)
d["v2"]["toqueExtra"] = []
d["v2"]["con3d"] = ["5", "6"]

# ---------- pasos del desarme (orden del manual, p. 6-34 y 6-35) ----------
d["pasos"] = [
    {"t": "<b>Tapa del depósito.</b> Quitas las cubiertas del manubrio (otra lámina) y lo dejas recto. Trapo sobre la pintura: el líquido la mancha. Salen los dos tornillos, la tapa, el soporte y el diafragma; sacas el líquido con jeringa o purgando por el cáliper.",
     "m": {"9": [0, -160], "8": [19, -137], "10": [17, -102], "7": [18, -39]}},
    {"t": "<b>Unión de la manguera.</b> Con el depósito vacío y un trapo debajo, sueltas el perno hueco: salen el perno y sus dos arandelas de cobre. Tapa la punta de la manguera con una bolsa. Al armar: arandelas nuevas y 26 N·m.",
     "m": {"2a": [-10, -63], "3a": [-14, -29]}},
    {"t": "<b>Manigueta.</b> Primero la tuerca de abajo, después el perno, y la manigueta sale hacia adelante. Al armar: grasa en el perno y tuerca autoblocante nueva a 7 N·m.",
     "m": {"14": [10, 60], "13": [0, -70], "12": [60, -20]}},
    {"t": "<b>Interruptor de la luz de freno.</b> Desconectas el cable, sueltas su tornillo y sale. Al armar, prueba que la luz prenda apenas aprietas la manigueta.",
     "m": {"17": [60, 40], "15": [40, 26]}},
    {"t": "<b>Abrazadera y bomba.</b> Sueltas los dos tornillos allen de la abrazadera y la bomba sale del manubrio. Al montarla: la marca «UP» de la abrazadera hacia arriba y 11 N·m.",
     "m": {"16": [13, 76], "11": [23, 31], "5": [11, -18], "6": [0, -20]}},
    {"t": "<b>Kit de adentro.</b> En el banco: quitas el guardapolvo y el seguro, y salen pistón, copas y resorte. El kit va completo y nuevo, lubricado con líquido de frenos DOT 4 nuevo. Al terminar: llenar y purgar.",
     "m": {"6": [120, 38]}},
    {"t": "<b>Manguera al cáliper.</b> Sueltas la unión en el cáliper (lámina del freno delantero, fig. 25) y la manguera sale. Tapa las puntas para que no entre mugre. Al armar: arandelas nuevas, 26 N·m y purgar.",
     "m": {"2b": [40, 30], "3b": [-10, 20], "1": [11, -22]}},
]

# ---------- «Cómo funciona», cadenas, cuándo y página ----------
fp = d["funciona"]["pasos"]
fp[3]["t"] = fp[3]["t"].replace(", pasando por la unidad ABS", " por la manguera")
d["funciona"] = recorrer(d["funciona"])
d["cadenas"] = d["cadenas"][:3] + [{"t": "Abrazadera floja", "p": [
    ["16", "Los tornillos de la abrazadera quedan sin su torque después de mover el manubrio."],
    ["11", "La bomba gira en el manubrio cuando frenas fuerte."],
    ["12", "La manigueta queda corrida o choca con el puño: frenas tarde."]]}]
d["cadenas"][1]["p"] = [["5", "El orificio de compensación se tapa con mugre u óxido."],
                        ["6", "Al soltar, el líquido no puede regresar al depósito."],
                        ["1", "Con el calor el líquido de la manguera se dilata y no tiene a dónde ir."],
                        ["liquido", "La presión sigue llegando al cáliper: el freno queda pegado y se calienta."]]
d["cadenas"] = recorrer(d["cadenas"])
OKS = '<span class="esq-s-ok">Seguro</span>'
d["cuando"] = [
    {"que": "Líquido de frenos DOT 4: cambiar", "cuando": "Cada <b>2 años</b>, ruede lo que ruede", "tarea": "liquido-frenos",
     "fuente": f"Manual del propietario Crypton FI, cuadro de mantenimiento (p. 41). {OKS}"},
    {"que": "Kit de reparación de la bomba: cambiar", "cuando": "Cada <b>2 años</b>, junto con el líquido, o antes si la manigueta se hunde",
     "tarea": "liquido-frenos", "fuente": f"Manual del propietario Crypton FI, p. 43 (componentes internos de la bomba y la pinza). {OKS}"},
    {"que": "Manguera del freno: cambiar", "cuando": "Cada <b>4 años</b>",
     "fuente": f"Manual del propietario Crypton FI, cuadro de mantenimiento (p. 41). {OKS}"},
    {"que": "Nivel del líquido en el depósito: mirar", "cuando": "<b>Antes de cada salida</b>, con el manubrio recto",
     "fuente": f"Manual del propietario Crypton FI, p. 57 (marca de nivel mínimo). {OKS}"},
]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 28",
               "titulo": "Bomba del freno delantero · Yamaha Crypton FI 115",
               "aviso": "Prototipo local. Dibujos propios; números de la figura 28 del catálogo Crypton FI 115 (BF24). El freno trasero es de tambor (cable): no lleva bomba."}
d["visor"] = {"titulo": "Bomba, manguera y líquido", "sub": "Figura 28 · 17 números · visto desde el asiento"}
d["textos"].update(laminaAria="Dibujo de la bomba del freno delantero de la Crypton FI 115 en el manubrio derecho, con su manigueta, su interruptor y la manguera que baja al cáliper. Cada número abre la ficha de su pieza.",
                   pestanasAria="Qué ver de la bomba de freno",
                   introCuando="Lo que pide el manual del propietario de la Crypton para el líquido, el kit y la manguera.")
d["textoArmado"] = "<b>Armado.</b> Así ves el manubrio desde el asiento: la bomba va a la derecha, con la manigueta adelante, y de ella baja la manguera al cáliper delantero. Lo de adentro de la bomba no se ve: elige «Transparente» o tócalo en la lista."
d["pie"] = "TallerYa · piloto de esquema · 28-nov-2026 · solo local"
d["fuentes"] = {"seguro": ["Catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia 2019), fig. 28 «Cilindro maestro delantero»: números, nombres, cantidades y códigos.",
                           f"Torques 26, 11, 7 (tuerca de la manigueta) y 2 N·m (tornillos de la tapa), marca «UP», orden del desarme, DOT 4: {MAN}.",
                           f"Líquido cada 2 años, kit cada 2 años, manguera cada 4 años y nivel antes de salir: {PROP}."],
                "aproximado": ["Forma de las piezas: dibujos propios de TallerYa, no a escala (parten de otra bomba Yamaha del mismo tipo).",
                               "Funcionamiento y fallas: práctica de taller."],
                "lista": ["Catálogo de partes Crypton FI 115 BF24 (uso local).", "Manual de taller Crypton FI 115 (uso local).", "Manual del propietario Crypton FI (uso local)."]}
d["pendientes"] = ["Las cubiertas del manubrio (se quitan primero) van en otra lámina."]

out = M / "datos" / f"{L}.json"
out.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------- arte ----------
a = (R / "arte_crypton-bomba-freno.base.js").read_text(encoding="utf-8")
AR = [("/* Arte de la lámina 26 de la NMAX 155 (bombas de freno, mangueras y soportes): dibujos propios de TallerYa.\n   Vista desde el puesto del piloto: la bomba delantera va en el manubrio derecho y la trasera en el izquierdo.",
       "/* Arte de la fig. 28 de la Crypton FI 115 (bomba del freno delantero): dibujos propios de TallerYa (parten de la bomba de la NMAX).\n   Vista desde el puesto del piloto: la bomba va en el manubrio derecho; la manguera baja al cáliper."),
      ("const H={15:[[686,139],[652,152],[618,205],[602,285],[594,360],[590,428]],",
       "const H={15:[[686,139],[652,152],[622,210],[608,290],[622,370],[668,430]],"),
      ("const arteManguera1=()=>manguera(15,true);",
       "const arteManguera1=()=>manguera(15,true,`<text class=\"esq-ctx-txt\" x=\"668\" y=\"466\" text-anchor=\"middle\">Al cáliper (fig. 25)</text>`);"),
      ("""    <rect x="490" y="90" width="110" height="62" rx="8" fill="#2b3135" stroke="#59646a" stroke-dasharray="4 3"/>
    <text class="esq-fn-et esq-claro" x="545" y="118" data-ym="112" text-anchor="middle">Unidad ABS</text>
    <text class="esq-fn-et" x="545" y="138" data-ym="140" text-anchor="middle">(otra lámina)</text>""",
       """    <path class="esq-solo-pc" d="M520,152 L520,130 Q520,118 532,118 L558,118 Q570,118 570,130 L570,152" fill="none" stroke="#151515" stroke-width="12"/>
    <path class="esq-solo-pc esq-fn26-fl" d="M520,152 L520,130 Q520,118 532,118 L558,118 Q570,118 570,130 L570,152" fill="none" stroke="#e8a92a" stroke-width="4"/>
    <path class="esq-solo-movil" d="M520,90 L520,130 Q520,118 532,118 L558,118 Q570,118 570,130 L570,152" fill="none" stroke="#151515" stroke-width="12"/>
    <path class="esq-solo-movil esq-fn26-fl" d="M520,90 L520,130 Q520,118 532,118 L558,118 Q570,118 570,130 L570,152" fill="none" stroke="#e8a92a" stroke-width="4"/>"""),
      ("<!-- rueda: manguera, ABS y cáliper", "<!-- rueda: manguera y cáliper"),
      ("a la derecha, la manguera, la unidad ABS y el cáliper</title>", "a la derecha, la manguera y el cáliper</title>")]
for o, n in AR:
    assert o in a, o[:50]
    a = a.replace(o, n)
a = re.sub(r"function arteABS\(\)\{.*?\n\}\n", "function arteABS(){return \"\";}\n", a, count=1, flags=re.S)
(M / "datos" / f"{L}-arte.js").write_text(a, encoding="utf-8")

for c in ([PY, str(M / "separar_numeros.py"), str(out), "--escribir"],
          [PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L] if (M / "datos" / f"{L}.hallazgos.json").exists() else None,
          [PY, str(M / "autocontrol.py"), L, "--rapido"]):
    if c:
        r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8", errors="replace")
        print((r.stdout + r.stderr).strip()[-1500:])
