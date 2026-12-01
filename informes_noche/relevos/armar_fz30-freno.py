"""Arma motor/datos/fz30-freno.json (freno delantero FZ 3.0, BGK5, fig. 25) desde la copia remapeada de cb125f-freno.
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_fz30-freno.py"""
import json, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "fz30-freno"
d = json.loads((D / f"{L}.remap.json").read_text(encoding="utf-8"))
esq = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = esq[k]
d.get("v2", {}).pop("deriva", None)
d["hermana"] = "cb125f-freno"
d["lamina"] = L

def fix(s):
    if not isinstance(s, str): return s
    s = s.replace("[[3b|soporte]]", "soporte del [[3|cáliper]]").replace("[[3b|", "[[3|").replace("DOT3 o DOT4", "DOT 4").replace("CB 125F", "FZ 3.0").replace("CB125F", "FZ 3.0")
    return s.replace("manual del propietario Honda", "manual del propietario")
def fixall(o):
    if isinstance(o, dict): return {k: fixall(v) for k, v in o.items()}
    if isinstance(o, list): return [fixall(v) for v in o]
    return fix(o)

# ---------- piezas ----------
P = {p["id"]: p for p in d["piezas"]}
for x in ("x4", "x7", "14b", "16b"):
    P.pop(x, None)
P["3b"]["n"] = "3"
P["1"] = {"id": "1", "n": "1", "arte": "arteDisco", "anc": [462, 581], "et": [-80, 8], "vis": "arm"}
P["2"] = {"id": "2", "n": "2", "arte": "arteTornillosDisco", "anc": [540, 505], "et": [34, 52], "vis": "arm"}
P["7"] = {"id": "7", "n": "7", "arte": "arteBota7", "anc": [442.032, 277.424], "et": [44, 12], "vis": "exp", "chica": 1}
P["15a"] = {"id": "15a", "n": "15", "arte": "arteGrapaA", "anc": [398.375, 271.221], "et": [-30, -40], "vis": "exp", "chica": 1}
P["15b"] = {"id": "15b", "n": "15", "arte": "arteGrapaB", "anc": [389.71, 279.968], "et": [20, -40], "vis": "exp", "chica": 1}
P["9"] = {"id": "9", "n": "9", "comun": "placa", "vis": "exp", "p": {"contorno": [[-10, -5], [10, -5], [10, 5], [-10, 5]], "huecos": [], "x": 520, "y": 300}, "anc": [520, 300], "et": [44, -24]}
P["10"] = {"id": "10", "n": "10", "comun": "pasador", "marco": "LOC", "vis": "exp", "chica": 1, "anc": [470, 250], "et": [44, -54],
           "p": {"x": 40, "y": -73, "cuerpo": "lateral", "r": 4.5, "largo": 40, "cabeza": 6}}
P["11"] = {"id": "11", "n": "11", "comun": "pasador", "marco": "LOC", "vis": "exp", "chica": 1, "anc": [470, 420], "et": [44, 30],
           "p": {"x": 40, "y": 73, "cuerpo": "lateral", "r": 4.5, "largo": 44, "cabeza": 9}}
P["18"] = {"id": "18", "n": "18", "comun": "placa", "vis": "arm", "p": {"contorno": [[8.4, -67.1], [-25.8, 62.5], [-8.4, 67.1], [25.8, -62.5]], "huecos": [[14.1, -53.2, 4], [-14.1, 53.2, 4]], "x": 478, "y": 375}, "anc": [478, 375], "et": [-56, -4]}
P["9"], P["12"] = dict(P["12"], id="9", n="9"), dict(P["9"], id="12", n="12")
P["12"]["p"]["contorno"] = [[-13, -7], [13, -7], [13, -3], [7, -3], [7, 3], [13, 3], [13, 7], [-13, 7], [-13, 3], [-7, 3], [-7, -3], [-13, -3]]
P["12"]["oculto"] = True
orden = ["1", "2", "13a", "13b", "12", "9", "4a", "4b", "5a", "5b", "3b", "10", "11", "8", "7", "15a", "15b", "16", "3", "14", "6", "18", "17"]
d["piezas"] = [P[i] for i in orden]
d["contexto"] = [c for c in d["contexto"] if c["arte"] not in ("arteDisco", "arteTornillosDisco")]

# ---------- pasos ----------
R = d["pasos"]
CAL = ["3", "3b", "8", "7", "10", "11", "6", "4a", "4b", "5a", "5b", "13a", "13b", "12", "9", "14", "15a", "15b", "16"]
pas = [
    {"t": "<b>Tornillos del soporte.</b> Moto firme en su soporte y freno frío. Cubre pintura y plásticos: el líquido de frenos los daña. Afloja los dos tornillos del soporte del cáliper en la barra derecha; con ellos sale el sostén del cable.", "m": {"17": R[0]["m"]["17"], "18": [395, -290]}},
    {"t": "<b>Sacar el cáliper.</b> Sale con su soporte, fuera del disco. Para cambiar pastillas no sueltes la manguera: déjala colgando sin estirarla. No aprietes la manigueta con el cáliper fuera: los pistones se salen.", "m": {i: [-30, -40] for i in CAL}, "manguera": False},
    {"t": "<b>Tapón y pasador de las pastillas.</b> Quita el tapón y saca el pasador con sus dos presillas: sostiene las pastillas y, al salir, caen. Si está oxidado o doblado, va nuevo.", "m": {"14": R[3]["m"]["14"], "15a": [-300, -185], "15b": [-140, -215]}},
    {"t": "<b>Pastillas.</b> Salen las dos. Mira el indicador de desgaste: si una llegó a él, cambia las dos. <b>Al armar:</b> limpia los pistones antes de empujarlos, despacio y vigilando el depósito.", "m": R[4]["m"]},
    {"t": "<b>Soporte y presilla de las pastillas.</b> Los mantienen firmes para que no traqueteen. Al armar, cada uno va en la misma posición; si perdieron tensión o están oxidados, van nuevos.", "m": dict(R[5]["m"], **{"9": [70, -60]})},
    {"t": "<b>Separar el cuerpo del soporte.</b> El cuerpo se desliza hasta separarse: sale con su pasador y deja el perno atornillado en el soporte. Para cambiar pastillas no hace falta drenar ni soltar la manguera.", "m": dict({k: v for k, v in R[6]["m"].items() if not k.startswith("x")}, **{"7": [-88, -126], "10": [-88, -126], "16": [-88, -126], "11": [187, -138]})},
    {"t": "<b>Pasador, perno y guardapolvos.</b> Desenrosca el pasador del cuerpo y el perno del soporte, y saca los cauchos; rotos o duros, van nuevos. <b>Al armar:</b> grasa de silicona para frenos en los pasadores; el perno, al torque del manual de servicio.", "m": {"8": [40, 70], "7": [40, -40], "10": [90, -60], "11": [90, 60]}},
    {"t": "<b>Pistones.</b> Antes drena el líquido y suelta el tornillo de unión de la manguera. Con el purgador puesto y cerrado, sácalos con aire a poca presión por la entrada del líquido, trapo grueso delante y gafas. Nunca los dedos.", "m": R[9]["m"]},
    {"t": "<b>Sellos.</b> Sácalos con un palillo de plástico, sin rayar la ranura. Van siempre nuevos. <b>Al armar:</b> líquido DOT 4 de envase sellado y purga; con ABS, la purga completa se hace en el taller. Prueba la manigueta antes de rodar.", "m": R[10]["m"]},
    {"t": "<b>Purgador y tapón.</b> Quita el tapón de arriba del cuerpo. Desenrosca el purgador con cuidado: es de acero y el cáliper de aluminio. Si está pegado, no lo fuerces. <b>Al armar:</b> ciérralo antes de llenar el líquido y purga por él.", "m": {"6": R[8]["m"].get("6", [40, -40]), "16": [200, -81]}},
    {"t": "<b>Tornillos del disco.</b> Con la rueda desmontada (fig. 24), afloja en cruz los cinco tornillos del disco. Llevan fijador de rosca.", "m": {"2": [40, 14]}},
    {"t": "<b>Disco.</b> <b>Al armar:</b> tornillos con fijador, en cruz y al torque del manual de servicio; pastillas nuevas si cambiaste el disco; purga hasta que la manigueta quede firme. <b>Antes de rodar, prueba el freno con la moto quieta.</b>", "m": {"1": [150, 30], "2": [150, 30]}},
]
ids = {p["id"] for p in d["piezas"]}
for s_ in pas: s_["m"] = {k: v for k, v in s_["m"].items() if k in ids}
d["pasos"] = pas
d["sujeta"] = {"17": ["3b", "3", "18"], "14": ["13a", "13b"], "2": ["1"]}

# ---------- grupos ----------
d["v2"]["grupos"] = [
    {"id": "disco", "nombre": "Disco", "piezas": ["1"], "torn": [{"nombre": "Tornillos del disco", "corto": "Tornillos", "ids": ["2"], "cant": 5}], "pasos": [10, 11], "marca": [650, 500]},
    {"id": "caliper", "nombre": "Cáliper", "piezas": ["3", "3b", "8", "7", "10", "11", "6", "16", "4a", "4b", "5a", "5b", "18"], "torn": [{"nombre": "Tornillos del soporte", "corto": "Tornillos", "ids": ["17"], "cant": 2}], "pasos": [0, 1, 5, 6, 7, 8, 9], "marca": [450, 290]},
    {"id": "pastillas", "nombre": "Pastillas", "piezas": ["13a", "13b", "12", "9", "14", "15a", "15b"], "torn": [], "pasos": [2, 3, 4], "marca": [372, 300]},
]
d["v2"]["toqueExtra"] = ["16", "14"]
d["v2"]["con3d"] = []

# ---------- fichas ----------
F = {n: f for n, f in d["fichas"].items() if not n.startswith("x") and n != "3b"}
d["fichas"] = F
def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None):
    F.setdefault(n, {}).update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision,
                porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))
ficha("1", "Disco de freno",
      "El disco de acero perforado que va atornillado al lado derecho del cubo de la rueda delantera con cinco [[2|tornillos]]. Trae grabado su espesor mínimo.",
      "Gira con la rueda; las [[13|pastillas]] lo prensan y convierten el movimiento en calor.",
      ["Vibra o pulsa la manigueta al frenar.", "Rayas profundas o un escalón en el borde.", "Color azulado por calor."],
      [["desgaste", "Las pastillas lo adelgazan con los años; con pastillas al metal se raya en pocos días."], ["calor", "Una bajada larga frenando o un freno pegado lo tuercen."], ["maluso", "Aceite o grasa en la cara lo dejan sin agarre."]],
      "cambia", "Por debajo del espesor mínimo grabado, torcido o con rayas profundas va nuevo, y con pastillas nuevas. No se rectifica a mano.",
      "taller", "Míralo cada vez que revises las pastillas: cada 3.000 km.",
      ["Disco torcido → pulsa la manigueta → las pastillas se gastan disparejo."], ["2", "13", "3"])
ficha("2", "Tornillos del disco",
      "Los cinco tornillos que sujetan el [[1|disco]] al cubo de la rueda.",
      "Pasan toda la fuerza de la frenada del disco a la rueda. Son de seguridad.",
      ["Clic al frenar o al empujar la moto.", "El disco se mueve con la mano."],
      [["vibracion", "Se aflojan si se armaron sin fijador o sin apriete."], ["maluso", "La cabeza se barre con una llave que no calza."]],
      "cambia", "Barridos o dudosos, van nuevos. Se arman con fijador de rosca, en cruz y al torque del manual de servicio.",
      "taller", "Revísalos cuando saques la rueda o cambies el disco.",
      ["Tornillo flojo → el disco golpea → el freno vibra y el agujero se ovala."], ["1"])
ficha("7", "Guardapolvo del pasador",
      "El fuelle de caucho pequeño que cubre el [[10|pasador]] del soporte, entre el soporte y el cuerpo del [[3|cáliper]].",
      "Protege el perno para que el cáliper siga flotando sin oxidarse.",
      ["El caucho está rajado o fuera de su sitio.", "Las pastillas se gastan disparejo."],
      [["edad", "El caucho se reseca y se raja."], ["maluso", "Se hincha con grasa común (no de frenos)."]],
      "cambia", "Rajado, duro o suelto, va nuevo.", "taller", "Míralo en cada cambio de pastillas.",
      ["Guardapolvo roto → el [[11|perno]] se oxida → el cáliper deja de flotar."], ["11", "3"])
ficha("9", "Resorte de las pastillas",
      "Una presilla pequeña de acero que va en el soporte del [[3|cáliper]], donde se apoya la oreja de las [[13|pastillas]].",
      "Les da una superficie lisa para deslizarse y las mantiene firmes, sin traqueteo.",
      ["Traqueteo en el empedrado.", "Chillido al frenar.", "Las pastillas se trancan y no se despegan."],
      [["humedad", "Se oxida y las pastillas dejan de deslizarse."], ["perdida", "Se cae al cambiar pastillas y se arma sin ella."]],
      "cambia", "Si está oxidada, deformada o perdió tensión, va nueva; es barata.",
      "taller", "Límpiala y revísala en cada cambio de pastillas.",
      ["Presilla oxidada → la pastilla no se despega → el freno roza y se calienta."], ["13", "3", "12"])
ficha("10", "Pasador del soporte",
      "El pasador que va atornillado al cuerpo del [[3|cáliper]] y se desliza dentro del soporte, cubierto por el [[8|guardapolvo]] del soporte.",
      "Deja que el cáliper flote para que las dos pastillas aprieten parejo.",
      ["Una pastilla se gasta mucho más que la otra.", "El cáliper no se mueve con la mano."],
      [["humedad", "Se oxida si el guardapolvo está roto."], ["maluso", "Sin grasa, o con grasa común, se traba."]],
      "reutiliza", "Si solo está sucio, se limpia y se engrasa con grasa de silicona para frenos; picado o doblado, va nuevo.",
      "taller", "Límpialo y engrásalo en cada cambio de pastillas.",
      ["Pasador trabado → el cáliper no flota → frena una sola pastilla."], ["8", "3", "11"])
ficha("11", "Perno del soporte",
      "El perno que hace de segundo pasador: se atornilla al soporte y el cuerpo del [[3|cáliper]] se desliza sobre su parte lisa, cubierta por el [[7|guardapolvo]] del cuerpo.",
      "Une el cuerpo al soporte y lo deja flotar.",
      ["El cáliper traquetea.", "Las pastillas se gastan en cuña."],
      [["humedad", "Se oxida si el guardapolvo está roto."], ["vibracion", "Se afloja si se armó sin el apriete."]],
      "reutiliza", "Se limpia y se engrasa con grasa de silicona; con la rosca o la parte lisa dañadas, va nuevo. Se aprieta al torque del manual de servicio.",
      "taller", "Revísalo cada vez que separes el cuerpo del soporte.",
      ["Perno flojo → el cuerpo golpea al frenar → las pastillas se gastan en cuña."], ["7", "3", "10"])
ficha("15", "Presillas del pasador",
      "Dos presillas de alambre que van con el [[14|pasador]] de las pastillas.",
      "Mantienen el pasador en su sitio para que no se salga con la vibración.",
      ["El pasador se corre.", "Falta una de las presillas."],
      [["perdida", "Se pierden al cambiar pastillas."], ["edad", "Pierden tensión al doblarlas muchas veces."]],
      "cambia", "Si una está floja, deformada o falta, va nueva: es barata y es de seguridad.",
      "taller", "Revísalas en cada cambio de pastillas.",
      ["Sin presilla → el pasador se sale → las pastillas quedan sueltas en el cáliper."], ["14", "13"])
ficha("18", "Sostén del cable",
      "La platina que se fija con los dos [[17|tornillos del soporte]] del cáliper y guía el cable del sensor de la rueda (ABS) y la manguera.",
      "Mantiene el cable y la manguera lejos de la rueda y del disco cuando la suspensión trabaja.",
      ["El cable roza la llanta o el disco.", "Se enciende la luz del ABS después de un trabajo en el freno."],
      [["golpe", "Se dobla en una caída o al desmontar sin cuidado."], ["perdida", "Se arma sin él y el cable queda colgando."]],
      "reutiliza", "Se vuelve a poner siempre; si está doblado o partido, va nuevo.",
      "facil", "Revísalo cada vez que sueltes el cáliper.",
      ["Sin sostén → el cable del sensor roza la rueda → luz del ABS y cable cortado."], ["17", "3"])
F["3"].update(
    nombre="Cáliper (completo)",
    que="La «pinza» del freno: un cuerpo de aluminio con dos pistones adentro y su soporte, que se atornilla a la barra derecha. Es flotante: el cuerpo se desliza sobre el [[10|pasador]] y el [[11|perno]] del soporte. El catálogo lo vende completo (número 3).",
    conecta=["4", "5", "6", "13", "14", "10", "11", "7", "8", "17"])
F["8"]["nombre"] = "Guardapolvo del perno"
F["8"]["que"] = "El fuelle de caucho grande entre el cuerpo del [[3|cáliper]] y el [[11|perno]] del soporte."
F["8"]["conecta"] = ["10", "3"]
F["4"]["nombre"] = "Pistones del cáliper (juego)"
F["16"].update(fallas=[["perdida", "Se pierde al desarmar."], ["edad", "El caucho o la rosca se dañan con los años."]], sintomas=["Falta el tapón.", "Mugre o agua dentro del cuerpo."], arrastra=["Sin tapón → entra agua al cuerpo del [[3|cáliper]] → óxido por dentro."], conecta=["3"])
F["17"]["que"] = "Los dos tornillos que fijan el soporte del [[3|cáliper]] y el [[18|sostén del cable]] a las orejas de la barra derecha."
F["17"]["conecta"] = ["3", "18"]
F["6"]["que"] = "Un tornillo hueco en la parte alta del [[3|cáliper]], con una tapita de caucho (el catálogo los vende juntos)."
F["6"]["cuando"] = "Se usa en cada cambio de líquido: cada 2 años, con el líquido que dice la tapa del depósito (DOT 4)."
F["13"]["conecta"] = ["4", "14", "12", "9"]
F["12"]["nombre"] = "Soporte de las pastillas"
F["16"]["nombre"] = "Tapón del cuerpo"
F["12"]["que"] = "Una lámina de acero doblada que hace de resorte sobre las [[13|pastillas]], dentro del [[3|cáliper]]."
F["16"]["que"] = "Un tapón roscado que cierra un agujero en la parte alta del cuerpo del [[3|cáliper]] para que no entren agua ni mugre. No sujeta el [[14|pasador]]: a ese lo sujetan las [[15|presillas]]."
F["14"]["conecta"] = ["13", "15", "16", "3"]
F["5"]["cuando"] = "Van nuevos cada vez que abras el cáliper. Revísalos al cambiar el líquido, cada 2 años, o antes si hay fuga o el freno no suelta."
F["4"]["cuando"] = "Revísalos cada vez que abras el cáliper o cambies el líquido (cada 2 años). Antes de meterlos para poner pastillas nuevas, límpiales la parte que queda afuera."
for n, f in F.items():
    e = esq["fichas"][n]
    f["cat"], f["codigo"], f["certeza"] = e["cat"], e["codigo"], e["certeza"]
for f in F.values():
    if "conecta" in f: f["conecta"] = list(dict.fromkeys("3" if c == "3b" else c for c in f["conecta"]))
d["fichas"] = fixall(F)
d["nombres"] = {n: f["nombre"] for n, f in d["fichas"].items()}
d["ordenChips"] = ["13", "14", "15", "16", "12", "9", "4", "5", "6", "7", "8", "10", "11", "3", "17", "18", "1", "2"]
d["ocultas"] = [o for o in d.get("ocultas", []) if not str(o).startswith("x") and o not in ("14b", "16b")]

# ---------- cadenas ----------
d["cadenas"] = fixall(d["cadenas"])
d["cadenas"][2] = {"t": "Pasador del soporte seco", "p": [["7", "El guardapolvo roto deja entrar agua y polvo."], ["10", "El pasador del soporte se oxida y el cáliper deja de flotar."], ["13", "Frena una sola pastilla: se gasta dispareja y la moto frena menos."]]}
d["funciona"] = fixall(d["funciona"])

# ---------- página ----------
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · fig. 25", "titulo": "Freno delantero · FZ 3.0",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la figura 25 del catálogo de partes de la FZ 3.0 (FZ15 3.0, BGK5, 2026, Colombia). El rotor del sensor de la rueda va en la fig. 24."}
d["visor"] = {"titulo": "Cáliper de freno delantero y pastillas", "sub": "Fig. 25 · 18 piezas · dibujo TallerYa"}
d["textos"].update(laminaAria="Dibujo del freno delantero de la FZ 3.0. Cada número abre la ficha de su pieza.",
                   introFunciona="De la mano al disco en siete pasos. El cáliper aparece cortado por la mitad, como si lo miraras desde arriba: de sus dos pistones ves uno.")
d["pie"] = "TallerYa · piloto de esquema v8 · 29-nov-2026 · solo local"
FU = "Manual del propietario Yamaha FZ-S FI V3.0 (FZN150, Yamaha Argentina: otra versión), cuadro general, p. 7-3 (según garaje/intervalos; no hay copia local)"
d["cuando"] = [
    {"que": "Pastillas del freno delantero: revisar", "cuando": "Cada <b>3.000 km</b>. Cambia las dos cuando una llegue al indicador de desgaste.",
     "fuente": FU + ". <span class=\"esq-s-ap\">Aproximado</span>", "tarea": "pastillas-del"},
    {"que": "Líquido de frenos: cambiar", "cuando": "Cada <b>2 años</b>, aunque la moto ruede poco: el líquido absorbe agua. Las mangueras, cada 4 años. Con ABS, la purga completa se hace en el taller.",
     "fuente": FU + ". <span class=\"esq-s-ap\">Aproximado</span>", "tarea": "liquido-frenos"},
]
d["fuentes"] = {
    "seguro": ["Números, nombres y cantidad de piezas: catálogo de partes FZ15 3.0 (BGK5, 2026, Colombia), figura 25 «Calibre freno delantera».",
               "Cáliper flotante de <b>dos pistones</b> (el catálogo los vende como un solo conjunto, cantidad 1), del lado derecho, con disco de cinco tornillos, pasador y perno en el soporte (catálogo y plano).",
               "Sensor del ABS en la rueda delantera: rotor del sensor en la fig. 24 del mismo catálogo."],
    "aproximado": ["Dibujo propio de TallerYa, adaptado del cáliper de dos pistones de otra lámina del esquema: vista de lado, proporciones aproximadas.",
                   "El soporte del cáliper no tiene número propio: viene con el cáliper completo (3).",
                   "Intervalos del manual del propietario de la versión argentina (FZN150): no hay manual local de la FZ 3.0 colombiana.",
                   "DOT 4 y torques: sin manual de servicio («manual de servicio»)."],
    "lista": ["Catálogo de partes FZ15 3.0 (BGK5, 2026, Colombia), fig. 25, pág. 33. Copia local, solo referencia.", FU + "."]}
d["pendientes"] = ["Torques de los tornillos del soporte, del perno y del disco (sin manual de servicio).",
                   "Confirmar con el manual del propietario colombiano: tipo de líquido (DOT 4) e intervalos.",
                   "Función exacta de las presillas 15 (dos) y de la presilla 9 en este cáliper."]

(D / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
py = sys.executable
subprocess.run([py, str(M / "separar_numeros.py"), str(D / f"{L}.json"), "--escribir"], stdout=subprocess.DEVNULL)
if (D / f"{L}.hallazgos.json").exists():
    subprocess.run([py, str(M / "aplicar_hallazgos.py"), "--reaplicar", L])
print("ok")
_j = json.loads((D / f"{L}.json").read_text(encoding="utf-8"))
_j["pendientes"] = [x for x in _j.get("pendientes", []) if x.strip()]
(D / f"{L}.json").write_text(json.dumps(_j, ensure_ascii=False, indent=1), encoding="utf-8")
