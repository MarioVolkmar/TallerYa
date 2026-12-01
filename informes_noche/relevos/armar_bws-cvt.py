"""Arma motor/datos/bws-cvt.json (CVT de la BWS 125 BA54, fig. 10 «Embrague») desde la copia remapeada de nmax-fig12.
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_bws-cvt.py"""
import copy, json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "bws-cvt"
rem = D / f"{L}.remap.json"
if not rem.exists():
    rem.write_text((D / f"{L}.json").read_text(encoding="utf-8"), encoding="utf-8")
d = json.loads(rem.read_text(encoding="utf-8"))
esq = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = esq[k]
d.get("v2", {}).pop("deriva", None)
d["hermana"] = "nmax-fig12"
d["lamina"] = L
FUERA = {"x8", "x9", "x11", "x15", "x17", "x21", "x22", "x23", "x30", "x31", "x32", "x33"}
# lo que en la BWS va dentro de otra pieza del catálogo
DENTRO = {"x8": "23", "x9": "23", "x11": "23", "x17": "20", "x15": "18", "x21": "16", "x22": "16", "x23": "16", "x30": "tapa", "x31": "tapa", "x32": "tapa", "x33": "14"}
NOMBRE = {"x8": "zapatas", "x9": "amortiguadores", "x11": "seguros", "x17": "bujes", "x15": "sellos", "x21": "rodamiento", "x22": "anillo de seguro", "x23": "rodamiento de agujas", "x30": "rodamiento", "x31": "buje", "x32": "anillo de seguro", "x33": "arandela"}
def fix(s):
    if not isinstance(s, str): return s
    s = re.sub(r"\[\[(x\d+)\|([^\]]+)\]\]", lambda m: f"[[{DENTRO[m[1]]}|{m[2]}]]", s)
    for a, b in ((r"NMAX 155", "BWS 125"), (r"NMAX BBE4", "BWS 125 BA54"), (r"la NMAX", "la BWS"), (r"NMAX", "BWS 125"), (r"figura 12", "fig. 10"), (r"fig\. 12", "fig. 10"), (r"lámina 12", "fig. 10"),
                 (r"cuando parpadea el indicador V-BELT del tablero", "según el cuadro de mantenimiento"), (r",? y reinicia el aviso de correa del tablero", ""), (r"155 cc", "125 cc"), (r" con sus bujes", ""), (r"los bujes", "los pasadores"), (r" y sus bujes", ""), (r"cada 6\.000 km", "seguido, y más si andas con polvo"), (r"cuadro de mantenimiento de Yamaha", "cuadro de mantenimiento del fabricante"), (r"manual de Yamaha", "manual del fabricante"), (r"Yamaha no da", "El fabricante no da"), (r"1000PS", "ficha técnica")):
        s = re.sub(a, b, s)
    return s
def fixall(o):
    if isinstance(o, dict): return {k: fixall(v) for k, v in o.items()}
    if isinstance(o, list): return [fixall(v) for v in o]
    return fix(o)

# ---------- piezas ----------
P = {p["id"]: p for p in d["piezas"] if p["id"] not in FUERA}
P["23"]["arte"] = "arteConjunto"
P["23"]["vis"] = "arm"
def comun(i, tipo, x, y, p, vis="exp", extra=None):
    q = {"id": i, "n": i, "anc": [x, y], "et": [0, -46], "vis": vis, "chica": 1, "comun": tipo, "p": dict(x=x, y=y, **p)}
    q.update(extra or {}); return q
nuevas = {
    "1": comun("1", "rodamiento", 700.0, 326.0, {"r": 15, "ri": 8, "ancho": 9}, extra={"oculto": True}),
    "3": comun("3", "rodamiento", 668.0, 346.0, {"r": 20, "ri": 10, "ancho": 10}, extra={"oculto": True}),
    "4": comun("4", "reten", 652.0, 356.0, {"r": 18, "ri": 10, "ancho": 5}, extra={"oculto": True}),
    "2": {"id": "2", "n": "2", "arte": "arteEje", "args": [690.0, 332.0], "anc": [716.0, 306.0], "et": [48, -44], "vis": "arm"},
    "6": comun("6", "reten", 306.0, 396.0, {"r": 17, "ri": 11, "ancho": 4, "copias": [[10, -6], [-10, 6]]}),
    "19": comun("19", "oring", 595.0, 394.0, {"r": 18, "g": 3, "copias": [[8, -5], [-8, 5]]}),
}
orden = []
for p in d["piezas"]:
    i = p["id"]
    if i in FUERA: continue
    if i == "16": orden += [nuevas[k] for k in ("1", "2", "3", "4")]
    if i == "5": orden.append(nuevas["6"])
    if i == "17": orden.append(nuevas["19"])
    orden.append(P[i])
d["piezas"] = orden
for c in d.get("contexto", []):
    if c.get("despuesDe") in FUERA: c["despuesDe"] = "1"

# ---------- pasos ----------
S = d["pasos"]
for s in S:
    for k in list(s["m"]):
        if k in FUERA: del s["m"][k]
def mueve(i, otro):
    for s in S:
        if otro in s["m"]: s["m"][i] = list(s["m"][otro])
mueve("6", "5"); mueve("19", "18")
def paso(t, m, dif=None):
    p = {"t": t, "m": m}
    return p
orig = copy.deepcopy(S)
S[0]["t"] = "<b>Tapa de la CVT.</b> Con la moto en el gato central y el motor frío, suelta los tornillos de la tapa del lado izquierdo y retírala (es otra figura)."
S[2]["t"] = "<b>Polea de aletas.</b> Sale la mitad de afuera del variador, la que tiene aletas para ventilar la caja, y detrás de ella su arandela. La correa queda floja adelante."
S[6]["t"] = "<b>Polea móvil del variador.</b> Sale del cigüeñal con todo lo de adentro: buje, rodillos, leva y correderas. Sostenla cerrada para que los rodillos no se caigan."
S[8]["t"] = "<b>Leva y correderas.</b> Sale la leva, la pared de atrás contra la que se apoyan los rodillos. Las tres correderas plásticas la centran dentro de la polea y se gastan."
S[10]["t"] = "<b>Arandela y correderas.</b> Revisa la arandela plana que va entre el buje y la polea de aletas, y saca las correderas de la leva."
S[11]["t"] = "<b>Portador del clutch.</b> Con el compresor de resorte aprieta el resorte de la polea trasera y, con la llave especial, suelta la tuerca grande. Sale el portador con las zapatas puestas. <b>No sueltes la tuerca sin compresor:</b> el resorte salta."
S[12]["t"] = "<b>Resortes del clutch.</b> Revisa las zapatas y suelta los tres resortes. Mide el forro: si está delgado, vidriado o disparejo, cambia el portador completo."
S[14]["t"] = "<b>Las dos mitades de la polea trasera.</b> Saca los tres pasadores guía: la polea móvil sale con sus sellos y sus anillos O. <b>Al armar:</b> caras limpias y sin grasa; grasa solo por dentro; sellos y anillos O nuevos; tuercas al torque del manual de servicio."
S[10]["m"].pop("x33", None)
sellos = {"t": "<b>Sellos de la polea móvil del variador.</b> Salen los dos, uno a cada lado del centro. Van nuevos si están resecos o rotos.", "m": {"6": [(S[9]["m"].get("5", [0, 0])[0]) - 130, S[9]["m"].get("5", [0, 0])[1]]}}
eje = {"t": "<b>Eje de entrada de la transmisión.</b> Va detrás de la polea trasera y entra a la caja de engranajes: solo sale al abrir la caja (fig. 11), con su cojinete, retén y el otro cojinete. <b>Al armar:</b> retén nuevo.", "m": {"2": [70, -190], "4": [-70, -190], "3": [-150, -190], "1": [150, -190]}}
S.append(eje)
S.insert(10, sellos)
for s in S:
    if not s["m"]: s["m"] = {}
S[0]["m"] = {}

# ---------- grupos ----------
G = {g["id"]: g for g in d["v2"]["grupos"] if g["id"] != "tapa"}
def idx(*viejos):  # índice nuevo de los pasos viejos (se insertó uno en la posición 10; el último es el eje)
    return [i if i < 10 else i + 1 for i in viejos]
SEL, EJE = 10, len(S) - 1
G["variador"].update(piezas=["14", "5", "6", "7", "8", "9", "10", "12"], pasos=idx(1, 2, 6, 7, 8, 9, 10) + [SEL])
G["variador"]["torn"] = [{"nombre": "Tuerca y arandela del variador", "corto": "Tuerca", "ids": ["15", "11"], "cant": 2}]
G["variador"].pop("marca", None)
G["correa"]["pasos"] = idx(4, 5)
G["campana"]["pasos"] = idx(3)
G["clutch"].update(nombre="Clutch y polea trasera", piezas=["23", "24", "16", "17", "18", "19", "20", "21", "22"], pasos=idx(4, 11, 12, 13, 14))
G["eje"] = {"id": "eje", "nombre": "Eje de entrada", "corto": "Eje", "piezas": ["1", "2", "3", "4"], "torn": [], "pasos": [EJE], "marca": [740, 280]}
d["v2"]["grupos"] = [G[k] for k in ("variador", "correa", "campana", "clutch", "eje")]
d["v2"]["con3d"] = ["17", "26", "13"]
d["v2"]["toqueExtra"] = []
d["sujeta"] = {"15": ["11", "14"], "27": ["26"], "25": ["23"]}
# la arandela 12 sale con la polea de aletas (paso 2) y las correderas con la leva (paso 8): sin paso aparte
AR = next(i for i, x in enumerate(S) if x["t"].startswith("<b>Arandela y correderas"))
def junta(pid, destino, desde):
    tot = [0, 0]
    for j in range(desde, len(S)):
        if pid in S[j]["m"]:
            v = S[j]["m"].pop(pid); tot[0] += v[0]; tot[1] += v[1]
    S[destino]["m"][pid] = tot
junta("12", 2, 2); junta("9", 8, 7)
del S[AR]
S[2]["t"] = S[2]["t"].replace("su arandela", "su [[12|arandela]]")
for g in d["v2"]["grupos"]:
    g["pasos"] = [i if i < AR else i - 1 for i in g["pasos"] if i != AR]


# ---------- fichas ----------
F = {n: f for n, f in d["fichas"].items() if n not in FUERA}
def esqf(n):
    e = esq["fichas"][n]; F[n].update(cat=e["cat"], codigo=e["codigo"], certeza=[["ok", "Nombre y cantidad: catálogo de partes BWS 125 (BA54), fig. 10."]])
def ficha(n, nombre, que, sirve, fallas, sint, cuando, decision, porque, dif, conecta, arrastra=None):
    e = esq["fichas"][n]
    F[n] = {"nombre": nombre, "cat": e["cat"], "codigo": e["codigo"], "que": que, "sirve": sirve, "fallas": fallas, "sintomas": sint, "cuando": cuando,
            "decision": decision, "porque": porque, "dif": dif, "conecta": conecta, "rodar": "pronto",
            "certeza": [["ok", "Nombre y cantidad: catálogo de partes BWS 125 (BA54), fig. 10."], ["ap", "Función, fallas y revisión: práctica de taller."]],
            "certezaDe": {k: "ap" for k in ("que", "sirve", "sintomas", "fallas", "porque", "cuando")}}
    if arrastra: F[n]["arrastra"] = arrastra
ficha("1", "Cojinete interior del eje de entrada", "Un rodamiento de bolas en la punta del [[2|eje de entrada]], dentro de la caja de engranajes.", "Sostiene la punta del eje para que gire sin juego.",
      [["desgaste", "Las bolas y las pistas se pican con los años o con aceite viejo."], ["humedad", "Si entra agua a la caja, se oxida."]], ["Zumbido atrás que sube con la velocidad.", "Juego en la polea trasera al moverla con la mano."],
      "Revísalo cuando abras la caja de engranajes.", "cambia", "Un rodamiento ruidoso o con juego va nuevo; no se repara.", "taller", ["2"], ["Rodamiento dañado → el [[2|eje]] baila y daña el [[4|retén]]."])
ficha("2", "Eje de entrada de la transmisión", "El eje con piñón que atraviesa la [[16|polea fija trasera]] y la [[26|campana]] y entra a la caja de engranajes.", "Recibe el giro de la campana y lo lleva a los engranajes de la rueda.",
      [["desgaste", "Los dientes o las estrías se gastan."], ["maluso", "Con la [[27|tuerca]] floja se dañan las estrías."]], ["Ruido de engranajes que cambia al acelerar y soltar.", "La rueda no se mueve aunque la campana gire."],
      "Revísalo cuando abras la caja de engranajes.", "cambia", "Si tiene dientes picados o estrías redondeadas va nuevo, junto con el piñón que engrana.", "taller", ["1", "3", "4", "26"])
ficha("3", "Cojinete del eje de entrada", "El rodamiento grande que sostiene el [[2|eje de entrada]] en la pared de la caja.", "Aguanta la fuerza del eje y de la polea trasera.",
      [["desgaste", "Se pica y empieza a zumbar."], ["humedad", "El agua le lava la grasa y lo oxida."]], ["Zumbido en la rueda trasera.", "Polea trasera con juego."],
      "Revísalo cuando abras la caja o si la polea trasera tiene juego.", "cambia", "No se repara: va nuevo y con [[4|retén]] nuevo.", "taller", ["2", "4"])
ficha("4", "Retén del eje de entrada", "Un retén de caucho entre la caja de engranajes y el lado de la correa.", "Deja el aceite en la caja y no lo deja pasar a la [[13|correa]] ni a las zapatas.",
      [["desgaste", "El labio se reseca y se endurece."], ["maluso", "Si se instala torcido o sin lubricar, fuga desde el primer día."]], ["Aceite o goteo detrás del clutch.", "La correa o la campana aparecen aceitadas y el clutch patina."],
      "Revísalo en cada cambio de correa: busca aceite alrededor.", "cambia", "Un retén que gotea va nuevo, siempre.", "taller", ["2", "3", "13"], ["Aceite en la caja de la correa → la correa patina y las zapatas se contaminan."])
ficha("6", "Sellos de la polea móvil del variador", "Dos sellos de caucho, uno a cada lado del centro de la [[5|polea móvil]].", "Encierran la grasa del [[10|buje]] para que no llegue a la correa.",
      [["desgaste", "El caucho se reseca con el calor."], ["maluso", "Si se aplastan al armar, dejan salir la grasa."]], ["Grasa salpicada dentro de la tapa.", "La correa patina sin razón aparente."],
      "Revísalos en cada cambio de correa.", "cambia", "Van nuevos si están duros, cortados o dejan grasa.", "taller", ["5", "10"], ["Grasa en la correa → patina y se recalienta."])
ficha("19", "Anillos O de la polea trasera", "Dos anillos de caucho en el cuello de la [[17|polea móvil trasera]].", "Retienen la grasa de los [[20|pasadores guía]] dentro del cuello.",
      [["desgaste", "Se endurecen con el calor."], ["maluso", "Se cortan si se montan en seco o torcidos."]], ["Grasa en las caras de la polea trasera.", "La correa se unta y patina."],
      "Cámbialos cada vez que abras la polea trasera.", "cambia", "Son baratos: van nuevos en cada desarme.", "taller", ["17", "18", "20"], ["Anillo O roto → la grasa llega a la correa y a las zapatas."])
F["23"]["nombre"] = "Portador del clutch con zapatas"
F["23"]["que"] = "Una placa de aluminio montada en la polea trasera con las tres zapatas de fricción pivotando en sus pasadores; trae resortes ([[24|resortes]]), amortiguadores y seguros."
F["23"]["sirve"] = "Cuando sube la velocidad, las zapatas se abren y agarran la [[26|campana]]; en ralentí vuelven y la rueda queda suelta."
F["23"]["fallas"] = [["desgaste", "El forro de las zapatas se adelgaza o se vidria."], ["maluso", "Si le llega grasa o aceite, el clutch patina."]]
F["23"]["sintomas"] = ["La moto vibra al arrancar.", "Acelera y no avanza con fuerza.", "La rueda quiere avanzar en ralentí."]
F["23"]["porque"] = "El catálogo lo vende completo («portador de embrague completo»): si el forro está delgado o vidriado, va el conjunto; los resortes se venden aparte."
F["23"]["conecta"] = ["24", "26", "25"]
for n in ("5", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "20", "21", "22", "24", "25", "26", "27"):
    esqf(n)
for n, nom in {"5": "Polea móvil del variador", "7": "Rodillos del variador (juego)", "8": "Leva del variador", "9": "Correderas de la leva", "10": "Buje del variador",
               "11": "Arandela de la tuerca del variador", "12": "Arandela del buje", "14": "Polea fija del variador (con aletas)", "15": "Tuerca del variador", "16": "Polea fija trasera",
               "17": "Polea móvil trasera", "18": "Sellos de la polea móvil trasera", "20": "Pasadores guía", "21": "Resorte de la polea trasera", "22": "Asiento del resorte",
               "24": "Resortes de las zapatas", "25": "Tuerca del portador del clutch", "26": "Campana del clutch", "27": "Tuerca de la campana", "13": "Correa en V"}.items():
    F[n]["nombre"] = nom
F["8"]["que"] = "La leva de tres brazos, fija al cigüeñal detrás de los [[7|rodillos]]. Es la pared de atrás del variador; los canales donde corren los rodillos están en la [[5|polea móvil]]."
F["9"]["que"] = "Tres correderas de plástico en las puntas de los brazos de la [[8|leva]]."
F["12"]["que"] = "Una arandela plana entre el [[10|buje]] y la [[14|polea de aletas]]."
F["12"]["conecta"] = ["10", "14"]
F["18"]["que"] = "Dos sellos de aceite en el cuello de la [[17|polea móvil trasera]]."
F["20"]["que"] = "Tres pasadores cortos que van en el cuello de la polea trasera y asoman por las ranuras de la [[17|polea móvil]]."
F["16"]["que"] = "La mitad de adentro de la polea trasera, con un eje hueco largo que va sobre el [[2|eje de entrada]]; trae sus cojinetes."
F["16"]["conecta"] = ["17", "20", "2"]
F["16"]["porque"] = "Si la cara tiene escalón o los cojinetes suenan o tienen juego, va nueva (el catálogo la vende completa)."
for f in F.values():
    f["conecta"] = [DENTRO.get(c, c) for c in f.get("conecta", []) if DENTRO.get(c, c) in F]
    f["conecta"] = list(dict.fromkeys(f["conecta"]))
    if f.get("efectos"): f.pop("efectos")
d["fichas"] = fixall(F)
def _coj(o):
    if isinstance(o, str): return o.replace("Rodamiento", "Cojinete").replace("rodamientos", "cojinetes").replace("rodamiento", "cojinete")
    if isinstance(o, list): return [_coj(x) for x in o]
    if isinstance(o, dict): return {k: _coj(v) for k, v in o.items()}
    return o
d["fichas"] = _coj(d["fichas"])
d["nombres"] = {n: f["nombre"] for n, f in d["fichas"].items() if n in esq["fichas"]}
d["ordenChips"] = ["14", "15", "11", "12", "10", "5", "6", "7", "8", "9", "13", "26", "27", "23", "24", "25", "21", "22", "17", "18", "19", "20", "16", "1", "2", "3", "4", "tapa"]
d["ocultas"] = [x for x in d.get("ocultas", []) if x not in FUERA] + ["1", "3", "4"]
d.pop("remapeo", None)

# ---------- cadenas, funciona, cuándo, textos ----------
cad = fixall(d["cadenas"])
for c in cad:
    c["p"] = [[DENTRO.get(i, i), t] for i, t in c["p"]]
    c["p"] = [[i, t.replace("la placa", "la leva").replace("La rampa", "La leva")] for i, t in c["p"]]
d["cadenas"] = cad
d["funciona"] = fixall(d["funciona"])
FU = "Manual del propietario Yamaha YW125 (1CE-F8199-S0, otro mercado), cuadro de mantenimiento (pp. 6-3 a 6-5). <span class=\"esq-s-ap\">Aproximado</span>"
d["cuando"] = [
    {"que": "Cambiar la correa en V", "cuando": "Cada <b>18.000 km</b>.", "fuente": FU, "tarea": "correa-cvt"},
    {"que": "Revisar rodillos, correderas, sellos y zapatas", "cuando": "Con cada cambio de correa. Cámbialos si hay rodillos planos, correderas gastadas o forro vidriado.", "fuente": "Práctica de taller. <span class=\"esq-s-ap\">Aproximado</span>"}]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · fig. 10", "titulo": "Variador, correa y clutch · BWS 125",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 10 del catálogo de partes de la BWS 125 (BA54, Colombia)."}
d["visor"] = {"titulo": "Variador, correa y clutch", "sub": "Fig. 10 · 27 piezas · dibujo TallerYa"}
T = d["textos"]
T["pestanasAria"] = "Qué ver de la transmisión"
T["laminaAria"] = "Dibujo de la transmisión automática de la BWS 125 sin su tapa: variador, correa y polea trasera con el clutch. Cada número abre la ficha de su pieza."
T["introCuando"] = "Lo que pide el cuadro de mantenimiento y la práctica de taller."
T = d["textos"] = fixall(T)
d["pie"] = "TallerYa · piloto de esquema v8 · 29-nov-2026 · solo local"
d["fuentes"] = {
    "seguro": ["Números, nombres y cantidades: catálogo de partes BWS 125 (BA54, Colombia), fig. 10 «Embrague».", "Transmisión automática por correa en V con clutch centrífugo seco (disposición de la fig. 10)."],
    "aproximado": ["Dibujo propio de TallerYa, adaptado de la CVT de otro scooter: proporciones aproximadas.", "Orden de desarme: procedimiento general de una CVT de scooter; no hay manual de servicio de la BWS (torques: «manual de servicio»).",
                   "Cifras de la animación (rpm de ralentí y enganche): órdenes de magnitud típicos, no datos del fabricante.", "Intervalos del manual de la YW125, de otro mercado."],
    "lista": ["Catálogo de partes BWS 125 (BA54, Colombia), fig. 10. Copia local, solo referencia.", "Manual del propietario Yamaha YW125 (1CE-F8199-S0). Copia local."]}
d["certeza"] = d["fuentes"].get("certeza", d.get("certeza")) or d.get("certeza")
if d["certeza"] is None: del d["certeza"]
d["pendientes"] = ["Torques de las tuercas del variador, portador y campana (sin manual de servicio de la BWS).", "Confirmar el orden de la arandela 12 (entre buje y polea de aletas) y de la leva con una moto real.",
                   "Medidas de desgaste de correa, rodillos y zapatas."]
tp = d["fichas"]["tapa"]
tp.update(cat="Otra figura (cárter izquierdo)", certeza=[["ap", "Práctica de taller."]], conecta=["13"], porque="Pon empaque nuevo si se ve reseco y deja limpio el filtro de la caja, si tu versión lo trae.")
(D / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------- arte ----------
a = D / f"{L}-arte.js"; s = a.read_text(encoding="utf-8")
if "arteConjunto" not in s:
    n13 = (D / "nmax-fig13-arte.js").read_text(encoding="utf-8")
    nuevo = """
/* ---------- portador del clutch completo (23): placa, amortiguadores, zapatas y seguros ---------- */
function arteConjunto(x,y){return arteCarrier(x,y)+arteDamper(x,y)+arteZapatas(x,y)+arteClips(x,y)}
/* ---------- eje de entrada de la transmisión (2): eje largo con piñón, entra a la caja ---------- */
function arteEje(x,y){const E=`M${x-70} ${y+44} L${x+14} ${y-12} L${x+24} ${y+2} L${x-60} ${y+58} Z`;
  let s=`<g filter="url(#cvSombra)"><path d="${E}" fill="url(#cvAcero)" stroke="#2b3135"/>`;
  s+=`<g fill="url(#cvAcero)" stroke="#2b3135"><circle cx="${x+22}" cy="${y-10}" r="19"/></g>`;
  for(let k=0;k<14;k++){const g=k*360/14*Math.PI/180;s+=`<rect x="${f(x+22+19*Math.cos(g)-3)}" y="${f(y-10+19*Math.sin(g)-3)}" width="6" height="6" fill="#9aa3a8" stroke="#2b3135" stroke-width=".7"/>`}
  return s+`<circle cx="${x+22}" cy="${y-10}" r="8" fill="#2b3135"/></g>`}
"""
    i = s.rindex("return {")
    s = s[:i] + nuevo + s[i:]
    j = s.rindex("return {defs:DEFS,"); s = s[:j] + "return {defs:DEFS,arteConjunto,arteEje," + s[j + len("return {defs:DEFS,"):]
s = s.replace('ESQ_ARTE["nmax-fig12"]', 'ESQ_ARTE["bws-cvt"]')
for v, n in (("Fija (6)", "Fija (14)"), ("Móvil (1)", "Móvil (5)"), ("Placa (3)", "Leva (8)"), ("Rodillo (2)", "Rodillo (7)"), ("Campana (24)", "Campana (26)"), ("Zapatas (8)", "Zapatas (23)")):
    s = s.replace(v, n)
a.write_text(s, encoding="utf-8")
py = sys.executable
subprocess.run([py, str(M / "separar_numeros.py"), str(D / f"{L}.json"), "--escribir"], stdout=subprocess.DEVNULL)
if (D / f"{L}.hallazgos.json").exists():
    subprocess.run([py, str(M / "aplicar_hallazgos.py"), "--reaplicar", L])
print("ok")
# --- ajustes de la 1.ª revisión que no son reemplazos de texto
import re as _re
_j = json.loads((D / f"{L}.json").read_text(encoding="utf-8"))
_j["funciona"]["pasos"][0]["s"]["rpm"] = 1800
_F = _j["fichas"]
_F["tapa"]["porque"] = _F["tapa"]["porque"].replace(", si tu versión lo trae", "")
_F["13"]["cuando"] = _F["13"]["cuando"].replace("se revisa seguido", "se limpia cada 6.000 km")
for _n, _f in _F.items():
    if "conecta" in _f: _f["conecta"] = [c for c in _f["conecta"] if c != _n]
_F["16"]["fallas"][1][1] = _F["16"]["fallas"][1][1].replace("[[16|cojinete de agujas]]", "cojinete de agujas")
_F["23"]["arrastra"] = [_re.sub(r"\[\[23\|([^\]]+)\]\]", r"\1", t).replace("Huecos gastados", "Pasadores de las zapatas gastados") for t in _F["23"]["arrastra"]]
_j["pendientes"] = [p for p in _j["pendientes"] if "arandela 12" not in p]
_FU = "Manual del propietario Yamaha YW125 (1CE-F8199-S0, otro mercado), cuadro de mantenimiento (p. 6-4). <span class=\"esq-s-ap\">Aproximado</span>"
if not any("filtro" in c["que"].lower() for c in _j["cuando"]):
    _j["cuando"].append({"que": "Limpiar el filtro de la caja de la correa", "cuando": "Cada <b>6.000 km</b>; más seguido si andas con polvo.", "fuente": _FU})
(D / f"{L}.json").write_text(json.dumps(_j, ensure_ascii=False, indent=1), encoding="utf-8")
