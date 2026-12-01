import sys, copy, math; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "victory-clutch"; d = cargar(L); e = esq(L)
CAT = "catálogo de partes Victory One MP 2026 (Auteco), fig. 7 «Clutch» (pp. 20-21)"
MAN = "Manual del propietario Victory One MP (Auteco)"

# ---------- arte: desde el de la hermana, con el «Cómo funciona» del centrífugo ----------
A = open(os.path.join(M, "datos", "sport100-clutch-arte.js"), encoding="utf8").read()
i0 = A.index("function fnAplicar(s,$){"); i1 = A.index("return {defs:DEFS")
FN = r'''function fnAplicar(s,$){
  const L=s.sep, P=s.pedal||0;     // sep: 0 discos apretados .. 1 sueltos; pedal 0..1
  const g=f(-10*L);
  $("akf-mueve").style.transform=`translate(${g}px,0)`;
  $("akf-imp").style.transform=`translate(${f(-10*P)}px,0)`;
  $("akf-leva").style.transform=`rotate(${f(-18*P)}deg)`;
  document.querySelectorAll("#fn .esq-akf-d").forEach(e=>{const i=+e.dataset.i;e.style.transform=`translate(${f(-L*(3.5-i)*2.4)}px,0)`;
    const r=e.querySelector("rect");if(r&&r.getAttribute("height")==="192")r.setAttribute("stroke",s.patina?"#f2611d":"#2b2119");});
  const x0=258, x1=f(284+g), paso=(x1-x0)/8;
  [CY-40,CY+40].forEach((yy,k)=>{let d=`M${x0} ${yy}`;for(let i=1;i<=8;i++)d+=` L${f(x0+paso*i)} ${yy+(i%2?-7:7)}`;$("akf-res"+(k+1)).setAttribute("d",d)});
  $("akf-luz").textContent=`Luz entre discos: ${s.luz}`;
  $("akf-barra").setAttribute("height",f(156*s.r));$("akf-barra").setAttribute("y",f(254-156*s.r));
  $("akf-pct").textContent=s.rpm;
  $("akf-marcha").textContent=s.marcha;$("akf-marcha").setAttribute("fill",s.caja==="quieto"?"#9aa3a8":"#f2611d");$("akf-estado").textContent=s.estado;
  const vel=(id,v)=>{const e=$(id);e.classList.remove("esq-lento","esq-quieto");if(v)e.classList.add("esq-"+v)};
  vel("akf-gcaja",s.cig);vel("akf-gcor",s.caja);vel("akf-gpin",s.caja);
}
'''
A = A[:i0] + FN + A[i1:]
for a, b in [('ESQ_ARTE["sport100-clutch"]', 'ESQ_ARTE["victory-clutch"]'),
    ("Corte del clutch de la TVS Sport 100: campana, discos, portadiscos, placa de presión, resortes y el empujador que los separa; a la derecha, el piñón del cigüeñal moviendo la campana y el eje de la caja adentro",
     "Corte del clutch centrífugo de la Victory One: corona, discos, corona interna, resortes y el empujador que los separa al cambiar; a la derecha, el cigüeñal en el centro, el clutch alrededor y el engranaje que lleva el giro a la caja"),
    (">Eje de</text>", ">Eje del</text>"), (">la caja</text>", ">cigüeñal</text>"), ('data-xm="96">Campana</text>', 'data-xm="96">Corona</text>'),
    (">Manzana</text>", ">Corona interna</text>"), (">Cable</text>", ">Pedal</text>"), ("Campana y eje, de frente", "Clutch y cigüeñal, de frente"),
    ('y="300" text-anchor="middle">Campana</text>', 'y="300" text-anchor="middle">Clutch</text>'), ('y="260" text-anchor="middle">Cigüeñal</text>', 'y="260" text-anchor="middle">A la caja</text>'),
    (">Palanca</text>", ">rpm</text>"), ('id="akf-pct" x="801" y="284" text-anchor="middle">0 %</text>', 'id="akf-pct" x="801" y="284" text-anchor="middle">1.500</text>'),
    ("Pegado: todo gira junto", "Suelto: la caja quieta"), ("dentado(gx,gy,67,100,110)", "dentado(gx,gy,60,104,107)"), ("TVS Sport 100", "Victory One"), ("datos/sport100-clutch.json", "datos/victory-clutch.json")]:
    assert a in A, a; A = A.replace(a, b)
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(A)

# ---------- cabeza y textos ----------
quitar(d, "x1")
d.update(moto="victory-one", catalogo="victory-one", figura=7, intervalos="victory_one")
d["cabeza"].update(cinta="TallerYa · esquema piloto · lámina 7", titulo="Clutch · Victory One MP",
  aviso="Prototipo local. Dibujos propios. Es la figura 7 del catálogo: el clutch centrífugo multidisco, en la punta derecha del cigüeñal. La tapa derecha del motor, con las levas y el empujador del clutch y su tornillo de ajuste, va en otra figura del catálogo («Cubierta clutch»).")
d["visor"]["sub"] = "Lámina 7 · 32 números"
d["textos"].update(laminaAria="Dibujo del clutch centrífugo de la Victory One en el cigüeñal: tapa del clutch con su rodamiento, tuerca, corona, porta resorte, resortes, discos, corona interna, piñón primario y la corona que lleva el giro a la caja. Cada número abre la ficha de su pieza.",
  introCuando="Lo que pide el manual del propietario de la Victory One y lo que conviene revisar en el taller.",
  introFunciona="Del ralentí al cambio de marcha en cinco pasos. A la izquierda, el clutch cortado; a la derecha, el cigüeñal en el centro, el clutch alrededor, el engranaje hacia la caja y las rpm del motor.")
d["pie"] = "Dibujo propio de TallerYa a partir del catálogo de partes Victory One MP 2026 de Auteco (fig. 7). Prototipo local."
d["textoArmado"] = "El clutch va en la punta derecha del cigüeñal, bañado en aceite, detrás de la tapa derecha del motor. No tiene palanca: arranca solo con las revoluciones y se suelta al pisar el pedal de cambios. Toca un grupo para ver sus piezas."
d["fuentes"] = {"seguro": [f"Números, nombres, códigos y cantidades de las 32 piezas: {CAT}.",
   "Rodamiento 6000, tornillos M5 × 10 y M5 × 12, arandelas M5 y seguro de 45: descripción del catálogo, fig. 7.",
   f"Caja de 4 velocidades semiautomática rotativa con embrague centrífugo multidisco y pedal de cambios al lado izquierdo; no bajar cambios a altas rpm: {MAN}, p. 30.",
   f"Aceite SAE 10W-40 (JASO MA / MA2, API SL), 900 cc al cambiarlo (1.000 cc con el motor desarmado), primer cambio a los 500 km y luego cada 2.500 km; nivel por la varilla tras 3 a 5 minutos de ralentí y 3 de reposo: {MAN}, pp. 36 y 41.",
   f"«Sistema de clutch: inspeccionar y ajustar» a los 500, 5.000, 10.000, 15.000 y 20.000 km, y luego cada 5.000 km: {MAN}, p. 42. Ralentí 1.500 ± 100 rpm: p. 40."],
  "aproximado": ["Proporciones, vista y orden del dibujo: deducidos del plano del catálogo (vista caballera con el cigüeñal hacia ti); el arte parte de otro clutch TallerYa (TVS Sport 100).",
   "Qué hace cada pieza del centrífugo (porta resorte, resortes del centrífugo, pines, antivibrantes) y el orden interno del clutch completo: deducidos del plano y de la práctica de taller en clutch centrífugos multidisco de este tipo; el catálogo no lo explica.",
   "Torques, largo libre de los resortes, espesor de los discos y el ajuste del clutch: no están en el manual del propietario; van como «manual de servicio»."],
  "lista": ["Catálogo de partes Victory One MP 2026, Auteco (manual_despiece/victory-one, solo local).", f"{MAN} (solo local)."]}

# ---------- piezas ----------
P = {p["id"]: p for p in d["piezas"]}
P["27"]["id"] = P["27"]["n"] = "28"; P["28"] = P.pop("27")      # los tornillos de la hermana son los de la tapa (5 × 10)
d["fichas"]["28"] = d["fichas"].pop("27"); d["nombres"]["28"] = d["nombres"].pop("27", "Tornillos de la tapa del clutch")
P["28"]["p"].update(cabeza=5, brida=6, largo=10, d=5)
P["13"]["p"].update(x=480, y=300, r=7, largo=22, copias=[[-80, 0], [-80, 80], [0, 80]]); P["13"]["anc"] = [480, 300]; P["13"]["et"] = [36, -30]
def pz(i, **k):
    base = {"id": i, "n": i}; base.update(k); d["piezas"].append(base); P[i] = base
circ = lambda r, n=36: [[round(r * math.cos(2 * math.pi * k / n), 1), round(r * math.sin(2 * math.pi * k / n), 1)] for k in range(n)]
pz("3", comun="placa", p={"x": 446, "y": 343.8, "contorno": circ(46), "huecos": [[0, 0, 18], [32, 0, 3], [0, 32, 3], [-32, 0, 3], [0, -32, 3]], "e": 1, "material": "fibra"}, anc=[480, 372], et=[40, 30], vis="exp", oculto=True)
pz("24", comun="arandela", p={"x": 446.5, "y": 344.2, "r": 15, "ri": 7, "e": 2}, anc=[458, 352], et=[34, 24], vis="exp", oculto=True)
pz("27", comun="tornillo", p={"x": 480, "y": 300, "cabeza": 5, "brida": 6, "largo": 14, "d": 5, "copias": [[-80, 0], [-80, 80], [0, 80]]}, anc=[480, 300], et=[40, -10], vis="exp", oculto=True)
pz("25", comun="arandela", p={"x": 479, "y": 299.4, "r": 6.5, "ri": 2.6, "e": 1, "copias": [[-80, 0], [-80, 80], [0, 80]]}, anc=[479, 299], et=[44, 14], vis="exp", oculto=True)
pz("11", comun="resorte", p={"x": 498, "y": 340, "r": 7, "largo": 20, "vueltas": 5, "alambre": 2, "copias": [[-58, -58], [-116, 0], [-58, 58]]}, anc=[498, 340], et=[40, 10], vis="exp", oculto=True)
pz("32", comun="buje", p={"x": 456.6, "y": 348.5, "r": 6, "ri": 2, "largo": 8, "material": "plast", "copias": [[-69.2, 0], [-34.6, -60]]}, anc=[456, 348], et=[30, 30], vis="exp", oculto=True)
pz("14", comun="pasador", p={"x": 486, "y": 337, "r": 2.5, "largo": 8, "copias": [[round(48 * math.cos(math.radians(a)) - 48, 1), round(48 * math.sin(math.radians(a)), 1)] for a in range(45, 360, 45)]}, anc=[486, 337], et=[36, -10], vis="exp", oculto=True)
p8 = copy.deepcopy(P["7"]); p8.update(id="8", n="8"); p8["p"].update(x=430.5, y=333.9); p8["anc"] = [440, 405]; p8["et"] = [20, 40]; d["piezas"].append(p8); P["8"] = p8
pz("12", comun="resorte", p={"x": 473.4, "y": 291.6, "r": 3.5, "largo": 8, "vueltas": 4, "alambre": 1.2, "copias": [[-84.8, 0], [-84.8, 84.8], [0, 84.8]]}, anc=[473, 292], et=[30, -24], vis="exp", oculto=True)
pz("17", comun="seguro", p={"x": 420, "y": 327.2, "r": 66}, anc=[420, 393], et=[-20, 40], vis="exp", oculto=True)
pz("31", comun="arandela", p={"x": 419, "y": 326.6, "r": 48, "ri": 34, "e": 5}, anc=[419, 375], et=[-36, 30], vis="exp", oculto=True)
pz("26", comun="seguro", p={"x": 417, "y": 325.3, "r": 24}, anc=[417, 349], et=[-40, 20], vis="exp", oculto=True)
pz("5", comun="buje", p={"x": 415, "y": 324, "r": 10, "ri": 6, "largo": 16}, anc=[415, 324], et=[-40, -20], vis="exp", oculto=True)
pz("21", comun="pinon", p={"x": 413, "y": 322.7, "r": 24, "dientes": 16, "ri": 8}, anc=[400, 302], et=[-40, -30], vis="exp", oculto=True)
pz("19", comun="pinon", p={"x": 592, "y": 236, "r": 54, "dientes": 44, "ri": 14}, anc=[630, 210], et=[0, -26], vis="arm")
pz("18", comun="seguro", p={"x": 592, "y": 236, "r": 14}, anc=[592, 250], et=[30, 30], vis="arm")
d["refsFigura"] = [str(i) for i in range(1, 33)]
d["ordenChips"] = ["2", "29", "3", "28", "22", "23", "24", "1", "27", "25", "13", "11", "10", "16", "15", "32", "4", "14", "20", "7", "12", "8", "6", "17", "31", "26", "21", "5", "19", "18"]
d["kits"] = {"30": ["1", "4", "6", "7", "8", "10", "11", "12", "13", "14", "15", "16", "17", "20", "25", "26", "27", "31", "32"], "9": ["6", "7", "8"]}
for i in d["ordenChips"]:
    d["fichas"].setdefault(i, copy.deepcopy(e["fichas"][i]))
for k in ("9", "30"): d["fichas"].pop(k, None); d["nombres"].pop(k, None)
d["carcasas"] = [{"id": "2", "transparente": 0.3, "rayosx": 0.22, "brillo": True}, {"id": "1", "transparente": 0.4, "rayosx": 0.22}]

# ---------- grupos, sujeta y pasos ----------
def G(i, nombre, corto, piezas, pasos, marca, torn=None):
    return {"id": i, "nombre": nombre, "corto": corto, "piezas": piezas, "torn": torn or [], "pasos": pasos, "marca": marca}
d["v2"]["grupos"] = [
  G("tapa", "Tapa del clutch y rodamiento", "Tapa", ["2", "29", "3"], [1], [560, 420], torn=[{"nombre": "Tornillos de la tapa del clutch", "corto": "Tornillos", "ids": ["28"], "cant": 4}]),
  G("centrifugo", "Corona y centrífugo", "Centrífugo", ["1", "10", "11", "13", "32"], [2, 3, 9, 10], [318, 262],
    torn=[{"nombre": "Tuerca y arandelas del cigüeñal", "corto": "Tuerca", "ids": ["22", "23", "24"], "cant": 3},
          {"nombre": "Tornillos y arandelas de los resortes", "corto": "Tornillos", "ids": ["27", "25"], "cant": 8},
          {"nombre": "Arandelas del porta resorte", "corto": "Arandelas", "ids": ["15", "16"], "cant": 2}]),
  G("discos", "Discos y corona interna", "Discos", ["4", "14", "20", "7", "12", "8", "6"], [6, 7, 8], [520, 470],
    torn=[{"nombre": "Seguro y arandelas del paquete", "corto": "Seguro", "ids": ["17", "31", "26"], "cant": 3}]),
  G("primario", "Piñón primario y corona", "Primario", ["21", "5", "19"], [4, 5], [640, 300], torn=[{"nombre": "Seguro de la corona", "corto": "Seguro", "ids": ["18"], "cant": 1}])]
d["v2"]["con3d"] = ["1", "21"]
d["v2"]["inicio"] = "Piezas del clutch"
d["sujeta"] = {"28": ["2", "29", "3"], "22": ["23", "24", "1"], "18": ["19"], "26": ["31", "17", "6", "8", "7", "12", "20", "14", "4"],
  "27": ["25", "13", "11", "10", "16"], "4": ["32", "15", "10"], "1": ["21", "5"]}
BLOQUE = ["1", "10", "11", "13", "14", "32", "27", "25", "15", "16", "6", "7", "8", "12", "4", "20", "17", "31", "26"]
u = lambda k: [round(-34 * k), round(-14 * k)]
def paso(t, m): return {"t": t, "m": m}
d["pasos"] = [
  paso("<b>Antes.</b> Motor frío y moto en el soporte central. Drena el aceite en un recipiente y quita la tapa derecha del motor, la que trae el empujador del clutch. Al armar: empaque nuevo y 900 cc de 10W-40 JASO MA/MA2.", {}),
  paso("<b>Tapa del clutch.</b> Afloja en cruz los cuatro [[28|tornillos]] y saca la [[2|tapa]] con su [[29|rodamiento]] y el [[3|empaque]]. Al armar: empaque nuevo, rodamiento que gire suave y tornillos en cruz (torque: manual de servicio).",
       {"28": [218, -159], "2": [133, -204], "29": [311, -105], "3": [90, -150]}),
  paso("<b>Soltar la tuerca.</b> Traba el clutch con una herramienta de sujeción y afloja la [[22|tuerca]]; saca las [[23|arandelas]] [[24|de asiento]]. Al armar: arandelas en su orden y tuerca al torque del manual de servicio.",
       {"22": [292, 60], "23": [355, -21], "24": [250, 20]}),
  paso("<b>Todo el clutch afuera.</b> Sácalo del cigüeñal derecho, sin golpes ni palancas, y llévalo a un banco limpio. Mira el estriado del cigüeñal. Al armar: estrías limpias y aceitadas, y que entre hasta el fondo.",
       {i: [-20, 250] for i in BLOQUE}),
  paso("<b>Piñón primario.</b> Todavía en la moto, saca el [[21|piñón primario]] con su [[5|buje]]. Revisa los dientes y el buje: si el buje tiene juego, el piñón suena. Al armar: buje aceitado y dientes sin picaduras.",
       {"21": [-150, -120], "5": [-190, -150]}),
  paso("<b>Corona.</b> Quita el [[18|seguro]] con pinzas y saca la [[19|corona]], que engrana con el piñón primario. Al armar: seguro nuevo o firme, bien asentado en su ranura.",
       {"19": [90, -30], "18": [150, -90]}),
  paso("<b>En el banco: seguro.</b> Quita el [[26|seguro]] con pinzas y saca las arandelas [[31|grande]] y [[17|de seguridad]]. Al armar: el seguro entero dentro de su ranura, sin quedar flojo.",
       {"26": [-317, -245], "31": [-199, -287], "17": [-380, -77]}),
  paso("<b>En el banco: discos.</b> Saca los [[6|discos de fricción]], los [[8|discos]] [[7|metálicos]] y los [[12|resortes separadores]], fijándote en el orden. Al armar: discos remojados en aceite del motor, en el mismo orden.",
       {"6": [-221, -143], "8": [-147, -114], "12": [-71, -84], "7": [-72, -85]}),
  paso("<b>En el banco: corona interna.</b> Saca el [[20|buje porta discos]], los [[14|pines]] y la [[4|corona interna]]. Revisa sus estrías: si tienen escalones, los discos se traban y el clutch no suelta parejo.",
       {"20": [-208, 147], "14": [-118, 133], "4": [-117, 132]}),
  paso("<b>En el banco: resortes.</b> Saca los [[32|antivibrantes]] y la [[15|arandela del porta resorte]]. Afloja en cruz los [[27|tornillos]] con sus [[25|arandelas]]: salen los [[13|resortes del clutch]] y los [[11|del centrífugo]]. Al armar: en cruz y parejo.",
       {"32": [38, 222], "15": [162, 234], "27": [240, 58], "25": [220, 46], "13": [200, 33], "11": [195, 30]}),
  paso("<b>En el banco: porta resorte.</b> Separa el [[10|porta resorte]] y la [[16|arandela de la corona]] de la [[1|corona]]. Mira las caras de apoyo y las ranuras: si están marcadas, el clutch patina o arranca a saltos.",
       {"10": [35, 220], "16": [216, 230], "1": [180, 20]})]

ORDEN = ["19", "18", "21", "5", "26", "31", "17", "6", "8", "7", "12", "20", "4", "14", "10", "32", "15", "16", "1", "11", "13", "25", "27", "3", "24", "23", "22", "2", "29", "28"]
d["piezas"].sort(key=lambda p: ORDEN.index(p["id"]))
# ---------- «Cómo funciona» ----------
S = lambda **k: k
d["funciona"]["pasos"] = [
  {"t": "<b>1 · Ralentí en primera.</b> El cigüeñal gira a unas 1.500 rpm, pero los contrapesos del centrífugo casi no empujan y los [[11|resortes del centrífugo]] mantienen los discos separados: la caja queda quieta y la moto no avanza.",
   "s": S(sep=1, pedal=0, r=0.25, rpm="1.500", luz="≈1 mm", patina=False, marcha="Primera", cig="lento", caja="quieto", estado="Suelto: la caja quieta")},
  {"t": "<b>2 · Aceleras.</b> Con más vueltas, la fuerza centrífuga empuja el [[10|porta resorte]] contra los discos: empiezan a rozar y patinan un poco, y la moto sale suave. Aquí es donde más se gastan los [[6|discos de fricción]].",
   "s": S(sep=0.45, pedal=0, r=0.5, rpm="≈2.500", luz="casi 0", patina=True, marcha="Primera", cig="", caja="lento", estado="Patina: la moto arranca")},
  {"t": "<b>3 · Andando.</b> Ya arriba de vueltas, los discos quedan apretados: la [[4|corona interna]] gira con la [[1|corona]], el [[21|piñón primario]] mueve la [[19|corona]] y toda la fuerza va a la caja.",
   "s": S(sep=0, pedal=0, r=0.8, rpm="≈4.000", luz="0 mm", patina=False, marcha="Segunda", cig="", caja="", estado="Pegado: la moto anda")},
  {"t": "<b>4 · Pisas el pedal de cambios.</b> No hay palanca de clutch: el pedal gira las levas de la tapa derecha y el empujador presiona la [[2|tapa]] por su [[29|rodamiento]]. Los discos se separan un instante y el cambio entra sin golpe.",
   "s": S(sep=1, pedal=1, r=0.6, rpm="≈3.000", luz="≈1 mm", patina=False, marcha="Cambiando", cig="", caja="lento", estado="Suelto: entra el cambio")},
  {"t": "<b>5 · Sueltas el pedal.</b> El centrífugo, con la fuerza de los [[13|resortes del clutch]], vuelve a apretar los discos. Baja cambios sin acelerar de más: a altas rpm daña el motor y la llanta trasera puede deslizarse (manual, p. 30).",
   "s": S(sep=0, pedal=0, r=0.7, rpm="≈3.500", luz="0 mm", patina=False, marcha="Tercera", cig="", caja="", estado="Pegado: marcha nueva")}]

# ---------- «Si falla» ----------
d["cadenas"] = [
  {"t": "Patina: sube de vueltas y no avanza", "p": [["6", "Los [[6|discos de fricción]] se gastan o se vitrifican, sobre todo con aceite sin JASO MA o muy viejo."],
     ["13", "Los [[13|resortes del clutch]] cansados aprietan menos el paquete."],
     ["1", "El motor sube de rpm, la moto no responde en subidas y huele a quemado. Revisa primero el aceite y el ajuste del clutch."]]},
  {"t": "Se va hacia adelante en ralentí", "p": [["11", "Los [[11|resortes del centrífugo]] se cansan o se parten y ya no separan los discos en ralentí."],
     ["10", "El [[10|porta resorte]] se queda pegado contra los discos."],
     ["4", "En primera y con el motor en mínimo la moto se arrastra o se apaga al frenar. Antes de abrir, revisa que el ralentí esté en 1.500 ± 100 rpm."]]},
  {"t": "Los cambios entran duro o con golpe", "p": [["29", "El [[29|rodamiento]] de la tapa del clutch se pone duro, o el ajuste del clutch en la tapa derecha queda corrido."],
     ["2", "La [[2|tapa del clutch]] no alcanza a separar los discos al pisar el pedal."],
     ["7", "Cada cambio suena «clac», la moto da un tirón y se gastan los dientes de la caja. Haz el ajuste del clutch que pide el manual en cada revisión."]]}]

# ---------- «Cuándo» y pendientes ----------
d["cuando"] = [dict(e["cuando"][0], que="Aceite del motor (baña el clutch)", cuando="El primero a los <b>500 km</b> y luego cada <b>2.500 km</b>: 900 cc de 10W-40 JASO MA / MA2, API SL. Revisa el nivel cada día."),
  {"que": "Revisar y ajustar el sistema de clutch", "cuando": "A los <b>500 km</b> y luego cada <b>5.000 km</b> (también después de los 20.000). El ajuste va en la tapa derecha del motor.", "fuente": f"{MAN}, tabla de mantenimiento (p. 42). <span class=\"esq-s-ok\">Seguro</span>"},
  {"que": "Discos y resortes del clutch", "cuando": "En taller, cuando patine o arrastre aunque el aceite y el ajuste estén bien. El manual del propietario no da un kilometraje.", "fuente": "Práctica de taller. <span class=\"esq-s-ap\">Aprox.</span>"}]
d["pendientes"] = ["Torques de la tuerca del cigüeñal y de los tornillos, largo libre de los resortes, espesor de los discos y procedimiento del ajuste del clutch: manual de servicio (no está en el del propietario).",
  "Qué son exactamente los 32 pines 14 («pin arandela clutch»), los antivibrantes 32 y las arandelas 15, 16, 17 y 31, y el orden interno del clutch completo: deducidos del plano; confirmar en un clutch desarmado.",
  "Los contrapesos del centrífugo no tienen número propio en la figura (vendrían con el porta resorte 10 o con el clutch completo 30).",
  "Dónde va la corona 19 (eje de la caja u otro): el plano la dibuja aparte; aprox.",
  "La tarea «sistema de clutch» (p. 42) no está en garaje/intervalos/victory_one.json.",
  "El kit 9 (discos y separadores) trae 6, 7 y 8 (aprox., por su nombre); el clutch completo 30, todo lo del recuadro del plano."]
guardar(L, d)
subprocess.run([PY, os.path.join(M, "plantillas_ficha.py"), os.path.join(M, "datos", L + ".json"), "--hermana", "sport100-clutch", "--escribir"], capture_output=True)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
cat_de(d, e, f"Nombre, código y cantidad: {CAT}.")
exec(open(os.path.join(os.path.dirname(__file__), "armar_victory-clutch_fichas.py"), encoding="utf8").read()) if os.path.exists(os.path.join(os.path.dirname(__file__), "armar_victory-clutch_fichas.py")) else None
guardar(L, d)
final(L)
