"""Arma motor/datos/bws-freno.json (freno delantero BWS 125, BA54, fig. 20) desde la copia remapeada de cb125f-freno.
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_bws-freno.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "bws-freno"
d = json.loads((D / f"{L}.remap.json").read_text(encoding="utf-8"))
esq = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = esq[k]
d.get("v2", {}).pop("deriva", None)
d["hermana"] = "cb125f-freno"
d["lamina"] = L

def fix(s):
    if not isinstance(s, str): return s
    s = s.replace("[[3b|", "[[3|").replace("DOT3 o DOT4", "DOT 4").replace("CB 125F", "BWS 125").replace("CB125F", "BWS 125")
    s = s.replace("manual del propietario Honda", "manual del propietario")
    return s
def fixall(o):
    if isinstance(o, dict): return {k: fixall(v) for k, v in o.items()}
    if isinstance(o, list): return [fixall(v) for v in o]
    return fix(o)

# ---------- piezas ----------
P = {p["id"]: p for p in d["piezas"]}
for x in ("x4", "x7", "x9", "x9b", "8b"):
    P.pop(x, None)
P["3b"]["n"] = "3"
P["1"] = {"id": "1", "n": "1", "arte": "arteDisco", "anc": [462, 581], "et": [-80, 8], "vis": "arm"}
P["2"] = {"id": "2", "n": "2", "arte": "arteTornillosDisco", "anc": [540, 505], "et": [34, 52], "vis": "arm"}
P["11"] = {"id": "11", "n": "11", "comun": "placa", "vis": "exp", "p": {"contorno": [[-10, -5], [10, -5], [10, 5], [-10, 5]], "huecos": [], "x": 520, "y": 300}, "anc": [520, 300], "et": [44, -24]}
P["8"].update(anc=[470, 420], et=[44, 30], p={"x": 40, "y": 73, "cuerpo": "lateral", "r": 4.5, "largo": 40, "cabeza": 8})
P["11"]["anc"] = [528, 290]; P["11"]["vis"] = "arm"; P["11"]["p"]["x"], P["11"]["p"]["y"] = 528, 290
orden = ["1", "2", "7a", "7b", "10", "11", "4a", "4b", "5a", "5b", "3b", "9", "8", "3", "6", "12"]
d["piezas"] = [P[i] for i in orden]
d["contexto"] = [c for c in d["contexto"] if c["arte"] not in ("arteDisco", "arteTornillosDisco")]
for c in d["contexto"]:
    if c.get("despuesDe") == "x9": c["despuesDe"] = "8"

# ---------- pasos ----------
R = d["pasos"]
def m(ids, v): return {i: v for i in ids}
pas = [
    {"t": "<b>Tornillos del soporte.</b> Moto firme en su gato central y freno frío. Cubre pintura y plásticos: el líquido de frenos los daña. Afloja los dos tornillos del soporte del cáliper en la barra izquierda.", "m": R[0]["m"]},
    {"t": "<b>Sacar el cáliper.</b> Sale con su soporte, fuera del disco. Para cambiar pastillas no sueltes la manguera: déjala colgando sin estirarla. No aprietes la manigueta con el cáliper fuera: los pistones se salen.",
     "m": m(["3", "3b", "9", "6", "4a", "4b", "5a", "5b", "7a", "7b", "10", "11", "8"], [-30, -40]), "manguera": False},
    {"t": "<b>Separar el cuerpo del soporte.</b> Desliza el cuerpo del cáliper fuera del soporte: las pastillas quedan colgadas del soporte. Para cambiar pastillas no hace falta drenar ni soltar la manguera.", "m": {k: v for k, v in R[6]["m"].items() if k in ("3", "6", "4a", "4b", "5a", "5b", "10")}},
    {"t": "<b>Pastillas.</b> Salen las dos del soporte. Mira la ranura de desgaste: si una llegó al límite, cambia las dos (manual del propietario). <b>Al armar:</b> limpia los pistones antes de empujarlos, despacio y vigilando el depósito.", "m": R[4]["m"]},
    {"t": "<b>Lámina y grapa de soporte.</b> Las pastillas se apoyan en ellas para no traquetear. Al armar, cada una va en la misma posición; si perdieron tensión o están oxidadas, van nuevas.", "m": dict(R[5]["m"], **{"11": [70, -60]})},
    {"t": "<b>Pasador de abajo y guardapolvo.</b> Con el cuerpo ya fuera, saca del soporte el pasador de abajo con su caucho y el guardapolvo del agujero de arriba. Rajados o duros, van nuevos. <b>Al armar:</b> grasa de silicona para frenos.", "m": {"8": [-60, 60], "9": [40, 40]}},
    {"t": "<b>Pistones.</b> Antes drena el líquido y suelta el tornillo de unión de la manguera. Con el purgador puesto y cerrado, sácalos con aire a poca presión por la entrada del líquido, trapo grueso delante y gafas. Nunca los dedos.", "m": R[9]["m"]},
    {"t": "<b>Sellos.</b> Sácalos con un palillo de plástico, sin rayar la ranura. Van siempre nuevos. <b>Al armar:</b> líquido DOT 4 de envase sellado, purgar y probar la manigueta antes de rodar.", "m": R[10]["m"]},
    {"t": "<b>Purgador.</b> Desenróscalo con cuidado: es de acero y el cáliper de aluminio. Si está pegado, no lo fuerces. <b>Al armar:</b> ciérralo antes de llenar el líquido y purga por él.", "m": {"6": R[8]["m"].get("6", [40, -40])}},
    {"t": "<b>Tornillos del disco.</b> Con la rueda desmontada (otra lámina), afloja en cruz los cinco tornillos del disco. Llevan fijador de rosca.", "m": {"2": [40, 14]}},
    {"t": "<b>Disco.</b> <b>Al armar:</b> tornillos con fijador, en cruz y al torque del manual de servicio; pastillas nuevas si cambiaste el disco; líquido DOT 4 nuevo y purgar hasta que la manigueta quede firme. <b>Antes de rodar, prueba el freno con la moto quieta.</b>", "m": {"1": [150, 30], "2": [150, 30]}},
]
ids = {p["id"] for p in d["piezas"]}
for s_ in pas: s_["m"] = {k: v for k, v in s_["m"].items() if k in ids}
d["pasos"] = pas
d["sujeta"] = {"12": ["3b", "3"], "2": ["1"]}

# ---------- grupos ----------
d["v2"]["grupos"] = [
    {"id": "disco", "nombre": "Disco", "piezas": ["1"], "torn": [{"nombre": "Tornillos del disco", "corto": "Tornillos", "ids": ["2"], "cant": 5}], "pasos": [9, 10], "marca": [650, 500]},
    {"id": "caliper", "nombre": "Cáliper", "piezas": ["3", "3b", "9", "8", "6", "4a", "4b", "5a", "5b"], "torn": [{"nombre": "Tornillos del soporte", "corto": "Tornillos", "ids": ["12"], "cant": 2}], "pasos": [0, 1, 2, 5, 6, 7, 8], "marca": [450, 290]},
    {"id": "pastillas", "nombre": "Pastillas", "piezas": ["7a", "7b", "10", "11"], "torn": [], "pasos": [3, 4], "marca": [370, 440]},
]
d["v2"]["toqueExtra"] = ["8"]
d["v2"]["con3d"] = []

# ---------- fichas ----------
F = {n: f for n, f in d["fichas"].items() if not n.startswith("x") and n != "3b"}
d["fichas"] = F
def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None):
    F.setdefault(n, {}).update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision,
                porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))
ficha("1", "Disco de freno",
      "El disco de acero perforado que va atornillado al lado izquierdo del cubo de la rueda delantera con cinco [[2|tornillos]]. Trae grabado su espesor mínimo.",
      "Gira con la rueda; las [[7|pastillas]] lo prensan y convierten el movimiento en calor.",
      ["Vibra o pulsa la manigueta al frenar.", "Rayas profundas o un escalón en el borde.", "Color azulado por calor."],
      [["desgaste", "Las pastillas lo adelgazan con los años; con pastillas al metal se raya en pocos días."], ["calor", "Una bajada larga frenando o un freno pegado lo tuercen."], ["maluso", "Aceite o grasa en la cara lo dejan sin agarre."]],
      "cambia", "Por debajo del espesor mínimo grabado, torcido o con rayas profundas va nuevo, y con pastillas nuevas. No se rectifica a mano.",
      "taller", "Míralo cada vez que revises las pastillas: cada 6.000 km o cada año.",
      ["Disco torcido → pulsa la manigueta → las pastillas se gastan disparejo."], ["2", "7", "3"], {"cuando": "ok"})
ficha("2", "Tornillos del disco",
      "Los cinco tornillos que sujetan el [[1|disco]] al cubo de la rueda.",
      "Pasan toda la fuerza de la frenada del disco a la rueda. Son de seguridad.",
      ["Clic al frenar o al empujar la moto.", "El disco se mueve con la mano."],
      [["vibracion", "Se aflojan si se armaron sin fijador o sin apriete."], ["maluso", "La cabeza se barre con una llave que no calza."]],
      "cambia", "Barridos o dudosos, van nuevos. Se arman con fijador de rosca, en cruz y al torque del manual de servicio.",
      "taller", "Revísalos cuando saques la rueda o cambies el disco.",
      ["Tornillo flojo → el disco golpea → el freno vibra y el agujero se ovala."], ["1"])
ficha("11", "Grapa de soporte de las pastillas",
      "Una grapa pequeña de acero que va en el soporte del [[3|cáliper]], donde se apoya la oreja de las [[7|pastillas]]. El catálogo trae dos piezas con el mismo nombre: esta y la [[10|lámina bajo las pastillas]].",
      "Da a las pastillas una superficie lisa para deslizarse y las mantiene firmes, sin traqueteo.",
      ["Traqueteo en el empedrado.", "Chillido al frenar.", "Las pastillas se trancan y no se despegan."],
      [["humedad", "Se oxida y las pastillas dejan de deslizarse."], ["perdida", "Se cae al cambiar pastillas y se arma sin ella."]],
      "cambia", "Si está oxidada, deformada o perdió tensión, va nueva; es barata.",
      "taller", "Límpiala y revísala en cada cambio de pastillas.",
      ["Grapa oxidada → la pastilla no se despega → el freno roza y se calienta."], ["7", "3", "10"])
ficha("10", "Lámina de soporte de las pastillas",
      "Una lámina de acero doblada que va bajo las [[7|pastillas]], dentro del [[3|cáliper]].",
      "Las empuja contra su apoyo para que no traqueteen ni vibren.",
      ["Traqueteo en los huecos o en el empedrado.", "Chillido.", "Pastillas gastadas en cuña."],
      [["edad", "Pierde tensión."], ["humedad", "Se oxida."], ["maluso", "Se monta al revés al cambiar pastillas."]],
      "cambia", "Si perdió tensión o está oxidada, cámbiala; es barata.",
      "taller", "Revísala en cada cambio de pastillas.",
      ["Lámina floja → las [[7|pastillas]] traquetean y se gastan en cuña."], ["7", "3", "11"])
F["8"].update(
    nombre="Pasador de abajo del soporte",
    que="Un pasador de acero con cabeza hexagonal y un caucho que, según el plano, va en el agujero de abajo del soporte del [[3|cáliper]]; no atraviesa las [[7|pastillas]]. El catálogo lo llama «spring, support» (caja de control).",
    sirve="Es una de las dos guías sobre las que se desliza (flota) el cuerpo del cáliper; las pastillas las sostienen la [[11|grapa]] y la [[10|lámina]].",
    sintomas=["Una pastilla se gasta mucho más que la otra.", "El cuerpo no se desliza con la mano.", "Ruido metálico al frenar."],
    cuando="Límpialo y engrásalo con grasa de silicona para frenos cada vez que separes el cuerpo del soporte.",
    arrastra=["Pasador oxidado → el cuerpo no flota → frena una sola [[7|pastilla]] y se recalienta."],
    conecta=["9", "3"])
F["8"].setdefault("certezaDe", {})["que"] = "ap"
F["3"].update(
    nombre="Cáliper (completo)",
    que="La «pinza» del freno: un cuerpo de aluminio con dos pistones adentro y su soporte, que se atornilla a la barra izquierda. En la BWS 125 es flotante: el cuerpo se desliza sobre los pasadores del soporte. El catálogo lo vende completo (número 3).",
    conecta=["4", "5", "6", "7", "8", "9", "10", "11", "12"])
F["9"]["que"] = "Un fuelle de caucho en el agujero de arriba del soporte, donde entra el pasador largo del cuerpo del [[3|cáliper]]."
F["12"]["que"] = "Los dos tornillos que fijan el soporte del [[3|cáliper]] a las orejas de la barra izquierda."
F["12"]["conecta"] = ["3"]
F["6"]["que"] = "Un tornillo hueco en la parte alta del [[3|cáliper]], con una tapita de caucho (el catálogo los vende juntos)."
F["6"]["cuando"] = "Se usa en cada cambio de líquido: cada 2 años, con DOT 4 (manual del propietario)."
F["7"]["que"] = "Dos placas de acero con un bloque de material de fricción pegado. Tienen una ranura que avisa el desgaste."
F["7"]["conecta"] = ["4", "8", "10", "11"]
F["5"]["cuando"] = "Van nuevos cada vez que abras el cáliper, y cada 2 años con el líquido (el manual pide cambiar los componentes internos de la pinza cada dos años), o antes si hay fuga."
F["4"]["cuando"] = "Revísalos cada vez que abras el cáliper o cambies el líquido (cada 2 años). Antes de meterlos para poner pastillas nuevas, límpiales la parte que queda afuera."
for n, f in F.items():
    e = esq["fichas"][n]
    f["cat"], f["codigo"], f["certeza"] = e["cat"], e["codigo"], e["certeza"]
F["8"]["certeza"] = F["8"]["certeza"] + [["ap", "Pasador de abajo del soporte según el plano (línea punteada al agujero de abajo); el catálogo dice «spring, support»."]]
for f in F.values():
    if "conecta" in f: f["conecta"] = list(dict.fromkeys("3" if c == "3b" else c for c in f["conecta"]))
    f["arrastra"] = [a.replace("[[3b|soporte]]", "soporte del [[3|cáliper]]").replace("[[3|soporte]]", "soporte del [[3|cáliper]]") for a in f.get("arrastra", [])]
d["fichas"] = fixall(F)
F["5"]["que"] = "Dos juegos de cauchos, uno por [[4|pistón]]: el sello va en la ranura del cáliper y el guardapolvo afuera. En el dibujo, cada número 5 es el par de su pistón."
d["fichas"]["5"]["que"] = F["5"]["que"]
d["nombres"] = {n: f["nombre"] for n, f in d["fichas"].items()}
d["ordenChips"] = ["7", "8", "10", "11", "4", "5", "6", "9", "3", "12", "1", "2"]
d["ocultas"] = [o for o in d.get("ocultas", []) if not str(o).startswith("x")]

# ---------- cadenas ----------
d["cadenas"] = fixall(d["cadenas"])
d["cadenas"][2] = {"t": "Pasador del soporte seco", "p": [["9", "El guardapolvo roto deja entrar agua y polvo."], ["3", "El pasador del soporte se oxida y el cáliper deja de flotar."], ["7", "Frena una sola pastilla: se gasta dispareja y la moto frena menos."]]}
d["funciona"] = fixall(d["funciona"])

# ---------- página ----------
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · fig. 20", "titulo": "Freno delantero · BWS 125",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la figura 20 del catálogo de partes de la BWS 125 (YW125FI, BA54, 2018, Colombia)."}
d["visor"] = {"titulo": "Cáliper de freno delantero y pastillas", "sub": "Fig. 20 · 12 piezas · dibujo TallerYa"}
d["textos"].update(laminaAria="Dibujo del freno delantero de la BWS 125. Cada número abre la ficha de su pieza.",
                   introFunciona="De la mano al disco en siete pasos. El cáliper aparece cortado por la mitad, como si lo miraras desde arriba: de sus dos pistones ves uno.")
d["pie"] = "TallerYa · piloto de esquema v8 · 29-nov-2026 · solo local"
FU = "Manual del propietario Yamaha YW125 (1CE, otro mercado; la BWS colombiana es otra versión)"
d["cuando"] = [
    {"que": "Pastillas del freno delantero: revisar", "cuando": "Cada <b>6.000 km</b> o <b>1 año</b>. Cambia las dos cuando una llegue a la línea límite de la ranura de desgaste.",
     "fuente": FU + ", cuadro de mantenimiento (págs. 6-3 a 6-5) y págs. 6-18 y 6-19: pastillas. <span class=\"esq-s-ap\">Aproximado</span>", "tarea": "pastillas-del"},
    {"que": "Líquido de frenos y componentes internos del cáliper: cambiar", "cuando": "Cada <b>2 años</b> (manual de la YW125 de otro mercado), con DOT 4 de envase sellado, y siempre que desmontes el cáliper. La manguera, cada 4 años. Revisa el nivel antes de rodar: no debe bajar de la marca de nivel mínimo.",
     "fuente": FU + ", nota del cuadro de mantenimiento (pág. 41 del PDF), págs. 6-19 y 6-20 y especificaciones (pág. 8-2: DOT 4). <span class=\"esq-s-ok\">Seguro</span>"},
]
d["fuentes"] = {
    "seguro": ["Números, nombres y cantidad de piezas: catálogo de partes Yamaha BWS 125 (YW125FI, BA54, 2018, Colombia), figura 20 «Calibre freno delantera».",
               "Cáliper flotante de <b>dos pistones</b> (el catálogo los vende como un solo conjunto, cantidad 1), del lado izquierdo, con disco de cinco tornillos (catálogo y plano).",
               "Líquido DOT 4, cambio del líquido y de los componentes internos cada 2 años y manguera cada 4: manual del propietario YW125, pág. 41 del PDF y págs. 6-19, 6-20 y 8-2."],
    "aproximado": ["Dibujo propio de TallerYa, adaptado del cáliper de dos pistones de otra lámina del esquema: vista de lado, proporciones aproximadas.",
                   "El soporte del cáliper no tiene número propio: viene con el cáliper completo (3).",
                   "La pieza 8 es el pasador de abajo del soporte, como en el plano; el catálogo la llama «spring, support». Este cáliper no tiene pasador de pastillas: cuelgan del soporte.",
                   "Los avisos «los pistones, pero el catálogo trae 1» no aplican: el plano dibuja dos pistones y el número 4 es el juego.",
                   "Torques: no tenemos el manual de servicio («manual de servicio»)."],
    "lista": ["Catálogo de partes Yamaha BWS 125 (BA54, 2018, Colombia), fig. 20, pág. 27. Copia local, solo referencia.",
              FU + ": págs. 6-18 a 6-20, 8-2 y nota del cuadro de mantenimiento. Copia local."]}
d["pendientes"] = ["Torques de los tornillos del soporte y del disco (sin manual de servicio).",
                   "Confirmar la pieza 8 («spring, support» en el catálogo, pasador de abajo del soporte en el plano).",
                   "El cambio del líquido de frenos no tiene tarea en garaje/intervalos/yamaha_bws_125.json."]

(D / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
py = sys.executable
subprocess.run([py, str(M / "separar_numeros.py"), str(D / f"{L}.json"), "--escribir"], stdout=subprocess.DEVNULL)
if (D / f"{L}.hallazgos.json").exists():
    subprocess.run([py, str(M / "aplicar_hallazgos.py"), "--reaplicar", L])
print("ok")
