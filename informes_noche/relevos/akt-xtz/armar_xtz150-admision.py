import sys, json, copy, subprocess; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "xtz150-admision"; d = cargar(L); e = esq(L)
CIT = "Nombre, código y cantidad: catálogo Yamaha XTZ150 BBL1 (2019, Colombia), fig. 6 (pp. 14-15)."
CIT7 = "Cuerpo del acelerador y lo que trae: catálogo XTZ150 BBL1 (2019, Colombia), fig. 7 (p. 16)."
MP = "manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6"
TC = "Función y fallas: práctica de taller."
KIT = " · también en el kit ref. 12 (filtro de aire completo, " + e["fichas"]["12"].get("codigo", "") + ")"

# ---------------- arte ----------------
A = open(os.path.join(M, "datos", L + "-arte.remap.js"), encoding="utf8").read()
A = "/* Arte de la fig. 6 de la XTZ 150 (BBL1): admisión, inyector y filtro de aire; el cuerpo del acelerador (fig. 7) va como contexto. Dibujos propios de TallerYa. */\n" + A.split("\n", 1)[1]
A = A.replace(">Culata (fig. 1)<", ">Culata<")
A = A.replace(">Tornillo de ralentí<", ">Tornillo de aire<")
A = A.replace('$("fn8-rpm").textContent=s.rpm.toLocaleString("es-CO")+" rpm";', '$("fn8-rpm").textContent=(s.rpm?"≈ ":"")+s.rpm.toLocaleString("es-CO")+" rpm";')
A = A.replace("// ralentí: el motor de ralentí retira su vástago y abre el paso chico", "// ralentí: el tornillo de aire deja abierto el paso chico")
# cuerpo del acelerador: contexto con ficha, corrido 44 px para dejar sitio a la junta
A = A.replace("const arteCuerpo=()=>`<g filter=\"url(#a8Sombra)\">", "const arteCuerpo=()=>`<g data-ctx=\"cuerpo\" transform=\"translate(44 0)\"><g filter=\"url(#a8Sombra)\">", 1)
A = A.replace('<path d="M262,168 H350" stroke="#fff" stroke-opacity=".5" stroke-width="1.4"/></g>`;', '<path d="M262,168 H350" stroke="#fff" stroke-opacity=".5" stroke-width="1.4"/></g></g>`;', 1)
NUEVO = r'''/* tobera (1): brida de aluminio entre la culata y el múltiple */
const arteTobera=()=>`<g filter="url(#a8Sombra)">
  <rect x="112" y="253" width="76" height="15" rx="3" fill="url(#a8AlumOsc)" stroke="#2a2f33"/>
  <rect x="104" y="256" width="12" height="9" rx="3" fill="#59646a" stroke="#2a2f33"/><rect x="184" y="256" width="12" height="9" rx="3" fill="#59646a" stroke="#2a2f33"/>
  <path d="M116,256 H184" stroke="#fff" stroke-opacity=".35" stroke-width="1.2"/></g>`;
/* inyector (5): el conjunto con su acople de gasolina arriba y el conector de lado */
const arteInyector5=()=>arteInyector()+arteUnion4();
/* bandas (11): flejes que aprietan las dos puntas de la junta */
const banda=x=>`<g filter="url(#a8Sombra)"><rect x="${x-3}" y="158" width="7" height="64" rx="2" fill="url(#a8Acero)" stroke="#3a4144"/>
  <rect x="${x-5}" y="150" width="11" height="10" rx="2" fill="#8a9297" stroke="#3a4144"/><circle cx="${x+0.5}" cy="155" r="2.2" fill="#2a2f33"/></g>`;
const arteBanda1=()=>banda(256);
const arteBanda2=()=>banda(286);
'''
A = A.replace("/* ---------- «Cómo funciona»", NUEVO + "\n/* ---------- «Cómo funciona»", 1)
A = re.sub(r"return \{defs:DEFS,[^}]*?funciona:", "return {defs:DEFS,arteBanda1,arteBanda2,arteCuerpo,arteCulata,arteFiltro,arteInyector5,arteMultiple,arteSellos,arteTobera,funciona:", A)
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(A)

# ---------------- piezas ----------------
M0 = {}
for p in d["pasos"]:
    for k, v in p.get("m", {}).items(): M0.setdefault(k, v)
for r in [p["id"] for p in d["piezas"] if p["id"].startswith("x")] + ["cuerpo"]: quitar(d, r)
for r in [k for k in list(d["fichas"]) if k.startswith("x")]: quitar(d, r)
pz = {p["id"]: p for p in d["piezas"]}
pz["5"].update({"arte": "arteInyector5", "anc": [186, 150], "et": [-44, -6], "vis": "arm"})
pz["6"].update({"comun": "oring", "p": {"x": 186, "y": 194, "r": 6, "g": 2}, "anc": [186, 194], "et": [-30, 10], "vis": "exp", "oculto": True})
pz["4"].update({"comun": "placa", "p": {"x": 150, "y": 252, "contorno": [[-30, -2], [30, -2], [30, 2], [-30, 2]], "material": "caucho", "copias": [[0, 0], [0, 17]]}, "anc": [150, 252], "et": [-70, 30], "vis": "exp"})
pz["3"]["p"]["tipo"] = "allen"; pz["3"]["et"] = [-40, -10]
pz["8"].update({"p": {"x": 212, "y": 172, "cabeza": 6, "largo": 22, "d": 6, "brida": 8}, "anc": [212, 172], "et": [28, 0]})
pz["10"]["p"]["x"] = 410; pz["10"]["anc"] = [410, 190]; pz["10"]["et"] = [-14, -44]
pz["17"]["p"]["puntos"] = [[470, 300], [440, 268], [410, 214]]; pz["17"]["anc"] = [442, 268]
pz["23"]["p"]["copias"] = [[-180, -55], [180, -55], [-180, 58], [60, 64], [180, 58]]
nuevas = [
    {"id": "1", "n": "1", "arte": "arteTobera", "anc": [150, 260], "et": [-40, 40], "vis": "arm"},
    {"id": "7", "n": "7", "comun": "placa", "p": {"x": 186, "y": 202, "contorno": [[-13, -3], [13, -3], [13, 3], [-13, 3]], "huecos": [[0, 0, 5]], "material": "fibra"}, "anc": [186, 202], "et": [34, 10], "vis": "exp", "oculto": True},
    {"id": "9", "n": "9", "comun": "ducto", "p": {"x": 0, "y": 0, "puntos": [[250, 190], [294, 190]], "r0": 30, "r1": 30, "boca": False, "cara": "#2a2e31", "lado": "#1b1e20"}, "anc": [272, 214], "et": [0, 40], "vis": "arm"},
    {"id": "11a", "n": "11", "arte": "arteBanda1", "anc": [256, 155], "et": [-10, -40], "vis": "arm"},
    {"id": "11b", "n": "11", "arte": "arteBanda2", "anc": [286, 155], "et": [10, -40], "vis": "exp"},
    {"id": "14", "n": "14", "comun": "tuerca", "p": {"x": 884, "y": 292, "r": 5, "alto": 4, "copias": [[0, 0], [0, 48], [0, 96]]}, "anc": [884, 292], "et": [0, 24], "vis": "exp", "oculto": True},
    {"id": "19", "n": "19", "comun": "caja", "p": {"x": 452, "y": 206, "w": 40, "h": 26, "rx": 8, "prof": 6, "cara": "url(#a8Plast)"}, "anc": [452, 206], "et": [24, -36], "vis": "arm"},
    {"id": "20", "n": "20", "comun": "abrazadera", "p": {"x": 448, "y": 228, "r": 6, "giro": 0}, "anc": [448, 228], "et": [-34, 6], "vis": "exp"},
    {"id": "24", "n": "24", "comun": "ducto", "p": {"x": 0, "y": 0, "puntos": [[600, 228], [600, 186]], "r0": 15, "r1": 20, "cara": "url(#a8Plast)"}, "anc": [600, 196], "et": [0, -34], "vis": "arm"},
    {"id": "26", "n": "26", "comun": "manguera", "p": {"x": 446, "y": 404, "puntos": [[0, 0], [-46, 22], [-76, 58]], "g": 9}, "anc": [410, 430], "et": [-34, 0], "vis": "arm"},
    {"id": "27", "n": "27", "comun": "abrazadera", "p": {"x": 446, "y": 404, "r": 6, "giro": 0}, "anc": [446, 404], "et": [26, 22], "vis": "exp"},
    {"id": "28", "n": "28", "comun": "abrazadera", "p": {"x": 370, "y": 462, "r": 6, "giro": 0}, "anc": [370, 462], "et": [-28, 14], "vis": "exp"},
    {"id": "29", "n": "29", "comun": "tuerca", "p": {"x": 700, "y": 436, "r": 5, "alto": 4}, "anc": [700, 436], "et": [10, 30], "vis": "exp"},
]
d["piezas"] = d["piezas"] + nuevas
d["contexto"] = [{"arte": "arteCulata", "alPrincipio": True}, {"arte": "arteCuerpo", "alPrincipio": True}]
d["kits"] = {"12": [str(i) for i in range(13, 25)]}
d["comun"]["colores"]["fibra"] = "#7a6a52"

# ---------------- pasos ----------------
def paso(t, ids, extra=None):
    m = {}
    for i in ids: m[i] = (extra or {}).get(i) or M0.get(i) or [0, 60]
    return {"t": t, "m": m}
d["pasos"] = [
    paso("<b>Tapa de la caja.</b> Moto apagada y fría. Sueltas los cinco [[23|tornillos]] de la [[15|tapa]] (uno entra en la [[29|tuerca de resorte]]) y la bajas recta, sin forzarla.", ["23", "29", "15"], {"23": [0, 340], "29": [0, 350], "15": [0, 330]}),
    paso("<b>Filtro y sello.</b> Sacas el [[16|filtro]] sin sacudirlo dentro de la caja, para que la mugre no caiga hacia el lado limpio, y luego el [[18|sello del filtro]]. Mira si el sello está duro o cortado.", ["16", "18"], {"16": [0, 170]}),
    paso("<b>Tubo de drenaje.</b> Sueltas la [[22|presilla]] y sacas el [[21|drenaje de la caja]] para vaciarlo y limpiarlo; si trae agua o aceite, revisa también el filtro.", ["22", "21"]),
    paso("<b>Tubo respiradero.</b> Sueltas las presillas [[27|de la caja]] y [[28|del motor]] y sacas el [[26|tubo respiradero]]. Si escurre aceite, anótalo: viene del motor.", ["27", "28", "26"], {"27": [-30, 40], "28": [-50, 50], "26": [-40, 46]}),
    paso("<b>Unión y resonador.</b> Aflojas la [[10|brida]] (sin sacarle el tornillo) y separas la [[17|unión]] del cuerpo del acelerador. Sueltas la [[20|presilla]] y sacas el [[19|resonador]]. Tapa la boca del cuerpo con un trapo limpio.", ["10", "17", "20", "19"], {"20": [10, -70], "19": [40, -110]}),
    paso("<b>Caja del filtro.</b> Sacas los dos [[25|tornillos]] de montaje (entran en las [[14|tuercas]] de la caja) y retiras la [[13|caja]] con su [[24|conducto]].", ["25", "14", "13", "24"], {"14": [30, 30], "24": [-11, -8]}),
    paso("<b>Inyector.</b> Motor frío, sin chispas ni llamas y un trapo debajo: hay gasolina con presión. Sueltas conector y [[30|tubo de combustible]], el [[8|tornillo]] y sacas el [[5|inyector completo]]. Al armar: [[6|o-ring]] y [[7|empaque]] nuevos; revisa que no gotee antes de prender.", ["30", "8", "5", "6", "7"], {"5": [-91, -96], "6": [-91, -130], "7": [-60, -60]}),
    paso("<b>Junta.</b> Aflojas las dos [[11|bandas]], corres el cuerpo del acelerador hacia atrás (cable y conector siguen puestos) y sacas la [[9|junta]] de caucho. Si está rajada, va nueva.", ["11a", "11b", "9"], {"11a": [-20, -80], "11b": [20, -80], "9": [0, 96]}),
    paso("<b>Múltiple y tobera.</b> Sacas los dos [[3|tornillos allen]]: sale el [[2|múltiple]] y, debajo, la [[1|tobera]] con sus dos [[4|o-rings]]. Tapa la entrada de la culata. Al armar: o-rings nuevos y apriete del manual de servicio.", ["3", "2", "1", "4"], {"1": [-70, 40], "4": [-150, 0]}),
]
d["sujeta"] = {"23": ["15"], "29": ["15"], "10": ["17"], "20": ["19"], "25": ["13", "14", "24"], "22": ["21"], "27": ["26"], "28": ["26"], "8": ["5", "7"], "30": ["5"], "11a": ["9"], "11b": ["9"], "3": ["2", "1", "4"]}
d["textoArmado"] = "<b>Armado.</b> El aire entra por el [[24|conducto]] a la [[13|caja]], pasa por el [[16|filtro]], sigue por la [[17|unión]] al cuerpo del acelerador, cruza la [[9|junta]] y baja por el [[2|múltiple]] y la [[1|tobera]] a la culata; en el múltiple, el [[5|inyector]] le pone la gasolina."

# ---------------- grupos ----------------
d["v2"]["grupos"] = [
    {"id": "tapa", "nombre": "Tapa y filtro", "corto": "Tapa", "piezas": ["15", "16", "18"], "torn": [{"nombre": "Tornillos de la tapa", "corto": "Tornillos", "ids": ["23"], "cant": 5}, {"nombre": "Tuerca de resorte", "corto": "Tuerca", "ids": ["29"], "cant": 1}], "pasos": [0, 1], "marca": [640, 480]},
    {"id": "caja", "nombre": "Caja del filtro", "corto": "Caja", "piezas": ["13", "24", "21"], "torn": [{"nombre": "Presilla del drenaje", "corto": "Presilla", "ids": ["22"], "cant": 1}, {"nombre": "Montaje de la caja", "corto": "Montaje", "ids": ["25", "14"], "cant": 5}], "pasos": [2, 5], "marca": [700, 175]},
    {"id": "resp", "nombre": "Tubo respiradero", "corto": "Respiradero", "piezas": ["26"], "torn": [{"nombre": "Presillas del respiradero", "corto": "Presillas", "ids": ["27", "28"], "cant": 2}], "pasos": [3], "marca": [380, 500]},
    {"id": "union", "nombre": "Unión y resonador", "corto": "Unión", "piezas": ["17", "19"], "torn": [{"nombre": "Brida de la unión", "corto": "Brida", "ids": ["10"], "cant": 1}, {"nombre": "Presilla del resonador", "corto": "Presilla", "ids": ["20"], "cant": 1}], "pasos": [4], "marca": [470, 300]},
    {"id": "inyector", "nombre": "Inyector", "corto": "Inyector", "piezas": ["5", "6", "7", "30"], "torn": [{"nombre": "Tornillo del inyector", "corto": "Tornillo", "ids": ["8"], "cant": 1}], "pasos": [6], "marca": [120, 70]},
    {"id": "junta", "nombre": "Junta al cuerpo del acelerador", "corto": "Junta", "piezas": ["9"], "torn": [{"nombre": "Bandas de la junta", "corto": "Bandas", "ids": ["11a", "11b"], "cant": 2}], "pasos": [7], "marca": [272, 120]},
    {"id": "multiple", "nombre": "Múltiple y tobera", "corto": "Múltiple", "piezas": ["2", "1", "4"], "torn": [{"nombre": "Tornillos allen", "corto": "Tornillos", "ids": ["3"], "cant": 2}], "pasos": [8], "marca": [80, 205]},
]
d["v2"]["con3d"] = ["13", "17"]
d["ordenChips"] = []; d["ocultas"] = []
d["carcasas"] = [c for c in d.get("carcasas", []) if c["id"] in ("13", "15")]

# ---------------- fichas ----------------
F = d["fichas"]
F.pop("cuerpo", None)
def nf(ref, nombre, cert_extra=None, **kw):
    f = {"nombre": nombre, "certeza": [["ok", CIT], ["ap", TC]] + (cert_extra or []), "certezaDe": {"porque": "ap", "cuando": "ap"}}
    f.update(kw); F[ref] = f; d.setdefault("nombres", {})[ref] = nombre
HT = {"herr": "Llave hexagonal (allen) y copa", "min": 20}
nf("1", "Tobera", que="La brida de aluminio que va entre la culata y el [[2|múltiple]]; lleva un [[4|o-ring]] de cada lado.",
   corto="Une el múltiple con la entrada de la culata y sella con sus dos o-rings. Es la brida que queda pegada a la culata.",
   sirve="Hace de puente entre el [[2|múltiple]] y la culata: por ella pasa la mezcla hacia la válvula de admisión.",
   sintomas=["Ralentí que sube y baja o un silbido cerca de la culata.", "Hollín o humedad de gasolina en el borde de la brida."],
   fallas=[["calor", "Los o-rings de sus dos caras se endurecen con el calor del motor y dejan entrar aire falso."], ["maluso", "Apretada sin los o-rings bien asentados, queda torcida y no sella."]],
   decision="reutiliza", porque="La brida dura; lo que va nuevo son sus dos [[4|o-rings]] cada vez que se suelta.", dif="taller",
   cuando="Solo se suelta si hay entrada de aire falso o se trabaja la culata.", conecta=["2", "4", "3"],
   arrastra=["O-ring de la tobera duro → entra aire falso → ralentí inestable."], hazlo=HT)
F["2"].update({"que": "El codo de aluminio que va de la [[9|junta]] a la [[1|tobera]] de la culata, con el asiento del [[5|inyector]].",
   "corto": "Lleva el aire desde el cuerpo del acelerador hasta la entrada del motor y sostiene el inyector. Es un codo de aluminio que se atornilla a la culata.",
   "sirve": "Lleva el aire hasta la válvula de admisión y sostiene el [[5|inyector]].",
   "sintomas": ["El ralentí es inestable y se oye un silbido.", "Ves una grieta o una unión que sopla."],
   "fallas": [["calor", "Los o-rings de la tobera se cocinan con el calor del motor."], ["golpe", "Una caída lo puede rajar."]],
   "porque": "El múltiple dura: lo que se cambia son los [[4|o-rings]] de la tobera cada vez que se suelta.",
   "arrastra": ["Unión que sopla → entra aire falso y el ralentí sube y baja."], "conecta": ["1", "4", "3", "5", "9"]})
F["3"].update({"nombre": "Tornillos allen del múltiple", "que": "Los dos tornillos allen que sujetan el [[2|múltiple]] y la [[1|tobera]] a la culata."})
F["4"].update({"nombre": "O-rings de la tobera", "que": "Los dos anillos de caucho que sellan la [[1|tobera]]: uno contra la culata y otro contra el [[2|múltiple]].",
   "corto": "Sellan las dos caras de la tobera para que no entre aire sin medir. Son anillos de caucho que van nuevos en cada desarme.",
   "sirve": "Sellan la [[1|tobera]] por sus dos caras: así todo el aire que llega al motor pasó por el cuerpo del acelerador.", "conecta": ["1", "2"],
   "porque": "El caucho no se repara: van nuevos cada vez que sueltas el múltiple."})
nf("5", "Inyector", que="El inyector completo: la válvula eléctrica que rocía la gasolina en el [[2|múltiple]], con su acople para el [[30|tubo de combustible]] y su [[6|o-ring]].",
   corto="Rocía la gasolina dentro del múltiple en pulsos cortos que manda el computador. Se pide completo, con su o-ring.",
   sirve="Pone la gasolina en el aire que va al motor: el computador lo abre más o menos tiempo según el aire que entra.",
   sintomas=["La moto tironea o falla al acelerar.", "Cuesta prenderla en frío.", "Huele a gasolina cerca del inyector."],
   fallas=[["edad", "La punta se tapa con residuos de la gasolina y el rocío sale chorreado."], ["maluso", "Un golpe o un mal montaje parte el acople o corta el o-ring."]],
   decision="repara", porque="Primero se prueba en el taller (rocío y caudal) y se limpia; si no mejora, va nuevo. La prueba y sus valores: manual de servicio.",
   dif="taller", cuando="Solo si la moto falla al acelerar o huele a gasolina.", conecta=["2", "6", "7", "8", "30"],
   arrastra=["Punta tapada → rocío chorreado → la moto tironea al acelerar."], hazlo={"herr": "Copa, trapo y extintor a la mano", "min": 25})
F["6"].update({"nombre": "O-ring del inyector", "que": "El anillo de caucho de la punta del [[5|inyector]], que sella contra el [[2|múltiple]].",
   "sirve": "Sella la punta del [[5|inyector]] en el múltiple: sin él entra aire falso.", "conecta": ["5", "2"]})
nf("7", "Empaque del asiento del inyector", que="El empaque plano que va entre el asiento del [[5|inyector]] y el [[2|múltiple]].",
   corto="Sella el asiento del inyector en el múltiple. Es un empaque plano que va nuevo cada vez que sacas el inyector.",
   sirve="Sella la base del [[5|inyector]] contra el [[2|múltiple]] y lo aísla del calor.",
   sintomas=["Silbido o ralentí inestable después de sacar el inyector."], fallas=[["calor", "Se aplasta y se endurece con el calor."], ["maluso", "Se reutiliza aplastado y deja de sellar."]],
   decision="cambia", porque="Una vez apretado queda marcado: va nuevo cada vez que sacas el inyector.", dif="taller",
   cuando="Cada vez que saques el inyector.", conecta=["5", "2", "8"], arrastra=["Empaque reutilizado → aire falso → ralentí inestable."], hazlo={"herr": "A mano; empaque nuevo", "min": 5})
F["8"].update({"nombre": "Tornillo del inyector", "que": "El tornillo que sujeta el [[5|inyector]] en su asiento del [[2|múltiple]].",
   "porque": "Si la rosca y la cabeza están sanas, se vuelve a poner; si está barrido u oxidado, va nuevo. Al armar, el torque del manual de servicio: no a ojo.",
   "cuando": "Al armar: o-ring y empaque nuevos, y el tornillo al torque del manual de servicio.", "conecta": ["5", "7", "2"]})
nf("9", "Junta del múltiple al cuerpo", que="El manguito de caucho que une el [[2|múltiple]] con el cuerpo del acelerador; lo aprietan dos [[11|bandas]].",
   corto="Une el múltiple con el cuerpo del acelerador y aguanta la vibración del motor. Es un manguito de caucho con una banda en cada punta.",
   sirve="Lleva el aire medido del cuerpo del acelerador al [[2|múltiple]] sin dejar entrar aire de afuera, y aísla el cuerpo de la vibración.",
   sintomas=["Ralentí alto o que sube y baja.", "Ves grietas en el caucho al doblarlo con la mano.", "La moto petardea al soltar el acelerador."],
   fallas=[["edad", "El caucho se reseca con el calor y se raja."], ["maluso", "Las bandas apretadas de más lo cortan."]],
   decision="cambia", porque="Si tiene una grieta, va nueva: por ahí entra aire que el computador no midió.", dif="taller",
   cuando="Revísala cuando trabajes la admisión o si el ralentí se vuelve inestable.", conecta=["11", "2"],
   arrastra=["Junta rajada → aire sin medir → mezcla pobre, ralentí inestable y petardeo."], hazlo={"herr": "Destornillador o llave para las bandas", "min": 20})
nf("11", "Bandas de la junta", que="Los dos flejes con tornillo que aprietan las puntas de la [[9|junta]]: uno contra el [[2|múltiple]] y otro contra el cuerpo del acelerador.",
   corto="Aprietan la junta en sus dos puntas para que no entre aire. Son flejes metálicos con tornillo.",
   sirve="Aprietan la [[9|junta]] contra el múltiple y contra el cuerpo del acelerador para que no entre aire.",
   sintomas=["La junta gira con la mano o se sale de su sitio.", "El fleje está oxidado o deformado."],
   fallas=[["maluso", "Apretada de más corta el caucho; floja, deja pasar aire."], ["humedad", "El óxido la debilita."]],
   decision="reutiliza", porque="Se reutiliza si el fleje y el tornillo están sanos. Al armar, apriétala parejo, sin cortar el caucho.", dif="media",
   cuando="Cada vez que sueltes la junta.", conecta=["9", "2"], arrastra=["Banda floja → aire sin medir → ralentí inestable."], hazlo={"herr": "Destornillador o llave", "min": 5})
F["10"].update({"nombre": "Brida de la unión", "que": "La abrazadera de tornillo que aprieta la [[17|unión]] contra el cuerpo del acelerador."})
F["13"].update({"conecta": ["15", "17", "16", "24", "21", "14"]})
nf("14", "Tuercas de la caja", que="Las tres tuercas que van encajadas en la [[13|caja]], donde entran sus [[25|tornillos]] de montaje.",
   corto="Reciben los tornillos que sujetan la caja del filtro a la moto. Van encajadas en el plástico de la caja.",
   sirve="Dan una rosca firme para los [[25|tornillos]] de montaje sin que se barra el plástico de la caja.",
   sintomas=["La caja vibra o queda floja.", "El tornillo gira sin apretar."], fallas=[["maluso", "Apretado de más, la tuerca gira o se sale de su encaje."]],
   decision="reutiliza", porque="Se reutilizan; si giran en su encaje o tienen la rosca barrida, van nuevas.", dif="facil",
   cuando="Míralas cuando saques la caja.", conecta=["25", "13"], arrastra=["Tuerca barrida → la caja queda floja → vibra y se raja."], hazlo={"herr": "Copa", "min": 5})
F["15"].update({"sirve": "Cierra la caja por abajo para que solo entre aire por el [[24|conducto]].", "cuando": "Se abre para limpiar el filtro cada 3.000 km y para cambiarlo cada 6.000 km.",
   "conecta": ["13", "23", "18", "29"]})
F["16"].update({"nombre": "Filtro de aire", "que": "El elemento filtrante que va dentro de la caja, entre la [[15|tapa]] y la [[13|caja]].",
   "corto": "Atrapa el polvo de la calle antes de que llegue al motor. Es el elemento que va dentro de la caja del filtro.",
   "sirve": "Atrapa el polvo antes de que llegue al cuerpo del acelerador y al cilindro.",
   "sintomas": ["La moto pierde fuerza al subir o con pasajero.", "Tienes que acelerar más para andar igual.", "El elemento se ve negro, aceitoso o roto."],
   "fallas": [["desgaste", "Se llena de polvo y deja pasar cada vez menos aire."], ["humedad", "Mojado o empapado de aceite se tapa y se deforma."], ["maluso", "Limpiado de forma distinta a la del manual, se rompe y deja pasar mugre."]],
   "decision": "cambia", "porque": "Se limpia cada 3.000 km como indica el manual del propietario y se cambia cada 6.000 km, o antes si está roto o empapado.",
   "cuando": "Límpialo cada 3.000 km y cámbialo cada 6.000 km; más seguido si andas en polvo o barro.", "conecta": ["13", "15", "18"],
   "certeza": [["ok", CIT], ["ok", "Limpiar cada 3.000 km y cambiar cada 6.000 km: " + MP + "."], ["ap", TC]], "certezaDe": {"porque": "ok", "cuando": "ok"}})
F["17"].update({"nombre": "Unión de la caja al cuerpo", "conecta": ["13", "10", "19"], "que": "El fuelle de caucho que une la [[13|caja]] con el cuerpo del acelerador; lleva el [[19|resonador]] encima."})
F["18"].update({"nombre": "Sello del filtro", "corto": "Sella el borde del filtro para que todo el aire pase por el elemento y nada se cuele sucio. Es el marco de caucho que cierra contra la caja.", "sirve": "Sella el borde del [[16|filtro]]: así todo el aire pasa por el elemento."})
nf("19", "Resonador", que="La cámara de plástico que va sobre la [[17|unión]], sujeta con su [[20|presilla]].",
   corto="Calma el ruido y las pulsaciones del aire que entra al motor. Es una cámara hueca sobre la unión de la caja.",
   sirve="Amortigua las pulsaciones del aire en la admisión: baja el ruido de succión y ayuda a que el aire llegue parejo.",
   sintomas=["Se oye más fuerte la succión del motor.", "El resonador está suelto, rajado o falta."], fallas=[["golpe", "Se raja con un golpe o al desarmar."], ["maluso", "Se arma sin su presilla y se suelta."]],
   decision="cambia", porque="Si está rajado o falta, va nuevo: sin él la admisión suena más y puede entrar mugre por la boca.", dif="facil",
   cuando="Míralo cuando sueltes la unión.", conecta=["17", "20"], arrastra=["Resonador suelto → entra aire por su boca → ruido y mugre en la unión."], hazlo={"herr": "Alicate", "min": 5})
nf("20", "Presilla del resonador", que="La grapa que sujeta el [[19|resonador]] a la [[17|unión]].", corto="Sujeta el resonador en su sitio. Es una grapa elástica.",
   sirve="Mantiene el [[19|resonador]] firme sobre la [[17|unión]].", sintomas=["La grapa está floja, oxidada o rota."], fallas=[["edad", "Pierde la fuerza del resorte."]],
   decision="reutiliza", porque="Si aprieta bien, se vuelve a poner; floja, va nueva.", dif="facil", cuando="Cada vez que saques el resonador.", conecta=["19", "17"],
   arrastra=["Presilla floja → el resonador se suelta."], hazlo={"herr": "Alicate", "min": 2})
F["21"].update({"nombre": "Tubo de drenaje", "sintomas": ["Está rajado, duro o doblado.", "Gotea agua o aceite por su punta."], "arrastra": ["Tubo rajado o tapado → el agua se queda en la caja y moja el filtro."], "que": "El tubo del fondo de la [[13|caja]] por donde sale el agua y el aceite que se juntan adentro.",
   "cuando": "Revísalo y vacíalo en cada servicio; más seguido con lluvia o polvo.", "certezaDe": {"porque": "ap", "cuando": "ok"},
   "certeza": [["ok", CIT], ["ok", "Limpiar el tubo de drenaje en cada servicio: " + MP + "."], ["ap", TC]]})
F["22"].update({"nombre": "Presilla del drenaje", "que": "La grapa que sujeta el [[21|tubo de drenaje]] a la caja."})
F["23"].update({"que": "Los cinco tornillos con arandela que cierran la [[15|tapa]] contra la [[13|caja]]; uno entra en la [[29|tuerca de resorte]].",
   "corto": "Aprietan la tapa de la caja del filtro para que cierre parejo y no entre polvo. Son cinco tornillos con arandela.", "conecta": ["15", "13", "29"]})
nf("24", "Conducto de entrada", que="La boca de plástico por donde entra el aire a la [[13|caja]] del filtro.",
   corto="Toma el aire de la moto y lo lleva a la caja del filtro. Es la boca de plástico de la parte de arriba de la caja.",
   sirve="Toma el aire por un lugar alto y protegido, lejos del agua y del barro de la rueda.",
   sintomas=["Hojas, barro o un trapo tapando la boca.", "El conducto está rajado o suelto."], fallas=[["maluso", "Se tapa con mugre o con algo guardado debajo del asiento."], ["golpe", "Se raja al desarmar."]],
   decision="reutiliza", porque="Se limpia y se vuelve a poner; rajado, va nuevo.", dif="facil", cuando="Míralo cada vez que limpies el filtro.", conecta=["13"],
   arrastra=["Conducto tapado → poco aire → la moto pierde fuerza."], hazlo={"herr": "A mano", "min": 5})
F["25"].update({"nombre": "Tornillos de la caja", "que": "Los dos tornillos de reborde que sujetan la [[13|caja]] del filtro; entran en sus [[14|tuercas]].", "conecta": ["13", "14"]})
nf("26", "Tubo respiradero", que="La manguera que lleva los vapores del motor a la [[13|caja]] del filtro, con una [[27|presilla]] en cada punta.",
   corto="Lleva los vapores del motor a la caja del filtro para que se quemen y no salgan al aire. Es una manguera con una presilla en cada punta.",
   sirve="Saca los vapores de aceite del motor y los manda a la admisión para que se quemen.",
   sintomas=["Aceite en la caja o en el tubo de drenaje.", "La manguera está rajada, dura o suelta."], fallas=[["edad", "El caucho se reseca y se raja."], ["calor", "El calor del motor la endurece."]],
   decision="cambia", porque="Rajada o dura, va nueva: si se suelta, salen vapores de aceite y entra mugre al motor.", dif="facil",
   cuando="Revísala en cada servicio.", conecta=["27", "28", "13"], arrastra=["Respiradero suelto → vapor de aceite afuera → mugre y olor."], hazlo={"herr": "Alicate", "min": 10})
nf("27", "Presilla del respiradero (caja)", que="La grapa que sujeta el [[26|tubo respiradero]] a la caja.", corto="Sujeta el tubo respiradero a la caja. Es una grapa elástica.",
   sirve="Mantiene el [[26|tubo respiradero]] firme en la caja.", sintomas=["La grapa está floja u oxidada."], fallas=[["edad", "Pierde la fuerza del resorte."]],
   decision="reutiliza", porque="Si aprieta bien, se vuelve a poner; floja, va nueva.", dif="facil", cuando="Cada vez que sueltes el respiradero.", conecta=["26"],
   arrastra=["Presilla floja → el tubo se suelta."], hazlo={"herr": "Alicate", "min": 2})
nf("28", "Presilla del respiradero (motor)", que="La grapa que sujeta el [[26|tubo respiradero]] al motor.", corto="Sujeta el tubo respiradero en el motor. Es una grapa elástica.",
   sirve="Mantiene el [[26|tubo respiradero]] firme en el motor.", sintomas=["La grapa está floja u oxidada."], fallas=[["calor", "El calor del motor le quita fuerza."]],
   decision="reutiliza", porque="Si aprieta bien, se vuelve a poner; floja, va nueva.", dif="facil", cuando="Cada vez que sueltes el respiradero.", conecta=["26"],
   arrastra=["Presilla floja → salen vapores de aceite."], hazlo={"herr": "Alicate", "min": 2})
nf("29", "Tuerca de resorte", que="La tuerca de lámina que se mete a presión en la [[15|tapa]] y recibe uno de sus [[23|tornillos]].",
   corto="Da rosca a un tornillo de la tapa en el plástico. Es una lámina de acero que se encaja a presión.",
   sirve="Da una rosca firme a un [[23|tornillo]] de la tapa sin barrer el plástico.", sintomas=["El tornillo gira sin apretar.", "La tuerca se cayó o está oxidada."],
   fallas=[["maluso", "Apretada de más se abre y deja de agarrar."], ["humedad", "Se oxida."]], decision="cambia", porque="Si se abrió o está oxidada, va nueva: es barata.", dif="facil",
   cuando="Mírala cada vez que abras la tapa.", conecta=["23", "15"], arrastra=["Tuerca abierta → la tapa queda floja en esa esquina → entra polvo."], hazlo={"herr": "A mano", "min": 2})
nf("30", "Tubo de combustible", que="El tubo que lleva la gasolina con presión desde la bomba del tanque hasta el [[5|inyector]], con su acople rápido.",
   corto="Lleva la gasolina con presión hasta el inyector. Es un tubo con acople rápido que se suelta con el motor frío y sin presión.",
   sirve="Lleva la gasolina con presión de la bomba al [[5|inyector]] sin fugas.",
   sintomas=["Olor a gasolina cerca del inyector.", "Humedad en el acople o el tubo rajado."], fallas=[["edad", "Se reseca y se raja."], ["maluso", "El acople se fuerza al soltarlo y se parte la traba."]],
   decision="cambia", porque="Con fuga o rajado va nuevo: es gasolina con presión junto al motor. Presión de la bomba: manual de servicio.", dif="taller",
   cuando="Revísalo en cada servicio: sin olor ni humedad en el acople.", conecta=["5"],
   arrastra=["Acople que gotea → gasolina sobre el motor caliente → riesgo de incendio."], hazlo={"herr": "A mano, trapo y extintor a la mano", "min": 10})
cat_de(d, e, CIT)
for k in [str(i) for i in range(13, 25)]:
    F[k]["cat"] = F[k]["cat"].split(" · también")[0] + KIT
F["cuerpo"] = {"ctx": True, "nombre": "Cuerpo del acelerador",
   "cat": "Fig. 7 del catálogo: CAJA DE ACELERADOR COMPL. · 1 pieza (trae tornillo, válvula solenoide con su o-ring, juego del tornillo de aire y placa: refs. 2 a 6)", "codigo": "B0L-E3750-00",
   "que": "El cuerpo de aluminio con la mariposa que abre el cable del acelerador; va entre la [[9|junta]] y la [[17|unión]].",
   "corto": "Deja pasar más o menos aire al motor según cuánto aceleres, y le avisa al computador para que mande la gasolina justa. El cable del acelerador mueve su mariposa.",
   "sirve": "Dosifica el aire que entra al motor. Le avisa al computador cuánto abriste, y el computador manda la gasolina justa al [[5|inyector]]. Su tornillo de aire fija el paso chico del ralentí.",
   "sintomas": ["La moto se apaga al soltar el acelerador.", "Ralentí alto o que sube y baja.", "Se prende el testigo del motor."],
   "fallas": [["edad", "Se le pega carbón alrededor de la mariposa y el ralentí se desajusta."], ["maluso", "Lavado con chorro o químicos fuertes, se dañan sus partes eléctricas."]],
   "decision": "repara", "porque": "Casi siempre basta con limpiarlo con el limpiador correcto. El tornillo de aire y la válvula solenoide se ajustan o prueban solo con el manual de servicio; si falla, va el conjunto.",
   "dif": "taller", "cuando": "Límpialo en el taller si el ralentí se vuelve inestable.", "arrastra": ["Mariposa sucia → ralentí inestable y la moto se apaga en los semáforos."],
   "conecta": ["9", "17", "10", "11"], "certeza": [["ok", CIT7], ["ap", TC]], "certezaDe": {"porque": "ap", "cuando": "ap"}}
d["nombres"]["cuerpo"] = "Cuerpo del acelerador"
for k in list(d["nombres"]):
    if k not in F and k not in ("11a", "11b"): d["nombres"].pop(k)

# ---------------- Cómo funciona ----------------
fp = d["funciona"]["pasos"]
fp[1]["t"] = "<b>2 · Ralentí.</b> La mariposa sigue cerrada. El tornillo de aire del cuerpo deja abierto un paso chico al lado: entra poco aire (aprox. 8 %). El inyector da pulsos cortos y el motor queda en ralentí (las rpm exactas, en el manual de servicio)."
fp[0]["t"] = fp[0]["t"].replace("[[xi|inyector]]", "inyector")
for p in fp:
    s = p["s"]
    if s.get("rpm") == 1600: s["rpm"] = 1500
    if s.get("rpm") == 8000: s["rpm"] = 7500
    if s.get("rpm") == 5200: s["rpm"] = 4800
fp[5]["t"] = fp[5]["t"].replace("por el papel lleno de mugre", "por el filtro lleno de mugre")
d["funciona"]["pasos"] = fp
d["cadenas"] = [
    {"t": "Filtro sin limpiar", "p": [["16", "Pasa de los 3.000 km sin limpiarlo o anda mucho en polvo y se tapa."], ["cuerpo", "Llega poco aire a la mariposa aunque aceleres."], ["5", "Con menos aire medido, el inyector rocía menos gasolina."], ["2", "La moto pierde fuerza y tienes que acelerar más para andar igual."]]},
    {"t": "Junta rajada", "p": [["9", "El caucho se reseca con el calor y se raja."], ["11", "Aunque aprietes las bandas, la grieta sigue abierta."], ["2", "Por la grieta entra aire que el computador no midió."], ["5", "La mezcla queda pobre: ralentí inestable y petardeo al soltar."]]},
    {"t": "Drenaje lleno", "p": [["21", "Nadie lo vacía y se llena de agua y aceite."], ["13", "Lo que sigue entrando se queda en el fondo de la caja."], ["16", "El filtro se moja, se tapa y la moto pierde fuerza."], ["26", "Si es aceite, viene del respiradero: revisa el nivel del motor."]]}]

# ---------------- página ----------------
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · XTZ 150 · fig. 6", "titulo": "Admisión e inyector · XTZ 150",
   "aviso": "Prototipo local. Dibujos propios; números de la figura 6 del catálogo XTZ150 (BBL1). El cuerpo del acelerador es de la figura 7 y se ve como contexto, con su ficha."}
d["textos"].update({"laminaAria": "Dibujo de la admisión de la XTZ 150: caja y filtro de aire, unión con resonador, cuerpo del acelerador como contexto, junta, inyector, múltiple y tobera. Cada número abre la ficha de su pieza.",
   "laminaTit": "Admisión de la XTZ 150"})
fila = e["cuando"][0]
d["cuando"] = [
    {"que": "Cambiar filtro de aire", "cuando": "<b>Cada 6.000 km</b>. Antes si andas en polvo o barro.", "tarea": "filtro-aire", "plazo": "Cada 6.000 km", "detalle": "Antes si andas en polvo o barro.",
     "fuente": "Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6. <span class=\"esq-s-ok\">Seguro</span>"},
    {"que": "Limpiar filtro de aire", "cuando": "<b>Cada 3.000 km</b>, entre cambios.", "plazo": "Cada 3.000 km", "detalle": "Entre cambios.",
     "fuente": "Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6. <span class=\"esq-s-ok\">Seguro</span>"},
    {"que": "Limpiar tubo de drenaje de la caja", "cuando": "<b>En cada servicio</b>. Más seguido con lluvia o polvo.", "plazo": "En cada servicio", "detalle": "Más seguido con lluvia o polvo.",
     "fuente": "Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6. <span class=\"esq-s-ok\">Seguro</span>"}]
d["fuentes"] = {"seguro": ["Catálogo de partes Yamaha XTZ150 BBL1 (Colombia, 2019), fig. 6 «Admisión 1» (pp. 14-15): números, nombres, cantidades y códigos; fig. 7 «Admisión 2» (p. 16): cuerpo del acelerador.",
                           "Filtro: limpiar cada 3.000 km y cambiar cada 6.000 km; tubo de drenaje en cada servicio: " + MP + "."],
   "aproximado": ["Forma de las piezas: dibujos propios de TallerYa, no a escala (parten de la admisión de otra moto con inyección).",
                  "Lugar de la tobera, el empaque del inyector y las bandas: plano de la fig. 6; el resonador, el conducto y el respiradero, dibujados en un lugar aproximado.",
                  "Funcionamiento, fallas y orden del desarme: práctica de taller; las rpm del «Cómo funciona» son aproximadas."],
   "lista": ["Catálogo de partes Yamaha XTZ150 BBL1 (2019). Copia local.", "Manual del propietario y garantía Yamaha XTZ150 (Incolmotos, rev. may-2025). Copia local."]}
d["pendientes"] = ["Torques (tornillos allen del múltiple, tornillo del inyector, bandas y brida), presión de la bomba de gasolina, prueba del inyector, rpm de ralentí y ajuste del tornillo de aire: manual de servicio XTZ150 (no hay copia en texto).",
                   "Función exacta de la válvula solenoide del cuerpo (fig. 7, ref. 3): manual de servicio.",
                   "«Limpiar filtro cada 3.000 km» y «tubo de drenaje en cada servicio» no son tareas propias en garaje/intervalos/yamaha_xtz_150.json (van en las notas de filtro-aire).",
                   "La unión (17) y la junta (9) se dibujan lisas con la biblioteca."]
d["v2"].pop("deriva", None)
for k in ("moto", "catalogo", "intervalos", "refsFigura"): d[k] = e[k]
d["visor"] = {"titulo": "Admisión e inyector", "sub": "Figura 6 · 30 números"}
d["pie"] = "TallerYa · piloto de esquema · 30-nov-2026 · solo local"
# ---- revisora 1 (lo que no es reemplazo directo) ----
F["18"].update({"nombre": "Sello de la tapa", "corto": "Sella la tapa contra la caja para que el aire solo entre por el conducto y pase por el filtro. Es un cordón de caucho del contorno de la tapa."})
d["nombres"]["18"] = "Sello de la tapa"
F["3"]["cuando"] = "Al armar: torque del manual de servicio."
F["8"].update({"sintomas": ["El inyector queda flojo o con juego en su asiento.", "El tornillo tiene la cabeza redondeada."],
   "fallas": [["maluso", "Apretado de más, la rosca se estira o se barre; flojo, el inyector vibra y deja pasar aire."], ["humedad", "El óxido lo pega y la cabeza se daña al soltarlo."]]})
F["22"].update({"sirve": "Mantiene el [[21|drenaje de la caja]] en su sitio para que no se suelte ni roce."})
F["22"]["corto"] = "Sostiene el tubo de drenaje de la caja del filtro para que no se suelte ni roce con nada. Es la grapa que lo abraza en su sitio."
F["21"].update({"porque": "Se reutiliza si no está rajado ni tapado.", "corto": "Bota el agua y el aceite que se juntan dentro de la caja del filtro, para que no mojen el filtro. Es un tubo corto que cuelga de la caja.",
   "fallas": [["edad", "El caucho se agrieta con los años."], ["calor", "El calor del motor lo reseca."], ["maluso", "Se dobla o se pellizca si se monta mal."]]})
F["30"]["certeza"] = F["30"]["certeza"] + [["ok", "Ref. 30: el catálogo en español dice «ANILLO DE ESPACIADOR» (mala traducción); en inglés, «PIPE, FUEL 1» (tubo de combustible)."]]
fp[5]["t"] = fp[5]["t"].replace("menos rpm, menos fuerza, y gastas más porque tienes que acelerar más", "menos rpm y menos fuerza; en el día a día tienes que acelerar más para andar igual").replace("Cambia el filtro a tiempo.", "Cámbialo a tiempo.")
d["cadenas"][2]["p"][3] = ["cuerpo", "Si lo que llega es aceite, ensucia la mariposa y el ralentí se desajusta."]
F["26"]["sintomas"] = F["26"]["sintomas"] + ["Mucho aceite en el drenaje: revisa el nivel del motor."]
d = reemplazar(d, [("Crypton FI 115 (BF24)", "XTZ150 (BBL1)"), ("Crypton FI 115", "XTZ 150"), ("Crypton FI", "XTZ 150"), ("Yamaha XTZ150", "XTZ150"), ("re:,? ?\\d+[,.]?\\d* N·m", " con el torque del manual de servicio"), ("[[5|inyector]]", "[[5|inyector de gasolina]]"), ("[[21|tubo de drenaje]]", "[[21|drenaje de la caja]]"), ("cuerpo de aceleración", "cuerpo del acelerador"), ("Cuerpo de aceleración", "Cuerpo del acelerador"), ("apriétalos en cruz", "apriétalos parejo, alternando"), ("manual de taller", "manual de servicio")])
pz2 = [p for p in d["piezas"] if p["id"] == "2"][0]; pz2["et"] = [40, 36]
guardar(L, d)
r = subprocess.run([PY, os.path.join(M, "plantillas_ficha.py"), os.path.join(M, "datos", L + ".json"), "--escribir"], capture_output=True, text=True, encoding="utf8", errors="replace")
print("plantillas:", (r.stdout + r.stderr).strip().splitlines()[-1:])
final(L)
