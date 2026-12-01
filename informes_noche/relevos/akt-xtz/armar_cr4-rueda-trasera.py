import sys, json, copy, subprocess; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "cr4-rueda-trasera"; d = cargar(L); e = esq(L)
P = {p["arte"]: p for p in d["piezas"] if p.get("arte")}
tens = [p for p in d["piezas"] if p.get("arte") == "arteTensor"]
args = {"corona": P["arteCorona"]["args"], "cadena": P["arteCadena"].get("args", []), "t1": tens[0]["args"], "t2": tens[1]["args"]}
# ---- arte ----
A = open(os.path.join(M, "datos", L + "-arte.remap.js"), encoding="utf8").read()
A = A.replace("figura F-8 de la AKT NKD 125 CBS 2025 (rueda trasera y transmisión final)", "figura F-7 de la AKT CR4 125 (rueda trasera, freno de tambor y porta sprocket)")
A = A.replace("Tijera (fig. F-14)", "Tijera (fig. F-17)").replace("fig. F-14", "fig. F-17").replace("de la NKD 125", "de la CR4 125")
A = A.replace("los cauchos de la campana", "los cauchos del cubo").replace("Campana por dentro", "Cubo por dentro")
ja = lambda a: ",".join(str(x) for x in a)
extra = """
/* ---------- rin de aleación (3): cubo con tambor, tres brazos curvos y aro ---------- */
function arteRinAleacion(x,y){let s=arteRin(x,y)+`<g filter="url(#ntSombra)">`;
  for(let k=0;k<3;k++){const a=k*120-90,P=(r,g)=>[f(x+r*Math.cos(rad(g))),f(y+r*Math.sin(rad(g)))];
    const [a1,b1]=P(27,a-14),[a2,b2]=P(99,a+10),[a3,b3]=P(99,a+34),[a4,b4]=P(27,a+10),[c1,d1]=P(70,a-6),[c2,d2]=P(66,a+30);
    s+=`<path d="M${a1} ${b1} Q${c1} ${d1} ${a2} ${b2} L${a3} ${b3} Q${c2} ${d2} ${a4} ${b4} Z" fill="url(#ntNegro)" stroke="#6c7479" stroke-width="1.2"/>`}
  return s+`</g>`+arteCampana(x,y);}
/* ---------- contexto (fig. F-17): cadena, corona y tensores del kit de arrastre ---------- */
const ctxCadena=()=>`<g data-ctx="cadena">${arteCadena(CAD)}${arteCorona(COR)}</g>`;
const ctxTensores=()=>`<g data-ctx="tensores">${arteTensor(T1)}${arteTensor(T2)}</g>`;
"""
extra = extra.replace("CAD", ja(args["cadena"])).replace("COR", ja(args["corona"])).replace("T1", ja(args["t1"])).replace("T2", ja(args["t2"]))
A = A.replace("\nreturn {defs:DEFS,", extra + "\nreturn {defs:DEFS,arteRinAleacion,ctxCadena,ctxTensores,")
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(A)
# ---- piezas ----
fuera = {"arteCampana", "arteRadios", "arteNeumatico", "arteLeva", "arteIndicador", "arteCorona", "arteCadena", "arteTensor"}
pz = [p for p in d["piezas"] if p.get("arte") not in fuera and not p["id"].startswith("x")]
d["piezas"] = pz
for p in pz:
    if p.get("arte") == "arteRin": p["arte"] = "arteRinAleacion"
    if p["id"] == "11":
        c = p["p"].pop("copias", [[17, -11]])[0]
        p2 = copy.deepcopy(p); p2.update(id="2", n="2"); p2["p"].update(x=round(p["p"]["x"] + c[0], 1), y=round(p["p"]["y"] + c[1], 1), r=16, ri=7.5)
        p2["anc"] = [p2["p"]["x"], p2["p"]["y"]]; p2["et"] = [26, -34]
    if p["id"] == "10": p["p"].pop("copias", None)
pz.append(p2)
e7 = copy.deepcopy(next(p for p in e["piezas"] if p["id"] == "7")); p10 = next(p for p in pz if p["id"] == "10")
e7["p"].update(x=round(p10["p"]["x"] - 20, 1), y=round(p10["p"]["y"] + 22, 1)); e7["anc"] = [e7["p"]["x"], e7["p"]["y"]]; e7["et"] = [-30, 30]; e7["vis"] = "exp"
pz.append(e7)
d["contexto"] = [{"arte": "arteTijera", "alPrincipio": True}, {"arte": "ctxTensores", "alPrincipio": True}, {"arte": "ctxCadena", "despuesDe": "13"}]
# ---- fichas ----
for k in [k for k in d["fichas"] if k.startswith("x")]: d["fichas"].pop(k)
d["nombres"] = {a: b for a, b in d.get("nombres", {}).items() if not a.startswith("x")}
d.update(moto="akt-cr4", figura="F7", catalogo="akt-cr4", intervalos="akt_cr4_125")
d["refsFigura"] = [str(i) for i in range(1, 18)]
d["ordenChips"] = ["1", "12", "17", "13", "6", "8", "14", "7", "10", "15", "16", "3", "11", "2", "5", "4"]
d["ocultas"] = [x for x in d.get("ocultas", []) if not x.startswith("x")]
d["kits"] = {"9": ["8", "13", "14"]}
for k in ("2", "7"): d["fichas"][k] = {}
d["fichas"]["7"].update(que="La lámina de acero que va debajo de las cabezas de los [[10|tornillos]] de la corona, contra el [[13|porta sprocket]].",
    sirve="Reparte el apriete de los tornillos y, doblada contra sus cabezas, no deja que se aflojen.",
    sintomas=["Tornillos de la corona flojos o con juego.", "Pestañas de la platina rotas o sin doblar."],
    fallas=[["maluso", "Reutilizarla después de doblarla varias veces la debilita y se rompe."]],
    decision="cambia", porque="Es barata: si sus pestañas ya se doblaron o se rajaron, va nueva al cambiar la corona.", dif="taller",
    cuando="Cámbiala cuando cambies la corona o el kit de arrastre.", certeza=[["ap", "Para qué sirve y cuándo cambiarla: práctica de taller."]])
cat_de(d, e, "Nombre, código y cantidad: catálogo AKT 125 CR4 CBS, fig. F-7 (p. 20 del PDF).")
for k in d["kits"]["9"]:
    d["fichas"][k]["cat"] += " · también en el kit ref. 9 (Portasprocket R3/CR4, 290390008-0001)"
N = {"1": "Eje de la rueda trasera", "12": "Buje izquierdo del eje", "2": "Rodamiento grande de la rueda", "11": "Rodamiento pequeño de la rueda",
     "5": "Retén del cubo", "6": "Cauchos del cubo", "3": "Rin de aleación", "4": "Llanta", "7": "Platina de los tornillos de la corona", "10": "Tornillo de la corona"}
for k, v in N.items(): ficha(d, k, nombre=v)
d["fichas"]["cadena"] = {"ctx": True, "nombre": "Kit de arrastre (cadena, piñón y corona)", "cat": "Fig. F-17 del catálogo: Kit Arrast 14/40x124 125R3", "codigo": "",
    "que": "La cadena 428 de 124 eslabones, el piñón de 14 dientes del motor y la corona de 40 dientes atornillada al [[13|porta sprocket]].",
    "sirve": "Lleva la fuerza del motor a la rueda trasera.", "sintomas": ["Ruido de cadena seca o golpes al soltar el acelerador.", "Dientes de la corona en punta o torcidos."],
    "fallas": [["desgaste", "La cadena se estira y los dientes se gastan con los km."], ["maluso", "Sin lubricar o muy tensa, se gasta el doble."]],
    "decision": "cambia", "porque": "Cadena, piñón y corona se cambian juntos: una cadena nueva en dientes gastados dura poco.", "dif": "taller",
    "cuando": "Lubrícala cada 600 km y revisa el juego cada vez que la lubricas.", "certeza": [["ok", "Kit 14/40 × 124: catálogo AKT 125 CR4 CBS, fig. F-17 (p. 30)."]]}
d["fichas"]["tensores"] = {"ctx": True, "nombre": "Tensores de la cadena", "cat": "Fig. F-17 del catálogo: Tensor Cadena 162CR4", "codigo": "",
    "que": "Las dos piezas en las puntas de la tijera que corren el eje hacia atrás para templar la cadena.", "sirve": "Ajustan el juego de la cadena y alinean la rueda.",
    "sintomas": ["Marcas distintas a cada lado.", "La rueda queda torcida y la cadena se monta en los dientes."], "fallas": [["maluso", "Girar uno más que el otro tuerce la rueda."]],
    "decision": "repara", "porque": "Se ajustan; solo van nuevos si la rosca está dañada.", "dif": "facil", "cuando": "Cada vez que ajustes la cadena.",
    "certeza": [["ok", "Tensor de cadena: catálogo AKT 125 CR4 CBS, fig. F-17 (p. 30)."]]}
# ---- pasos ----
m = {}
for p in d["pasos"]:
    for k, v in p.get("m", {}).items(): m.setdefault(k, v)
m["2"] = [60, -30]; m["7"] = [-40, 40]
mv = lambda *ids: {i: m.get(i, [40, -40]) for i in ids}
d["pasos"] = [
 {"m": mv("17"), "t": "<b>Rueda en el aire.</b> Motor apagado, en neutro y la moto en el gato central. Afloja la [[17|tuerca del eje]] y los [[tensores|tensores]], empuja la rueda adelante y saca la [[cadena|cadena]] de la corona. Nunca gires la rueda con la mano entre cadena y corona."},
 {"m": mv("1", "12"), "t": "<b>Eje y buje.</b> Suelta la varilla del freno y el brazo de torque. Saca la tuerca y el [[1|eje]] sosteniendo la rueda; anota de qué lado va el [[12|buje izquierdo]]. Al armar: eje con grasa y tuerca con el torque del manual."},
 {"m": mv("13", "6", "10", "7"), "t": "<b>Porta sprocket y cauchos.</b> Con la rueda afuera, el [[13|porta sprocket]] sale con la corona jalándolo hacia ti. Saca los [[6|cauchos]]. Para cambiar la corona, quita los [[10|tornillos]] y su [[7|platina]]. Al armar: tornillos en cruz con su torque."},
 {"m": mv("14", "8"), "t": "<b>Rodamiento del porta sprocket.</b> Saca el [[8|buje]] y el [[14|rodamiento]] con extractor o un botador desde el otro lado, sin golpear la pista de adentro. Al armar: rodamiento nuevo, metido por la pista de afuera."},
 {"m": mv("15", "16"), "t": "<b>Freno de tambor.</b> Saca el [[15|portabandas]] y limpia el polvo con trapo húmedo, sin soplarlo. Quita las [[16|bandas]] con sus resortes. Al armar: poca grasa en la leva, sin tocar los forros, y prueba el freno con la moto quieta."},
 {"m": mv("11", "2", "5", "4", "3"), "t": "<b>Rueda.</b> Cambiar la [[4|llanta]] es trabajo de desmontadora. Los rodamientos [[11|pequeño]] y [[2|grande]] y el [[5|retén]] salen del cubo del [[3|rin]] con extractor y van nuevos. Rin de aleación rajado: va nuevo."}]
d["sujeta"] = {"17": ["1"], "1": ["12", "13", "15", "3"], "10": ["13"]}
G = {"eje": (["1", "12"], [0, 1]), "arrastre": (["13", "6", "8", "14", "7"], [2, 3]), "rueda": (["15", "16", "3", "11", "2", "5", "4"], [4, 5])}
d["v2"]["grupos"] = [g for g in d["v2"]["grupos"] if g["id"] != "freno"]
for g in d["v2"]["grupos"]:
    g["piezas"], g["pasos"] = G[g["id"]]
    if g["id"] == "eje": g["nombre"], g["corto"] = "Eje y buje", "Eje"
    if g["id"] == "arrastre":
        g["nombre"], g["corto"] = "Porta sprocket y cauchos", "Porta sprocket"; g["torn"] = [{"nombre": "Tornillo de la corona", "corto": "Tornillo", "ids": ["10"], "cant": 1}]
    if g["id"] == "rueda": g["nombre"], g["corto"] = "Rueda y freno de tambor", "Rueda"
d["v2"]["con3d"] = ["13"]
d = reemplazar(d, [("[[x|campana]]", "cubo del [[3|rin]]"), ("[[x|tensores]]", "[[tensores|tensores]]"), ("[[x|tensor]]", "[[tensores|tensor]]"),
    ("[[x|cadena]]", "[[cadena|cadena]]"), ("[[x|eje abrebandas]]", "eje abrebandas"), ("[[x|leva]]", "leva"), ("[[x|resortes]]", "resortes"),
    ("[[10|rodamiento]]", "[[11|rodamiento]]"), ("[[12|campana]]", "cubo del [[3|rin]]"),
    ("AKT NKD 125 CBS 2025", "AKT 125 CR4 CBS"), ("AKT NKD 125", "AKT CR4 125"), ("NKD 125", "CR4 125"), ("de la NKD", "de la CR4"),
    ("lámina F-8", "lámina F-7"), ("Lámina F-8", "Lámina F-7"), ("fig. F-8", "fig. F-7"), ("Figura F-8", "Figura F-7"), ("fig. F-14", "fig. F-17"), ("F-14", "F-17"),
    ("15 dientes", "14 dientes"), ("38 dientes", "40 dientes"), ("3.00-18", "110/80-17"), ("akt_nkd_125", "akt_cr4_125")])
F = d["fichas"]
F["1"]["que"] = "La varilla de acero que atraviesa la tijera, el [[12|buje]], el [[13|porta sprocket]] y el cubo del [[3|rin]], y se cierra con la [[17|tuerca]]."
F["3"]["que"] = "La rueda de aluminio de una sola pieza: aro de 2.15 × 17, tres brazos curvos y el cubo con el tambor del freno adentro."
F["3"]["porque"] = "Un rin de aleación con un golpe leve lo revisa un taller especializado; rajado o con el aro doblado, va nuevo."
F["4"]["que"] = "La cubierta de caucho con labrado, medida 110/80-17, montada en el [[3|rin]]."
F["16"]["que"] = "El juego de bandas con forro que va adentro del tambor, en el cubo del [[3|rin]]."
F["11"]["que"] = "Uno de los dos rodamientos sellados del cubo del [[3|rin]]: el pequeño, medida 6202; el otro es el [[2|grande]], medida 6302."
F["13"]["sirve"] = "Pasa el giro de la [[cadena|cadena]] a la rueda a través de los [[6|cauchos]]."
F["5"]["que"] = "El retén de caucho de 22 × 35 × 5 mm que tapa un rodamiento del cubo del [[3|rin]]."
F["7"]["arrastra"] = ["Platina reutilizada → un [[10|tornillo]] de la corona se afloja y la corona bambolea."]
F["cadena"]["arrastra"] = ["Cadena estirada → se comen los dientes de la corona y del piñón, y se cambia el kit completo."]
d["pendientes"] = [x for x in d.get("pendientes", []) if "NKD" not in x and "campana" not in x.lower() and "Lado de la tuerca" not in x] + [
    "El catálogo vende el tornillo de la corona por unidad (cant. 1): pide los que lleve tu corona."]
CAD = {"Cadena sin lubricar": [["cadena", "Seca, la cadena se estira y los dientes de la corona se afilan."], ["tensores", "Corres los tensores hasta el tope y ya no alcanzan."], ["6", "Los tirones de la cadena floja rompen los cauchos."], ["13", "El porta sprocket golpea el cubo y se come sus asientos."]],
 "Tensores desiguales": [["tensores", "Corres uno de los tensores más que el otro."], ["1", "El eje queda cruzado y la rueda no va en línea con el piñón."], ["cadena", "La cadena se come los costados de los dientes y se puede salir."], ["14", "El rodamiento del porta sprocket recibe carga de lado y se gasta."]]}
d["cadenas"] = [c for c in d["cadenas"] if c["t"] in CAD]
for c in d["cadenas"]: c["p"] = CAD[c["t"]]
d["cadenas"].append({"t": "Rodamiento del porta sprocket gastado", "p": [["14", "El rodamiento toma juego por agua o por la cadena muy tensa."], ["13", "El porta sprocket bambolea con la corona."], ["cadena", "La cadena trabaja torcida y se estira más rápido."]]})
for f in d["fichas"].values():
    if isinstance(f.get("conecta"), list): f["conecta"] = [x for x in f["conecta"] if not (x == "x" or (isinstance(x, list) and x and x[0] == "x"))]
d = reemplazar(d, [("El [[x|indicador]] en el límite.", "La palanca del freno baja más de lo normal antes de frenar."), ("Entra agua si el [[x|retén]] está roto.", "Entra agua al lavar la moto con hidrolavadora de cerca."),
    ("[[1|eje]] sosteniendo", "[[1|eje]] sosteniendo"), ("el [[12|buje]], el [[13|porta", "el buje izquierdo, el [[13|porta")])
for c in d["cuando"]:
    if c.get("tarea") == "cadena-lubricar": c.pop("tarea"); c["fuente"] = "Plan de TallerYa: lubricación de la cadena cada 600 km para todas las líneas (decisión del 15-nov-2026); el manual de la CR4 no trae cuadro. <span class=\"esq-s-ap\">Aproximado</span>"
d["pendientes"].append("«Cuándo»: la lubricación de la cadena no está en garaje/intervalos/akt_cr4_125.json.")
d["cabeza"]["aviso"] = "Prototipo local. Dibujos propios. Figura F-7 del catálogo (125 CR4 CBS): rueda trasera, freno de tambor y porta sprocket. La cadena, la corona y los tensores se ven como contexto: van en la F-17."
d["visor"]["sub"] = "Lámina F-7 · 17 números"
d["pie"] = "Dibujos propios de TallerYa a partir del catálogo de partes AKT 125 CR4 CBS (fig. F-7). Datos sin fuente marcados como aproximados."
d["textos"]["introFunciona"] = "Cómo llega la fuerza del motor a la rueda, en cinco pasos. A la izquierda, piñón, cadena y corona; a la derecha, los cauchos del cubo y las marcas de los tensores."
d["textos"]["laminaAria"] = "Dibujo de la rueda trasera de la AKT CR4 125 desde el lado de la cadena: porta sprocket, eje, rin de aleación y, detrás, el freno de tambor; cadena, corona y tensores como contexto. Cada número abre la ficha de su pieza."
d["fuentes"]["seguro"] = ["Números, nombres, códigos y cantidades: catálogo de partes AKT 125 CR4 CBS, fig. F-7 «Rueda trasera» (p. 20 del PDF).",
    "Rodamientos 6302-2RS, 6202-2RS y 6004-2RS, retén 22×35×5, rin 2.15×17, llanta 110/80-17 y tuerca M14: mismo catálogo.",
    "Kit de arrastre 14/40 × 124, cadena 428H × 124 y tensores: catálogo, fig. F-17 (p. 30 del PDF)."]
d["fuentes"]["aproximado"] = [x.replace(" (el manual dice 500 km, según la lectura del auditor del manual escaneado)", "") for x in d["fuentes"]["aproximado"]] + ["Rin de aleación de tres brazos curvos: dibujado a ojo."]
d["fuentes"]["lista"] = ["Catálogo de partes AKT 125 CR4 CBS (local)", "Manual del propietario AKT CR4 125 (escaneado)"]
d = reemplazar(d, [("125 CR4 CBS", "125 CR4")])
guardar(L, d)
r = subprocess.run([PY, os.path.join(M, "plantillas_ficha.py"), os.path.join(M, "datos", L + ".json"), "--hermana", "nkd-transmision", "--escribir"], capture_output=True, text=True, encoding="utf8", errors="replace")
print("plantillas:", (r.stdout + r.stderr).strip().splitlines()[-1:])
final(L)
