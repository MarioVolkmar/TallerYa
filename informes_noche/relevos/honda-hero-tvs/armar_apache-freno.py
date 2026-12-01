"""TVS Apache RTR 160 4V · freno delantero (fig. 39: bomba 1-24 + cáliper 25-43).
Parte de dos remapeos: datos/apache-freno.remap.json (cáliper, desde hunk-freno) y
datos/apache-freno-bomba.json (bomba, desde crypton-bomba-freno). Los junta en un solo lienzo:
bomba arriba a la izquierda (vista desde adelante, s=-1 en O=[250,160]) y cáliper abajo a la derecha
(el arte de la Hunk corrido +33,+60)."""
import sys, json, os, re, copy, subprocess
sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import M, PY, quitar, reemplazar, ficha, guardar, final
L = "apache-freno"
J = lambda n: json.load(open(os.path.join(M, "datos", n), encoding="utf8"))
d = J(L + ".remap.json")            # cáliper
b = J(L + "-bomba.json")            # bomba
e = J(L + ".esqueleto.json")
iv = json.load(open(r"C:\dev\TallerYa\garaje\intervalos\tvs_apache_rtr_160_4v.json", encoding="utf8"))["tareas"]
cat = {p["ref"]: p for p in J(r"..\catalogo\tvs-apache160-4v.json".replace("..\\", "../"))["figuras"]["39"]["partes"]} if False else \
      {p["ref"]: p for p in json.load(open(os.path.join(M, "catalogo", "tvs-apache160-4v.json"), encoding="utf8"))["figuras"]["39"]["partes"]}
CITA = "Catálogo de partes TVS Apache RTR 160 4V (Colombia, 2026), fig. 39 «Caliper delantero», pp. 54-55 del catálogo (pp. 70-71 del PDF)"
MAN = "Manual de usuario TVS Apache RTR 160 4V TFT (India, en inglés)"
SH = (33, 60)

# ======================= ARTE =======================
ah = open(os.path.join(M, "datos", L + "-arte.remap.js"), encoding="utf8").read()
ah = re.sub(r'ESQ_ARTE\["[^"]+"\]=\(function', 'ESQ_ARTE["apache-freno"]=(function', ah, count=1)
ah = ah.replace(">(fig. F-7)<", "><").replace(">(fig. F-3A)<", "><")
if "arteTapon2" not in ah:
    ah = ah.replace("\nreturn {defs:DEFS", '\nconst arteTapon2=()=>arteTapon().replace("translate(-44 -64)","translate(-44 64)");\nreturn {defs:DEFS')
    ah = ah.replace("arteTapon,", "arteTapon,arteTapon2,")
ab = open(os.path.join(M, "datos", L + "-bomba-arte.js"), encoding="utf8").read()
ab = re.sub(r'ESQ_ARTE\["[^"]+"\]=\(function', 'ESQ_ARTE["_apacheBomba"]=(function', ab, count=1)
ab = ab.replace('const O={1:[770,175],"-1":[330,175]};', 'const O={1:[770,175],"-1":[250,160]};')
assert '"-1":[250,160]' in ab
ab = ab.replace("15:[[686,139],[652,152],[622,210],[608,290],[622,370],[668,430]]",
                "15:[[334,124],[362,136],[398,170],[428,215],[452,255],[465,289]]")
ab = ab.replace('<text class="esq-ctx-txt" x="668" y="466" text-anchor="middle">Al cáliper (fig. 25)</text>', "")
ab = ab.replace(">DOT 4</text>", ">DOT 3/4</text>")
MANUBRIO = '''function arteManubrio(){
  let r="";for(let x=74;x<176;x+=9)r+=`<line x1="${x}" y1="${O[-1][1]-15}" x2="${x}" y2="${O[-1][1]+15}" stroke="#2f2f2f" stroke-width="2"/>`;
  return `<g class="esq-ctx">
    <rect x="60" y="${O[-1][1]-13}" width="560" height="26" rx="13" fill="#3b4246"/>
    <rect x="60" y="${O[-1][1]-11}" width="560" height="6" rx="3" fill="#fff" opacity=".12"/>
    <rect x="64" y="${O[-1][1]-18}" width="118" height="36" rx="16" fill="url(#b26Puno)"/>${r}
    <text class="esq-ctx-txt" x="560" y="${O[-1][1]+36}" text-anchor="middle">Manubrio</text>
  </g>`;
}
'''
ab = re.sub(r"function arteManubrio\(\)\{.*?\n\}\n", lambda m: MANUBRIO, ab, count=1, flags=re.S)
# kit: solo pistón y copas (resorte, seguro, guardapolvos y aislante van aparte, refs. 2-6)
ab = ab.replace("for(let k=0;k<6;k++)r+=`<ellipse cx=\"${-46+k*7}\"", "for(let k=0;k<0;k++)r+=`<ellipse cx=\"${-46+k*7}\"")
ab = re.sub(r'\n    <path d="M42,-45 L58,-43[^\n]*', "", ab)
ab = re.sub(r'\n    <rect x="58" y="-39"[^\n]*', "", ab)
ab = re.sub(r'\n    <path d="M44,-49 A12,12[^\n]*', "", ab)
if "arteCable19" not in ab:
    ab = ab.replace("\nreturn {defs:DEFS", '''
const arteCable19=()=>`<g filter="url(#b26Sombra)"><path d="M206,170 C204,200 182,222 128,232" fill="none" stroke="#0d0d0d" stroke-width="6" stroke-linecap="round"/>
  <path d="M206,170 C204,200 182,222 128,232" fill="none" stroke="#4a4a4a" stroke-width="1.6" stroke-linecap="round" transform="translate(-1 -1.5)"/>
  <rect x="100" y="222" width="30" height="18" rx="3" fill="#2a2f33" stroke="#5b6267"/><rect x="92" y="226" width="9" height="10" rx="2" fill="#7c858a"/></g>`;
return {defs:DEFS''')
    ab = ab.replace("arteAbrazadera,arteBase46", "arteAbrazadera,arteCable19,arteBase46")
ah = ah.replace('ESQ_ARTE["apache-freno"]=(function', 'ESQ_ARTE["_apacheCal"]=(function', 1)
nA = [x for x in re.findall(r"\w+", re.search(r"return\s*\{defs:DEFS,(.*?)funciona:", ah, re.S).group(1)) if x.startswith("arte")]
nB = [x for x in re.findall(r"\w+", re.search(r"return\s*\{defs:DEFS,(.*?)funciona:", ab, re.S).group(1)) if x.startswith("arte") and x not in nA and x != "arteABS"]
UNIR = ("/* Freno delantero Apache RTR 160 4V (fig. 39): une el cáliper (arte de hunk-freno, corrido %d,%d) y la bomba (arte de crypton-bomba-freno, s=-1). */\n"
        "window.ESQ_ARTE=window.ESQ_ARTE||{};\n"
        "function unirApacheFreno(A,B){const SH=\"translate(%d %d)\",w=g=>(...a)=>`<g transform=\"${SH}\">${g(...a)}</g>`;const DEFS=A.defs+B.defs,montar=A.montar;\n"
        "  %s\n  %s\n"
        "  return {defs:DEFS,montar,marcos:{LOC:SH+\" \"+A.marcos.LOC},%s,funciona:A.funciona};}\n") % (
        SH[0], SH[1], SH[0], SH[1], ";".join(f"const {n}=w(A.{n})" for n in nA) + ";", ";".join(f"const {n}=B.{n}" for n in nB) + ";", ",".join(nA + nB))
FIN = '\nESQ_ARTE["apache-freno"]=unirApacheFreno(ESQ_ARTE._apacheCal,ESQ_ARTE._apacheBomba);delete ESQ_ARTE._apacheCal;delete ESQ_ARTE._apacheBomba;\n'
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(UNIR + "\n" + ah.rstrip() + "\n\n" + ab.rstrip() + "\n" + FIN)

# ======================= PIEZAS =======================
BOMBA_G = {"arteKit", "arteBomba", "arteDiafragma", "artePlaca", "arteTapa", "arteAbrazadera", "arteInterruptor", "arteManigueta"}
def espejo(p):
    p = copy.deepcopy(p)
    p["anc"] = [round(1020 - p["anc"][0], 1), p["anc"][1] - 15]
    if "et" in p: p["et"] = [-p["et"][0], p["et"][1]]
    if p.get("arte") in BOMBA_G: p["args"] = [-1]
    if "p" in p:
        q = p["p"]; q["x"] = round(1020 - q["x"], 1); q["y"] = q["y"] - 15
        if "copias" in q: q["copias"] = [[-c[0], c[1]] for c in q["copias"]]
    return p
def corrido(p):
    p = copy.deepcopy(p)
    p["anc"] = [round(p["anc"][0] + SH[0], 1), round(p["anc"][1] + SH[1], 1)]
    if "p" in p and p.get("marco") != "LOC":
        p["p"]["x"] += SH[0]; p["p"]["y"] += SH[1]
    return p
quitar(d, "3")
for p in d["piezas"]:
    if p["id"] == "34b": p.update({"id": "35", "n": "35"})
    if p["id"] == "34a": p.update({"id": "34"})
    if p["id"] == "32": p["p"]["copias"] = [[0, 128]]
nuevasC = [
    {"id": "24", "n": "24", "arte": "arteTapon", "anc": [387.0, 283.4], "et": [-40, -30], "vis": "exp", "chica": 1},
    {"id": "24b", "n": "24", "arte": "arteTapon2", "anc": [353.9, 407.0], "et": [-40, 24], "vis": "exp", "chica": 1},
    {"id": "30", "n": "30", "comun": "pasador", "marco": "LOC", "p": {"x": 4, "y": 73, "r": 5, "largo": 30, "cabeza": 7}, "anc": [391.4, 426.4], "et": [-50, 40], "vis": "exp", "oculto": True},
    {"id": "38", "n": "38", "comun": "pasador", "marco": "LOC", "p": {"x": 4, "y": -73, "r": 5, "largo": 26, "cabeza": 7}, "anc": [429.2, 285.4], "et": [40, -40], "vis": "exp", "oculto": True},
    {"id": "40", "n": "40", "arte": "arteBota7", "anc": [429.2, 285.4], "et": [56, -10], "vis": "exp", "chica": 1},
    {"id": "37", "n": "37", "comun": "resorte", "marco": "LOC", "p": {"x": 4, "y": -73, "r": 4, "largo": 8, "vueltas": 3, "alambre": 1.6}, "anc": [429.2, 285.4], "et": [20, -60], "vis": "exp", "oculto": True, "chica": 1},
    {"id": "43a", "n": "43", "arte": "arteSello", "args": [-6, 17, 4, True, -26], "anc": [420.0, 300.0], "et": [-40, 70], "vis": "exp", "chica": 1},
    {"id": "43b", "n": "43", "arte": "arteSello", "args": [-6, 17, 4, True, 26], "anc": [407.0, 352.0], "et": [-30, 60], "vis": "exp", "chica": 1},
]
for p in d["piezas"]:
    if p["id"] in ("42a", "42b"): p["args"][3] = False
piezasC = [corrido(p) for p in d["piezas"] + nuevasC]
piezasB = [espejo(p) for p in b["piezas"]]
for p in piezasB:
    if p["id"] == "20": p["anc"] = [428, 215]
    if p["id"] in ("22b", "21b"):
        p["anc"] = [465, 289]; p["p"]["x"], p["p"]["y"] = 465, 289
        p["et"] = [-40, -30] if p["id"] == "22b" else [36, -40]
nuevasB = [
    {"id": "6", "n": "6", "comun": "resorte", "p": {"x": 282, "y": 123, "r": 7, "largo": 24, "eje": "horizontal"}, "anc": [282, 123], "et": [30, 40], "vis": "exp", "oculto": True},
    {"id": "4", "n": "4", "comun": "arandela", "p": {"x": 214, "y": 123, "r": 8, "ri": 3, "e": 2, "material": "plast", "eje": "horizontal"}, "anc": [214, 123], "et": [0, 50], "vis": "exp", "oculto": True, "chica": 1},
    {"id": "2", "n": "2", "comun": "seguro", "p": {"x": 204, "y": 123, "r": 9, "eje": "horizontal"}, "anc": [204, 123], "et": [-10, -50], "vis": "exp", "oculto": True, "chica": 1},
    {"id": "3", "n": "3", "comun": "reten", "p": {"x": 196, "y": 123, "r": 9, "ri": 3, "ancho": 5, "eje": "horizontal"}, "anc": [196, 123], "et": [-30, 50], "vis": "exp", "oculto": True, "chica": 1},
    {"id": "5", "n": "5", "comun": "reten", "p": {"x": 188, "y": 123, "r": 8, "ri": 3, "ancho": 4, "eje": "horizontal"}, "anc": [188, 123], "et": [-50, -30], "vis": "exp", "oculto": True, "chica": 1},
    {"id": "11", "n": "11", "comun": "oring", "p": {"x": 266, "y": 88, "r": 8, "g": 2.5}, "anc": [266, 88], "et": [40, -40], "vis": "exp", "oculto": True, "chica": 1},
    {"id": "19", "n": "19", "arte": "arteCable19", "anc": [150, 228], "et": [-30, 34], "vis": "arm"},
]
d["piezas"] = piezasB + nuevasB + piezasC
d["encuadreArmado"] = [0, -10, 900, 700]
d["comun"]["colores"]["cobre"] = "url(#b26Cobre)"
d["contexto"] = [{"arte": "arteManubrio", "alPrincipio": True}] + [c for c in d["contexto"] if c["arte"] != "arteManguera"]
for c in d["contexto"]:
    if c.get("despuesDe") == "3": c["despuesDe"] = "32"
d["carcasas"] = b["carcasas"] + d["carcasas"]
d["perfiles"] = b.get("perfiles", {})
d["refsFigura"] = [str(i) for i in range(1, 44) if i != 29]
d["kits"] = {"29": [str(i) for i in range(24, 44) if i not in (29, 36)]}
d["ocultas"] = ["1", "2", "3", "4", "5", "6", "11", "23", "10", "16", "39", "42", "43", "34", "35", "31", "33", "30", "38", "37"]
d["ordenChips"] = ["14", "1", "2", "3", "4", "5", "6", "9", "23", "10", "11", "8", "15", "7", "16", "12", "13", "17", "18", "19", "20", "22", "21",
                   "27", "41", "36", "25", "26", "39", "42", "43", "30", "28", "38", "40", "37", "33", "34", "35", "31", "32", "24"]
d["sujeta"] = {"8": ["9"], "9": ["23", "10"], "22a": ["20"], "22b": ["20"], "18": ["17"], "16": ["7"], "7": ["15"], "13": ["12"], "12": ["14"],
               "2": ["1", "6"], "36": ["41", "27"], "24": ["32"], "24b": ["32"], "32": ["34", "35"]}

POS = {"13": [30, 120], "20": [-10, 45], "17": [-134, 0], "18": [-124, 60], "19": [-20, 50], "25": [60, -10], "26": [10, -62]}
for p in d["piezas"]:
    if p["id"] in POS: p["et"] = POS[p["id"]]
# ======================= PASOS =======================
VC = [-30, -40]; VCU = [-88, -126]; VS = [187, -138]
cuerpo = ["27", "25", "26", "39a", "39b", "42a", "42b", "43a", "43b"]
soporte = ["41", "28", "33", "30", "38", "40", "37"]
pastill = ["34", "35", "31", "32", "24", "24b"]
P = lambda t, m, **k: dict(t=t, m=m, **k)
d["pasos"] = [
    P("<b>Tapa del depósito.</b> Manubrio recto y trapo sobre la pintura: el líquido de frenos la daña. Saca los dos [[8|tornillos]], la [[9|tapa]], la [[23|platina]] y el [[10|diafragma]], y vacía el depósito con una jeringa.",
      {"8": [0, -160], "9": [-19, -137], "23": [-17, -102], "10": [-18, -39], "11": [10, -60]}),
    P("<b>Unión en la bomba.</b> Con el depósito vacío y un trapo debajo, suelta el [[22|tornillo de unión]]: sale con sus dos [[21|arandelas]]. Tapa la punta de la [[20|manguera]] para que no entre mugre. Al armar: arandelas nuevas.",
      {"22a": [10, -75], "21a": [24, -20]}),
    P("<b>Manigueta.</b> Primero la [[16|tuerca]] de abajo, después el [[7|tornillo]], y la [[15|manigueta]] sale hacia adelante. Al armar: grasa en el tornillo y tuerca nueva bien apretada; la manigueta debe volver sola.",
      {"16": [-10, 60], "7": [0, -70], "15": [-60, -20]}),
    P("<b>Interruptor de la luz de freno.</b> Desconecta su [[19|cable]], suelta el [[18|tornillo]] y sale el [[17|interruptor]]. Al armar, prueba que la luz de freno prenda apenas aprietas la manigueta.",
      {"18": [-60, 40], "17": [-40, 26], "19": [-30, 40]}),
    P("<b>Abrazadera y bomba.</b> Suelta los dos [[13|tornillos]] de la [[12|abrazadera]] y la [[14|bomba]] sale del manubrio. Al montarla, aprieta primero el tornillo de arriba y deja la bomba en un ángulo cómodo para la mano.",
      {"13": [-13, 76], "12": [-23, 31], "14": [-11, -18], "1": [0, -20], "2": [0, -20], "3": [0, -20], "4": [0, -20], "5": [0, -20], "6": [0, -20], "11": [10, -60]}),
    P("<b>Por dentro de la bomba.</b> En el banco, con alicate de seguros: saca el [[3|guardapolvo]] y el [[2|seguro]], y salen el [[1|pistón]], el [[4|aislante]], el [[5|otro guardapolvo]] y el [[6|resorte]]. Van nuevos (kit), con líquido limpio.",
      {"1": [-120, 38], "6": [278, -43], "4": [206, -43], "2": [246, -43], "3": [284, -43], "5": [322, -43]}, dif="taller"),
    P("<b>Tornillos del soporte.</b> Para pastillas empieza aquí, sin soltar la manguera. Moto en su gato y freno frío. Saca los dos [[36|tornillos]] que sujetan el [[41|soporte]] a la barra. Si abrirás el cáliper, afloja antes su [[22|tornillo de unión]].",
      {"36": [300, -250]}),
    P("<b>Sacar el cáliper.</b> Sale con su soporte, deslizándolo fuera del disco. Si no vas a desarmarlo, déjalo colgando sin estirar la [[20|manguera]] y no aprietes la manigueta: los pistones se salen.",
      {k: VC for k in cuerpo + soporte + pastill + ["22b", "21b"]}, manguera=False),
    P("<b>Tapones y pasadores.</b> Quita los dos [[24|tapones]] y saca los dos [[32|pasadores de las pastillas]]: al salir, las pastillas quedan sueltas. Si un pasador está oxidado o doblado, va nuevo.",
      {"24": [-300, -185], "24b": [-300, -60], "32": [-222, -112]}),
    P("<b>Pastillas.</b> Salen la [[34|interna]] y la [[35|externa]]. Mira el indicador de desgaste: si una llegó, cambia el juego. <b>Al armar:</b> limpia los pistones, empújalos con la mano sin que rebose el depósito y bombea la manigueta antes de rodar.",
      {"34": [-183, 88], "35": [-93, 108]}),
    P("<b>Resorte de las pastillas.</b> Las mantiene firmes para que no traqueteen. Al armar, va en la misma posición.",
      {"31": [-275, 60]}),
    P("<b>Separar el cuerpo del soporte.</b> Con el cáliper en prensa de mordazas blandas, quita el [[22|tornillo de unión]] con sus dos [[21|arandelas]] (nuevas al armar), saca la [[20|manguera]] y drena el líquido. El cuerpo sale de los pasadores.",
      dict({k: VCU for k in cuerpo}, **{k: VS for k in soporte}, **{"22b": [-40, -200], "21b": [-20, -170], "20": [40, 60]}), dif="taller"),
    P("<b>Pasadores y guardapolvos.</b> Saca los pasadores [[30|largo]] y [[38|corto]] y sus guardapolvos ([[28|largo]], [[40|corto]]), el [[37|resorte]] y la [[33|tuerca deslizadora]]. Caucho roto va nuevo. <b>Al armar:</b> grasa de silicona.",
      {"28": [-89, 114], "33": [-90, 5], "30": [-40, 150], "38": [250, -200], "40": [280, -170], "37": [300, -215]}),
    P("<b>Pistones.</b> Con el purgador puesto y cerrado, sácalos con aire comprimido a poca presión por la entrada del líquido, un taco de madera frente a los dos, trapo grueso y los dedos lejos. Un pistón rayado o picado va nuevo.",
      {"39a": [113, -12], "39b": [95, 0]}, dif="taller"),
    P("<b>Purgador.</b> Sale después de los pistones: el aire necesita el purgador cerrado. Quita la [[26|tapa]] y desenrosca el [[25|purgador]] con cuidado: es de acero y el cáliper de aluminio. Si está pegado, no lo fuerces.",
      {"25": [54, -35], "26": [54, -70]}, dif="taller"),
    P("<b>Sellos y guardapolvos.</b> Saca los [[43|guardapolvos]] y los [[42|sellos]] con un palillo de plástico, sin rayar la ranura. Van siempre nuevos, untados con líquido limpio. <b>Al armar:</b> líquido DOT 3 o DOT 4 nuevo y purga.",
      {"42a": [159, 22], "42b": [223, 40], "43a": [130, 0], "43b": [190, 20]}, dif="taller"),
]
for p in d["pasos"]:
    assert len(p["t"]) <= 250, (len(p["t"]), p["t"][:40])

# ======================= GRUPOS =======================
def gid(i): return re.sub(r"[ab]$", "", i)
G = [
    ("bomba", "Bomba y depósito", ["14", "9", "23", "10", "11", "1", "2", "3", "4", "5", "6", "12"],
     [{"nombre": "Tornillos de la tapa", "corto": "Tornillos", "ids": ["8"], "cant": 2, "ancla": [300, 45]},
      {"nombre": "Tornillos de la abrazadera", "corto": "Tornillos", "ids": ["13"], "cant": 2, "ancla": [272, 176]}], [275, 1]),
    ("manigueta", "Manigueta e interruptor", ["15", "17", "19"],
     [{"nombre": "Tornillo y tuerca de la manigueta", "corto": "Eje y tuerca", "ids": ["7", "16"], "cant": 2, "ancla": [190, 114]},
      {"nombre": "Tornillo del interruptor", "corto": "Tornillo", "ids": ["18"], "cant": 1, "ancla": [194, 157]}], [45, 63]),
    ("manguera", "Manguera", ["20"],
     [{"nombre": "Unión en la bomba", "corto": "Unión", "ids": ["22a", "21a"], "cant": 3, "ancla": [334, 124]},
      {"nombre": "Unión en el cáliper", "corto": "Unión", "ids": ["22b", "21b"], "cant": 3, "ancla": [465, 289]}], [400, 150]),
    ("caliper", "Cáliper y soporte", ["27", "41", "25", "26", "39a", "39b", "42a", "42b", "43a", "43b", "28", "30", "38", "40", "37", "33"],
     [{"nombre": "Tornillos del soporte", "corto": "Tornillos", "ids": ["36"], "cant": 2}], [483, 350]),
    ("pastillas", "Pastillas", ["34", "35", "31", "32", "24", "24b"], [], [403, 500]),
]
grupos = []
for i, n, pz, torn, marca in G:
    todos = set(pz) | {x for t in torn for x in t["ids"]}
    pasos = [k for k, p in enumerate(d["pasos"]) if todos & set(p["m"])]
    grupos.append({"id": i, "nombre": n, "piezas": pz, "torn": torn, "pasos": pasos, "marca": marca})
d["v2"]["grupos"] = grupos
d["v2"]["con3d"] = ["14", "1"]
d["v2"]["conjunto3d"] = b["v2"].get("conjunto3d", {})
d["v2"]["toqueExtra"] = ["32"]
d["v2"]["inicio"] = "Piezas del freno delantero"

# ======================= FICHAS =======================
F = {}
F.update({k: v for k, v in d["fichas"].items()})
F.update({k: v for k, v in b["fichas"].items()})
F["35"] = copy.deepcopy(F["34"])
d["fichas"] = F
d["nombres"] = {}
NOM = {"1": "Pistón de la bomba", "2": "Seguro del pistón", "3": "Guardapolvo del seguro", "4": "Aislante del pistón", "5": "Guardapolvo del pistón",
       "6": "Resorte del pistón", "7": "Tornillo de la manigueta", "8": "Tornillos de la tapa", "9": "Tapa del depósito", "10": "Diafragma del depósito",
       "11": "Arandela de sello de la bomba", "12": "Abrazadera de la bomba", "13": "Tornillos de la abrazadera", "14": "Bomba del freno",
       "15": "Manigueta del freno", "16": "Tuerca de la manigueta", "17": "Interruptor de la luz de freno", "18": "Tornillo del interruptor",
       "19": "Cable del interruptor", "20": "Manguera del freno", "21": "Arandelas de la unión", "22": "Tornillos de unión", "23": "Platina del diafragma",
       "24": "Tapones de los pasadores", "25": "Purgador", "26": "Tapa del purgador", "27": "Cáliper (cuerpo)", "28": "Guardapolvo del pasador largo",
       "30": "Pasador deslizante largo", "31": "Resorte de las pastillas", "32": "Pasadores de las pastillas", "33": "Tuerca deslizadora",
       "34": "Pastilla interna", "35": "Pastilla externa", "36": "Tornillos del soporte", "37": "Resorte del pasador corto", "38": "Pasador deslizante corto",
       "39": "Pistones del cáliper", "40": "Guardapolvo del pasador corto", "41": "Soporte del cáliper", "42": "Sellos de los pistones",
       "43": "Guardapolvos de los pistones", "liquido": "Líquido de frenos DOT 3 o DOT 4"}
for k, n in NOM.items():
    d["fichas"].setdefault(k, {})["nombre"] = n; d["nombres"][k] = n
# cat, código y certeza desde el catálogo (códigos compartidos = se venden juntas)
porcod = {}
for r, p in cat.items():
    if p["codigo"]: porcod.setdefault(p["codigo"], []).append(r)
for k, f in d["fichas"].items():
    p = cat.get(k)
    if not p: continue
    n = p["cantidad"]
    c = f"{p['descripcion']} · {n} pieza{'s' if n > 1 else ''}"
    otros = [x for x in porcod.get(p["codigo"], []) if x != k]
    if otros: c += f" · mismo código que las refs. {', '.join(otros)}: se venden juntas"
    if not p["codigo"]: c += " · sin código propio en el catálogo"
    if k in d["kits"]["29"]: c += " · también en el kit ref. 29 (cáliper completo, N9111930)"
    f["cat"] = c; f["codigo"] = p["codigo"]
    cz = [x for x in f.get("certeza", []) if not re.search(r"hero|hunk|honda|cb125f|crypton|yamaha|F-8|F-10|fig\. 2[2-8]|ago-2012", str(x), re.I)]
    f["certeza"] = [["ok", CITA]] + cz
d["fichas"]["14"]["cat"] += " · el cuerpo no se vende solo: la bomba viene completa"
d["fichas"]["40"]["cat"] += " · por la forma en el plano es la goma del pasador"

ficha(d, "1", que="La pieza que empuja el líquido dentro de la bomba, con sus copas de caucho. La [[15|manigueta]] la empuja y el [[6|resorte]] la regresa.",
      sirve="Convierte el apretón de tu mano en presión del líquido, que baja por la [[20|manguera]] hasta los [[39|pistones del cáliper]].",
      sintomas=["La manigueta se va hasta el puño", "Líquido por el guardapolvo de la bomba", "El freno se queda pegado"],
      decision="cambia", porque="Se vende en el kit de reparación con las refs. 2 a 6, 10 y 11 (mismo código); copas hinchadas o rayadas no se reparan.",
      conecta=["15", "6", "2", "14"])
ficha(d, "2", que="Un anillo de acero en forma de C que se aloja en la boca del cilindro de la bomba.",
      sirve="Retiene el [[1|pistón]] y su [[6|resorte]] dentro de la bomba.",
      sintomas=["Pistón que asoma por la boca", "Seguro deformado o fuera de su ranura"],
      decision="cambia", porque="Viene en el kit de reparación (mismo código que las refs. 1, 3 a 6, 10 y 11); uno abierto o deformado no sujeta.",
      conecta=["1", "3"], dif="taller")
ficha(d, "3", que="Un capuchón de caucho que cubre la boca de la bomba, junto al [[2|seguro]].",
      sirve="No deja entrar agua ni polvo al cilindro de la bomba.",
      sintomas=["Caucho roto o reseco", "Óxido o mugre en la boca de la bomba"],
      decision="cambia", porque="Viene en el kit de reparación; roto deja entrar agua que oxida el cilindro.", conecta=["2", "1"], dif="taller")
ficha(d, "5", que="El otro guardapolvo de caucho de la bomba, del lado del [[1|pistón]], según el catálogo.",
      sirve="Protege el pistón de la mugre que entra por la boca de la bomba.",
      sintomas=["Caucho roto o reseco", "Mugre en el pistón"],
      decision="cambia", porque="Viene en el kit de reparación; se cambia con él.", conecta=["1", "3"], dif="taller")
ficha(d, "4", que="Una pieza pequeña del kit de la bomba que va con el [[1|pistón]]; el catálogo la llama «aislante».",
      sirve="Va entre el pistón y la punta de la [[15|manigueta]] según el plano; se cambia con el kit.",
      sintomas=["Pieza partida o gastada al desarmar"], decision="cambia", porque="Viene en el kit de reparación (mismo código que el pistón).",
      conecta=["1", "15"], dif="taller")
ficha(d, "6", que="Un resorte de acero dentro del cilindro de la bomba, detrás del [[1|pistón]].",
      sirve="Regresa el pistón y la [[15|manigueta]] cuando sueltas, para que el líquido vuelva al depósito.",
      sintomas=["La manigueta no regresa sola", "El freno queda frenando un poco"], decision="cambia",
      porque="Viene en el kit de reparación; se cambia con el pistón.", conecta=["1", "15"], dif="taller")
ficha(d, "11", que="Un anillo de sello de la bomba que el catálogo vende en el mismo código que el pistón y el diafragma.",
      sirve="Sella una unión de la bomba para que no salga líquido.", sintomas=["Humedad de líquido en el cuerpo de la bomba"],
      decision="cambia", porque="Viene en el kit de reparación y va nueva siempre que abras la bomba.", conecta=["14"], dif="taller")
ficha(d, "19", que="El cable con su conector que sale del [[17|interruptor]] de la luz de freno hacia la instalación de la moto.",
      sirve="Lleva la señal del interruptor para que la luz de freno prenda.",
      sintomas=["La luz de freno no prende con la manigueta", "Conector flojo o sulfatado"],
      decision="reutiliza", porque="Primero revisa el conector: limpio y bien encajado suele bastar; si el cable está roto, va con el interruptor (mismo código).",
      conecta=["17", "18"])
ficha(d, "24", que="Dos tapas pequeñas que cubren la cabeza de los [[32|pasadores de las pastillas]].",
      sirve="No dejan entrar agua ni barro a los pasadores, para que salgan fácil en el próximo cambio.",
      sintomas=["Tapón perdido", "Pasador oxidado y duro de sacar"], decision="cambia", porque="Si se pierde uno, ponlo nuevo: sin él, el pasador se oxida.",
      conecta=["32"])
ficha(d, "30", que="Un pasador de acero fijo al [[41|soporte]] por donde se desliza el [[27|cáliper]]; lo cubre su [[28|guardapolvo]].",
      sirve="Deja que el cáliper flote de lado para que las dos pastillas aprieten el disco por igual.",
      sintomas=["Una pastilla se gasta más que la otra", "El freno queda pegado", "Pasador seco u oxidado"],
      decision="reutiliza", porque="Si solo está seco, se limpia y se engrasa con grasa de silicona para frenos; oxidado o con escalones va nuevo.",
      conecta=["28", "41", "27"])
ficha(d, "38", que="El otro pasador del [[41|soporte]] donde se desliza el [[27|cáliper]]; lo cubre su [[40|guardapolvo]].",
      sirve="Con el [[30|pasador largo]], guía el cáliper para que flote sin trabarse.",
      sintomas=["Una pastilla se gasta más que la otra", "Pasador seco u oxidado"],
      decision="reutiliza", porque="Seco se limpia y se engrasa con grasa de silicona para frenos; oxidado o con escalones va nuevo.", conecta=["40", "37", "41"])
ficha(d, "40", que="Una goma que cubre el [[38|pasador corto]] del soporte (el catálogo la llama «pin pistón»).",
      sirve="Guarda la grasa del pasador y no deja entrar agua ni polvo.", sintomas=["Goma rota, dura o corrida"],
      decision="cambia", porque="Viene con los sellos del cáliper (mismo código); rota deja oxidar el pasador.", conecta=["38", "27"])
ficha(d, "37", que="Un resorte pequeño que va con el [[38|pasador corto]], según el catálogo.",
      sirve="Ayuda a que el cáliper no traquetee sobre su pasador.", sintomas=["Traqueteo del cáliper al pasar huecos"],
      decision="cambia", porque="Viene con el soporte y los pasadores (mismo código); si se pierde, va nuevo.", conecta=["38"])
ficha(d, "43", que="Dos anillos de caucho en la boca de los cilindros del cáliper, por fuera de los [[42|sellos]].",
      sirve="No dejan entrar agua ni polvo a los [[39|pistones]], que se pican si se ensucian.",
      sintomas=["Caucho roto o reseco", "Óxido en el borde de los pistones"],
      decision="cambia", porque="Van siempre nuevos con los sellos (mismo código) cuando se abre el cáliper.", conecta=["42", "39"], dif="taller")
ficha(d, "34", que="La pastilla del lado de los [[39|pistones]]: una placa de acero con un bloque de material de fricción pegado.")
ficha(d, "35", que="La pastilla del lado de afuera, la que el [[27|cáliper]] jala al flotar: placa de acero con material de fricción.",
      conecta=["27", "32", "31"])
ficha(d, "33", que="Una pieza pequeña del [[41|soporte]] por donde se desliza el cáliper (el catálogo la llama «tuerca deslizadora»).")

KITB = "Al cambiar el líquido, cada 21.000 km o 2 años (manual de usuario TVS, aprox.), mira si la bomba suda; con fuga o manigueta esponjosa se abre y lleva el kit nuevo."
SELC = "Cuando abras el cáliper por fuga o freno pegado; mira si hay humedad junto a los pistones al cambiar el líquido."
EXTRA = {
    "2": ([["maluso", "Se deforma si lo abres de más con el alicate al sacarlo."], ["humedad", "El agua que entra por el guardapolvo lo oxida."]], KITB, ["Seguro flojo → el pistón se corre y la manigueta pierde recorrido."]),
    "3": ([["edad", "El caucho se reseca y se agrieta con el sol y los años."], ["maluso", "Se rompe si lo sacas con un destornillador."]], KITB, ["Guardapolvo roto → entra agua → el cilindro de la bomba se oxida y las copas se rayan."]),
    "5": ([["edad", "El caucho se endurece con los años."], ["humedad", "El agua que pasa lo pudre."]], KITB, ["Guardapolvo dañado → mugre en el pistón → fuga por la bomba."]),
    "4": ([["desgaste", "La punta de la manigueta la empuja en cada frenada."], ["edad", "Se reseca y se parte con los años."]], KITB, ["Aislante gastado → juego en la manigueta antes de que frene."]),
    "6": ([["edad", "Con los años pierde fuerza."], ["humedad", "El óxido lo debilita cuando el líquido tiene agua."]], KITB, ["Resorte vencido → el pistón no regresa → el freno queda frenando un poco y se calienta."]),
    "11": ([["edad", "El caucho se endurece y deja de sellar."], ["maluso", "Se corta si se monta seco o torcido."]], KITB, ["Sello vencido → humedad de líquido en la bomba → el líquido daña la pintura."]),
    "19": ([["humedad", "El agua sulfata el conector."], ["maluso", "Se parte si queda templado al girar el manubrio."]], "Prueba la luz de freno antes de rodar.", ["Cable roto o conector sulfatado → la luz de freno no avisa al de atrás."]),
    "24": ([["maluso", "Se pierde al cambiar pastillas si no se guarda."], ["edad", "El plástico se reseca y se suelta."]], "Revísalos en cada cambio de pastillas.", ["Tapón perdido → pasador oxidado → cuesta sacarlo y se puede partir."]),
    "30": ([["humedad", "Sin grasa o con el guardapolvo roto se oxida."], ["desgaste", "El roce del cáliper le hace escalones."]], "Límpialo y engrásalo en cada cambio de pastillas.", ["Pasador trabado → el cáliper no flota → una pastilla se gasta más y el freno se calienta."]),
    "38": ([["humedad", "Sin grasa o con la goma rota se oxida."], ["desgaste", "El roce le hace escalones."]], "Límpialo y engrásalo en cada cambio de pastillas.", ["Pasador trabado → el cáliper no flota → pastillas disparejas."]),
    "37": ([["edad", "Con los años pierde fuerza."], ["humedad", "El óxido lo debilita."]], "Revísalo en cada cambio de pastillas.", ["Resorte vencido o perdido → el cáliper traquetea."]),
    "40": ([["edad", "La goma se endurece y se raja."], ["calor", "El calor del freno la reseca."]], "Revísalo en cada cambio de pastillas.", ["Goma rota → el pasador se oxida → el cáliper deja de flotar."]),
    "43": ([["edad", "El caucho se endurece y se raja con el calor del freno."], ["humedad", "El agua que pasa oxida el borde del pistón."]], SELC, ["Guardapolvo roto → pistón picado → rompe el sello → fuga y freno que no suelta."]),
}
for k, (fa, cu, ar) in EXTRA.items():
    f = d["fichas"][k]; f["fallas"] = fa; f["cuando"] = cu; f["arrastra"] = ar

# ======================= TEXTOS GENERALES =======================
REP = [
    ("las orejas de las dos [[34|pastillas]]", "las orejas de la pastilla [[34|interna]] y la [[35|externa]]"),
    ("La [[15|manigueta]] la empuja y el", "La [[15|manigueta]] la empuja a través del [[4|aislante]] y el"),
    ("Cámbialo cada 2 años, junto con el [[liquido|líquido]], o antes si la manigueta se hunde.", "Al cambiar el [[liquido|líquido]], cada 21.000 km o 2 años (manual de usuario TVS, aprox.), mira si la bomba suda; con fuga o manigueta que se hunde, se abre y lleva el kit nuevo."),
    ("Fuga en la punta → si cambias el [[22|tornillo]], pon [[21|arandelas]] nuevas.", "Fuga en la punta → entra aire por la unión ([[22|tornillo]] y [[21|arandelas]]) → la manigueta se hunde."),
    ("fijo al [[41|soporte]]", "montado en el [[41|soporte]]"),
    ("Buje trabado", "Tuerca deslizadora trabada"), ("El buje se oxida y el cáliper", "La tuerca deslizadora se oxida y el cáliper"),
    ("Diámetro: 26 mm (catálogo, «PISTON, 26»).", "Diámetro: sin dato (el catálogo de Colombia dice solo «PISTÓN»)."),
    ("cada 2 años, con DOT 3 o DOT 4 (manual de la Hero Hunk 125R, a falta del de la 150)", "cada 21.000 km o 2 años, con DOT 3 o DOT 4 (manual de usuario TVS, aprox.)"),
    ("(cada 2 años, manual de la Hunk 125R, aprox.)", "(cada 21.000 km o 2 años, manual de usuario TVS, aprox.)"),
    ("arandelas de cobre", "arandelas"), ("tuerca autoblocante", "tuerca"), ("pernos", "tornillos"), ("perno", "tornillo"),
    ("re:\\(manual de la (Hero )?Hunk 125R, aprox\\.\\)", "(manual de usuario TVS, aprox.)"),
    ("re:cada 3\\.000 km \\(manual de usuario TVS, aprox\\.\\)", "cada 6.000 km o 6 meses (manual de usuario TVS, aprox.)"),
    ("re:cada 2 años \\(manual de usuario TVS, aprox\\.\\)", "cada 21.000 km o 2 años (manual de usuario TVS, aprox.)"),
    ("Hunk 150", "Apache 160 4V"), ("Crypton FI 115", "Apache 160 4V"), ("Crypton FI", "Apache 160 4V"), ("Crypton", "Apache"),
    ("re:(?<!o )(?<!DOT 3 o )DOT ?4(?! o)", "DOT 3 o DOT 4"), ("DOT3 o DOT4", "DOT 3 o DOT 4"),
    ("re:\\b\\d+(,\\d+)? N·m\\b", "torque sin dato (manual de servicio)"),
    ("re:\\s*\\((lámina|lám\\.) del freno delantero, fig\\. 25\\)", ""), ("perno hueco", "tornillo de unión"),
]
d = reemplazar(d, REP)
d["cadenas"] = [c for c in d["cadenas"] if c["t"] not in ("Líquido viejo", "Abrazadera floja")] + [c for c in b["cadenas"] if c["t"] in ("Orificio de compensación tapado", "Arandelas reusadas")]
d = reemplazar(d, REP)
for c in d["cadenas"]:
    for e2 in c["p"]:
        if e2[0] == "33" and "se oxida y el cáliper deja de flotar" in e2[1]: e2[0] = "30"; e2[1] = "El pasador largo se oxida y el cáliper deja de flotar."
d["cuando"] = [
    {"que": "Líquido de frenos: cambiar", "cuando": "Cada <b>21.000 km o 2 años</b>, lo que llegue primero: el líquido absorbe agua. Usa DOT 3 o DOT 4 de envase sellado, sin mezclarlos. Si no tienes experiencia purgando, hazlo en el taller.",
     "tarea": "liquido-frenos", "fuente": f"{MAN}, cuadro de mantenimiento (pp. 91-94 del PDF); líquido «TVS Girling DOT 3 / DOT 4» (p. 95 del PDF). <span class=\"esq-s-ap\">Aproximado</span>"},
    {"que": "Pastillas: revisar", "cuando": "Cada <b>6.000 km o 6 meses</b>. Cambia el juego cuando el indicador de desgaste pase el límite.",
     "tarea": "pastillas-del", "fuente": f"{MAN}, cuadro de mantenimiento (pp. 92-93 del PDF) y «Replace the brake pads as a set» (p. 107 del PDF). <span class=\"esq-s-ap\">Aproximado</span>"},
    {"que": "Nivel del líquido: revisar", "cuando": "<b>Antes de rodar</b>, por la mirilla de la bomba, con el manubrio recto. Si bajó, revisa las pastillas antes de rellenar.",
     "fuente": f"{MAN}, «Brakes»: revisar el nivel por la mirilla de la bomba (p. 105 del PDF). <span class=\"esq-s-ap\">Aproximado</span>"},
]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · fig. 39", "titulo": "Freno delantero · TVS Apache RTR 160 4V",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 39 del catálogo de partes TVS Apache RTR 160 4V (Colombia, 2026): una sola manguera de la bomba al cáliper. La versión con antibloqueo lleva además una unidad hidráulica en medio (otra figura)."}
d["visor"] = {"titulo": "Bomba, manguera y cáliper del freno delantero", "sub": "Fig. 39 · 43 números · dibujo TallerYa"}
d["textos"]["laminaAria"] = "Dibujo del freno delantero de la Apache RTR 160 4V: arriba la bomba en el manubrio vista desde adelante, abajo el cáliper visto por el lado derecho. Cada número abre la ficha de su pieza."
d["textoArmado"] = "<b>Armado.</b> Arriba, la bomba en el manubrio derecho vista desde adelante, con su manigueta; de ella baja la manguera al cáliper, que abraza el disco (visto por el lado derecho). Lo de adentro no se ve: elige «Transparente» bajo el dibujo o toca un número."
d["fuentes"] = {
    "seguro": [f"Números, nombres y cantidades: {CITA}.",
               "Bomba con kit de reparación (refs. 1-6, 10 y 11 con el mismo código), una manguera con dos tornillos de unión y cuatro arandelas, y cáliper flotante de <b>dos pistones</b> con dos pasadores deslizantes y dos pasadores de pastillas con tapones (catálogo, fig. 39).",
               "Líquido «TVS Girling DOT 3 / DOT 4» (manual de usuario, p. 95 del PDF)."],
    "aproximado": ["Dibujo propio de TallerYa, adaptado de la bomba y el cáliper de otras láminas del esquema: bomba vista desde adelante, cáliper de lado, proporciones aproximadas.",
                   "Las piezas 2 a 6 de la bomba y los pasadores 30 y 38 se ubican según el plano chico del catálogo: su función exacta es aproximada.",
                   "El disco y la barra son contexto (van en otras figuras del catálogo).",
                   "Torques: no hay manual de servicio TVS a la mano («sin dato»).",
                   "Intervalos: del manual de usuario de la versión TFT con antibloqueo (India); en el catálogo de Colombia esta figura no trae esa unidad."],
    "lista": [CITA, f"{MAN}, copia entregada por el usuario."]}
d["moto"] = "tvs-apache160-4v"; d["catalogo"] = "tvs-apache160-4v"; d["figura"] = 39; d["intervalos"] = "tvs_apache_rtr_160_4v"; d["lamina"] = L
d["arte"] = L
d["hermana"] = "hunk-freno"
d.pop("mapa", None)
d["pendientes"] = ["Torques del soporte, tornillos de unión, abrazadera y purgador: sin manual de servicio TVS (sin dato).",
                   "Función exacta de las refs. 2-6 (kit de la bomba) y 37: el plano del catálogo es chico; nombres según el catálogo.",
                   "Versión con antibloqueo: la manguera va partida con su unidad hidráulica (otra figura); esta lámina sigue el catálogo de Colombia."]
guardar(L, d)
# plantillas para los campos vacíos de las fichas nuevas
out = subprocess.run([PY, os.path.join(M, "plantillas_ficha.py"), os.path.join(M, "datos", L + ".json"), "--escribir"], capture_output=True, text=True, encoding="utf8", errors="replace")
print("plantillas:", (out.stdout + out.stderr).strip()[-300:])
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d = reemplazar(d, REP)
s = json.dumps(d, ensure_ascii=False)
assert "\x01" not in s and "\\u0001" not in s
guardar(L, d)
final(L)
