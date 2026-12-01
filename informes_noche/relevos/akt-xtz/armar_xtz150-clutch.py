import sys, json, copy, subprocess; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "xtz150-clutch"; d = cargar(L); e = esq(L)
CIT = "Nombre, código y cantidad: catálogo Yamaha XTZ150 BBL1 (2019, Colombia), fig. 12 (p. 21)."
MP = "manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6"
TC = "Función y fallas: práctica de taller."
KIT = " · también en el kit ref. 5 (clutch completo, " + e["fichas"]["5"].get("codigo", "") + ")"
# ---- arte: «Cómo funciona» sin centrífugo ----
A = open(os.path.join(M, "datos", L + "-arte.remap.js"), encoding="utf8").read()
A = re.sub(r"Corte del multidisco del Crypton[^<]*", "Corte del clutch multidisco de la XTZ 150: campana, discos, cubo, plato de presión, resortes y la varilla que los separa; a la derecha, la manigueta del clutch", A)
A = A.replace(">Centrífugo, de frente<", ">Manigueta del clutch<").replace(">Tambor<", "><").replace(">Zapatas<", "><").replace(">Brazo<", ">Palanca<")
A = A.replace('<circle cx="704" cy="190" r="62"', '<circle style="display:none" cx="704" cy="190" r="62"').replace('<circle cx="704" cy="190" r="54"', '<circle style="display:none" cx="704" cy="190" r="54"')
A = A.replace('<g class="esq-giro" id="akf-gtam">', '<g class="esq-giro" id="akf-gtam" style="display:none">').replace('<g class="esq-giro" id="akf-gsop">', '<g class="esq-giro" id="akf-gsop" style="display:none">')
A = A.replace('"Pedal: "+(L?"pisado":"suelto")', '"Manigueta: "+(L?"apretada":"suelta")').replace(">Pedal: suelto<", ">Manigueta: suelta<").replace(">Ralentí: el tambor no gira<", ">Manigueta suelta: todo pegado<")
A = A.replace("i<4;i++){const xf=150+i*22", "i<5;i++){const xf=148+i*26").replace("i<3;i++){const xm=161+i*22", "i<4;i++){const xm=161+i*26")
A = A.replace('<g id="akf-imp" style="transition:transform .6s"><rect x="293" y="${CY-5}" width="60" height="10"', '<g id="akf-imp" style="transition:transform .6s"><rect x="40" y="${CY-3}" width="250" height="6"')
A = A.replace("transform-origin:372px ${CY}px\"><rect x=\"356\"", "transform-origin:30px ${CY}px\"><rect x=\"14\"")
A = A.replace('<text class="esq-fn-et" x="330" y="${CY-48}" text-anchor="middle">Varilla</text>', '<text class="esq-fn-et" x="70" y="${CY-24}" text-anchor="middle">Varillas</text>')
A = A.replace('<text class="esq-fn-et" x="400" y="${CY+122}" text-anchor="middle" data-ym="${CY+120}">Palanca</text>', '<text class="esq-fn-et" x="40" y="${CY+122}" text-anchor="middle" data-ym="${CY+120}">Palanca</text>')
A = A.replace('<rect x="812"', '<rect style="display:none" x="812"').replace('<rect id="akf-barra"', '<rect style="display:none" id="akf-barra"').replace('>rpm</text>', '></text>').replace('id="akf-rpm"', 'style="display:none" id="akf-rpm"')
MAN = '<g id="xtz-man" style="transition:transform .6s;transform-origin:540px 160px"><rect x="520" y="140" width="40" height="40" rx="8" fill="#59646a" stroke="#2b3135"/><path d="M552 162 L800 200" stroke="#c3c9cd" stroke-width="12" stroke-linecap="round"/></g><path d="M530 176 Q 580 260 740 262" stroke="#8c959a" stroke-width="3" fill="none"/><text class="esq-fn-et" x="600" y="248">Cable a la palanca</text>'
A = A.replace('<text class="esq-fn-et esq-claro" x="484" y="62">Manigueta del clutch</text>', '<text class="esq-fn-et esq-claro" x="484" y="62">Manigueta del clutch</text>' + MAN)
A = A.replace("const g=f(10*L);", "const g=f(10*L);$(\"xtz-man\").style.transform=`rotate(${f(-12*L)}deg)`;")
A = A.replace('<rect x="368" y="${CY+20}" width="8" height="70" fill="#9aa3a8"/>', "")
A = re.sub(r"Crypton FI 115|Crypton", "XTZ 150", A)
# limpieza del centrífugo oculto (display:none) del «Cómo funciona»
A = re.sub(r'\n    <circle style="display:none"[^\n]*', "", A)
A = re.sub(r'\n    <g class="esq-giro" id="akf-g(?:tam|sop)" style="display:none">[^\n]*', "", A)
A = re.sub(r'\n    <rect style="display:none"[^\n]*', "", A)
A = re.sub(r'\n    <text class="esq-fn-et[^"]*"(?: style="display:none" id="akf-rpm")? x="\d+" y="\d+" text-anchor="middle">(?:1\.500)?</text>', "", A)
A = re.sub(r'\nfunction zapatas\(\)\{.*?\n(?=const FN_SVG)', "\n", A, flags=re.S)
A = re.sub(r'\n  document\.querySelectorAll\("#fn \.esq-akf-zap"\).*?\}\);', "", A, flags=re.S)
A = re.sub(r'\n  const h=f\(156\*Math[^\n]*\n  \$\("akf-rpm"\)[^\n]*', "", A)
A = re.sub(r'\n  const vel=\(id,v\)[^\n]*\n  vel\("akf-gsop"[^\n]*', "", A)
A = A.replace("const L=s.pedal, Z=s.zapatas;          // pedal 0..1; zapatas 0 (recogidas) .. 1 (contra el tambor)", "const L=s.pedal;          // manigueta 0 (suelta) .. 1 (apretada)")
A = A.replace("corte del multidisco (izquierda) y, de frente, el centrífugo del cigüeñal (derecha)", "corte del multidisco (izquierda) y la manigueta del clutch (derecha)")
A = "/* Arte de la fig. 12 de la XTZ 150 (BBL1), adaptado de otra lámina de clutch: dibujos propios de TallerYa.\n" + A.split("\n", 1)[1]
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(A)
# ---- piezas ----
M0 = {}
for p in d["pasos"]:
    for k, v in p.get("m", {}).items(): M0.setdefault(k, v)
for r in [p["id"] for p in d["piezas"] if p["id"].startswith("x")]: quitar(d, r)
for r in [k for k in list(d["fichas"]) if k.startswith("x")]: quitar(d, r)
d["carcasas"] = [c for c in d.get("carcasas", []) if not c["id"].startswith("x")]
pz = d["piezas"]
nuevas = [
    {"id": "1", "n": "1", "comun": "pinon", "p": {"x": 355, "y": 452, "r": 20, "e": 6}, "anc": [340, 470], "et": [-40, 30], "vis": "arm"},
    {"id": "2", "n": "2", "comun": "pasador", "p": {"x": 372, "y": 436, "r": 2, "largo": 12}, "anc": [380, 428], "et": [40, -20], "vis": "exp", "oculto": True},
    {"id": "3", "n": "3", "comun": "arandela", "p": {"x": 355, "y": 452, "r": 12, "ri": 6, "e": 2}, "anc": [362, 446], "et": [40, 10], "vis": "exp"},
    {"id": "4", "n": "4", "comun": "tuerca", "p": {"x": 355, "y": 452, "r": 10, "alto": 7}, "anc": [352, 448], "et": [-50, -10], "vis": "arm"}]
for p in reversed(nuevas): pz.insert(0, p)
i6 = next(i for i, q in enumerate(pz) if q["id"] == "6")
pz.insert(i6, {"id": "20", "n": "20", "comun": "arandela", "p": {"x": 420, "y": 327, "r": 16, "ri": 10, "e": 1.5}, "anc": [420, 327], "et": [-60, -30], "vis": "exp", "oculto": True})
pz += [{"id": "14", "n": "14", "comun": "arandela", "p": {"x": 452, "y": 347, "r": 11, "ri": 3, "e": 3}, "anc": [452, 347], "et": [40, 40], "vis": "exp", "oculto": True},
       {"id": "16", "n": "16", "comun": "arandela", "p": {"x": 444, "y": 342, "r": 6, "ri": 3, "e": 1.5}, "anc": [444, 342], "et": [-40, -40], "vis": "exp"},
       {"id": "17", "n": "17", "comun": "tuerca", "p": {"x": 444, "y": 342, "r": 6, "alto": 5}, "anc": [444, 342], "et": [-30, -60], "vis": "arm"},
       {"id": "21", "n": "21", "comun": "pasador", "p": {"x": 610, "y": 250, "r": 5, "largo": 70, "eje": "vertical", "cabeza": 9}, "anc": [610, 250], "et": [44, -20], "vis": "arm"},
       {"id": "22", "n": "22", "comun": "resorte", "p": {"x": 610, "y": 300, "r": 7, "largo": 14, "vueltas": 3, "alambre": 1.6, "eje": "vertical"}, "anc": [610, 300], "et": [44, 0], "vis": "exp"},
       {"id": "27", "n": "27", "comun": "seguro", "p": {"x": 610, "y": 318, "r": 6}, "anc": [610, 318], "et": [-44, 10], "vis": "exp"},
       {"id": "26", "n": "26", "comun": "reten", "p": {"x": 610, "y": 334, "r": 8, "ri": 4, "ancho": 4}, "anc": [610, 334], "et": [44, 20], "vis": "exp"},
       {"id": "25", "n": "25", "comun": "rodamiento", "p": {"x": 610, "y": 352, "r": 8, "ri": 4, "ancho": 6}, "anc": [610, 352], "et": [-44, 30], "vis": "exp"}]
M0.update({"1": [-70, 60], "2": [-40, 30], "3": [-40, 10], "4": [-60, -10], "20": [-190, 70], "14": [60, 30], "16": [70, -50], "17": [90, -70],
           "21": [70, -40], "22": [80, 0], "27": [80, 20], "26": [80, 40], "25": [80, 60]})
for p in pz:
    if p["id"] == "23": M0["23"] = M0.get("23", [80, 40])
d["sujeta"] = {"17": ["14"], "16": ["14"], "13": ["12", "11"], "12": ["11"], "11": ["14", "9", "10"], "15": ["24"], "19": ["8"], "18": ["8"], "8": ["7", "6"], "6": ["20"],
               "4": ["3", "1"], "1": ["2"], "27": ["21"], "21": ["22", "23"], "23": ["26"], "26": ["25"]}
d["ocultas"] = sorted(set([x for x in d.get("ocultas", []) if not x.startswith("x")] + ["2", "14", "20"]), key=int)
d["refsFigura"] = [str(i) for i in range(1, 28) if i != 5]; d["ordenChips"] = d["refsFigura"][:]
d["kits"] = {"5": [str(i) for i in range(6, 14)]}
d["contexto"] = [c for c in (d.get("contexto") or []) if "x" not in json.dumps(c)]
# ---- pasos ----
def paso(t, ids, igual=None):
    m = {k: M0.get(k, [0, 40]) for k in ids}
    for k, o in (igual or {}).items(): m[k] = m[o]
    return {"t": t, "m": m}
d["pasos"] = [
    paso("<b>Plato de presión.</b> Afloja el cable en la manigueta, drena el aceite con el motor frío y saca la tapa derecha (otra figura). Afloja en cruz los [[13|tornillos]]: salen los [[12|resortes]] y el [[11|plato]] con la [[14|placa de empuje]] y su ajuste ([[17|tuerca]] y [[16|arandela]]).", ["13", "12", "11", "14", "17", "16"], {"14": "11", "17": "11", "16": "11"}),
    paso("<b>Varilla corta y esfera.</b> Saca la [[15|varilla corta]] y la [[24|esfera]] del centro del eje; guárdalas juntas, la esfera se pierde fácil. No toques el ajuste del plato si el clutch funcionaba bien.", ["15", "24"]),
    paso("<b>Discos.</b> Saca los cinco [[9|discos de fricción]] y los cuatro [[10|de acero]], en orden. Mide grosor y torcedura con los límites del manual de servicio. Al armar: untados de aceite de motor nuevo y en el mismo orden.", ["9", "10"]),
    paso("<b>Tuerca del cubo.</b> Endereza la lengüeta de la [[18|arandela de seguridad]], traba el [[8|cubo]] con el soporte universal de embrague y afloja la [[19|tuerca]]. Al armar: arandela de seguridad nueva, torque del manual de servicio y dobla la lengüeta.", ["19", "18"]),
    paso("<b>Piñón primario.</b> Con una cuña de aluminio entre el [[1|piñón primario]] y el engranaje de la campana, afloja la [[4|tuerca]]; salen la [[3|arandela]], el piñón y la [[2|chaveta]]. Al armar: chaveta en su ranura, cuña del otro lado y torque del manual de servicio.", ["4", "3", "1", "2"]),
    paso("<b>Cubo y campana.</b> Saca el [[8|cubo]], la [[7|arandela de empuje]], la [[6|campana]] y la [[20|arandela cónica]] de detrás. Mira las garras de la campana y las estrías del cubo: con escalones, el clutch trabaja a saltos.", ["8", "7", "6", "20"]),
    paso("<b>Palanca de empuje.</b> Del lado opuesto al clutch (bajo la tapa del piñón, otra figura): suelta el cable, saca el [[27|seguro]] y sale la [[21|palanca de empuje]] con su [[22|resorte]].", ["27", "21", "22"]),
    paso("<b>Varilla larga, retén y rodamiento.</b> Saca la [[23|varilla larga]] por el eje. El [[26|retén]] y el [[25|rodamiento]] de la palanca salen solo si gotea o tiene juego. Al armar: retén nuevo con grasa y ajusta el juego de la manigueta.", ["23", "26", "25"])]
d["v2"]["grupos"] = [
    {"id": "plato", "nombre": "Plato de presión y varilla corta", "corto": "Plato", "piezas": ["11", "12", "14", "15", "24"], "torn": [{"nombre": "Tornillos del plato", "corto": "Tornillos", "ids": ["13"], "cant": 4}, {"nombre": "Tuerca y arandela de ajuste", "corto": "Ajuste", "ids": ["17", "16"], "cant": 2}]},
    {"id": "cubo", "nombre": "Discos y cubo", "corto": "Discos", "piezas": ["9", "10", "8"], "torn": [{"nombre": "Tuerca y arandela del cubo", "corto": "Tuerca", "ids": ["19", "18"], "cant": 2}]},
    {"id": "campana", "nombre": "Campana y arandelas", "corto": "Campana", "piezas": ["6", "7", "20"], "torn": []},
    {"id": "primario", "nombre": "Piñón primario", "corto": "Primario", "piezas": ["1", "2"], "torn": [{"nombre": "Tuerca y arandela del piñón", "corto": "Tuerca", "ids": ["4", "3"], "cant": 2}]},
    {"id": "mando", "nombre": "Palanca de empuje y varilla larga", "corto": "Mando", "piezas": ["21", "22", "23", "26", "25"], "torn": [{"nombre": "Seguro de la palanca", "corto": "Seguro", "ids": ["27"], "cant": 1}]}]
viejos = {g["id"]: g for g in json.load(open(os.path.join(M, "datos", L + ".remap.json"), encoding="utf8"))["v2"]["grupos"]}
marcas = {"primario": [330, 500], "mando": [640, 220]}
for g in d["v2"]["grupos"]:
    if g["id"] in viejos and "marca" in viejos[g["id"]]: g["marca"] = viejos[g["id"]]["marca"]
    elif g["id"] in marcas: g["marca"] = marcas[g["id"]]
    ids = set(g["piezas"]) | {x for t in g["torn"] for x in t["ids"]}
    g["pasos"] = [i for i, p in enumerate(d["pasos"]) if ids & set(p["m"])]
d["v2"]["con3d"] = [x for x in d["v2"].get("con3d", []) if not x.startswith("x")]
d.update(moto="xtz150-bbl1", figura=12, catalogo="xtz150-bbl1", intervalos="yamaha_xtz_150")
cat_de(d, e, CIT)
for f in d["fichas"].values():
    if isinstance(f.get("certeza"), list): f["certeza"] = [c for c in f["certeza"] if not re.search(r"Crypton|manual de taller|p\. \d", c[1])]
def nueva(ref, nombre, **kw):
    kw.setdefault("certeza", [["ok", CIT], ["ap", TC]]); ficha(d, ref, nombre=nombre, **kw)
    d["fichas"][ref]["cat"] = e["fichas"][ref]["cat"]; d["fichas"][ref]["codigo"] = e["fichas"][ref].get("codigo", "")
nueva("1", "Piñón primario", que="El engranaje pequeño en la punta derecha del cigüeñal que mueve el engranaje de la [[6|campana]]. Lo fijan la [[2|chaveta]], la [[3|arandela]] y la [[4|tuerca]].",
      sirve="Pasa el giro del cigüeñal a la campana del clutch, reduciendo las vueltas.", sintomas=["Zumbido o chillido que sube con las rpm, en cualquier cambio.", "Golpeteo al acelerar y soltar."],
      fallas=[["desgaste", "Dientes gastados o picados con aceite viejo."], ["maluso", "La tuerca floja deja que el piñón trabaje la chaveta."]],
      decision="reutiliza", porque="Con dientes sanos se vuelve a poner; picado o con la ranura dañada, va nuevo junto con la revisión de la campana.", dif="taller",
      cuando="Míralo cada vez que abras la tapa del clutch.", conecta=["6", "2", "4"], arrastra=["Tuerca floja → la chaveta se gasta → el piñón golpea y daña su ranura."])
nueva("2", "Chaveta del piñón primario", que="La cuña recta que va en la ranura del cigüeñal y del [[1|piñón primario]].", sirve="Hace que el piñón gire junto con el cigüeñal, sin patinar.",
      sintomas=["Golpeteo seco al acelerar y soltar."], fallas=[["desgaste", "Se marca o se parte si la tuerca quedó floja."]], decision="cambia", porque="Si está marcada o deformada, va nueva: es barata.", dif="taller",
      cuando="Mírala cuando saques el piñón primario.", conecta=["1"], arrastra=["Chaveta marcada → el piñón toma juego → golpea."])
nueva("3", "Arandela del piñón primario", que="La arandela plana entre el [[1|piñón primario]] y su [[4|tuerca]].", sirve="Reparte el apriete de la tuerca sobre el piñón.",
      sintomas=["La tuerca del piñón se afloja."], fallas=[["desgaste", "Se marca o se deforma con el apriete."]], decision="reutiliza", porque="Plana y sin marcas se vuelve a poner; deformada, va nueva.", dif="taller",
      cuando="Mírala cuando saques el piñón.", conecta=["1", "4"], arrastra=["Arandela deformada → la tuerca pierde apriete → el piñón toma juego."])
nueva("4", "Tuerca del piñón primario", que="La tuerca de la punta del cigüeñal que sujeta el [[1|piñón primario]].", sirve="Mantiene el piñón apretado contra su chaveta.",
      sintomas=["Golpeteo en la tapa del clutch al acelerar y soltar."], fallas=[["maluso", "Mal apretada, se afloja con la vibración."]], decision="reutiliza",
      porque="Con la rosca sana se vuelve a poner. Al armar: cigüeñal trabado y torque del manual de servicio.", dif="taller", cuando="Al armar el piñón primario.", conecta=["1", "3"],
      arrastra=["Tuerca floja → el piñón se mueve → la chaveta se parte."])
nueva("14", "Placa de empuje", que="La pieza del centro del [[11|plato de presión]] que recibe el empuje de la [[15|varilla corta]]; su vástago sale por el plato y lleva la [[17|tuerca]] de ajuste.",
      sirve="Lleva el empuje de las varillas al plato de presión para separar los discos.", sintomas=["El clutch no suelta del todo aunque el cable tenga buen juego.", "Ruido en el centro del plato con la manigueta apretada."],
      fallas=[["desgaste", "La cara donde apoya la varilla se gasta o se pica."]], decision="reutiliza", porque="Con la cara lisa se vuelve a poner; picada o doblada, va nueva.", dif="taller",
      cuando="Mírala cada vez que saques el plato de presión.", conecta=["11", "15", "17"], arrastra=["Placa gastada → el plato no abre parejo → el clutch arrastra."])
nueva("16", "Arandela de la tuerca de ajuste", que="La arandela de la [[17|tuerca]] de ajuste, en el centro del [[11|plato de presión]].", sirve="Reparte el apriete de la contratuerca del ajuste.",
      sintomas=["El ajuste del mecanismo se corre solo."], fallas=[["desgaste", "Se aplasta con los aprietes."]], decision="reutiliza", porque="Si está deformada, va nueva.", dif="taller",
      cuando="Mírala cuando aflojes el ajuste.", conecta=["17", "14"], arrastra=["Arandela aplastada → la tuerca se afloja → el ajuste se corre."])
nueva("17", "Tuerca de ajuste del mecanismo", que="La contratuerca del centro del [[11|plato de presión]] que fija la [[14|placa de empuje]] en su punto.",
      sirve="Fija el ajuste del mecanismo de empuje para que el clutch suelte y agarre bien.", sintomas=["El juego de la manigueta cambia solo.", "El clutch arrastra o patina después de un desarme."],
      fallas=[["maluso", "Se arma sin marcar la posición y el ajuste queda corrido."]], decision="reutiliza",
      porque="Se vuelve a poner. Al armar: el ajuste como estaba (o el del manual de servicio) y la tuerca firme.", dif="taller", cuando="Cada vez que desarmes el plato de presión.", conecta=["14", "16"],
      arrastra=["Ajuste corrido → la varilla queda empujando → el clutch patina."])
nueva("20", "Arandela cónica", que="La arandela de resorte, en forma de plato, que va detrás de la [[6|campana]] sobre el eje.", sirve="Hace de resorte y quita el juego de lado de la campana.",
      sintomas=["Golpeteo de la campana en neutro."], fallas=[["desgaste", "Pierde la forma y queda plana."]], decision="reutiliza", porque="Con su forma de plato se vuelve a poner; plana, va nueva. Al armar: con la cara como estaba.", dif="taller",
      cuando="Mírala cuando saques la campana.", conecta=["6", "7"], arrastra=["Arandela plana → la campana toma juego → golpetea."])
nueva("21", "Palanca de empuje", que="El eje con brazo que va del lado opuesto al clutch; en su brazo engancha el cable y su eje empuja la [[23|varilla larga]].",
      sirve="Convierte el tirón del cable de la manigueta en el empuje que separa los discos.", sintomas=["La manigueta queda dura o no regresa.", "Aceite en el eje de la palanca."],
      fallas=[["desgaste", "Su eje se gasta donde apoya la varilla."], ["humedad", "Se oxida si el retén deja entrar agua."]], decision="reutiliza", porque="Se vuelve a poner si gira suave; gastada donde empuja, va nueva.", dif="taller",
      cuando="Engrasa el cable y mira que regrese sola cuando sueltas la manigueta.", conecta=["22", "23", "26", "25"], arrastra=["Palanca dura → el clutch no suelta del todo → los cambios entran duros."])
nueva("22", "Resorte de retorno de la palanca", que="El resorte que regresa la [[21|palanca de empuje]] cuando sueltas la manigueta.", sirve="Devuelve la palanca a su sitio para que la varilla deje de empujar.",
      sintomas=["La manigueta regresa despacio."], fallas=[["desgaste", "Se vence o se parte."]], decision="cambia", porque="Vencido o partido, va nuevo.", dif="taller",
      cuando="Míralo cuando saques la palanca.", conecta=["21"], arrastra=["Resorte vencido → la palanca no regresa → el clutch patina."])
nueva("27", "Seguro de la palanca", que="El anillo de resorte que retiene la [[21|palanca de empuje]] en su sitio.", sirve="No deja que la palanca se salga de su alojamiento.",
      sintomas=["La palanca tiene juego hacia arriba."], fallas=[["maluso", "Se abre o se pierde si se saca sin pinzas."]], decision="cambia", porque="Si quedó abierto, va nuevo.", dif="taller",
      cuando="Cada vez que saques la palanca.", conecta=["21"], arrastra=["Seguro abierto → la palanca se sale → el clutch deja de soltar."])
nueva("26", "Retén de la palanca", que="El retén de caucho del eje de la [[21|palanca de empuje]].", sirve="No deja salir aceite ni entrar agua por el eje de la palanca.",
      sintomas=["Gotas de aceite bajo la tapa del piñón."], fallas=[["desgaste", "El labio se endurece con los años."]], decision="cambia", porque="El caucho no se repara: va nuevo cada vez que sale.", dif="taller",
      cuando="Cámbialo si gotea o cuando saques la palanca.", conecta=["21", "25"], arrastra=["Retén duro → gotea aceite → baja el nivel."])
nueva("25", "Rodamiento de la palanca", que="El rodamiento donde gira el eje de la [[21|palanca de empuje]].", sirve="Deja que la palanca gire suave y sin juego.",
      sintomas=["La manigueta se siente áspera.", "La palanca tiene juego de lado."], fallas=[["desgaste", "Se gasta o se oxida."]], decision="cambia", porque="Con juego o áspero, va nuevo.", dif="taller",
      cuando="Míralo cuando saques la palanca.", conecta=["21", "26"], arrastra=["Rodamiento gastado → la palanca baila → el clutch suelta disparejo."])
F = d["fichas"]
ficha(d, "6", nombre="Campana del clutch", que="La canasta con el engranaje grande atrás: la mueve el [[1|piñón primario]] y en sus garras entran las orejas de los [[9|discos de fricción]].",
      sirve="Recibe el giro del cigüeñal y se lo pasa a los discos.", sintomas=["Golpeteo al soltar la manigueta.", "Zumbido con la moto andando."],
      fallas=[["desgaste", "Las orejas de los discos marcan escalones en las garras."], ["desgaste", "Juego entre su engranaje y el piñón primario."]],
      porque="Las rebabas leves se quitan; con escalones hondos, campana nueva; con juego entre los engranajes, se revisan la campana y el piñón primario.")
ficha(d, "7", nombre="Arandela de empuje")
ficha(d, "9", porque="Se cambian los cinco juntos cuando llegan al límite del manual de servicio o están quemados.", cuando="Mídelos al abrir el clutch, con el límite del manual de servicio.")
ficha(d, "10", cuando="Mide su torcedura al cambiar los de fricción, con el límite del manual de servicio.")
ficha(d, "12", porque="Si alguno está más corto que el límite del manual de servicio, se cambian los cuatro.", cuando="Mídelos al cambiar los discos.")
ficha(d, "13", cuando="Al armar: en cruz y parejo, con el torque del manual de servicio.")
ficha(d, "19", cuando="Al armar: trabando el cubo con el soporte universal y con el torque del manual de servicio.")
ficha(d, "23", porque="Recta, se vuelve a poner; doblada (límite en el manual de servicio), va nueva.", cuando="Ruédala sobre una superficie plana al sacarla: debe rodar derecha.")
for k in [str(i) for i in range(6, 14)]: F[k]["cat"] = F[k]["cat"].split(" · también")[0] + KIT
d = reemplazar(d, [("re:,? ?\\d+[,.]?\\d* N·m", " con el torque del manual de servicio"), ("Crypton FI 115 (BF24)", "XTZ150 (BBL1)"), ("Crypton FI 115", "XTZ 150"), ("pedal de cambio", "manigueta del clutch")])
# ---- Cómo funciona ----
FP = d["funciona"]["pasos"][:5]
FT = [("<b>1 · Manigueta suelta.</b> Los cuatro resortes aprietan el plato de presión contra los discos: fricción y acero quedan pegados y la campana arrastra el cubo y el eje de la caja. La moto anda.", 0, 4000, "Todo pegado: la moto anda"),
      ("<b>2 · Aprietas la manigueta.</b> El cable gira la palanca de empuje; su eje empuja la varilla larga, la esfera y la varilla corta por dentro del eje de la caja.", 1, 3000, "La palanca empuja las varillas"),
      ("<b>3 · El plato se aleja.</b> La placa de empuje separa el plato de presión contra los resortes: los discos se sueltan, la campana gira libre y el cambio entra sin golpe.", 1, 3000, "Discos sueltos: entra el cambio"),
      ("<b>4 · Sueltas despacio.</b> Los resortes vuelven a apretar los discos. El punto donde empiezan a agarrar es el que dosificas al arrancar; soltar de golpe con mucho acelerador da un tirón.", 0, 3500, "Agarra de nuevo"),
      ("<b>5 · El juego de la manigueta.</b> Sin juego, la varilla queda empujando y el clutch patina; con mucho, no suelta y los cambios entran duros. Se ajusta en el cable (dato del manual de servicio); el ajuste del plato, solo si el cable no alcanza.", 0, 3000, "Juego correcto")]
for p, (t, ped, rpm, est) in zip(FP, FT):
    p["t"] = t; p["s"] = {"pedal": ped, "zapatas": 0, "rpm": 0, "rpmTxt": "", "cig": "", "tambor": "", "estado": est}
d["funciona"]["pasos"] = FP
d["cadenas"] = [
    {"t": "Aceite viejo o para carro", "p": [["9", "Los aditivos del aceite para carro o el aceite viejo hacen patinar los discos de fricción."], ["10", "Los discos de acero se calientan y se tuercen."], ["12", "El calor debilita los resortes y el clutch patina más."]]},
    {"t": "Cable sin juego", "p": [["21", "El cable sin juego deja la palanca empujando."], ["15", "Las varillas mantienen el plato un poco abierto."], ["9", "Los discos de fricción patinan y se queman."], ["10", "Los de acero se tiñen de azul y se tuercen."]]},
    {"t": "Tuerca del cubo floja", "p": [["18", "Reusas la arandela de seguridad o no doblas su lengüeta."], ["19", "La tuerca se afloja con la vibración."], ["8", "El cubo toma juego en el eje y golpea los discos."]]}]
for c in d["cadenas"]: c["titulo"] = c["t"]
d["cuando"] = [{"que": "Cambiar aceite del motor", "cuando": "<b>A los 1.000 km y luego cada 3.000 km</b>. Baña el clutch: 10W-40 JASO MA; 1,00 L (1,10 L con filtro).", "tarea": "aceite",
                "plazo": "A los 1.000 km y luego cada 3.000 km", "detalle": "Baña el clutch: 10W-40 JASO MA; 1,00 L (1,10 L con filtro).",
                "fuente": "Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6, fila 24. <span class=\"esq-s-ok\">Seguro</span>"},
               {"que": "Revisar discos y resortes", "cuando": "<b>Si el clutch patina</b>. Con los límites del manual de servicio.", "plazo": "Si el clutch patina", "detalle": "Con los límites del manual de servicio.",
                "fuente": "Práctica de taller; límites: manual de servicio (sin dato aquí). <span class=\"esq-s-ap\">Aprox.</span>"}]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · XTZ 150 · fig. 12", "titulo": "Clutch · XTZ 150",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 12 del catálogo de partes XTZ150 (BBL1, 2019, Colombia): clutch multidisco en aceite, de cable, con palanca de empuje y piñón primario."}
d["visor"]["sub"] = "Figura 12 · 26 números · visto desde la derecha"
d["textos"]["laminaAria"] = "Dibujo del clutch de la XTZ 150: piñón primario, campana, discos, cubo, plato de presión con sus resortes, varillas y palanca de empuje. Cada número abre la ficha de su pieza."
d["pie"] = "TallerYa · piloto de esquema · 30-nov-2026 · solo local"
d["fuentes"] = {"seguro": ["Catálogo de partes Yamaha XTZ150 BBL1 (Colombia, 2019), fig. 12 «Embrague» (p. 21): números, nombres, cantidades y códigos (5 discos de fricción, 4 de acero, 4 resortes).",
                           "Aceite 10W-40 JASO MA, 1,00 L (1,10 L con filtro), a los 1.000 km y cada 3.000 km: " + MP + ", fila 24."],
                "aproximado": ["Proporciones del dibujo: adaptadas de otra lámina de clutch de TallerYa; no se midió una pieza real.",
                               "Palanca de empuje del lado opuesto al clutch: por el plano (la varilla larga atraviesa el eje de la caja).",
                               "Torques, límites de discos, resortes y varilla, juego de la manigueta: sin dato (no hay manual de servicio de la XTZ150 en texto)."],
                "lista": ["Catálogo de partes Yamaha XTZ150 BBL1 (Colombia, 2019), fig. 12. Copia local.", "Manual del propietario y garantía Yamaha XTZ150 (Incolmotos, rev. may-2025). Copia local escaneada."]}
d["pendientes"] = ["Torques (plato, cubo, piñón primario), límites de discos, resortes y varilla, y juego de la manigueta: manual de servicio XTZ150.",
                   "Tapa derecha, tapa del piñón y cable del clutch van en otras figuras.", "Sin 3D propio de la palanca de empuje (va con la forma común de pasador)."]
d["v2"].pop("deriva", None)
d["fichas"]["7"]["arrastra"] = ["Arandela gastada → la campana roza el cubo → se marcan los dos."]
d["fichas"]["15"]["arrastra"] = ["Varilla corta gastada → el plato abre menos → el clutch arrastra."]
d["fichas"]["24"]["arrastra"] = ["Esfera perdida o gastada → las varillas no empujan parejo → el clutch no suelta del todo."]
d["fuentes"]["aproximado"] = [x for x in d["fuentes"]["aproximado"] if not x.startswith("Palanca de empuje")]
d["fuentes"]["seguro"].append("Palanca de empuje a la izquierda: plano de la fig. 12 (la varilla larga atraviesa el eje de la caja hasta la palanca) y fotos de la moto (cadena y piñón a la izquierda).")
d = reemplazar(d, [("embragues centrífugos y multidisco", "embragues multidisco en aceite"), ("centrífugos y multidisco", "multidisco en aceite")])
d = reemplazar(d, [("Yamaha XTZ150", "XTZ150"), ("Yamaha ", "")])
guardar(L, d)
r = subprocess.run([PY, os.path.join(M, "plantillas_ficha.py"), os.path.join(M, "datos", L + ".json"), "--escribir"], capture_output=True, text=True, encoding="utf8", errors="replace")
print("plantillas:", (r.stdout + r.stderr).strip().splitlines()[-1:])
final(L)
