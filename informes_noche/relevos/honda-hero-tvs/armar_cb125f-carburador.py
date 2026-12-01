"""Honda CB 125F · carburador de vacío AVK3BY A (E-17-1). Parte de datos/cb125f-carburador.remap.json (remapeo de apache-carburador)."""
import sys, json, os, re, copy
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import M, ficha, guardar, final
L = "cb125f-carburador"
d = json.load(open(os.path.join(M, "datos", L + ".remap.json"), encoding="utf8"))
e = json.load(open(os.path.join(M, "datos", L + ".esqueleto.json"), encoding="utf8"))
CITA = "Catálogo de partes Honda CB125F (GLH125SH), fig. E-17-1 «Carburetor», pp. 100-101 del catálogo (pp. 39-40 del PDF), columna C (Colombia)"
MP = "Manual del propietario Honda CB125F Twister (español), copia entregada por el usuario"
GAS = " Motor frío, sin chispas cerca y revisa que no gotee antes de prender."

# ---------------- arte ----------------
a = open(os.path.join(M, "datos", L + "-arte.remap.js"), encoding="utf8").read()
a = re.sub(r"^/\*.*?\*/\n", """/* Arte del carburador de vacío Keihin AVK3BY A de la Honda CB 125F (fig. E-17-1 del catálogo Honda), dibujos propios de TallerYa.
   Vista de lado: el paso del aire va horizontal (motor a la izquierda, filtro a la derecha) y la torre vertical, con la cámara del diafragma arriba:
   tapa → resorte → pistón de vacío con su membrana → aguja; la taza con su flotador abajo; a los lados el cebador, la válvula de corte de aire,
   el soporte del cable y el calentador con su arnés. Cada función recibe (x,y) = centro.
   Exporta las funciones que nombra el JSON, las defs y «Cómo funciona» con aplicar(s,$). */
""", a, count=1, flags=re.S)
a = re.sub(r"/\* ---------- cuerpo \(1A\).*?\*/", "/* ---------- cuerpo (13): paso del aire, torre con la mitad de abajo de la cámara del diafragma, bloque de los boquereles ---------- */", a, count=1)
a = re.sub(r"/\* ---------- taza \(\w+\) ---------- \*/", "/* ---------- taza (4) con su tornillo de drenaje ---------- */", a, count=1)
a = re.sub(r"/\* ---------- tornillos de lado:.*?\*/", "/* ---------- tornillos de lado: dir 1 = cabeza a la izquierda; con resorte (5, 6) ---------- */", a, count=1)
a = re.sub(r"/\* tornillo vertical de la taza \(\w+\), cabeza abajo \*/", "/* tornillo vertical de la taza (29), cabeza abajo */", a, count=1)
a = re.sub(r"/\* ---------- aguja \(\w+\) con su pin ---------- \*/", "/* ---------- aguja (2) ---------- */", a, count=1)
a = re.sub(r"/\* ---------- boquerel de alta \(\w+\).*?\*/", "/* ---------- boquerel de alta (34), boquerel de baja (22), aguja del flotador (18), flotador (3) ---------- */", a, count=1)
a = re.sub(r"/\* ---------- piezas propias del carburador de vacío:.*?\*/", "/* ---------- tapa (14), membrana (15), pistón de vacío (15), platina de la aguja (7), porta pulverizador (20) ---------- */", a, count=1)
a = re.sub(r"/\* pares: .*?\*/", "/* pares: tornillos de la taza (29); empaque de canto (19) */", a, count=1)
a = re.sub(r"function artePasadorH\(.*?\n\}\n", "", a, count=1, flags=re.S)
NUEVAS = r"""/* ---------- piezas propias de la CB 125F: taza con drenaje (4), cebador (17, 8), válvula de corte de aire (9), soporte del cable (16), calentador (11) y su arnés (26) ---------- */
const arteTazaCB=(x,y)=>arteTaza(x,y)+arteTornillo(x+64,y+19,-1,20,0,6);
function arteCebador(x,y){
  return `<g filter="url(#cbSombra)"><rect x="${x-24}" y="${y-12}" width="6" height="24" fill="url(#cbAlumV)" stroke="#2c3236"/>
  <rect x="${x-18}" y="${y-18}" width="36" height="36" rx="5" fill="url(#cbAlum)" stroke="#2c3236"/>
  <circle cx="${x}" cy="${y}" r="7" fill="#1c2124" stroke="#8d969b"/>
  <line x1="${x-12}" y1="${y-13}" x2="${x+12}" y2="${y-13}" stroke="#eef1f2" stroke-opacity=".5" stroke-width="1.5"/>${toque(x-26,y-20,52,40)}</g>`;
}
function arteValvCebo(x,y){
  return `<g filter="url(#cbSombra)"><g class="esq-oculto-arm"><rect x="${x-4}" y="${y+12}" width="8" height="22" rx="3" fill="url(#cbAcero)" stroke="#2a3034"/></g>
  <rect x="${x-6}" y="${y-4}" width="12" height="16" fill="url(#cbAcero)" stroke="#2a3034"/>
  <path d="M${x} ${y-2} l26 -14" stroke="#3a3f42" stroke-width="6" stroke-linecap="round"/>
  <circle cx="${x+26}" cy="${y-16}" r="5" fill="#1b1e20" stroke="#6d777c"/>${toque(x-12,y-26,46,40)}</g>`;
}
function arteCorteAire(x,y){
  return `<g filter="url(#cbSombra)"><path d="M${x+22} ${y-20} h-24 q-18 0 -18 20 q0 20 18 20 h24 Z" fill="url(#cbAlum)" stroke="#2c3236"/>
  <rect x="${x-24}" y="${y-14}" width="6" height="28" rx="2" fill="#c3c9cc" stroke="#2c3236"/>
  <g class="esq-oculto-arm"><path d="M${x-6} ${y-8} l8 4 l-8 4 l8 4" stroke="#9fb0b8" stroke-width="2" fill="none"/><rect x="${x+8}" y="${y-14}" width="3" height="28" fill="#1b1e20"/></g>
  <line x1="${x-8}" y1="${y-15}" x2="${x+18}" y2="${y-15}" stroke="#eef1f2" stroke-opacity=".5" stroke-width="1.5"/>${toque(x-28,y-22,52,44)}</g>`;
}
function arteSoporteCable(x,y){
  return `<g filter="url(#cbSombra)"><path d="M${x-22} ${y+18} v-30 h30 v-8 h14 v14 h-30 v24 Z" fill="url(#cbAcero)" stroke="#2a3034"/>
  <circle cx="${x+15}" cy="${y-17}" r="3" fill="#1b1f22"/>${toque(x-26,y-26,52,48)}</g>`;
}
function arteCalentador(x,y){
  return `<g filter="url(#cbSombra)"><rect x="${x-5}" y="${y-22}" width="10" height="14" fill="url(#cbLaton)" stroke="#5a4313"/>${rosca(x-5,y-21,10,4,3)}
  <path d="M${x-9} ${y-8} h18 v10 h-18 Z" fill="url(#cbAcero)" stroke="#2a3034"/>
  <rect x="${x-4}" y="${y+2}" width="8" height="10" fill="#1b1e20" stroke="#6d777c"/>${toque(x-13,y-24,26,38)}</g>`;
}
function arteArnes(x,y){
  const p=`M${x} ${y} q0 30 -40 36 t-40 30`;
  return `<g filter="url(#cbSombra)"><path d="${p}" stroke="#141617" stroke-width="5" fill="none"/><path d="${p}" stroke="#4a4f53" stroke-width="2" fill="none"/>
  <rect x="${x-96}" y="${y+60}" width="20" height="14" rx="2" fill="#2a2d2f" stroke="#7b8388"/>${toque(x-100,y+20,104,58)}</g>`;
}
"""
a = a.replace("/* pares: ", NUEVAS + "/* pares: ", 1)
# «Cómo funciona»: paso aparte del cebador
a = a.replace('  <!-- rocío de gasolina -->', '''  <!-- cebador: paso aparte de mezcla rica que entra después de la mariposa -->
  <g class="esq-cbf-on" id="cbf-cebo" opacity="0"><path d="M74 330 V196 H48 V184" stroke="#ffb347" stroke-width="5" fill="none" stroke-dasharray="7 4"/><circle cx="48" cy="170" r="4" fill="#ffb347"/><circle cx="38" cy="160" r="3" fill="#ffb347"/></g>
  <!-- rocío de gasolina -->''', 1)
a = a.replace('>Campana</text>', '>Pistón</text>', 1)
a = a.replace('data-xm="232" data-ym="434">Aguja del flotador', 'data-xm="380" data-ym="434">Aguja del flotador', 1)
assert 'data-xm="380" data-ym="434"' in a
a = a.replace('el vacío sube la campana con su diafragma y su aguja', 'el vacío sube el pistón con su membrana y su aguja', 1)
a = a.replace('<text class="esq-fn-et" x="300" y="44">Diafragma</text>', '<text class="esq-fn-et" x="300" y="44">Membrana</text>', 1)
a = a.replace('<text id="cbf-est" class="esq-fn-et" x="500" y="340">En reposo</text>', '<text class="esq-fn-et" x="500" y="324">Cebador (paso naranja)</text>\n    <text id="cbf-est" class="esq-fn-et" x="500" y="370">En reposo</text>', 1)
a = a.replace('Vacío sobre el diafragma', 'Vacío sobre la membrana', 1)
a = a.replace('for(const k of ["entra","baja","alta","rebose","vac","roto"])', 'for(const k of ["entra","baja","alta","rebose","vac","roto","cebo"])', 1)
assert 'cbf-cebo' in a and '"cebo"]' in a
a = re.sub(r"return \{defs:DEFS,.*?\};", "return {defs:DEFS,arteCuerpo,arteTaza,arteTazaCB,arteOringLado,arteTornillo,arteTornTaza,arteTapaDiaf,arteDiafragma,arteCampana,arteAguja,arteChicle,arteBoquerel,arteAgujaFlota,arteFlota,arteTornTaza2,arteAnilloH,arteSoporte,artePulv,arteCebador,arteValvCebo,arteCorteAire,arteSoporteCable,arteCalentador,arteArnes,funciona:{svg:FN_SVG,aplicar:fnAplicar}};", a, count=1, flags=re.S)
for malo in ("Sport", "Boxer", "TVS", "Apache", "choke", "Cortina", "aislador", "(1A)", "(36)", "(38)"):
    assert malo not in a, (malo, a[max(0, a.find(malo) - 80):a.find(malo) + 40])
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(a)

# ---------------- piezas ----------------
viejas = {p["id"]: p for p in d["piezas"]}
esq_p = {p["id"]: p for p in e["piezas"]}
def V(i, **kw):
    p = copy.deepcopy(viejas[i]); p.update(kw); return p
def C(i, comun, p, anc, et, vis="exp", oculto=False, n=None):
    q = {"id": i, "n": n or i, "comun": comun, "p": p, "anc": anc, "et": et, "vis": vis}
    if oculto: q["oculto"] = True
    return q
def A(i, arte, args, anc, et, vis="exp", n=None):
    return {"id": i, "n": n or i, "arte": arte, "args": args, "anc": anc, "et": et, "vis": vis}
d["piezas"] = [
    viejas["29"], dict(viejas["13"], anc=[520, 340], et=[64, 84]),
    A("4", "arteTazaCB", [430, 425], [474, 440], [48, 12], vis="arm"),
    viejas["19"],
    C("12", "oring", {"x": 494, "y": 444, "r": 5, "g": 2, "eje": "horizontal"}, [494, 444], [30, 40], vis="arm"),
    dict(viejas["10"], et=[-60, -10]),
    A("15", "arteCampana", [430, 250], [454, 250], [44, 0]),
    viejas["2"], viejas["34"], viejas["22"], viejas["3"], viejas["18"],
    A("15b", "arteDiafragma", [430, 199], [480, 199], [44, -6], vis="arm", n="15"),
    A("14", "arteTapaDiaf", [430, 196], [400, 180], [-30, -38], vis="arm"),
    C("27", "tornillo", {"x": 358, "y": 186, "cabeza": 6, "largo": 16, "d": 6, "eje": "vertical", "copias": [[144, 0]]}, [358, 186], [-34, 8], vis="arm"),
    A("6", "arteTornillo", [360, 372, 1, 36, 1], [354, 372], [-50, -24], vis="arm"),
    A("5", "arteTornillo", [500, 372, -1, 30, 1], [506, 372], [40, -26], vis="arm"),
    viejas["7"], viejas["20"],
    viejas["24"], viejas["23"],
    C("33", "abrazadera", {"x": 540, "y": 308, "r": 6}, [540, 308], [34, -10], vis="arm"),
    C("32", "abrazadera", {"x": 386, "y": 468, "r": 6}, [386, 468], [30, 20], vis="arm"),
    A("17", "arteCebador", [492, 262], [500, 268], [40, 8], vis="arm"),
    A("8", "arteValvCebo", [492, 236], [518, 220], [34, -14], vis="arm"),
    C("25", "placa", {"x": 470, "y": 262, "contorno": [[-2, -14], [2, -14], [2, 14], [-2, 14]], "e": 1.5}, [470, 262], [-30, -12], oculto=True),
    C("31", "tornillo", {"x": 482, "y": 252, "cabeza": 4, "largo": 10, "d": 3, "copias": [[20, 20]]}, [482, 252], [-6, -44], vis="arm"),
    A("9", "arteCorteAire", [372, 256], [366, 262], [-44, 6], vis="arm"),
    C("28", "tornillo", {"x": 362, "y": 246, "cabeza": 3.5, "largo": 10, "d": 3, "copias": [[0, 20]]}, [362, 246], [-40, -16], vis="arm"),
    A("16", "arteSoporteCable", [318, 272], [306, 270], [-40, -4], vis="arm"),
    C("30", "tornillo", {"x": 304, "y": 284, "cabeza": 3.5, "largo": 10, "d": 3, "copias": [[0, -14]]}, [304, 284], [-40, 22], vis="arm"),
    A("11", "arteCalentador", [330, 374], [330, 378], [-56, 16], vis="arm"),
    C("21", "buje", {"x": 330, "y": 352, "r": 7, "ri": 4, "largo": 6}, [330, 352], [-20, 40], oculto=True),
    A("26", "arteArnes", [330, 386], [244, 453], [-36, 14], vis="arm"),
]
DEST = {"27": (358, 38), "14": (430, 70), "10": (430, 118), "15b": (430, 150), "15": (430, 214), "7": (600, 142), "2": (600, 214),
        "17": (720, 250), "8": (720, 176), "25": (650, 250), "31": (800, 240),
        "9": (250, 236), "28": (170, 236), "16": (250, 140), "30": (170, 150),
        "11": (250, 340), "21": (170, 336), "26": (250, 404),
        "6": (590, 320), "5": (720, 340), "24": (800, 380), "33": (800, 340),
        "29": (370, 595), "4": (430, 545), "19": (430, 452), "12": (574, 564), "23": (322, 633), "32": (280, 600),
        "34": (318, 519), "20": (221, 522), "22": (564, 532), "3": (257, 483), "18": (223, 455)}
def pos(i):
    p = next(q for q in d["piezas"] if q["id"] == i)
    if "p" in p: return p["p"]["x"], p["p"]["y"]
    return p["args"][0], p["args"][1]
def mv(*ids): return {i: [DEST[i][0] - pos(i)[0], DEST[i][1] - pos(i)[1]] for i in ids}

# ---------------- pasos ----------------
d["pasos"] = [
    {"t": "<b>Desmontarlo.</b> Suelta el cable del acelerador y el conector [[26|del calentador]]. Motor frío, llave de gasolina cerrada, sin chispas, trapo: suelta la manguera del tanque y la [[23|del drenaje]] con su [[32|abrazadera]], el ducto y el múltiple. Al armar: que no gotee.", "m": mv("26", "23", "32", "24", "33")},
    {"t": "<b>Soporte del cable.</b> Quita los dos [[30|tornillos]] y el [[16|soporte del cable]] del acelerador. Al armar: el cable sin dobleces y con su juego libre.", "m": mv("30", "16")},
    {"t": "<b>Tapa.</b> Quita los dos [[27|tornillos]] sujetando la [[14|tapa]] con el dedo: el [[10|resorte]] la empuja. Levántala derecha. Al armar: el resorte centrado en el pistón y los tornillos parejos, sin pasarte.", "m": mv("27", "14", "10")},
    {"t": "<b>Pistón de vacío.</b> Sácalo tomándolo del [[15|pistón]], nunca de la membrana: se rasga. Mírala contra la luz; con un poro, va el pistón completo. Al armar: la pestaña de la membrana en su muesca.", "m": mv("15b", "15")},
    {"t": "<b>Aguja.</b> Dentro del pistón, saca la [[7|platina]] con su resorte y luego la [[2|aguja]]. Mírala recta y sin marcas. Al armar: la aguja en su asiento y la platina trabada.", "m": mv("7", "2")},
    {"t": "<b>Taza.</b> Motor frío, sin chispas, trapo debajo: quita los tres [[29|tornillos]] y baja la [[4|taza]] con su [[19|empaque]]; el drenaje y su [[12|o-ring]], solo si gotea. Al armar: empaque nuevo y que no gotee antes de prender.", "m": mv("29", "4", "19", "12")},
    {"t": "<b>Flotador.</b> Saca el pasador del [[3|flotador]] y levántalo con su [[18|aguja]] colgada. Mira la punta: con un escalón o rayas no sella y la taza rebosa.", "m": mv("3", "18")},
    {"t": "<b>Boquereles.</b> Desenrosca el [[34|boquerel de alta]], el [[20|porta pulverizador]] y el [[22|boquerel de baja]]; empuja el pulverizador hacia arriba y sácalo. Límpialos con limpiador y aire, nunca con alambre: agranda el orificio. Al armar: alta #108 y baja #38.", "m": mv("34", "20", "22")},
    {"t": "<b>Ajuste.</b> Cierra suave el [[5|tornillo de mezcla]] contando las vueltas y sácalo; el [[6|tornillo del ralentí]], solo si lo cambias. Al armar: mismas vueltas y ralentí a 1.400 ± 100 rpm con el motor caliente.", "m": mv("5", "6")},
    {"t": "<b>Cebador.</b> Quita los dos [[31|tornillos]] y saca el [[17|cuerpo del cebador]] con su [[25|empaque]] y la [[8|válvula]]. Al armar: empaque nuevo y que la palanca pase suave por sus posiciones y cierre del todo.", "m": mv("31", "17", "25", "8")},
    {"t": "<b>Corte de aire y calentador.</b> Quita los dos [[28|tornillos]] y la [[9|válvula de corte de aire]]: el resorte la empuja. El [[11|calentador]] con su [[21|collar]], solo si lo cambias. Con gafas, sopla los pasos con aire.", "m": mv("28", "9", "11", "21")},
]
VIS = lambda t: re.sub(r"\[\[\w+\|([^\]]*)\]\]", r"\1", re.sub(r"<[^>]+>", "", t))
for p in d["pasos"]:
    assert len(VIS(p["t"])) <= 250, (len(VIS(p["t"])), p["t"][:40])
d["sujeta"] = {"27": ["14", "10", "15", "7", "2"], "14": ["10", "15"], "15": ["7", "2"], "7": ["2"],
               "29": ["4", "19", "3", "18", "34", "20", "22"], "4": ["3", "18", "34", "20", "22"], "3": ["18"],
               "31": ["17", "25", "8"], "17": ["8"], "28": ["9"], "30": ["16"]}

# ---------------- grupos ----------------
d["v2"]["grupos"] = [
    {"id": "cuerpo", "nombre": "Cuerpo, mangueras y soporte del cable", "corto": "Cuerpo", "piezas": ["13", "23", "32", "24", "33", "16", "30"], "torn": [], "pasos": [0, 1], "marca": [330, 336]},
    {"id": "tapa", "nombre": "Tapa y resorte", "corto": "Tapa", "piezas": ["14", "27", "10"], "torn": [], "pasos": [2], "marca": [430, 150]},
    {"id": "piston", "nombre": "Pistón de vacío y aguja", "corto": "Pistón", "piezas": ["15b", "15", "7", "2"], "torn": [], "pasos": [3, 4], "marca": [520, 199]},
    {"id": "taza", "nombre": "Taza, flotador y boquereles", "corto": "Taza", "piezas": ["4", "19", "29", "12", "3", "18", "34", "20", "22"], "torn": [], "pasos": [5, 6, 7]},
    {"id": "ajuste", "nombre": "Tornillos de mezcla y ralentí", "corto": "Ajuste", "piezas": ["5", "6"], "torn": [], "pasos": [8]},
    {"id": "cebador", "nombre": "Cebador", "corto": "Cebador", "piezas": ["17", "8", "25", "31"], "torn": [], "pasos": [9]},
    {"id": "corte", "nombre": "Válvula de corte de aire", "corto": "Corte de aire", "piezas": ["9", "28"], "torn": [], "pasos": [10]},
    {"id": "calentador", "nombre": "Calentador y su arnés", "corto": "Calentador", "piezas": ["11", "21", "26"], "torn": [], "pasos": [0, 10]},
]
d["v2"]["con3d"] = ["15", "2", "34"]
d["v2"]["toqueExtra"] = ["18"]
d["v2"]["inicio"] = "Piezas del carburador"
d["v2"].pop("deriva", None)
d["kits"] = {"1": ["19", "25", "12"]}
d["ocultas"] = ["10", "15", "2", "34", "22", "3", "18", "7", "20", "21", "25"]
d["carcasas"] = [{"id": "13", "transparente": 0.3, "rayosx": 0.2}, {"id": "4", "transparente": 0.3, "rayosx": 0.2}, {"id": "14", "transparente": 0.3, "rayosx": 0.2}]
d["perfiles"] = {"campana13": d["perfiles"]["campana13"], "aguja18": d["perfiles"]["aguja18"], "chicle10": d["perfiles"]["chicle10"]}

# ---------------- fichas ----------------
porref = e["fichas"]
d["fichas"] = {}; d["nombres"] = {}
TALLER = ["ap", "Función, fallas y decisión: práctica de taller."]
KIT = " · también en el kit ref. 1 (juego de empaques, 16010-KSP-911)"
def F(ref, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, ok=("que",), cat=None, extra=None):
    ef = porref[ref]
    certeza = [["ok", CITA]] + ([extra] if extra else []) + [TALLER]
    cd = {k: ("ok" if k in ok else "ap") for k in ("que", "sirve", "sintomas", "fallas", "porque", "cuando")}
    ficha(d, ref, nombre=nombre, cat=cat or ef["cat"], codigo=ef.get("codigo", ""), que=que, sirve=sirve, sintomas=sintomas, fallas=fallas,
          decision=decision, porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta, certeza=certeza, certezaDe=cd)
PLANO = ["ap", "Lugar dentro del carburador: según el plano de la fig. E-17-1; el catálogo no dice para qué es."]
RAL = ["ok", f"Ralentí 1.400 ± 100 rpm: {MP}, especificaciones (p. 115 del PDF)."]
EST = ["ok", f"Palanca del estrangulador y arranque en frío: {MP}, «Arranque del motor» (pp. 34-36 del PDF)."]
CHI = ["ok", "Boquerel de alta #108 y de baja #38: el número viene en el nombre del catálogo (refs. 34 y 22)."]

F("13", "Carburador completo", "El carburador Keihin «AVK3BY A» armado: el cuerpo de aluminio con el paso del aire, la mariposa, la mitad de abajo de la cámara del diafragma y los pasos de los boquereles.",
  "Mezcla el aire con la gasolina: el acelerador abre la mariposa y el vacío dosifica el resto por los pasos finos del cuerpo.",
  ["Prende mal o se apaga en ralentí aunque limpiaste los boquereles.", "Huele a gasolina o gotea por una unión."],
  [["mugre", "La gasolina vieja deja barniz que tapa los pasos finos."], ["golpe", "Una oreja o una rosca rota por apretar de más."]], "repara",
  "Se limpia con limpiador y aire; con una rosca o la cámara dañada, va el carburador completo." + GAS, "taller",
  "Límpialo si prende mal o se apaga después de que la moto estuvo parada.", ["Pasos tapados → ralentí que se cae → la moto se apaga en los semáforos."], ["4", "15", "34", "5"],
  cat=porref["13"]["cat"] + " · se vende armado; las demás refs. son sus repuestos")
F("27", "Tornillos de la tapa", "Dos tornillos que sujetan la [[14|tapa]] del diafragma al cuerpo.", "Aprietan la tapa contra el borde de la membrana del [[15|pistón]] para que la cámara no pierda vacío.",
  ["Tapa floja: el pistón sube a medias y la moto no pasa de media."], [["maluso", "Se aprietan de más y se barre la rosca del cuerpo."]], "reutiliza",
  "Se vuelven a usar si la cabeza y la rosca están sanas.", "media", "Revísalos cada vez que destapes el carburador.",
  ["Tornillo flojo → la cámara pierde vacío → la moto no acelera."], ["14", "15"])
F("14", "Tapa del diafragma", "La tapa redonda de arriba del carburador, con dos [[27|tornillos]]: cierra la cámara del diafragma.",
  "Encierra el vacío encima de la membrana y le da apoyo al [[10|resorte]] que empuja el [[15|pistón]] hacia abajo.",
  ["La moto no pasa de media aceleración.", "Grieta o golpe en la tapa."], [["golpe", "Una caída la raja y la cámara pierde vacío."]], "reutiliza",
  "Sana se vuelve a usar; rajada o torcida, va nueva.", "media", "Revísala cada vez que la quites: el borde debe asentar parejo.",
  ["Tapa rajada → el pistón no sube → la moto se queda sin fuerza arriba."], ["27", "10", "15"])
F("10", "Resorte del pistón", "El resorte largo entre la [[14|tapa]] y el [[15|pistón de vacío]].",
  "Empuja el pistón hacia abajo: así solo sube cuando hay vacío suficiente, y baja solo al soltar el acelerador.",
  ["La moto se ahoga al abrir rápido el acelerador.", "Responde lento al soltar."], [["fatiga", "Con los años pierde fuerza, o alguien lo cortó."]], "reutiliza",
  "Se cambia solo si está corto, torcido o cortado.", "media", "Revísalo cuando saques el pistón.",
  ["Resorte vencido → el pistón sube de golpe → la moto se ahoga al acelerar."], ["14", "15"])
F("15", "Pistón de vacío", "El pistón (la campana) que sube y baja dentro de la torre, con su membrana de caucho arriba y la [[2|aguja]] abajo. Se vende completo, con la membrana.",
  "El vacío del paso del aire lo levanta contra el [[10|resorte]]: abre el paso y sube la aguja, así la gasolina sigue al aire que pide el motor.",
  ["La moto va bien despacio, pero no pasa de media y se ahoga a fondo.", "Ralentí inestable que sube y baja."],
  [["desgaste", "La membrana se reseca, se raja o se le abre un poro."], ["maluso", "Sacarlo tirando de la membrana la rasga."]], "cambia",
  "Con la membrana rajada, porosa o dura va el pistón completo: la membrana no se vende sola en este catálogo.", "media",
  "Revísalo contra la luz cada vez que limpies el carburador.", ["Membrana rajada → el pistón no sube → la moto no pasa de media."], ["10", "2", "14"],
  ok=("que",), extra=["ok", "Membrana incluida en el pistón: el catálogo solo trae la ref. 15 «PISTON COMP., VACUUM», sin membrana aparte."])
F("7", "Platina de la aguja", "La pieza que traba la [[2|aguja]] por dentro del [[15|pistón]]; viene con su resorte pequeño.",
  "Mantiene la aguja apretada en su asiento para que suba y baje con el pistón sin bailar.",
  ["Tironeo a medio acelerador.", "La aguja baila o se sale del pistón."], [["maluso", "Se pierde o se arma sin su resorte."]], "reutiliza",
  "Se vuelve a usar si traba firme; si no, va el juego nuevo.", "media", "Revísala cuando saques la aguja.",
  ["Platina suelta → aguja que baila → tironeo a medio acelerador."], ["2", "15"])
F("2", "Aguja y pulverizador", "La aguja cónica que cuelga del [[15|pistón]] y el pulverizador de bronce por donde entra la aguja; Honda los vende juntos.",
  "Al subir con el pistón, la parte delgada de la aguja abre el pulverizador y deja pasar más gasolina a medio acelerador.",
  ["Tironea o falla a medio acelerador.", "Gasta más gasolina de lo normal."], [["desgaste", "El roce gasta la aguja y el pulverizador y la mezcla se enriquece."], ["golpe", "Doblada, roza y traba el pistón."]], "cambia",
  "Gastada o doblada va el juego nuevo; no se endereza.", "media", "Revísala cuando la moto tironee a medio acelerador o gaste de más.",
  ["Aguja gastada → mezcla rica a medio acelerador → gasto y hollín en la bujía."], ["15", "7", "20"])
F("29", "Tornillos de la taza", "Tres tornillos que sujetan la [[4|taza]] al cuerpo.", "Aprietan la taza parejo contra su [[19|empaque]].",
  ["Gotea por el borde de la taza."], [["maluso", "Apretados de más barren la rosca o tuercen la taza."]], "reutiliza",
  "Se vuelven a usar si la cabeza no está barrida; apriétalos en cruz.", "media", "Revísalos cada vez que bajes la taza.",
  ["Tornillo flojo → la taza gotea → gasolina sobre el motor."], ["4", "19"])
F("4", "Taza del carburador", "La taza (cuba) de abajo, con su tornillo de drenaje, donde se guarda la gasolina con el [[3|flotador]].",
  "Guarda la gasolina al nivel justo para los boquereles; por el drenaje la vacías sin desarmar.",
  ["Gotea por el borde o por el drenaje.", "Mugre o agua en el fondo."], [["mugre", "El agua y la mugre se asientan en el fondo."], ["golpe", "Un golpe la raja."]], "reutiliza",
  "Se limpia y se vuelve a usar; rajada, va nueva." + GAS, "media", "Límpiala cada vez que limpies el carburador.",
  ["Agua en el fondo de la taza → boquerel tapado → la moto se apaga."], ["3", "19", "29", "12"],
  cat=porref["4"]["cat"] + " · trae el tornillo de drenaje")
F("19", "Empaque de la taza", "El empaque entre la [[4|taza]] y el cuerpo.", "Sella la taza para que no gotee.", ["Gotea por el borde de la taza."],
  [["fatiga", "Se aplasta y se endurece con el calor."]], "cambia", "Va nuevo cada vez que bajes la taza: el aplastado no vuelve a sellar." + GAS, "media",
  "Cámbialo cada vez que destapes la taza.", ["Empaque duro → goteo → gasolina sobre el motor caliente."], ["4", "29"], cat=porref["19"]["cat"] + KIT)
F("12", "O-ring del drenaje", "El o-ring pequeño del tornillo de drenaje de la [[4|taza]].", "Sella el drenaje para que no gotee.", ["Gotea por el tornillo de drenaje."],
  [["fatiga", "Se aplasta y se corta con los años."]], "cambia", "Va nuevo si gotea o si lo sacas: es barato." + GAS, "media",
  "Cámbialo cuando el drenaje gotee.", ["O-ring cortado → goteo por el drenaje → gasolina en el piso."], ["4"], cat=porref["12"]["cat"] + KIT, extra=PLANO)
F("3", "Flotador", "El juego del flotador de plástico dentro de la [[4|taza]], con su pasador.", "Sube con la gasolina y empuja la [[18|aguja del flotador]] para cerrar la entrada cuando la taza está llena.",
  ["El carburador rebosa o gotea gasolina.", "La moto se ahoga."], [["desgaste", "Picado o con gasolina adentro, ya no flota."]], "cambia",
  "Con gasolina adentro o deformado va nuevo. El nivel se mide con el valor del manual de servicio." + GAS, "media",
  "Revísalo si el carburador rebosa o al limpiarlo.", ["Flotador pesado → taza rebosada → gasolina al motor o al piso."], ["18", "4"])
F("18", "Aguja del flotador", "La válvula con punta de caucho que cuelga del [[3|flotador]].", "Cierra la entrada de gasolina cuando la taza se llena.",
  ["Gotea por la manguera de drenaje con la moto quieta.", "Se ahoga después de estar parada."],
  [["desgaste", "La punta se marca y ya no cierra."], ["mugre", "Una basura entre la punta y el asiento la deja abierta."]], "cambia",
  "Con la punta marcada va nueva: no se lija." + GAS, "media", "Revísala si el carburador rebosa.",
  ["Aguja que no cierra → rebose → gasolina en el aceite del motor."], ["3", "4"])
F("34", "Boquerel de alta", "El chiclé de bronce #108 que se enrosca en el [[20|porta pulverizador]], dentro de la taza.",
  "Deja pasar la gasolina justa cuando aceleras a fondo.", ["Se ahoga o pierde fuerza a fondo.", "Petardea o se calienta en carretera."],
  [["mugre", "La mugre tapa el orificio y la mezcla queda pobre."], ["maluso", "Limpiarlo con alambre agranda el orificio y la mezcla queda rica."]], "repara",
  "Se limpia con limpiador y aire; agrandado o barrido, va uno nuevo del mismo número (#108).", "media",
  "Míralo cuando la moto se ahogue a fondo.", ["Boquerel de alta tapado → mezcla pobre a fondo → el motor se calienta."], ["20", "2", "4"], extra=CHI)
F("20", "Porta pulverizador", "La pieza de bronce que sostiene el pulverizador; abajo se le enrosca el [[34|boquerel de alta]].",
  "Une el boquerel de alta con el pulverizador para que la gasolina suba hasta la [[2|aguja]].", ["Se ahoga a fondo aunque el boquerel esté limpio."],
  [["mugre", "Sus agujeros se tapan con barniz."], ["maluso", "Se barre la rosca al apretar de más."]], "repara",
  "Se limpia con limpiador y aire; con la rosca barrida, va nuevo.", "media", "Límpialo junto con los boquereles.",
  ["Porta pulverizador tapado → poca gasolina a fondo → la moto se queda."], ["34", "2"])
F("22", "Boquerel de baja", "El chiclé delgado #38 que alimenta el ralentí; se ve al bajar la [[4|taza]].",
  "Da la gasolina del ralentí y de la salida desde parado.", ["No sostiene el ralentí o se apaga al soltar el acelerador.", "Le cuesta arrancar en frío."],
  [["mugre", "Su orificio es muy fino: la gasolina vieja lo tapa primero que a todos."]], "repara",
  "Se limpia con limpiador y aire, nunca con alambre; si no pasa el aire, va uno nuevo del mismo número (#38).", "media",
  "Míralo si el ralentí falla o la moto estuvo parada mucho tiempo con gasolina.", ["Boquerel de baja tapado → la moto se apaga en el semáforo."], ["5", "4"], extra=CHI)
F("5", "Tornillo de mezcla", "El juego del tornillo de mezcla del ralentí, con su resorte, su arandela y su o-ring; va en el costado del cuerpo.",
  "Regula cuánta mezcla pasa en ralentí: es el ajuste fino que se hace con el motor caliente.",
  ["Ralentí inestable o que se cae.", "Petardeo al soltar el acelerador."], [["maluso", "Se aprieta a fondo con fuerza y se daña la punta y su asiento."], ["fatiga", "El o-ring se endurece y entra aire."]], "reutiliza",
  "Se vuelve a usar con la punta sana; el ajuste de vueltas va según el manual de servicio.", "taller",
  "Ajústalo solo si el ralentí falla después de limpiar el carburador.", ["Tornillo mal ajustado → mezcla pobre en ralentí → petardeo al soltar."], ["22", "6"], extra=PLANO)
F("6", "Tornillo del ralentí", "El tornillo grande con resorte del costado: es el tope de la mariposa.",
  "Fija qué tan abierta queda la mariposa con el acelerador suelto: con él se pone el ralentí en 1.400 ± 100 rpm con el motor caliente.",
  ["El ralentí está muy alto o la moto se apaga al soltar."], [["maluso", "Lo suben para tapar otra falla, como el boquerel de baja tapado."]], "reutiliza",
  "Se vuelve a usar; si el ralentí no se sostiene, busca la causa antes de subirlo.", "media", "Revisa el ralentí con el motor caliente.",
  ["Ralentí bajo → se apaga en los semáforos."], ["5", "13"], ok=("que", "sirve"), extra=RAL)
F("17", "Cuerpo del cebador", "La caja pequeña del costado del cuerpo, con dos [[31|tornillos]]: guarda la [[8|válvula del cebador]].",
  "Lleva un paso aparte de mezcla rica para el arranque en frío.", ["No prende en frío aunque actives el estrangulador."],
  [["mugre", "Su paso se tapa con barniz."], ["golpe", "Se raja por un golpe."]], "repara",
  "Se limpia con limpiador y aire; rajado, va nuevo.", "media", "Revísalo si no prende en frío.",
  ["Paso del cebador tapado → no prende en frío → batería descargada de tanto intentar."], ["8", "25", "31"], extra=EST)
F("8", "Válvula del cebador", "El émbolo del cebador con su palanca, la del estrangulador, que va en el carburador.",
  "Al activar el estrangulador, sube y abre el paso del cebador; al cerrarlo, lo tapa.",
  ["No prende en frío.", "Con el motor caliente, gasta más y echa humo negro."], [["maluso", "Se deja activado con el motor caliente."], ["mugre", "Se pega y no cierra del todo."]], "repara",
  "Se limpia; gastada o pegada, va el juego nuevo.", "media", "Apenas prenda, pásala a la mitad y ciérrala del todo en unos 15 segundos; con frío, cuando el motor responda. Con 35 °C o más no se usa.",
  ["Estrangulador olvidado → mezcla rica → bujía con hollín."], ["17", "25"], ok=("que", "cuando"), extra=EST)
F("25", "Empaque del cebador", "El empaque entre el [[17|cuerpo del cebador]] y el cuerpo del carburador.", "Sella la unión para que no entre aire ni salga gasolina.",
  ["Ralentí inestable.", "Olor a gasolina en el costado."], [["fatiga", "Se aplasta con los años."]], "cambia",
  "Va nuevo cada vez que quites el cebador." + GAS, "media", "Cámbialo cuando desarmes el cebador.",
  ["Empaque aplastado → entra aire → ralentí inestable."], ["17", "8"], cat=porref["25"]["cat"] + KIT)
F("31", "Tornillos del cebador", "Dos tornillos con arandela que sujetan el [[17|cuerpo del cebador]].", "Aprietan el cebador contra su [[25|empaque]].",
  ["El cebador se mueve o gotea por la unión."], [["maluso", "Apretados de más barren la rosca del cuerpo."]], "reutiliza",
  "Se vuelven a usar con la cabeza sana.", "media", "Revísalos cuando quites el cebador.", ["Tornillo flojo → aire por la unión → ralentí inestable."], ["17", "25"])
F("9", "Válvula de corte de aire", "La tapa redonda del costado con su membrana y su resorte adentro; Honda la vende como juego.",
  "Al soltar el acelerador de golpe, el vacío la cierra y corta el aire del ralentí: la mezcla se enriquece un instante y no petardea el escape.",
  ["Petardea por el escape al soltar el acelerador.", "Ralentí que tarda en bajar."], [["desgaste", "La membrana se raja o se endurece."]], "cambia",
  "Con la membrana rajada va el juego nuevo.", "media", "Revísala si petardea al soltar el acelerador.",
  ["Membrana rajada → no corta el aire → petardeo al soltar."], ["28", "5"], extra=PLANO)
F("28", "Tornillos de la válvula de corte", "Dos tornillos que sujetan la [[9|válvula de corte de aire]] al cuerpo.", "Aprietan la tapa parejo contra la membrana.",
  ["Petardeo al soltar el acelerador."], [["maluso", "Apretados de más barren la rosca."]], "reutiliza", "Se vuelven a usar con la cabeza sana.", "media",
  "Revísalos cuando quites la válvula.", ["Tornillo flojo → la válvula pierde vacío → petardeo."], ["9"])
F("16", "Soporte del cable", "La platina doblada de arriba del cuerpo, con dos [[30|tornillos]]: sostiene la funda del cable del acelerador.",
  "Fija la funda para que el cable abra la mariposa sin juego de más.", ["Acelerador con juego de más o que no vuelve solo."],
  [["golpe", "Se dobla y el cable queda torcido."]], "reutiliza", "Se endereza o se cambia si está doblado.", "media",
  "Revísalo cuando ajustes el juego del acelerador.", ["Soporte doblado → cable torcido → el acelerador no vuelve solo."], ["30", "13"], extra=PLANO)
F("30", "Tornillos del soporte", "Dos tornillos que sujetan el [[16|soporte del cable]] al cuerpo.", "Mantienen firme el soporte.",
  ["El soporte se mueve."], [["maluso", "Apretados de más barren la rosca."]], "reutiliza", "Se vuelven a usar con la cabeza sana.", "media",
  "Revísalos cuando quites el soporte.", ["Tornillo flojo → el soporte se mueve → el acelerador cambia su juego."], ["16"])
F("11", "Calentador del carburador", "La resistencia eléctrica roscada en el cuerpo, con su [[26|arnés]].",
  "Calienta el cuerpo para que no se forme hielo dentro del paso con aire frío y húmedo.", ["Con frío y humedad, se apaga o falla en ralentí."],
  [["eléctrica", "Se quema la resistencia o se suelta el conector."]], "cambia", "Se mide con el multímetro; quemado va nuevo.", "taller",
  "Revísalo si la moto falla solo con frío y humedad.", ["Calentador quemado → hielo en el paso → la moto se apaga en clima frío."], ["26", "21"], extra=PLANO)
F("21", "Collar del calentador", "Un collar pequeño que va con el [[11|calentador]], según el plano.", "El catálogo no dice para qué es; por su lugar, asienta el calentador en el cuerpo.",
  ["Sin síntoma propio."], [["maluso", "Se pierde al cambiar el calentador."]], "reutiliza", "Se vuelve a usar si está sano.", "media",
  "Revísalo cuando cambies el calentador.", ["Collar perdido → calentador mal asentado → falla en frío."], ["11"], extra=PLANO)
F("26", "Arnés del calentador", "El cable con conector que lleva corriente al [[11|calentador]].", "Une el calentador con la instalación eléctrica de la moto.",
  ["El calentador no calienta."], [["eléctrica", "Conector sulfatado o cable roto."]], "cambia", "Con el cable roto va nuevo; el conector se limpia.", "media",
  "Revísalo si el calentador no calienta.", ["Conector sulfatado → calentador sin corriente → falla en frío."], ["11"])
F("23", "Manguera de drenaje", "La manguera delgada que baja de la [[4|taza]], con su [[32|abrazadera]].", "Lleva la gasolina que drenas, o la que rebosa, lejos del motor.",
  ["Gotea gasolina sobre el motor."], [["fatiga", "Se endurece y se raja."]], "cambia", "Rajada o dura, va nueva." + GAS, "media",
  "Revísala cada vez que limpies el carburador.", ["Manguera rajada → gasolina sobre el motor caliente → riesgo de incendio."], ["4", "32"])
F("32", "Abrazadera de la manguera de drenaje", "La abrazadera pequeña de la [[23|manguera de drenaje]].", "Sujeta la manguera para que no se salga.",
  ["La manguera se suelta."], [["fatiga", "Pierde presión."]], "cambia", "Floja, va nueva: es barata.", "media", "Revísala cuando sueltes la manguera.",
  ["Abrazadera floja → manguera suelta → goteo."], ["23"])
F("24", "Manguera de ventilación", "La manguera que sale de arriba del cuerpo, con su [[33|abrazadera]].", "Deja respirar la taza para que la gasolina baje pareja.",
  ["Se ahoga o falla al acelerar."], [["fatiga", "Se tapa o se dobla."]], "cambia", "Tapada o rajada, va nueva.", "media",
  "Revísala cada vez que limpies el carburador.", ["Manguera doblada → la taza no respira → mezcla que cambia."], ["33", "13"])
F("33", "Abrazadera de la manguera de ventilación", "La abrazadera pequeña de la [[24|manguera de ventilación]].", "Sujeta la manguera para que no se salga.",
  ["La manguera se suelta."], [["fatiga", "Pierde presión."]], "cambia", "Floja, va nueva: es barata.", "media", "Revísala cuando sueltes la manguera.",
  ["Abrazadera floja → manguera suelta → la taza no respira bien."], ["24"])
# 3D
d["fichas"]["15"]["forma3d"] = {"partes": [{"tipo": "torno", "perfil": "@campana13", "color": "acero"}]}
d["fichas"]["2"]["forma3d"] = {"partes": [{"tipo": "torno", "perfil": "@aguja18", "color": "acero"}]}
d["fichas"]["34"]["forma3d"] = {"partes": [{"tipo": "torno", "perfil": "@chicle10", "color": "#d9a441"}]}
ORDEN = [str(n) for n in range(2, 35)]
assert sorted(ORDEN) == sorted(d["fichas"].keys()), set(ORDEN) ^ set(d["fichas"].keys())
d["ordenChips"] = ORDEN
d["refsFigura"] = ["1"] + ORDEN

# ---------------- «Cómo funciona», cadenas, cuándo ----------------
d["funciona"]["pasos"] = [
    {"t": "<b>1 · Abres la llave.</b> La gasolina baja del tanque y entra por la [[18|aguja del flotador]], abierta porque el [[3|flotador]] está abajo. La taza se va llenando.",
     "s": {"acel": 0, "vacio": 0, "nivel": 0.45, "entra": True, "aire": False, "estado": "Llenando la taza"}},
    {"t": "<b>2 · Taza llena.</b> El flotador sube con la gasolina y empuja la aguja contra su asiento: cierra la entrada. Así el nivel queda siempre igual.",
     "s": {"acel": 0, "vacio": 0, "nivel": 1, "aire": False, "estado": "Nivel justo: entrada cerrada"}},
    {"t": "<b>3 · Arranque en frío.</b> Con la palanca del estrangulador activada, la [[8|válvula del cebador]] abre un paso aparte que lleva mezcla rica detrás de la mariposa. Apenas prenda, pásala a la mitad y ciérrala del todo en unos 15 segundos.",
     "s": {"acel": 0.04, "vacio": 0.03, "nivel": 1, "cebo": True, "baja": True, "estado": "Cebador abierto: mezcla rica"}},
    {"t": "<b>4 · Ralentí.</b> Mariposa casi cerrada y [[15|pistón]] abajo. El aire que pasa junto a la mariposa chupa gasolina por el [[22|boquerel de baja]]: poca, la de 1.400 rpm.",
     "s": {"acel": 0.06, "vacio": 0.04, "nivel": 1, "baja": True, "estado": "Ralentí"}},
    {"t": "<b>5 · Aceleras.</b> El cable abre la mariposa, no el pistón. Entra más aire por debajo del pistón, va más rápido y su presión baja: ahí nace el vacío.",
     "s": {"acel": 0.5, "vacio": 0.15, "nivel": 0.95, "baja": True, "estado": "Mariposa abierta, pistón abajo"}},
    {"t": "<b>6 · El vacío sube el pistón.</b> Por su agujero, el vacío llega encima de la membrana; abajo hay aire a presión normal y la empuja: el pistón sube contra el [[10|resorte]] y la [[2|aguja]] destapa el pulverizador.",
     "s": {"acel": 0.5, "vacio": 0.6, "nivel": 0.9, "vac": True, "baja": True, "alta": True, "entra": True, "estado": "El pistón sube solo"}},
    {"t": "<b>7 · A fondo.</b> Mariposa toda abierta y pistón arriba: manda el [[34|boquerel de alta]]. El nivel baja un poco y la aguja del flotador abre para reponer.",
     "s": {"acel": 1, "vacio": 1, "nivel": 0.8, "vac": True, "alta": True, "entra": True, "estado": "A fondo"}},
    {"t": "<b>8 · Membrana rota.</b> El vacío se escapa por la raja y el pistón casi no sube aunque abras todo: la moto va bien despacio, pero no pasa de media y se ahoga a fondo.",
     "s": {"acel": 1, "vacio": 0.1, "nivel": 1, "baja": True, "roto": True, "estado": "Membrana rota: el pistón no sube"}},
]
for p in d["funciona"]["pasos"]:
    assert len(p["t"]) <= 250, (len(p["t"]), p["t"][:40])
d["cadenas"] = [
    {"t": "Membrana del pistón con un poro", "p": [["15", "La membrana reseca se abre y el vacío de la cámara se escapa por ahí."],
                                                  ["2", "El pistón no levanta la aguja: el pulverizador queda casi tapado al abrir el acelerador."],
                                                  ["34", "El boquerel de alta no alcanza a mandar: la moto no pasa de media y se ahoga a fondo."]]},
    {"t": "Punta del flotador gastada", "p": [["18", "Con los años la punta de caucho se marca y no sella contra su asiento."],
                                              ["3", "El flotador sube y empuja, pero la gasolina sigue entrando: la taza rebosa."],
                                              ["23", "Lo que sobra sale por la [[23|manguera de drenaje]] y puede caer sobre el motor caliente: riesgo de incendio."]]},
    {"t": "Estrangulador olvidado", "p": [["8", "Arrancas en frío y sales sin cerrar la palanca del estrangulador."],
                                          ["17", "El cebador sigue mandando mezcla rica por su paso aparte, con el motor ya caliente."],
                                          ["13", "La moto gasta más, se ahoga en ralentí y la bujía se llena de hollín."]]},
]
ec = {r["tarea"]: r for r in e["cuando"]}
d["cuando"] = [
    {"que": "Cambiar el filtro de aire", "plazo": "Cada 16.000 km", "detalle": "En zonas húmedas o con polvo, antes: un filtro tapado deja la mezcla rica.",
     "cuando": "<b>Cada 16.000 km</b>. En zonas húmedas o con polvo, antes: un filtro tapado deja la mezcla rica.", "fuente": ec["filtro-aire"]["fuente"], "tarea": "filtro-aire"},
    {"que": "Cambiar la bujía", "plazo": "Cada 8.000 km", "detalle": "Revísala a los 4.000: negra de hollín avisa mezcla rica.",
     "cuando": "<b>Cada 8.000 km</b>. Revísala a los 4.000: negra de hollín avisa mezcla rica.", "fuente": ec["bujia"]["fuente"], "tarea": "bujia"},
    {"que": "Revisar el ralentí", "plazo": "1.400 ± 100 rpm", "detalle": "Con el motor caliente; el plazo va en el cuadro del manual.",
     "cuando": "<b>1.400 ± 100 rpm</b>, con el motor caliente. El manual lo pide en su cuadro de mantenimiento.",
     "fuente": f"{MP}: especificaciones (p. 115 del PDF) y fila «Velocidad de ralentí» del programa de mantenimiento (p. 45 del PDF) <span class=\"esq-s-ok\">Seguro</span>"},
    {"que": "Limpiar el carburador", "plazo": "Si prende mal o se apaga", "detalle": "En taller; antes, si la moto estuvo parada más de un mes.",
     "cuando": "<b>Si prende mal o se apaga</b>. En taller; antes, si la moto estuvo parada más de un mes.",
     "fuente": "Práctica de taller: el manual del propietario no le pone plazo. <span class=\"esq-s-ap\">Aprox.</span>"},
]

# ---------------- textos de la página ----------------
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina E-17-1", "titulo": "Carburador · Honda CB 125F",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. E-17-1 del catálogo Honda (columna C, Colombia: carburador AVK3BY A con calentador). La ref. 1 es el juego de empaques."}
d["visor"] = {"titulo": "Carburador de vacío: pistón, aguja, boquereles, flotador, cebador y calentador", "sub": f"Fig. E-17-1 · {len(ORDEN)} números · dibujo TallerYa"}
d["textos"] = {"pestanasAria": "Qué ver del carburador",
               "laminaAria": "Dibujo de lado del carburador de vacío de la Honda CB 125F: paso del aire, cámara del diafragma con su tapa, taza, cebador, válvula de corte de aire y calentador. Cada número abre la ficha de su pieza.",
               "introFunciona": "Cómo mezcla el carburador de vacío la gasolina con el aire, en ocho pasos: el acelerador abre la mariposa y el vacío sube el pistón solo.",
               "introCadenas": "Tres fallas que empiezan chiquitas y terminan en una moto sin fuerza, que gasta de más o que huele a gasolina.",
               "introCuando": "Plazos del manual de tu moto y de la práctica de taller."}
d["textoArmado"] = "<b>Armado, fuera de la moto.</b> El carburador visto de lado: el aire entra por la derecha y sale al motor por la izquierda. Arriba, la tapa del diafragma; lo de adentro (pistón, aguja, boquereles y flotador) se ve con «Transparente» o en la lista."
d["pie"] = "TallerYa · piloto del esquema · carburador Honda CB 125F · 30-nov-2026 · solo local"
d["moto"] = "honda-cb125f"; d["catalogo"] = "honda-cb125f"; d["figura"] = "E17-1"; d["intervalos"] = "honda_cb_125f"; d["lamina"] = L
d["fuentes"] = {
    "seguro": ["Números, nombres, códigos y cantidades de las piezas: catálogo de partes Honda CB125F (GLH125SH), fig. E-17-1 «Carburetor» (pp. 100-101 del catálogo; 39-40 del PDF), columna C; carburador AVK3BY A (16100-KVC-A01), boquerel de alta #108 y de baja #38, calentador y su arnés para Colombia.",
               "Filtro de aire cada 16.000 km y bujía cada 8.000 km: manual del propietario, cuadro de mantenimiento.",
               "Ralentí 1.400 ± 100 rpm (p. 115 del PDF) y uso de la palanca del estrangulador en el arranque en frío (pp. 34-36 del PDF): manual del propietario."],
    "aproximado": ["Vista, proporciones y lugar de cada pieza: deducidos del plano; el arte parte del carburador de vacío de otra lámina TallerYa, y el cebador, la válvula de corte de aire, el soporte del cable y el calentador son dibujos propios.",
                   "Para qué sirven la válvula de corte de aire (9), el collar (21) y el calentador (11): práctica de taller; el catálogo solo los nombra.",
                   "Nivel del flotador, vueltas del tornillo de mezcla y apriete de los tornillos: no vienen en el manual del propietario («manual de servicio»)."],
    "lista": [CITA, f"{MP}."],
}
d["pendientes"] = ["Nivel del flotador, vueltas del tornillo de mezcla y aprietes: falta el manual de servicio de la CB 125F.",
                   "Plazo de la revisión del ralentí: el cuadro de mantenimiento del manual (p. 45 del PDF) es gráfico y no se pudo leer el kilometraje.",
                   "Función exacta del collar (21), según el plano junto al calentador.",
                   "El catálogo no vende la membrana aparte del pistón de vacío (15): confirmar con un concesionario Honda."]
d["hermana"] = "apache-carburador"
_s = json.dumps({k: v for k, v in d.items() if k != "remapeo"}, ensure_ascii=False)
for malo in ("\\u0001", "\u0001", "TVS", "Apache", "Sport", "Boxer", "Auteco", "cortina", "Cortina", "campana\"", "fig. 14", "N9042580", "M1040340", "India", "inyección", "1A"):
    assert malo not in _s, (malo, _s[max(0, _s.find(malo) - 120):_s.find(malo) + 40])
guardar(L, d)
final(L)
