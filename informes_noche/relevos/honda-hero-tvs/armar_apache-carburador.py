"""TVS Apache RTR 160 4V · carburador de vacío (fig. 14). Parte de datos/apache-carburador.remap.json (remapeo de sport100-carburador)."""
import sys, json, os, re, copy
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import M, ficha, guardar, final
L = "apache-carburador"
d = json.load(open(os.path.join(M, "datos", L + ".remap.json"), encoding="utf8"))
e = json.load(open(os.path.join(M, "datos", L + ".esqueleto.json"), encoding="utf8"))
CITA = "Catálogo de partes TVS Apache RTR 160 4V (Colombia, 2026), fig. 14 «Carburador», pp. 19-20 del catálogo (pp. 35-36 del PDF), versión actual (1A)"
MP = "Manual de usuario TVS Apache RTR 160 4V TFT (India, en inglés; versión de inyección)"

# ---------------- arte ----------------
a = open(os.path.join(M, "datos", L + "-arte.remap.js"), encoding="utf8").read()
a = re.sub(r"^/\*.*?\*/\n", """/* Arte del carburador de vacío de la TVS Apache RTR 160 4V (fig. 14 del catálogo TVS Colombia), a partir del carburador de otra lámina TallerYa: dibujos propios.
   Vista de lado: el paso del aire va horizontal (motor a la izquierda, filtro a la derecha) y la torre vertical, con la cámara del diafragma arriba:
   tapa → resorte → diafragma y campana → aguja, y la taza con su flotador abajo. Cada función recibe (x,y) = centro.
   Exporta las funciones que nombra el JSON, las defs y «Cómo funciona» con aplicar(s,$). */
""", a, count=1, flags=re.S)
viejo_torre = re.search(r'  <rect x="\$\{x-32\}" y="\$\{y-108\}".*?\n  <rect x="\$\{x-38\}" y="\$\{y-116\}".*?\n', a).group(0)
a = a.replace(viejo_torre, """  <rect x="${x-30}" y="${y-96}" width="60" height="72" fill="url(#cbAlumV)" stroke="#2c3236"/>
  <path d="M${x-60} ${y-118} h120 v14 q0 8 -10 10 h-100 q-10 -2 -10 -10 Z" fill="url(#cbAlum)" stroke="#2c3236"/>
  <line x1="${x-56}" y1="${y-113}" x2="${x+56}" y2="${y-113}" stroke="#eef1f2" stroke-opacity=".5" stroke-width="1.5"/>
""")
a = a.replace("/* ---------- cuerpo (1): paso del aire, torre de la cortina, bloque de los chiclés ---------- */",
              "/* ---------- cuerpo (1A): paso del aire, torre con la mitad de abajo de la cámara del diafragma, bloque de los boquereles ---------- */")
for fn in ("arteAislador", "arteIman", "arteCable", "arteTapon", "arteConexChoke", "arteValvChoke", "arteBaseBoq", "arteTapa", "arteCortina"):
    a = re.sub(r"function " + fn + r"\(.*?\n\}\n", "", a, count=1, flags=re.S)
for com in (r"/\* ---------- aislador \(2\).*?\*/\n", r"/\* ---------- sensor \(13, 14\).*?\*/\n", r"/\* ---------- tapa \(16\).*?\*/\n",
            r"/\* ---------- cortina \(12\).*?\*/\n", r"/\* ---------- piezas propias de la Sport 100.*?\*/\n"):
    a = re.sub(com, "", a, count=1, flags=re.S)
a = a.replace("/* ---------- aguja (18) con su seguro ---------- */", "/* ---------- aguja (11) con su pin ---------- */")
a = a.replace("/* ---------- chiclé y difusor (10), boquerel de baja (19), aguja de la flota (20), flota (21) ---------- */",
              "/* ---------- boquerel de alta (26), boquerel de baja (27), aguja del flotador (31), flotador (32) ---------- */")
a = a.replace("/* ---------- taza (1, parte del cuerpo) ---------- */", "/* ---------- taza (36) ---------- */")
a = a.replace("/* ---------- tornillos de lado: dir 1 = cabeza a la izquierda; con resorte (7, 8) ---------- */", "/* ---------- tornillos de lado: dir 1 = cabeza a la izquierda; con resorte (22, 30) ---------- */")
a = a.replace("/* tornillo vertical de la taza (11), cabeza abajo */", "/* tornillo vertical de la taza (38), cabeza abajo */")
a = a.replace("/* pares: tornillos del aislador (9) y de la taza (11); anillos de canto (5) */", "/* pares: tornillos de la taza (38); anillos de canto (14, 35) */")
PROPIAS = r"""/* ---------- piezas propias del carburador de vacío: tapa (3), diafragma (12), campana (13), soporte de la aguja (6), pulverizador (23), pasador (34) ---------- */
function arteTapaDiaf(x,y){
  return `<g filter="url(#cbSombra)"><path d="M${x-62} ${y} v-10 q0 -22 26 -26 h72 q26 4 26 26 v10 Z" fill="url(#cbAlum)" stroke="#2c3236"/>
  <rect x="${x-78}" y="${y-8}" width="156" height="8" rx="3" fill="#c3c9cc" stroke="#2c3236"/>
  <path d="M${x-30} ${y-30} q30 -6 60 0" stroke="#eef1f2" stroke-opacity=".6" stroke-width="2" fill="none"/>
  <circle cx="${x+40}" cy="${y-18}" r="3" fill="#2c3236"/></g>`;
}
function arteDiafragma(x,y){
  return `<g filter="url(#cbSombra)"><path d="M${x-62} ${y-3} h124 v6 h-124 Z" fill="#1b1e20" stroke="#6d777c" stroke-width=".8"/>
  <g class="esq-oculto-arm"><path d="M${x-56} ${y} q12 12 28 12 h56 q16 0 28 -12" fill="none" stroke="#2b2f31" stroke-width="3.5"/>
  <rect x="${x-34}" y="${y+9}" width="68" height="5" rx="2" fill="#3a3f42" stroke="#6d777c" stroke-width=".6"/></g>${toque(x-64,y-9,128,22)}</g>`;
}
function arteCampana(x,y){
  return `<g class="esq-oculto-arm" filter="url(#cbSombra)"><path d="M${x-24} ${y-36} h48 v66 q0 10 -10 10 h-28 q-10 0 -10 -10 Z" fill="url(#cbAcero)" stroke="#2a3034"/>
  <path d="M${x-34} ${y-44} h68 v8 h-68 Z" fill="#aeb6ba" stroke="#2a3034"/>
  <ellipse cx="${x}" cy="${y-36}" rx="16" ry="4" fill="#1b1f22"/>
  <circle cx="${x+12}" cy="${y+30}" r="3.4" fill="#14181a" stroke="#6d777c" stroke-width=".6"/>
  <rect x="${x-3}" y="${y+8}" width="6" height="30" fill="#2a3034" opacity=".6"/></g>`;
}
"""
a = a.replace("function arteSoporte(", PROPIAS + "function arteSoporte(", 1)
FN = r"""/* ---------- Cómo funciona: corte del carburador de vacío ---------- */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Corte del carburador de vacío: el acelerador abre la mariposa, el vacío sube la campana con su diafragma y su aguja, y el flotador cierra la entrada de gasolina cuando la taza se llena</title>
  <style>
    #cbf-camp,#cbf-flota{transition:transform .8s cubic-bezier(.5,0,.3,1)}
    #cbf-mar{transition:transform .8s;transform-origin:90px 145px}
    #cbf-res{transition:transform .8s;transform-origin:200px 6px}
    #cbf-diaf{transition:d .8s}
    #cbf-gas{transition:y .8s,height .8s}
    #cbf-acel,#cbf-vacb{transition:width .8s}
    .esq-cbf-on{transition:opacity .5s}
  </style>
  <rect width="900" height="440" fill="#151a1c"/>
  <!-- paso del aire -->
  <rect x="16" y="110" width="444" height="70" fill="#22292c" stroke="#8f989d" stroke-width="2"/>
  <g class="esq-cbf-on" id="cbf-aire"><path d="M450 145 h-90 m12 -9 l-12 9 l12 9" stroke="#7fd0ff" stroke-width="4" fill="none"/><path d="M140 145 h-100 m12 -9 l-12 9 l12 9" stroke="#7fd0ff" stroke-width="4" fill="none"/></g>
  <!-- torre y cámara del diafragma: arriba la tapa (vacío), abajo el aire a presión normal -->
  <rect x="160" y="52" width="80" height="60" fill="#2a3235" stroke="#8f989d" stroke-width="2"/>
  <path d="M110 52 V22 Q110 6 128 6 H272 Q290 6 290 22 V52 Z" fill="#2a3235" stroke="#8f989d" stroke-width="2"/>
  <rect x="110" y="52" width="180" height="14" fill="#262d30" stroke="#8f989d" stroke-width="2"/>
  <path d="M410 110 V60 H290" stroke="#7fd0ff" stroke-width="3" fill="none" stroke-dasharray="6 4" opacity=".75"/>
  <!-- taza con la gasolina -->
  <path d="M60 215 h300 v135 q0 20 -20 20 h-260 q-20 0 -20 -20 Z" fill="#20272a" stroke="#8f989d" stroke-width="2"/>
  <rect id="cbf-gas" x="64" y="246" width="292" height="120" fill="url(#cbGas)"/>
  <!-- pulverizador y boquerel de alta -->
  <rect x="193" y="180" width="14" height="84" fill="#8d6a22" stroke="#f0cf72"/>
  <path d="M187 262 h26 v16 h-26 Z" fill="url(#cbLaton)" stroke="#5a4313"/>
  <!-- boquerel de baja y su conducto, que sale junto a la mariposa -->
  <path d="M100 300 V196 H120 V180" stroke="#f0cf72" stroke-width="7" fill="none"/>
  <rect x="94" y="268" width="12" height="34" fill="url(#cbLaton)" stroke="#5a4313"/>
  <!-- entrada de gasolina y asiento de la aguja del flotador -->
  <path d="M470 197 H310 V206" stroke="#9aa3a8" stroke-width="10" fill="none"/>
  <g class="esq-cbf-on" id="cbf-entra" opacity="0"><path d="M292 206 v22 m-7 -9 l7 9 l7 -9" stroke="#ffd36b" stroke-width="4" fill="none"/></g>
  <g id="cbf-flota"><rect x="230" y="232" width="100" height="30" rx="9" fill="url(#cbPlast)" stroke="#6d6a5e"/>
    <rect x="304" y="206" width="12" height="26" fill="#c9cfd2" stroke="#2a3034"/><path d="M304 206 l6 -6 l6 6 Z" fill="#1d1d1d"/></g>
  <!-- mariposa: la abre el cable del acelerador -->
  <g id="cbf-mar"><rect x="86" y="114" width="8" height="62" rx="3" fill="#c9cfd2" stroke="#2a3034"/></g>
  <circle cx="90" cy="145" r="4" fill="#5d676d"/>
  <!-- campana con su aguja: la sube el vacío -->
  <g id="cbf-camp"><rect x="166" y="52" width="68" height="122" fill="#b6bec2" stroke="#2a3034"/>
    <circle cx="214" cy="164" r="5" fill="#14181a"/>
    <path d="M198 174 h4 l-1 70 h-2 Z" fill="#dfe4e6" stroke="#2a3034" stroke-width=".6"/>
    <g class="esq-cbf-on" id="cbf-vac" opacity="0"><path d="M214 156 V70" stroke="#ff8a7a" stroke-width="3" stroke-dasharray="5 5"/><path d="M207 80 l7 -10 l7 10" stroke="#ff8a7a" stroke-width="3" fill="none"/></g></g>
  <path id="cbf-diaf" d="M110 54 Q150 54 166 54 H234 Q250 54 290 54" stroke="#0d0f10" stroke-width="5" fill="none"/>
  <path id="cbf-res" d="M185 8 L215 14 L185 20 L215 26 L185 32 L215 38 L185 44 L200 50" stroke="#9fb0b8" stroke-width="3" fill="none"/>
  <g class="esq-cbf-on" id="cbf-roto" opacity="0"><path d="M252 44 l10 10 m0 -10 l-10 10" stroke="#ff5d4d" stroke-width="4"/></g>
  <!-- rocío de gasolina -->
  <g class="esq-cbf-on" id="cbf-baja" opacity="0"><circle cx="118" cy="168" r="4" fill="#ffd36b"/><circle cx="108" cy="160" r="3" fill="#ffd36b"/><circle cx="98" cy="152" r="2.5" fill="#ffd36b"/></g>
  <g class="esq-cbf-on" id="cbf-alta" opacity="0"><circle cx="196" cy="165" r="5" fill="#ffd36b"/><circle cx="180" cy="152" r="4" fill="#ffd36b"/><circle cx="160" cy="146" r="4" fill="#ffd36b"/><circle cx="140" cy="140" r="3" fill="#ffd36b"/><circle cx="120" cy="148" r="3" fill="#ffd36b"/></g>
  <g class="esq-cbf-on" id="cbf-rebose" opacity="0"><path d="M352 372 q6 12 0 18 q-6 -6 0 -18Z" fill="#ffd36b"/><path d="M340 392 q5 10 0 15 q-5 -5 0 -15Z" fill="#ffd36b"/></g>
  <!-- rótulos -->
  <text class="esq-fn-et" x="300" y="44">Diafragma</text>
  <text class="esq-fn-et" x="300" y="98">Campana</text>
  <text class="esq-fn-et" x="420" y="98" data-xm="400" data-ym="98">Aire</text>
  <text class="esq-fn-et" x="16" y="56">Al motor</text>
  <text class="esq-fn-et" x="16" y="98">Mariposa</text>
  <text class="esq-fn-et" x="330" y="230" data-xm="320" data-ym="200">Gasolina</text>
  <text class="esq-fn-et" x="16" y="402">Boquerel de baja</text>
  <text class="esq-fn-et" x="190" y="428">Boquerel de alta</text>
  <text class="esq-fn-et" x="262" y="402">Flotador</text>
  <text class="esq-fn-et" x="248" y="196" data-xm="232" data-ym="434">Aguja del flotador</text>
  <path d="M100 384 V304 M206 408 V280 M300 384 V300" stroke="#8f989d" stroke-width="1.5" stroke-dasharray="3 3"/>
  <g id="fnCorte">
    <text id="cbf-pct" class="esq-fn-et" x="500" y="164">Acelerador 0 %</text>
    <rect x="500" y="176" width="280" height="26" rx="6" fill="#22292c" stroke="#5d676d"/>
    <rect id="cbf-acel" x="504" y="180" width="0" height="18" rx="3" fill="#e2b33f"/>
    <text class="esq-fn-et" x="500" y="246">Vacío sobre el diafragma</text>
    <rect x="500" y="258" width="280" height="26" rx="6" fill="#22292c" stroke="#5d676d"/>
    <rect id="cbf-vacb" x="504" y="262" width="0" height="18" rx="3" fill="#ff8a7a"/>
    <text id="cbf-est" class="esq-fn-et" x="500" y="340">En reposo</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const c=(v,m)=>Math.max(0,Math.min(m||1,v));
  const a=c(s.acel||0), v=c(s.vacio||0), n=c(s.nivel==null?1:s.nivel,1.15), r=f(v*34);
  $("cbf-camp").style.transform=`translate(0px,${-r}px)`;
  $("cbf-res").style.transform=`scaleY(${((46-r)/46).toFixed(3)})`;
  $("cbf-diaf").setAttribute("d",`M110 54 Q150 54 166 ${f(54-r)} H234 Q250 54 290 54`);
  $("cbf-mar").style.transform=`rotate(${f(8+a*76)}deg)`;
  const top=366-n*120; $("cbf-gas").setAttribute("y",f(top)); $("cbf-gas").setAttribute("height",f(370-top));
  $("cbf-flota").style.transform=`translate(0px,${f((1-Math.min(n,1))*120)}px)`;
  $("cbf-acel").setAttribute("width",f(a*272)); $("cbf-vacb").setAttribute("width",f(v*272));
  $("cbf-pct").textContent="Acelerador "+Math.round(a*100)+" %";
  $("cbf-est").textContent=s.estado||"";
  $("cbf-aire").style.opacity=s.aire===false?0:1;
  for(const k of ["entra","baja","alta","rebose","vac","roto"]) $("cbf-"+k).style.opacity=s[k]?1:0;
}
"""
a = re.sub(r"/\* ---------- Cómo funciona: corte del carburador ---------- \*/.*?\nfunction fnAplicar\(s,\$\)\{.*?\n\}\n", lambda m: FN, a, count=1, flags=re.S)
a = re.sub(r"return \{defs:DEFS,.*?\};", "return {defs:DEFS,arteCuerpo,arteTaza,arteOringLado,arteTornillo,arteTornTaza,arteTapaDiaf,arteDiafragma,arteCampana,arteAguja,arteChicle,arteBoquerel,arteAgujaFlota,arteFlota,arteTornTaza2,arteAnilloH,arteSoporte,artePulv,artePasadorH,funciona:{svg:FN_SVG,aplicar:fnAplicar}};", a, count=1, flags=re.S)
a = a.replace("const arteTornillo2=(x,y,dir,largo,dy)=>arteTornillo(x,y,dir,largo,0,8)+arteTornillo(x,y+dy,dir,largo,0,8);\n", "")
for malo in ("Sport", "Boxer", "choke", "Cortina", "cortina", "aislador"):
    assert malo not in a, (malo, a[max(0, a.find(malo) - 80):a.find(malo) + 40])
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(a)

# ---------------- piezas ----------------
viejas = {p["id"]: p for p in d["piezas"]}
def V(i, **kw):
    p = copy.deepcopy(viejas[i]); p.update(kw); return p
def C(i, comun, p, anc, et, vis="exp", oculto=False):
    q = {"id": i, "n": i, "comun": comun, "p": p, "anc": anc, "et": et, "vis": vis}
    if oculto: q["oculto"] = True
    return q
def A(i, arte, args, anc, et, vis="exp"):
    return {"id": i, "n": i, "arte": arte, "args": args, "anc": anc, "et": et, "vis": vis}
v21 = copy.deepcopy(viejas["21"]); v21["p"].pop("copias", None)
v20 = copy.deepcopy(viejas["20"]); v20["p"].pop("copias", None)
v19 = copy.deepcopy(viejas["19"]); v19["p"].pop("copias", None)
d["piezas"] = [
    viejas["38"], viejas["1A"], viejas["36"], viejas["35"],
    viejas["4"],
    A("13", "arteCampana", [430, 250], [454, 250], [44, 0]),
    viejas["11"], viejas["26"], viejas["27"], viejas["32"], viejas["31"],
    A("14", "arteAnilloH", [430, 210, 36, 1], [466, 210], [40, 0]),
    A("12", "arteDiafragma", [430, 199], [480, 199], [44, -6], vis="arm"),
    A("3", "arteTapaDiaf", [430, 196], [400, 180], [-30, -38], vis="arm"),
    C("2", "tornillo", {"x": 358, "y": 186, "cabeza": 6, "largo": 16, "d": 6, "eje": "vertical", "copias": [[144, 0]]}, [358, 186], [-34, 8], vis="arm"),
    viejas["22"], viejas["30"],
    C("28", "resorte", {"x": 484, "y": 262, "r": 5, "largo": 14, "vueltas": 5, "eje": "horizontal"}, [484, 262], [-40, 36], oculto=True),
    C("29", "arandela", {"x": 470, "y": 262, "r": 6, "ri": 3, "e": 1.5, "material": "plast", "eje": "horizontal"}, [470, 262], [-20, -30], oculto=True),
    viejas["6"], viejas["7"], V("8", et=[-40, 20]), V("9", et=[-40, -4]),
    C("5", "tornillo", {"x": 424, "y": 256, "cabeza": 3.5, "largo": 8, "d": 3, "eje": "vertical", "copias": [[12, 0]]}, [424, 256], [-40, -18], oculto=True),
    v20, v19, v21,
    viejas["23"],
    C("24", "oring", {"x": 430, "y": 376, "r": 5, "g": 2, "eje": "horizontal"}, [430, 376], [-40, 0], oculto=True),
    viejas["34"],
    C("33", "tornillo", {"x": 470, "y": 420, "cabeza": 4, "largo": 8, "d": 3, "eje": "vertical"}, [470, 420], [40, 0], oculto=True),
    viejas["40"],
    C("15", "pasador", {"x": 352, "y": 250, "r": 2, "largo": 12, "eje": "vertical"}, [352, 250], [-34, -10], oculto=True),
    C("16", "arandela", {"x": 352, "y": 264, "r": 7, "ri": 3, "e": 2, "eje": "horizontal"}, [352, 264], [-34, 0], oculto=True),
    C("17", "oring", {"x": 352, "y": 278, "r": 6, "g": 2, "eje": "horizontal", "copias": [[0, 12]]}, [352, 278], [-34, 10], oculto=True),
    C("50", "tornillo", {"x": 330, "y": 312, "cabeza": 3.5, "largo": 8, "d": 3, "copias": [[0, 16]]}, [330, 312], [-30, 0], oculto=True),
    C("51", "placa", {"x": 482, "y": 302, "contorno": [[-12, -6], [12, -6], [12, 6], [-12, 6]], "huecos": [[-6, 0, 2], [6, 0, 2]], "e": 2, "material": "acero"}, [482, 302], [30, -16], vis="arm"),
    A("41", "arteTornillo", [514, 332, -1, 22, 0, 6], [514, 332], [30, 10], vis="arm"),
    viejas["37"], viejas["39"],
]
# posiciones del despiece (destino absoluto) → movimientos
DEST = {"2": (358, 38), "3": (430, 70), "4": (430, 118), "12": (430, 150), "13": (430, 214), "14": (540, 214),
        "5": (600, 122), "6": (600, 142), "7": (640, 150), "11": (600, 214), "9": (652, 184), "8": (652, 214),
        "38": (370, 595), "36": (430, 545), "35": (430, 452), "37": (574, 564), "39": (322, 633),
        "33": (205, 542), "34": (255, 540), "32": (257, 483), "31": (223, 455),
        "26": (318, 519), "23": (221, 522), "24": (221, 494), "27": (564, 532), "41": (612, 342),
        "22": (333, 365), "21": (286, 384), "19": (229, 368), "20": (193, 324), "30": (590, 272), "28": (548, 272), "29": (530, 272),
        "40": (616, 340), "15": (290, 226), "16": (290, 252), "17": (290, 278), "50": (246, 300), "51": (560, 300)}
def pos(i):
    p = next(q for q in d["piezas"] if q["id"] == i)
    if "p" in p: return p["p"]["x"], p["p"]["y"]
    return p["args"][0], p["args"][1]
def mv(*ids): return {i: [DEST[i][0] - pos(i)[0], DEST[i][1] - pos(i)[1]] for i in ids}

# ---------------- pasos ----------------
d["pasos"] = [
    {"t": "<b>Fuera de la moto.</b> Afloja el cable del acelerador. Motor frío, llave cerrada, sin chispas: vacía la taza por el [[37|drenaje]] y su [[39|manguera]]. Suelta la manguera de gasolina sobre un trapo y el [[40|respiradero]]. Al armar: que no gotee.", "m": mv("40")},
    {"t": "<b>Tapa.</b> Quita los dos [[2|tornillos]] sujetando la [[3|tapa]] con el dedo: el [[4|resorte]] la empuja. Levántala derecha. Al armar: el resorte centrado en la campana y los tornillos parejos, sin pasarte.", "m": mv("2", "3", "4")},
    {"t": "<b>Diafragma y campana.</b> Saca la [[13|campana]] tomándola del cuerpo, nunca del [[12|diafragma]]: se rasga. Míralo contra la luz; con un poro, va nuevo. Saca el [[14|anillo]]. Al armar: la pestaña del diafragma en su muesca.", "m": mv("12", "13", "14")},
    {"t": "<b>Aguja.</b> Dentro de la campana, quita los [[5|tornillos]] y la [[6|platina]]; saca el [[7|resorte]] y la [[11|aguja]] con su [[9|pin]] y su [[8|arandela]]. Al armar: el pin en la misma ranura y la aguja recta.", "m": mv("5", "6", "7", "11", "9", "8")},
    {"t": "<b>Taza.</b> Motor frío, sin chispas, trapo debajo: quita los [[38|tornillos]] y baja la [[36|taza]] con su [[35|empaque]]; el [[37|drenaje]] y su [[39|manguera]] salen solo si gotean. Al armar: empaque nuevo y que no gotee antes de prender.", "m": mv("38", "36", "35", "37", "39")},
    {"t": "<b>Flotador.</b> Afloja el [[33|tornillo]] que traba el [[34|pasador]], sácalo y levanta el [[32|flotador]] con su [[31|aguja]] colgada. Mira la punta: con un escalón o rayas no sella y la taza rebosa.", "m": mv("33", "34", "32", "31")},
    {"t": "<b>Boquereles.</b> Desenrosca el [[26|boquerel de alta]] y el [[27|de baja]]; saca el [[23|pulverizador]] con su [[24|o-ring]] y el [[41|tornillo del boquerel]]. Límpialos con limpiador y aire, nunca con alambre: agranda el orificio.", "m": mv("26", "27", "23", "24", "41")},
    {"t": "<b>Ajuste.</b> Cierra suave la [[22|aguja de aire]] contando las vueltas; sácala con [[21|resorte]], [[20|arandela]] y [[19|o-ring]], y el [[30|tornillo del ralentí]] con [[28|resorte]] y [[29|arandela]]. Al armar: mismas vueltas.", "m": mv("22", "21", "20", "19", "30", "28", "29")},
    {"t": "<b>Cuerpo.</b> Sopla los pasos con limpiador y aire. Los [[50|tornillos]] de la mariposa, la [[51|platina]], el [[15|pin]], el [[16|empaque]] y los [[17|o-rings]] salen solo si cambias su pieza. Al armar: o-rings nuevos.", "m": mv("50", "51", "15", "16", "17")},
]
for p in d["pasos"]:
    assert len(p["t"]) <= 250, (len(p["t"]), p["t"][:40])
d["sujeta"] = {"2": ["3", "4", "12", "13", "14"], "3": ["4", "12", "13"], "13": ["11", "5", "6", "7", "8", "9"], "5": ["6", "7", "11", "9", "8"],
               "38": ["36", "35", "33", "34", "32", "31", "26", "23", "24", "27"], "36": ["33", "34", "32", "31", "26", "23", "24", "27"],
               "33": ["34", "32", "31"], "34": ["32", "31"], "26": ["23", "24"]}

# ---------------- grupos ----------------
d["v2"]["grupos"] = [
    {"id": "tapa", "nombre": "Tapa y resorte", "corto": "Tapa", "piezas": ["3", "2", "4"], "torn": [], "pasos": [1], "marca": [430, 150]},
    {"id": "campana", "nombre": "Diafragma, campana y aguja", "corto": "Campana", "piezas": ["12", "13", "14", "11", "5", "6", "7", "8", "9"], "torn": [], "pasos": [2, 3], "marca": [520, 199]},
    {"id": "cuerpo", "nombre": "Cuerpo y mangueras", "corto": "Cuerpo", "piezas": ["1A", "40", "51", "15", "16", "17", "50"], "torn": [], "pasos": [0, 8], "marca": [330, 336]},
    {"id": "chicles", "nombre": "Boquereles y pulverizador", "corto": "Boquereles", "piezas": ["26", "27", "23", "24", "41"], "torn": [], "pasos": [6], "marca": [548, 340]},
    {"id": "ajuste", "nombre": "Tornillos de ajuste", "corto": "Ajuste", "piezas": ["22", "21", "20", "19", "30", "28", "29"], "torn": [], "pasos": [7]},
    {"id": "taza", "nombre": "Taza, flotador y drenaje", "corto": "Taza", "piezas": ["36", "35", "38", "37", "39", "32", "31", "34", "33"], "torn": [], "pasos": [4, 5]},
]
d["v2"]["con3d"] = ["13", "11", "26"]
d["v2"]["toqueExtra"] = ["31"]
d["v2"]["inicio"] = "Piezas del carburador"
d["v2"].pop("deriva", None)
d["kits"] = {"1": ["1A"]}
d["ocultas"] = ["4", "13", "11", "26", "27", "32", "31", "14"]
d["carcasas"] = [{"id": "1A", "transparente": 0.3, "rayosx": 0.2}, {"id": "36", "transparente": 0.3, "rayosx": 0.2}, {"id": "3", "transparente": 0.3, "rayosx": 0.2}]
d["perfiles"] = {"campana13": [[0, 0], [12, 0], [12, 33], [17, 33], [17, 37], [0, 37]], "aguja18": d["perfiles"]["aguja18"], "chicle10": d["perfiles"]["chicle10"]}

# ---------------- fichas ----------------
porref = e["fichas"]
d["fichas"] = {}; d["nombres"] = {}
TALLER = ["ap", "Función, fallas y decisión: práctica de taller."]
def F(ref, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, ok=("que",), cat=None, extra=None):
    ef = porref[ref]
    certeza = [["ok", CITA]] + ([extra] if extra else []) + [TALLER]
    cd = {k: ("ok" if k in ok else "ap") for k in ("que", "sirve", "sintomas", "fallas", "porque", "cuando")}
    ficha(d, ref, nombre=nombre, cat=cat or ef["cat"], codigo=ef.get("codigo", ""), que=que, sirve=sirve, sintomas=sintomas, fallas=fallas,
          decision=decision, porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta, certeza=certeza, certezaDe=cd)
PLANO = ["ap", "Lugar dentro del carburador: según el plano de la fig. 14; el catálogo no dice para qué es."]

F("1A", "Cuerpo del carburador", "El cuerpo de aluminio con el paso del aire, la mariposa, la mitad de abajo de la cámara del diafragma y los pasos de los boquereles. Es la versión actual.",
  "Mezcla el aire con la gasolina: por dentro lleva los pasos finos que alimentan los boquereles.",
  ["Prende mal o se apaga en ralentí aunque limpiaste los boquereles.", "Huele a gasolina o gotea por una unión."],
  [["mugre", "La gasolina vieja deja barniz que tapa los pasos finos."], ["golpe", "Una oreja o una rosca rota por apretar de más."]], "repara",
  "Se limpia con limpiador y aire; con una rosca o la cámara dañada, va el carburador completo.", "taller",
  "Límpialo si prende mal o se apaga después de que la moto estuvo parada.", ["Pasos tapados → ralentí que se cae → la moto se apaga en los semáforos."], ["36", "13", "26", "22"],
  cat=porref["1A"]["cat"] + " · la versión hasta 2020 es la ref. 1 (N9042580)")
F("2", "Tornillos de la tapa", "Dos tornillos que sujetan la [[3|tapa]] del diafragma al cuerpo.", "Aprietan la tapa contra el borde del [[12|diafragma]] para que la cámara no pierda vacío.",
  ["Tapa floja: la campana sube a medias y la moto no pasa de media."], [["maluso", "Se aprietan de más y se barre la rosca del cuerpo."]], "reutiliza",
  "Se vuelven a usar si la cabeza y la rosca están sanas.", "media", "Revísalos cada vez que destapes el carburador.",
  ["Tornillo flojo → la cámara pierde vacío → la moto no acelera."], ["3", "12"])
F("3", "Tapa del diafragma", "La tapa redonda de arriba del carburador, con dos [[2|tornillos]]: cierra la cámara del [[12|diafragma]].",
  "Encierra el vacío encima del diafragma y le da apoyo al [[4|resorte]] que empuja la [[13|campana]] hacia abajo.",
  ["La moto no pasa de media aceleración.", "Grieta o golpe en la tapa."], [["golpe", "Una caída la raja y la cámara pierde vacío."]], "reutiliza",
  "Sana se vuelve a usar; rajada o torcida, va nueva.", "media", "Revísala cada vez que la quites: el borde debe asentar parejo.",
  ["Tapa rajada → la campana no sube → la moto se queda sin fuerza arriba."], ["2", "4", "12"])
F("4", "Resorte del diafragma", "El resorte largo entre la [[3|tapa]] y la [[13|campana]].",
  "Empuja la campana hacia abajo: así solo sube cuando hay vacío suficiente, y baja sola al soltar el acelerador.",
  ["La moto se ahoga al abrir rápido el acelerador.", "Responde lento al soltar."], [["fatiga", "Con los años pierde fuerza, o alguien lo cortó."]], "reutiliza",
  "Se cambia solo si está corto, torcido o cortado.", "media", "Revísalo cuando saques la campana.",
  ["Resorte vencido → la campana sube de golpe → la moto se ahoga al acelerar."], ["3", "13"])
F("5", "Tornillos de la platina", "Dos tornillos pequeños dentro de la [[13|campana]] que sujetan la [[6|platina]] de la aguja.",
  "Mantienen la [[11|aguja]] en su sitio dentro de la campana.", ["La aguja baila o se sale de la campana."],
  [["maluso", "Se barren con un destornillador que no es justo."]], "reutiliza", "Sanos se vuelven a usar; barridos, van nuevos.", "media",
  "Revísalos cuando cambies la aguja.", ["Tornillo flojo → la aguja se corre → mezcla rica o pobre."], ["6", "11"])
F("6", "Platina de la aguja", "La platina que tapa la aguja por dentro de la [[13|campana]], con dos [[5|tornillos]].",
  "Sujeta la [[11|aguja]] y su [[7|resorte]] para que suban y bajen con la campana.", ["Mezcla rica o pobre aunque los boquereles estén limpios."],
  [["desgaste", "Se dobla al armar a la fuerza."]], "reutiliza", "Plana se vuelve a usar; doblada, va nueva.", "media",
  "Revísala cuando cambies la aguja.", ["Platina doblada → la aguja queda alta → mezcla rica."], ["5", "7", "11"])
F("7", "Resorte de la aguja", "El resorte pequeño encima de la [[11|aguja]], debajo de la [[6|platina]].", "Aprieta la aguja hacia abajo para que no vibre dentro de la campana.",
  ["Aceleración irregular a media marcha."], [["perdida", "Se pierde al desarmar: es pequeño."]], "reutiliza", "Se vuelve a usar; si se pierde, va nuevo.", "media",
  "Cuídalo cuando saques la aguja.", ["Sin resorte → la aguja vibra y se gasta → mezcla irregular."], ["11", "6"])
F("8", "Arandela plástica de la aguja", "La arandela plástica de la [[11|aguja]], junto a su [[9|pin]].", "Apoya la aguja en el fondo de la campana y la deja centrar.",
  ["Aguja con juego dentro de la campana."], [["desgaste", "Se aplasta o se raja con los años."]], "cambia", "Es barata: aplastada o rajada, va nueva.", "media",
  "Revísala cuando cambies la aguja.", ["Arandela rota → la aguja queda torcida → gasta el pulverizador."], ["11", "9"])
F("9", "Pin de la aguja", "El pin que va en una de las ranuras de la [[11|aguja]].",
  "Fija la altura de la aguja: en una ranura más alta o más baja cambia la mezcla a media aceleración.",
  ["Mezcla rica o pobre a media aceleración después de una limpieza."], [["mal ajuste", "Se cambia de ranura al armar sin anotar dónde estaba."]], "reutiliza",
  "Se vuelve a usar en la misma ranura; la ranura de fábrica va en el manual de servicio.", "media", "Anota su ranura antes de sacarlo.",
  ["Pin en otra ranura → mezcla rica → bujía negra y más consumo."], ["11", "8"])
F("11", "Aguja del carburador", "La aguja cónica que cuelga de la [[13|campana]] y entra en el [[23|pulverizador]].",
  "Sube con la campana y, como es cónica, destapa más el pulverizador: dosifica la gasolina a media aceleración.",
  ["Mezcla rica: humo negro y bujía con hollín.", "Tirones a media marcha."], [["desgaste", "La punta se gasta de un lado por el roce con el pulverizador."]], "cambia",
  "Gastada no se repara: va nueva, y revisa el pulverizador.", "media", "Revísala cuando limpies el carburador.",
  ["Aguja gastada → mezcla rica a media marcha → más consumo."], ["13", "23", "9", "6"])
F("12", "Diafragma", "La membrana de caucho pegada arriba de la [[13|campana]]; su borde queda apretado entre la [[3|tapa]] y el cuerpo.",
  "Separa la cámara de arriba, con vacío, de la de abajo, con aire a presión normal: esa diferencia sube la campana.",
  ["La moto va bien despacio, pero no pasa de media.", "Se ahoga al acelerar a fondo."],
  [["edad", "El caucho se reseca y se raja con la gasolina vieja."], ["maluso", "Se rasga al sacar la campana jalando del caucho."]], "cambia",
  "Un poro ya deja escapar el vacío: no se parcha, va nuevo.", "media", "Míralo contra la luz cada vez que destapes el carburador.",
  ["Diafragma roto → la campana no sube → la moto se queda sin fuerza arriba."], ["13", "3", "4"])
F("13", "Campana", "El cilindro que sube y baja dentro de la torre, con el [[12|diafragma]] arriba y la [[11|aguja]] abajo. No va colgada del cable.",
  "Abre más o menos el paso del aire según el vacío del motor: el acelerador mueve la mariposa y la campana la sigue sola.",
  ["La moto no pasa de media aceleración.", "Tirones al acelerar."],
  [["mugre", "Barniz de gasolina vieja que la frena en la torre."], ["desgaste", "Rayas por polvo que entra sin filtro."]], "repara",
  "Pegada se limpia; rayada o con juego, va nueva.", "media", "Revísala si la moto ya no sube de vueltas como antes.",
  ["Campana pegada → no sube → la moto se queda sin fuerza arriba."], ["12", "4", "11"])
F("14", "Anillo de la campana", "El anillo que el catálogo llama «anillo cortina»; en el plano va entre la [[13|campana]] y el cuerpo.",
  "Ayuda a que la campana asiente sin escapes de vacío; su función exacta va en el manual de servicio.", ["La campana sube a medias."],
  [["edad", "Se endurece o se deforma con los años."]], "cambia", "Es barato: duro o deformado, va nuevo.", "media", "Revísalo cuando saques la campana.",
  ["Anillo deformado → escape de vacío → la campana no sube del todo."], ["13", "12"], extra=PLANO)
F("15", "Pin de seguridad", "Un pin pequeño del cuerpo; en el plano va arriba a la izquierda, junto al [[16|empaque]].",
  "Traba una pieza del cuerpo para que no gire ni se salga; el catálogo no dice cuál.", ["Una pieza del cuerpo con juego."],
  [["perdida", "Se pierde al desarmar."]], "reutiliza", "Se vuelve a usar; si se pierde, va nuevo.", "taller", "Solo sale si cambias la pieza que traba.",
  ["Sin pin → la pieza gira → escape o mal ajuste."], ["16", "1A"], extra=PLANO)
F("16", "Empaque", "Un empaque pequeño del cuerpo; en el plano va arriba a la izquierda, junto al [[15|pin de seguridad]].",
  "Sella esa unión para que no entre aire ni salga gasolina.", ["Humedad de gasolina en esa unión."],
  [["edad", "Se aplasta y se endurece."]], "cambia", "Cuando sale, va nuevo.", "taller", "Cámbialo si gotea o cada vez que lo saques.",
  ["Empaque duro → escape → mezcla pobre o goteo."], ["15", "17", "1A"], extra=PLANO)
F("17", "O-rings del cuerpo", "Dos o-rings del cuerpo; en el plano, uno va junto al [[16|empaque]] y el otro en el eje de la mariposa.",
  "Sellan esas uniones contra el aire y la gasolina.", ["Ralentí que sube y baja.", "Humedad de gasolina en el cuerpo."],
  [["edad", "El caucho se endurece con la gasolina y el calor."]], "cambia", "Van nuevos cada vez que salen.", "taller", "Cámbialos si sacas su pieza.",
  ["O-ring duro → entra aire → ralentí inestable."], ["16", "50", "1A"], extra=PLANO)
F("19", "O-ring de la aguja de aire", "El o-ring pequeño en la punta de la [[22|aguja de aire]].", "Sella la aguja para que no entre aire por la rosca.",
  ["El ralentí no se deja ajustar."], [["edad", "Se endurece o se queda pegado en el fondo del hueco."]], "cambia", "Es barato: va nuevo cada vez que sacas la aguja de aire.", "taller",
  "Cámbialo cuando saques la aguja de aire.", ["O-ring perdido → entra aire → el ralentí no se estabiliza."], ["22", "20"])
F("20", "Arandela de la aguja de aire", "La arandela entre el [[21|resorte]] y el [[19|o-ring]] de la aguja de aire.", "Apoya el resorte y empuja el o-ring contra su asiento.",
  ["El o-ring no sella."], [["perdida", "Se queda en el fondo del hueco al sacar la aguja."]], "reutiliza", "Se vuelve a usar; si se queda adentro, sácala antes de armar.", "taller",
  "Revisa que salga con la aguja de aire.", ["Arandela olvidada adentro → la aguja no asienta → ralentí inestable."], ["22", "19", "21"])
F("21", "Resorte de la aguja de aire", "El resorte en el vástago de la [[22|aguja de aire]].", "Frena la aguja para que no gire con la vibración.",
  ["El ajuste del ralentí se pierde solo."], [["fatiga", "Pierde tensión con los años."]], "reutiliza", "Se cambia si está corto o roto.", "taller",
  "Revísalo cuando saques la aguja de aire.", ["Resorte flojo → la aguja gira sola → el ralentí cambia."], ["22", "20"])
F("22", "Aguja de aire", "El tornillo con punta del costado del cuerpo, con su [[21|resorte]], su [[20|arandela]] y su [[19|o-ring]]: regula la mezcla del circuito de baja.",
  "Al cerrarla o abrirla cambias qué tan rica queda la mezcla en ralentí y casi sin acelerar.",
  ["El ralentí queda inestable después de una limpieza.", "La moto se apaga al soltar el acelerador."],
  [["mal ajuste", "Alguien la movió sin contar vueltas."], ["golpe", "Apretarla a fondo daña la punta y su asiento."]], "reutiliza",
  "Sana se vuelve a usar; las vueltas de fábrica van en el manual de servicio.", "taller", "Ajústala solo si el ralentí queda mal después de limpiar.",
  ["Mal ajustada → el ralentí se cae o el motor queda rico."], ["21", "20", "19", "27"])
F("23", "Pulverizador", "El tubo de bronce con agujeros encima del [[26|boquerel de alta]]; por él entra la [[11|aguja]].",
  "Mezcla la gasolina con un poco de aire antes de soltarla al paso del aire.", ["Mezcla rica a media marcha.", "Tirones al acelerar."],
  [["desgaste", "La aguja lo ovala con el roce."], ["mugre", "Agujeros tapados por barniz."]], "repara",
  "Tapado se limpia; ovalado, va nuevo junto con la aguja.", "taller", "Revísalo cuando cambies la aguja.",
  ["Pulverizador ovalado → mezcla rica → bujía negra."], ["26", "24", "11"])
F("24", "O-ring del pulverizador", "El o-ring que sella el [[23|pulverizador]] en su hueco del cuerpo.", "Evita que pase gasolina por fuera del pulverizador.",
  ["Mezcla rica que no cede con los boquereles limpios."], [["edad", "Se endurece y deja pasar."]], "cambia", "Va nuevo cada vez que sale el pulverizador.", "taller",
  "Cámbialo al sacar el pulverizador.", ["O-ring duro → pasa gasolina de más → mezcla rica."], ["23"])
F("26", "Boquerel de alta", "El chiclé de bronce que se enrosca debajo del [[23|pulverizador]], dentro de la taza.",
  "Su orificio calibrado limita cuánta gasolina pasa con el acelerador abierto.", ["La moto se apaga o tironea al acelerar a fondo.", "Falta de fuerza arriba."],
  [["mugre", "Agua o mugre de la taza lo tapa."], ["maluso", "Limpiarlo con alambre agranda el orificio."]], "repara",
  "Tapado se limpia con limpiador y aire; agrandado, va nuevo del mismo número (el número va en el manual de servicio).", "taller",
  "Límpialo si la moto se apaga al acelerar.", ["Boquerel tapado → mezcla pobre arriba → el motor se calienta."], ["23", "36"])
F("27", "Boquerel de baja", "El chiclé delgado que alimenta el ralentí; se ve al bajar la [[36|taza]].",
  "Deja pasar la poca gasolina del ralentí y del primer toque del acelerador.", ["La moto no se sostiene en ralentí.", "Prende solo con el choke puesto."],
  [["mugre", "Es el orificio más fino: lo tapa primero la gasolina vieja."]], "repara", "Tapado se limpia; si sigue tapado, va nuevo.", "taller",
  "Límpialo si la moto estuvo parada más de un mes.", ["Boquerel tapado → el ralentí se cae → la moto se apaga en los semáforos."], ["22", "36"])
F("28", "Resorte del tornillo del ralentí", "El resorte en el vástago del [[30|tornillo del ralentí]].", "Frena el tornillo para que no gire con la vibración.",
  ["El ralentí cambia solo con los días."], [["fatiga", "Pierde tensión con los años."]], "reutiliza", "Se cambia si está corto o roto.", "media",
  "Revísalo cuando saques el tornillo.", ["Resorte flojo → el tornillo gira → el ralentí sube o baja."], ["30", "29"])
F("29", "Arandela plástica del ralentí", "La arandela plástica del [[30|tornillo del ralentí]].", "Apoya el [[28|resorte]] contra el cuerpo.",
  ["El resorte roza y el tornillo se traba."], [["desgaste", "Se raja con el calor."]], "cambia", "Es barata: rajada, va nueva.", "media",
  "Revísala cuando saques el tornillo.", ["Arandela rota → el resorte se clava → el ajuste se pierde."], ["30", "28"])
F("30", "Tornillo del ralentí", "El tornillo grande con resorte del costado: es el tope de la mariposa.",
  "Fija cuánto queda abierta la mariposa con el acelerador suelto, y así las vueltas del ralentí.", ["Ralentí alto que no baja.", "La moto se apaga al soltar el acelerador."],
  [["mal ajuste", "Se sube para tapar otra falla, como el boquerel de baja tapado."]], "reutiliza",
  "Se ajusta; las rpm del ralentí van en el manual de servicio.", "media", "Ajústalo con el motor caliente, después de limpiar.",
  ["Tope muy abierto → ralentí alto → la moto jala al meter el cambio."], ["28", "29", "22"])
F("31", "Aguja del flotador", "La aguja con punta de caucho que cuelga del [[32|flotador]].", "Cierra la entrada de gasolina cuando la taza se llena.",
  ["Gotea por la manguera de drenaje.", "Huele a gasolina y la bujía se ahoga."],
  [["desgaste", "La punta se marca con los años y deja de sellar."], ["mugre", "Un grano de mugre la deja abierta."]], "cambia",
  "Con escalón o rayas no sella: va nueva.", "taller", "Revísala si la taza rebosa o gotea.",
  ["Aguja que no sella → la taza rebosa → gasolina sobre el motor caliente."], ["32", "34"])
F("32", "Flotador", "El flotador de plástico dentro de la [[36|taza]], con su [[34|pasador]].",
  "Sube con la gasolina y empuja la [[31|aguja]] contra su asiento: mantiene el nivel siempre igual.", ["La taza rebosa.", "La moto se queda sin gasolina a fondo."],
  [["golpe", "Se raja, le entra gasolina y ya no flota."], ["desgaste", "El pasador ovala su oreja."]], "cambia",
  "Rajado o pesado no se repara: va nuevo.", "taller", "Revísalo cuando bajes la taza.", ["Flotador pesado → nivel alto → mezcla rica y goteo."], ["31", "34", "36"])
F("33", "Tornillo del flotador", "El tornillo pequeño que traba el [[34|pasador]] del flotador.", "Evita que el pasador se salga con la vibración.",
  ["El flotador se suelta dentro de la taza."], [["maluso", "Se barre la cabeza con un destornillador que no es justo."]], "reutiliza",
  "Sano se vuelve a usar; barrido, va nuevo.", "taller", "Revísalo cuando saques el flotador.", ["Tornillo flojo → el pasador se sale → la taza rebosa."], ["34", "32"])
F("34", "Pasador del flotador", "El pasador en el que gira el [[32|flotador]].", "Es el eje del flotador: debe girar libre y sin juego.",
  ["El flotador se traba y la taza rebosa o se vacía."], [["desgaste", "Se ovala o se tuerce y el flotador cae torcido."]], "reutiliza",
  "Recto y liso se vuelve a usar.", "taller", "Revísalo cuando saques el flotador.", ["Pasador torcido → el flotador se traba → rebose."], ["32", "33"])
F("35", "Empaque de la taza", "El empaque entre la [[36|taza]] y el cuerpo.", "Sella la taza para que no gotee.", ["Gotea por el borde de la taza."],
  [["edad", "Se endurece y se encoge con la gasolina."]], "cambia", "Va nuevo cada vez que bajas la taza.", "taller", "Cámbialo cada vez que abras la taza.",
  ["Empaque duro → gotera → gasolina sobre el motor caliente."], ["36", "38"])
F("36", "Taza del carburador", "La taza (cuba) de abajo, donde se guarda la gasolina con el [[32|flotador]]. El catálogo le repite por error el nombre y el código del flotador.",
  "Guarda un nivel fijo de gasolina para los boquereles.", ["Gotea por el borde o por el drenaje.", "Mugre o agua en el fondo."],
  [["mugre", "Agua y sedimento se asientan en el fondo."], ["golpe", "Una rosca barrida por apretar de más."]], "repara",
  "Sucia se limpia; rajada, va nueva: pídela con el plano, no por el código repetido.", "taller",
  "Vacíala y límpiala si la moto estuvo parada o se apaga.", ["Agua en la taza → tapa el boquerel de baja → la moto se apaga."], ["35", "38", "37", "32"],
  cat="FLOTADOR DE CARBURADOR · 1 pieza · por el plano es la taza (cuba): la tabla le repite el nombre y el código M1040340 del flotador (32)")
F("37", "Tornillo de drenaje", "El tornillo del fondo de la [[36|taza]], con su [[39|manguera]].", "Al aflojarlo vacías la taza sin desarmar.",
  ["Gotea por la manguera con la moto quieta."], [["maluso", "Apretarlo de más daña su asiento."]], "reutiliza",
  "Se vuelve a usar; si su asiento gotea, va nuevo.", "facil", "Úsalo para vaciar la taza antes de guardar la moto o de desarmar.",
  ["Drenaje flojo → gotera → gasolina sobre el motor caliente."], ["36", "39"])
F("38", "Tornillos de la taza", "Dos tornillos que sujetan la [[36|taza]] al cuerpo.", "Aprietan la taza parejo contra su [[35|empaque]].",
  ["Gotea por una esquina de la taza."], [["maluso", "Se barren o se pasan de apriete."]], "reutiliza", "Sanos se vuelven a usar; barridos, van nuevos.", "taller",
  "Apriétalos parejo, sin pasarte, cada vez que cierres la taza.", ["Tornillo flojo → gotera → gasolina sobre el motor caliente."], ["36", "35"])
F("39", "Manguera de drenaje", "La manguera delgada que baja del [[37|drenaje]].", "Lleva la gasolina que drenas, o la que rebosa, lejos del motor caliente.",
  ["Gotea por la punta con la moto quieta: la aguja del flotador no sella."], [["edad", "Se reseca y se raja."]], "reutiliza",
  "Sana se vuelve a usar; rajada, va nueva.", "facil", "Revísala cuando laves la moto.", ["Manguera rajada → la gasolina cae sobre el motor → riesgo de incendio."], ["37", "36"])
F("40", "Manguera de ventilación", "La manguera que sale del cuerpo y deja respirar la taza.", "Iguala la presión de la taza con la de afuera para que la gasolina baje pareja.",
  ["La moto se ahoga o se apaga si la manguera queda doblada o tapada."], [["maluso", "Queda doblada o pellizcada al montar el carburador."]], "reutiliza",
  "Sana se vuelve a usar; rajada, va nueva.", "facil", "Revisa que no quede doblada cada vez que montes el carburador.",
  ["Manguera tapada → la taza no respira → la moto se ahoga."], ["36", "1A"])
F("41", "Tornillo del boquerel", "Un tornillo de bronce del costado del cuerpo que el catálogo llama «tornillo boquerel».",
  "Cierra el acceso a un paso de gasolina del cuerpo; su función exacta va en el manual de servicio.", ["Humedad de gasolina en el costado del carburador."],
  [["maluso", "Se barre la cabeza con un destornillador que no es justo."]], "reutiliza", "Se vuelve a usar si la cabeza y la rosca están sanas.", "taller",
  "Solo sale para limpiar el cuerpo a fondo.", ["Tornillo flojo → escape → olor a gasolina."], ["1A", "26"], extra=PLANO)
F("50", "Tornillos de la mariposa", "Dos tornillos pequeños que sujetan la mariposa a su eje, dentro del paso del aire.", "Mantienen firme la mariposa, la tapa que abre el acelerador.",
  ["Ralentí que no baja.", "Ruido metálico en el carburador."], [["perdida", "Un tornillo flojo puede caer al motor."]], "reutiliza",
  "No se tocan al limpiar; si los sacas, van con fijador de roscas.", "taller", "Solo salen si cambias la mariposa o su eje.",
  ["Tornillo flojo → cae al motor → daña una válvula o el pistón."], ["1A", "17"])
F("51", "Platina de seguridad", "Una platina pequeña de afuera del cuerpo.", "Traba una pieza del cuerpo para que no se afloje; el catálogo no dice cuál.",
  ["Una pieza del cuerpo con juego."], [["golpe", "Se dobla con un golpe."]], "reutiliza", "Plana se vuelve a usar; doblada, va nueva.", "taller",
  "Revísala cuando desmontes el carburador.", ["Platina doblada → la pieza se afloja → escape o mal ajuste."], ["1A"], extra=PLANO)
# 3D
d["fichas"]["13"]["forma3d"] = {"partes": [{"tipo": "torno", "perfil": "@campana13", "color": "acero"}]}
d["fichas"]["11"]["forma3d"] = {"partes": [{"tipo": "torno", "perfil": "@aguja18", "color": "acero"}]}
d["fichas"]["26"]["forma3d"] = {"partes": [{"tipo": "torno", "perfil": "@chicle10", "color": "#d9a441"}]}
ORDEN = ["1A", "2", "3", "4", "5", "6", "7", "8", "9", "11", "12", "13", "14", "15", "16", "17", "19", "20", "21", "22", "23", "24", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36", "37", "38", "39", "40", "41", "50", "51"]
assert sorted(ORDEN) == sorted(p["id"] for p in d["piezas"]), set(ORDEN) ^ set(p["id"] for p in d["piezas"])
d["ordenChips"] = ORDEN
d["refsFigura"] = ["1"] + ORDEN

# ---------------- «Cómo funciona», cadenas, cuándo ----------------
d["funciona"]["pasos"] = [
    {"t": "<b>1 · Abres la llave.</b> La gasolina baja del tanque y entra por la [[31|aguja del flotador]], abierta porque el [[32|flotador]] está abajo. La taza se va llenando.",
     "s": {"acel": 0, "vacio": 0, "nivel": 0.45, "entra": True, "aire": False, "estado": "Llenando la taza"}},
    {"t": "<b>2 · Taza llena.</b> El flotador sube con la gasolina y empuja la aguja contra su asiento: cierra la entrada. Así el nivel queda siempre igual.",
     "s": {"acel": 0, "vacio": 0, "nivel": 1, "aire": False, "estado": "Nivel justo: entrada cerrada"}},
    {"t": "<b>3 · Ralentí.</b> La mariposa está casi cerrada y la [[13|campana]] abajo. El aire que pasa junto a la mariposa chupa gasolina por el [[27|boquerel de baja]]: poca, la del ralentí.",
     "s": {"acel": 0.06, "vacio": 0.04, "nivel": 1, "baja": True, "estado": "Ralentí"}},
    {"t": "<b>4 · Aceleras.</b> El cable abre la mariposa, no la campana. Entra más aire por debajo de la campana, va más rápido y su presión baja: ahí nace el vacío.",
     "s": {"acel": 0.5, "vacio": 0.15, "nivel": 0.95, "baja": True, "estado": "Mariposa abierta, campana abajo"}},
    {"t": "<b>5 · El vacío sube la campana.</b> Por el agujero de la campana el vacío llega encima del [[12|diafragma]]; abajo hay aire a presión normal y lo empuja: la campana sube contra el [[4|resorte]] y la [[11|aguja]] destapa el [[23|pulverizador]].",
     "s": {"acel": 0.5, "vacio": 0.6, "nivel": 0.9, "vac": True, "baja": True, "alta": True, "entra": True, "estado": "La campana sube sola"}},
    {"t": "<b>6 · A fondo.</b> Con la mariposa toda abierta y la campana arriba, manda el [[26|boquerel de alta]]. El nivel baja un poco y la aguja del flotador abre para reponer.",
     "s": {"acel": 1, "vacio": 1, "nivel": 0.8, "vac": True, "alta": True, "entra": True, "estado": "A fondo"}},
    {"t": "<b>7 · Diafragma roto.</b> El vacío se escapa por la raja y la campana casi no sube aunque abras todo: la moto va bien despacio, pero no pasa de media y se ahoga a fondo.",
     "s": {"acel": 1, "vacio": 0.1, "nivel": 1, "baja": True, "roto": True, "estado": "Diafragma roto: la campana no sube"}},
]
for p in d["funciona"]["pasos"]:
    assert len(p["t"]) <= 250, (len(p["t"]), p["t"][:40])
d["cadenas"] = [
    {"t": "Diafragma rajado", "p": [["12", "Un poro o una raja en el caucho deja escapar el vacío de la cámara."],
                                     ["13", "La campana ya no sube, o sube a medias, aunque abras el acelerador."],
                                     ["11", "La aguja se queda tapando el pulverizador: la moto va bien despacio, pero no pasa de media y se ahoga a fondo."]]},
    {"t": "Aguja del flotador rayada", "p": [["31", "La punta se marca con los años y deja de sellar."],
                                              ["32", "Aunque el flotador suba y empuje, la aguja rayada no sella: la taza rebosa."],
                                              ["39", "La gasolina que sobra sale por la [[39|manguera]] de drenaje y puede caer sobre el motor caliente: riesgo de incendio."]]},
    {"t": "Agua en la gasolina", "p": [["36", "El agua, más pesada que la gasolina, se asienta en el fondo de la taza."],
                                        ["27", "Tapa primero el boquerel de baja, el más fino: el ralentí se cae."],
                                        ["26", "Si sigue, llega al boquerel de alta: la moto se apaga al acelerar."]]},
]
ec = {r["tarea"]: r for r in e["cuando"]}
F_MP = ec["filtro-aire"]["fuente"]
d["cuando"] = [
    {"que": "Cambiar el filtro de aire", "plazo": "Cada 12.000 km", "detalle": "Con polvo, antes: un filtro tapado deja la mezcla rica.",
     "cuando": "<b>Cada 12.000 km</b>. Con polvo, antes: un filtro tapado deja la mezcla rica.", "fuente": F_MP, "tarea": "filtro-aire"},
    {"que": "Cambiar la bujía", "plazo": "Cada 12.000 km o 1 año", "detalle": "Mírala antes: negra de hollín avisa mezcla rica.",
     "cuando": "<b>Cada 12.000 km o 1 año</b>. Mírala antes: negra de hollín avisa mezcla rica.", "fuente": ec["bujia"]["fuente"], "tarea": "bujia"},
    {"que": "Limpiar el carburador", "plazo": "Si prende mal o se apaga", "detalle": "En taller; antes, si la moto estuvo parada más de un mes.",
     "cuando": "<b>Si prende mal o se apaga</b>. En taller; antes, si la moto estuvo parada más de un mes.",
     "fuente": "Práctica de taller: el manual de usuario que tenemos es de la versión de inyección y no trae el carburador. <span class=\"esq-s-ap\">Aprox.</span>"},
]

# ---------------- textos de la página ----------------
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 14", "titulo": "Carburador · TVS Apache RTR 160 4V",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 14 del catálogo TVS Colombia, versión actual (1A). La ref. 1 es el carburador completo hasta 2020."}
d["visor"] = {"titulo": "Carburador de vacío: diafragma, campana, aguja, boquereles y flotador", "sub": f"Fig. 14 · {len(ORDEN)} números · dibujo TallerYa"}
d["textos"] = {"pestanasAria": "Qué ver del carburador",
               "laminaAria": "Dibujo de lado del carburador de vacío de la TVS Apache RTR 160 4V: paso del aire, cámara del diafragma con su tapa, taza y tornillos de ajuste. Cada número abre la ficha de su pieza.",
               "introFunciona": "Cómo mezcla el carburador de vacío la gasolina con el aire, en siete pasos: el acelerador abre la mariposa y el vacío sube la campana sola.",
               "introCadenas": "Tres fallas que empiezan chiquitas y terminan en una moto sin fuerza, que se apaga o que huele a gasolina.",
               "introCuando": "Plazos del manual de tu moto y de la práctica de taller."}
d["textoArmado"] = "<b>Armado, fuera de la moto.</b> El carburador visto de lado: el aire entra por la derecha y sale al motor por la izquierda. Arriba, la tapa del diafragma; lo de adentro (campana, aguja, boquereles y flotador) se ve con «Transparente» o en la lista."
d["pie"] = "TallerYa · piloto del esquema · carburador Apache RTR 160 4V · 30-nov-2026 · solo local"
d["moto"] = "tvs-apache160-4v"; d["catalogo"] = "tvs-apache160-4v"; d["figura"] = 14; d["intervalos"] = "tvs_apache_rtr_160_4v"; d["lamina"] = L
d["fuentes"] = {
    "seguro": ["Números, nombres, códigos y cantidades de las piezas: catálogo de partes TVS Apache RTR 160 4V (Colombia, 2026), fig. 14 «Carburador» (pp. 19-20 del catálogo; 35-36 del PDF), versión actual 1A; la ref. 36 se lee como la taza por el plano.",
               "Filtro de aire cada 12.000 km y bujía cada 12.000 km o 1 año: manual de usuario (India), cronograma (pp. 91-94 del PDF)."],
    "aproximado": ["Vista, proporciones y lugar de cada pieza dentro del cuerpo: deducidos del plano; el arte parte del carburador de otra lámina TallerYa y el diafragma y la campana son dibujos propios.",
                   "Para qué sirven el pin de seguridad (15), el empaque (16), los o-rings (17), el tornillo del boquerel (41) y la platina de seguridad (51): el catálogo solo los nombra.",
                   "Números de los boquereles, ranura del pin de la aguja, vueltas de la aguja de aire y rpm del ralentí: el manual de usuario que tenemos es de la versión de inyección y no los trae («manual de servicio»)."],
    "lista": [CITA, f"{MP}, copia entregada por el usuario."],
}
d["pendientes"] = ["Números de los boquereles de alta y baja, ranura del pin de la aguja, vueltas de la aguja de aire y rpm del ralentí: falta el manual de servicio de la versión con carburador.",
                   "La ref. 36 del catálogo repite el nombre y el código del flotador (M1040340); por el plano es la taza: confirmar el código real con TVS.",
                   "Función exacta del pin de seguridad (15), el empaque (16), los o-rings (17), el tornillo del boquerel (41) y la platina de seguridad (51).",
                   "Fila de «Cuándo» para limpiar el carburador sin plazo del manual: el de usuario es de la versión de inyección.",
                   "Las refs. 25 y 52 del plano no tienen fila en la tabla del catálogo."]
d["hermana"] = "sport100-carburador"
_s = json.dumps(d, ensure_ascii=False)
for malo in ("\\u0001", "\u0001", "Sport", "Boxer", "Auteco", "AHO", "cortina", "Cortina", "choke de cable", "1.300", "1.700", "#42", "#82", "fig. 15", "flota\"", "la flota", "chiclé de alta", "boquerel de mínima", "UR4AC", "5.000 km"):
    if malo in ("cortina",):
        # «anillo cortina» es el nombre del catálogo, citado entre comillas
        assert _s.replace("«anillo cortina»", "").replace("ANILLO CORTINA", "").replace("AGUJA CORT", "").replace("AGUJA CORTINA", "").find(malo) < 0, malo
        continue
    assert malo not in _s, (malo, _s[max(0, _s.find(malo) - 120):_s.find(malo) + 40])
guardar(L, d)
final(L)
