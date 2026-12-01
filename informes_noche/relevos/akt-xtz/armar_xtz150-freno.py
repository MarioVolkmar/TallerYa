import sys, json, copy, subprocess; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "xtz150-freno"; d = cargar(L); e = esq(L)
# ---- arte ----
A = open(os.path.join(M, "datos", L + "-arte.remap.js"), encoding="utf8").read()
A = A.replace("Barra derecha", "Barra izquierda").replace("(fig. 21)", "(fig. 22)").replace("(fig. 28)", "(fig. 29)").replace("Puño derecho", "Puño derecho")
A = re.sub(r"Crypton FI 115|Crypton", "XTZ 150", A)
A = "/* Arte de la fig. 26 de la XTZ 150 (BBL1), adaptado de otra lámina de freno (freno delantero): dibujos propios de TallerYa.\n" + A.split("\n", 1)[1]
A = A.replace("\nreturn {defs:DEFS,", "\nconst artePiston2=()=>`<g transform=\"translate(34,-10)\">${artePiston()}</g>`;\nreturn {defs:DEFS,artePiston2,")
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(A)
# ---- piezas ----
quitar(d, "x")
for r in ("xa", "xb"): quitar(d, r)
pz = d["piezas"]
for p in pz:
    if p["id"] == "4": p["id"] = "4a"
p4 = next(p for p in pz if p["id"] == "4a"); p4b = copy.deepcopy(p4); p4b["id"] = "4b"; p4b["arte"] = "artePiston2"
p4b["args"] = [a + o for a, o in zip(p4.get("args", [0, 0])[:2], (34, -10))] + p4.get("args", [])[2:] if p4.get("args") else p4b.get("args")
p4b["anc"] = [p4["anc"][0] + 34, p4["anc"][1] - 10]; p4b["et"] = [30, 60]
pz.insert(pz.index(p4) + 1, p4b)
p11 = next(p for p in pz if p["id"] == "11")
p13 = {"id": "13", "n": "13", "comun": "seguro", "p": {"r": 6, "x": p11["p"]["x"] + 26, "y": p11["p"]["y"] + 18}, "anc": [p11["p"]["x"] + 26, p11["p"]["y"] + 18], "et": [44, 16], "vis": "exp"}
pz.insert(pz.index(p11) + 1, p13)
for pa in d["pasos"]:
    if "4" in pa.get("m", {}):
        v = pa["m"].pop("4"); pa["m"]["4a"] = v; pa["m"]["4b"] = [v[0] + 20, v[1] + (110 if v[0] > 100 else 0)]
    if "11" in pa.get("m", {}): pa["m"]["13"] = pa["m"]["11"]
for g in d["v2"]["grupos"]:
    g["piezas"] = [y for x in g["piezas"] for y in (["4a", "4b"] if x == "4" else ["11", "13"] if x == "11" else [x])]
    if g["id"] == "disco": g["torn"] = [{"nombre": "Tornillos del disco", "corto": "Tornillos", "ids": ["2"], "cant": 6}]
d["sujeta"] = {"15": ["12", "3"], "10": ["14a", "14b"], "2": ["1"]}
d.update(moto="xtz150-bbl1", figura=26, catalogo="xtz150-bbl1", intervalos="yamaha_xtz_150")
d.pop("mapa", None)
d["refsFigura"] = [str(i) for i in range(1, 16)]
d["ordenChips"] = [str(i) for i in range(1, 16)]
d["fichas"]["13"] = {}
cat_de(d, e, "Nombre, código y cantidad: catálogo Yamaha XTZ150 BBL1 (2019, Colombia), fig. 26 (p. 31).")
ficha(d, "4", nombre="Pistones del cáliper")
ficha(d, "11", nombre="Tope del pasador")
ficha(d, "13", nombre="Seguro del soporte",
      que="El clip pequeño que va en el [[12|soporte]] del cáliper y retiene su pasador.", sirve="No deja que el pasador del soporte se salga ni vibre.",
      sintomas=["El cáliper suena o se mueve de más en el soporte."], fallas=[["maluso", "Se pierde o se deforma al desarmar sin cuidado."]],
      decision="cambia", porque="Si quedó flojo o deformado, va nuevo: es barato.", dif="taller", cuando="Míralo cuando desarmes el soporte.",
      certeza=[["ap", "Función del seguro: práctica de taller, por su lugar en el plano."]])
ficha(d, "11", que="La pieza pequeña que va sobre un pasador, entre el [[12|soporte]] y el cuerpo del [[3|cáliper]].",
      sirve="Marca el tope del cáliper sobre su pasador para que deslice sin golpear.", certeza=[["ap", "Función del tope: práctica de taller, por su lugar en el plano."]])
F = d["fichas"]
d = reemplazar(d, [("[[x|placa]]", "placa"), ("Sale con su placa.", "Sale con sus seis tornillos."),
    ("Freno delantero · Crypton FI 115", "Freno delantero · Yamaha XTZ 150"), ("fig. 25", "fig. 26"), ("Fig. 25", "Fig. 26"),
    ("Crypton FI 115 BF24, 2019, Colombia", "XTZ150 BBL1, 2019, Colombia"), ("Crypton FI 115 (BF24)", "XTZ150 (BBL1)"), ("Crypton FI 115", "XTZ 150"),
    ("catálogo crypton-bf24", "catálogo XTZ150 BBL1"), ("En la Crypton es flotante y de un solo pistón.", "En la XTZ 150 es flotante, va a la izquierda y tiene dos pistones."),
    ("El [[4|pistón]] empuja una pastilla", "Los [[4|pistones]] empujan una pastilla"), ("Barra derecha", "Barra izquierda"), ("barra derecha", "barra izquierda"),
    ("Los cuatro tornillos que unen el [[1|disco]] y su placa al cubo", "Los seis tornillos que unen el [[1|disco]] al cubo"),
    ("Una placa redonda de acero, atornillada al cubo de la rueda con su placa.", "Una placa redonda de acero, atornillada al cubo de la rueda por el lado izquierdo."),
    ("Fig. 28 · HOSE", "Fig. 29 · HOSE"), ("16 piezas", "15 números")])
F = d["fichas"]
# datos sin manual de taller de la XTZ: torques y límites a «manual de servicio»
F["1"]["cuando"] = "Mide el grosor y mira si está torcido en cada cambio de [[14|pastillas]]. Cámbialo si baja del mínimo grabado en el disco o si está torcido (límite en el manual de servicio Yamaha)."
F["1"]["certeza"] = [["ok", "Nombre, código y cantidad: catálogo Yamaha XTZ150 BBL1, fig. 26 (p. 31)."], ["ap", "Mínimo y torcido: sin dato; van grabados en el disco o en el manual de servicio."]]
F["2"]["porque"] = "Si están barridos van nuevos. Al armar: fijador de rosca, en cruz y con el torque del manual de servicio Yamaha (aquí no hay dato)."
F["8"]["cuando"] = "Se usa en cada cambio de líquido: cada 2 años (manual del propietario). Ciérralo con suavidad y con el torque del manual de servicio: es fácil barrer la rosca."
F["9"]["porque"] = "Va nuevo si está deformado o flojo; lo usual es cambiarlo con cada juego de pastillas. Fíjate que quede puesto como estaba."
F["14"]["cuando"] = "Revísalas cada 3.000 km (manual del propietario). Cámbialas cuando el material llegue a la ranura de desgaste o a cerca de 1 mm."
F["14"]["certeza"] = [["ok", "Nombre, código y cantidad: catálogo Yamaha XTZ150 BBL1, fig. 26 (p. 31)."], ["ok", "Revisión cada 3.000 km: manual del propietario XTZ150, cuadro de mantenimiento pp. 6-4 a 6-6."], ["ap", "Límite de cerca de 1 mm: práctica de taller."]]
F["15"]["porque"] = "Si están barridos o dudosos, van nuevos. Al armar: con el torque del manual de servicio Yamaha (aquí no hay dato)."
F["5"]["que"] = "El juego de anillos de caucho de los dos pistones: un sello adentro y un guardapolvo afuera en cada uno."
F["5"]["porque"] = "El caucho no se repara. Se cambia el juego completo, nunca se reutiliza."
F["4"]["que"] = "Los dos cilindros cortos de metal que salen del cáliper y empujan la pastilla de su lado. El catálogo los vende juntos."
F["4"]["sirve"] = "El líquido los empuja por detrás y ellos empujan la [[14|pastilla]]. Como suman mucha más área que el pistón de la bomba, multiplican la fuerza de tu mano."
F["12"]["que"] = "Una pieza fundida que se atornilla a la barra izquierda. Sobre sus pasadores se desliza el cuerpo del [[3|cáliper]]."
if "manguera" in F:
    F["manguera"]["porque"] = "El caucho no se repara: si está agrietada o inflada, se cambia, con arandelas nuevas en los pernos de unión y el torque del manual de servicio. Después hay que purgar."
for p in d["pasos"]:
    t = p["t"]
    if t.startswith("<b>Pastillas."): p["t"] = "<b>Pastillas.</b> Salen las dos. Si el material llega a la ranura o le queda cerca de 1 mm, cambia el juego completo."
    if t.startswith("<b>Resorte de las pastillas."): p["t"] = "<b>Soporte de las pastillas.</b> La lámina que las mantiene firmes para que no traqueteen. Hasta aquí llega un cambio de pastillas normal. Al armar: tornillos del soporte al torque del manual y bombea la manigueta hasta que quede firme."
    if t.startswith("<b>Pistón."): p["t"] = "<b>Pistones.</b> Sácalos con aire comprimido a poca presión por la entrada del líquido, con un trapo delante y un taco de madera entre ellos. Nunca con los dedos delante."
    if t.startswith("<b>Empaques."): p["t"] = "<b>Empaques.</b> Saca los sellos y guardapolvos de los dos pistones con un palillo de plástico, sin rayar las ranuras. El juego va siempre nuevo."
    if t.startswith("<b>Disco."): p["t"] = "<b>Disco.</b> Sale al quitar sus seis tornillos. <b>Al armar:</b> tornillos con fijador y en cruz, todo al torque del manual de servicio; líquido nuevo del tipo de la tapa del depósito y purgar hasta que la manigueta quede firme."
d["cabeza"]["aviso"] = "Prototipo local. Dibujos propios de TallerYa; números de la fig. 26 del catálogo de partes (XTZ150 BBL1, 2019, Colombia). Cáliper flotante de dos pistones, a la izquierda; la bomba va en la fig. 29."
d["fuentes"]["seguro"] = ["Números, nombres y cantidad de piezas: catálogo de partes Yamaha XTZ150 BBL1 (2019, Colombia), fig. 26 «Front brake caliper» (p. 31).",
    "Cáliper izquierdo de dos pistones con soporte, tope y seguro; seis tornillos del disco (catálogo, fig. 26).",
    "Pastillas: revisar cada 3.000 km; líquido de frenos: cada 2 años (manual del propietario XTZ150, cuadro de mantenimiento pp. 6-4 a 6-6)."]
d["fuentes"]["aproximado"] = ["Proporciones del dibujo: adaptadas de la lámina del freno de la Crypton de TallerYa; no se midió una pieza real.", "Torques y límites: sin dato (no hay manual de servicio de la XTZ150 en texto)."]
d["fuentes"]["lista"] = ["Catálogo de partes Yamaha XTZ150 BBL1 (Colombia, 2019), fig. 26 y fig. 29. Copia local.", "Manual del propietario y garantía Yamaha XTZ150 (Incolmotos, rev. may-2025): cuadro de mantenimiento pp. 6-4 a 6-6. Copia local escaneada."]
d["cuando"] = [c for c in e.get("cuando", [])] or d["cuando"]
d["pendientes"] = ["Torques (disco, soporte, purgador, pernos de unión) y límites de disco y pastillas: manual de servicio Yamaha XTZ150.", "Tipo de líquido: el del depósito (DOT 3 o DOT 4); confirmar en la tapa."]
d["v2"]["con3d"] = []
viejos = d["pasos"]; nuevo = {}; ps = []
for i, p in enumerate(viejos):
    if p.get("m"): nuevo[i] = len(ps); ps.append(p)
d["pasos"] = ps
for g in d["v2"]["grupos"]: g["pasos"] = [nuevo[i] for i in g["pasos"] if i in nuevo]
d = reemplazar(d, [("Yamaha XTZ150", "XTZ150"), ("Yamaha XTZ 150", "XTZ 150"), ("manual de servicio Yamaha", "manual de servicio"),
    ("de la lámina del freno de la Crypton de TallerYa", "de otra lámina de freno de TallerYa"), ("El clip pequeño", "El seguro pequeño")])
d = reemplazar(d, [("re:\\d+[,.]?\\d* N·m", "el torque del manual"), ("0,8 mm", "cerca de 1 mm"), ("3,0 mm", "el mínimo grabado")])
f = d["fichas"]["11"]
f["cuando"] = "Revísalo cuando separes el cuerpo del cáliper de su soporte."
f["fallas"] = [["desgaste", "Se gasta o se oxida con el agua y el polvo."], ["maluso", "Se deforma si se desarma a la fuerza."]]
f["conecta"] = ["12", "3"]
d["cadenas"][0]["p"][3][1] = d["cadenas"][0]["p"][3][1].replace("Al meter el pistón", "Al meter los pistones")
d["fichas"]["14"]["que"] = d["fichas"]["14"]["que"].replace(" con su lámina antirruido (cuña)", "").replace(", con su lámina antirruido", "")
# purgador después de los empaques (con su hueco abierto el aire no saca los pistones)
ps = d["pasos"]; ip = next(i for i, p in enumerate(ps) if p["t"].startswith("<b>Purgador")); ie = next(i for i, p in enumerate(ps) if p["t"].startswith("<b>Empaques"))
orden = [i for i in range(len(ps)) if i != ip]; orden.insert(orden.index(ie) + 1, ip)
nuevo = {v: k for k, v in enumerate(orden)}; d["pasos"] = [ps[i] for i in orden]
for g in d["v2"]["grupos"]: g["pasos"] = sorted(nuevo[i] for i in g["pasos"])
d["fichas"]["13"]["arrastra"] = ["Seguro perdido → el pasador del [[12|soporte]] se sale o vibra y el [[3|cáliper]] golpea al frenar."]
d["fichas"]["13"]["conecta"] = ["12", "3"]
guardar(L, d)
r = subprocess.run([PY, os.path.join(M, "plantillas_ficha.py"), os.path.join(M, "datos", L + ".json"), "--hermana", "crypton-freno", "--escribir"], capture_output=True, text=True, encoding="utf8", errors="replace")
print("plantillas:", (r.stdout + r.stderr).strip().splitlines()[-1:])
final(L)
