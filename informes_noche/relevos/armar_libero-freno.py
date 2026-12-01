"""Arma motor/datos/libero-freno.json (freno delantero Libero 125, 1BV3, fig. 26) desde la copia remapeada de crypton-freno (misma familia de cáliper 4S5).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_libero-freno.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "libero-freno"
d = json.loads((D / f"{L}.remap.json").read_text(encoding="utf-8"))
esq = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = esq[k]
d.get("v2", {}).pop("deriva", None)
d["hermana"] = "crypton-freno"
d["lamina"] = L
TQ = "al torque del manual de servicio"
SUB = [(r"\s*\(manual de taller Crypton FI 115, p\. [\d-]+\)", ""), (r"a 23 N·m", TQ), (r"a 35 N·m", TQ), (r", 23 N·m", ", " + TQ),
       (r"Al cerrarlo, 6 N·m: es fácil barrer la rosca\.", "Al cerrarlo, no lo aprietes de más: es fácil barrer la rosca."),
       (r"DOT 3 o DOT 4", "DOT 4"), (r"DOT 3/4", "DOT 4"), (r"Crypton FI 115", "Libero 125"), (r"la Crypton", "la Libero"), (r"\[\[x1\|placa\]\]", "cubo"),
       (r"Cámbialas cuando les quede 0,8 mm de material\.", "Cámbialas cuando la ranura casi desaparezca."), (r"Si les queda 0,8 mm o menos de material", "Si la ranura casi desapareció")]
def fix(s):
    if not isinstance(s, str): return s
    for a, b in SUB: s = re.sub(a, b, s)
    return s
def fixall(o):
    if isinstance(o, dict): return {k: fixall(v) for k, v in o.items()}
    if isinstance(o, list): return [fixall(v) for v in o]
    return fix(o)

d["piezas"] = [p for p in d["piezas"] if p["id"] != "x1"]
for s_ in d["pasos"]: s_["m"].pop("x1", None)
d["pasos"][5]["t"] = "<b>Resorte de las pastillas.</b> Las mantiene firmes para que no traqueteen. Hasta aquí llega un cambio de pastillas normal. Al armar: tornillos del soporte al torque del manual de servicio, y bombea la manigueta hasta que quede firme antes de rodar."
d["pasos"][12]["t"] = "<b>Disco.</b> <b>Al armar:</b> tornillos con fijador, en estrella y al torque del manual de servicio, igual que el cáliper y el purgador; líquido DOT 4 nuevo y purgar hasta que la manigueta quede firme. <b>Antes de rodar, prueba el freno con la moto quieta.</b>"
# el purgador sale después del pistón y los sellos: el aire se aplica con el purgador cerrado
d["pasos"][9]["t"] = "<b>Pistón.</b> Con el purgador puesto y cerrado, sácalo con aire comprimido a poca presión por la entrada del líquido, con un trapo delante. Nunca con los dedos delante del pistón."
d["pasos"][8:11] = [d["pasos"][9], d["pasos"][10], d["pasos"][8]]
for g in d["v2"]["grupos"]:
    g["piezas"] = [x for x in g["piezas"] if x != "x1"]
    for t in g["torn"]:
        if t["ids"] == ["2"]: t["cant"] = 5
P = {q["id"]: q for q in d["piezas"]}
P["10"]["p"]["contorno"] = [[-13, -7], [13, -7], [13, -3], [7, -3], [7, 3], [13, 3], [13, 7], [-13, 7], [-13, 3], [-7, 3], [-7, -3], [-13, -3]]
P["10"]["oculto"] = True
ps = d["pasos"]
ps[5]["m"]["10"] = [95, -70]
ps[6]["m"].pop("10", None)
ps[5]["t"] = "<b>Resorte y guía de las pastillas.</b> Salen del soporte; la [[10|guía]] va nueva. Fin del cambio de pastillas. <b>Al armar:</b> limpia y empuja el pistón (vigila el depósito), aprieta al torque del manual de servicio y bombea la manigueta hasta que quede firme."
ps[11]["m"]["2"] = [-190, 60]
ps[12]["m"].pop("2", None)
for g in d["v2"]["grupos"]:
    if g["id"] == "pastillas" and "10" not in g["piezas"]: g["piezas"].append("10")
    elif g["id"] != "pastillas" and "10" in g["piezas"]: g["piezas"].remove("10")
d["sujeta"] = {k: [x for x in v if x != "x1"] for k, v in d.get("sujeta", {}).items()}

F = {n: f for n, f in d["fichas"].items() if n != "x1"}
for n, f in F.items():
    if n in esq["fichas"]:
        e = esq["fichas"][n]; f["cat"], f["codigo"], f["certeza"] = e["cat"], e["codigo"], e["certeza"]
    if "conecta" in f: f["conecta"] = [c for c in f["conecta"] if c != "x1"]
F["1"]["cuando"] = "Mide el grosor y mira si está torcido en cada cambio de [[6|pastillas]]. Cámbialo si baja del espesor mínimo grabado en el disco o si está torcido (límite en el manual de servicio)."
F["2"]["que"] = "Los cinco tornillos que unen el [[1|disco]] al cubo de la rueda."
F["2"]["porque"] = "Si están barridos van nuevos. Al armar: fijador de rosca, en estrella y al torque del manual de servicio."
F["3"]["que"] = "La «pinza» del freno: un cuerpo de aluminio con un cilindro adentro. En la Libero es flotante y de un solo pistón, del lado derecho."
F["15"]["porque"] = "Si están barridos o dudosos, van nuevos. Al armar: al torque del manual de servicio."
F["11"]["porque"] = "Va nuevo con cada juego de pastillas. Fíjate que quede puesto como estaba."
F["5"]["nombre"] = "Sellos del pistón (juego)"
F["12"]["nombre"] = "Funda del cáliper"
F["9"]["nombre"] = "Funda del segundo pasador"
F["11"]["nombre"] = "Soporte de las pastillas"
if "manguera" in F:
    F["manguera"]["cat"] = "Fig. 29 · manguera de la bomba al cáliper, con pernos de unión y arandelas"
    F["manguera"]["porque"] = "El caucho no se repara: si está agrietada o inflada, se cambia, con arandelas nuevas en los pernos de unión (torque del manual de servicio). Después hay que purgar."
F["liquido"]["nombre"] = "Líquido de frenos DOT 4"
F["liquido"]["porque"] = "Es DOT 4 (lo que diga la tapa del depósito) y se cambia por tiempo, no por kilómetros."
for n, f in F.items():
    f["certeza"] = [c for c in f.get("certeza", []) if not re.search(r"manual de taller", c[1])]
d["fichas"] = fixall(F)
d["nombres"] = {n: f["nombre"] for n, f in d["fichas"].items() if n in esq["fichas"]}
d["ordenChips"] = [x for x in d.get("ordenChips", []) if x != "x1"]
for k in ("cadenas", "funciona", "pasos"): d[k] = fixall(d[k])

FU = "Manual del propietario Yamaha YBR125ED (2010, España: otra moto de la misma familia; no hay manual local de la Libero)"
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · fig. 26", "titulo": "Freno delantero · Libero 125",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 26 del catálogo de partes de la Libero 125 (1BV3, 2013, Colombia). Freno de disco sencillo, sin unidad antibloqueo."}
d["visor"] = {"titulo": "Cáliper de freno delantero y pastillas", "sub": "Fig. 26 · 15 piezas · dibujo TallerYa"}
d["textos"]["laminaAria"] = "Dibujo del freno delantero de la Libero 125. Cada número abre la ficha de su pieza."
d["pie"] = "TallerYa · piloto de esquema v8 · 29-nov-2026 · solo local"
d["cuando"] = [
    {"que": "Pastillas del freno delantero: revisar", "cuando": "Cada <b>6.000 km</b> o <b>1 año</b>. Cambia las dos cuando la ranura casi desaparezca.",
     "fuente": FU + ", cuadro de mantenimiento (cap. 6). <span class=\"esq-s-ap\">Aproximado</span>", "tarea": "pastillas-del"},
    {"que": "Líquido de frenos: cambiar", "cuando": "Cada <b>2 años</b>, aunque la moto ruede poco; la manguera, cada 4 años.",
     "fuente": FU + ", nota del cuadro de mantenimiento (aprox.: práctica Yamaha; confirmar con el manual de la Libero). <span class=\"esq-s-ap\">Aproximado</span>"}]
d["fuentes"] = {
    "seguro": ["Números, nombres y cantidad de piezas: catálogo de partes Libero 125 (1BV3, 2013, Colombia), fig. 26 «Calibre freno delantera».",
               "Cáliper flotante de <b>un pistón</b>, del lado derecho, con soporte, dos fundas de pasador y disco de <b>cinco tornillos</b> (catálogo, fig. 26); es la misma familia de cáliper (códigos 4S5) que la Crypton."],
    "aproximado": ["Dibujo propio de TallerYa, adaptado del freno de la Crypton (mismo tipo de cáliper): proporciones aproximadas.",
                   "Intervalos del manual de la YBR125ED europea, otra moto de la misma familia.",
                   "Torques, espesor mínimo del disco y límite de las pastillas: sin manual de servicio de la Libero («manual de servicio»)."],
    "lista": ["Catálogo de partes Libero 125 (1BV3, 2013, Colombia), fig. 26, pág. 29. Copia local, solo referencia.", FU + ". Copia local."]}
d["pendientes"] = ["Torques, espesor mínimo del disco y límite de las pastillas (sin manual de servicio de la Libero).",
                   "Confirmar el tipo de líquido y el intervalo del líquido con el manual de la Libero; no hay tarea de líquido en garaje/intervalos/yamaha_libero_125.json."]
(D / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
py = sys.executable
subprocess.run([py, str(M / "separar_numeros.py"), str(D / f"{L}.json"), "--escribir"], stdout=subprocess.DEVNULL)
if (D / f"{L}.hallazgos.json").exists():
    subprocess.run([py, str(M / "aplicar_hallazgos.py"), "--reaplicar", L])
print("ok")
