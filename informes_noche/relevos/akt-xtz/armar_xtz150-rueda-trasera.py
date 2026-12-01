import sys, json, copy, math, subprocess; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "xtz150-rueda-trasera"; d = cargar(L); e = esq(L)
CIT = "Nombre, código y cantidad: catálogo Yamaha XTZ150 BBL1 (2019, Colombia), fig. 27 (pp. 32-33)."
MP = "manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6"
TC = "Función y fallas: práctica de taller."
# ---- arte ----
A = open(os.path.join(M, "datos", L + "-arte.remap.js"), encoding="utf8").read()
A = A.replace("Basculante (fig. 19)", "Basculante").replace("Transmisión final de la Crypton FI 115", "Transmisión final de la XTZ 150")
A = A.replace("a la derecha, los cauchos del cubo y las marcas de los tensores", "a la derecha, la corona atornillada al cubo y las marcas de los tensores")
A = A.replace(">Cubo por dentro<", ">Corona sobre el cubo<").replace(">Cauchos<", ">Seis espárragos<")
estr = "".join(f'<circle cx="{590+44*math.cos(a*math.pi/3):.0f}" cy="{190+44*math.sin(a*math.pi/3):.0f}" r="7" fill="#9aa3a8" stroke="#2b3135"/>' for a in range(6))
A = A.replace('<g id="ntf-cauchos"></g>', '<g id="ntf-cauchos" style="display:none"></g>' + estr)
A = re.sub(r"Crypton FI 115|Crypton", "XTZ 150", A)
A = "/* Arte de la fig. 27 de la XTZ 150 (BBL1), adaptado de otra lámina de rueda trasera: dibujos propios de TallerYa.\n" + A.split("\n", 1)[1]
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(A)
# ---- movimientos de la hermana por pieza ----
M0 = {}
for p in d["pasos"]:
    for k, v in p.get("m", {}).items(): M0.setdefault(k, v)
# ---- quitar lo que la XTZ no tiene ----
for r in [p["id"] for p in d["piezas"] if p["id"].startswith("x")]: quitar(d, r)
for r in [k for k in list(d["fichas"]) if k.startswith("x")]: quitar(d, r)
pz = d["piezas"]
for p in pz:
    if p["id"] == "26a": p["id"] = "26"; p["n"] = "26"
    if p["id"] == "26b": p["id"] = "27"; p["n"] = "27"
    if p["id"] == "6": p["p"] = {"x": 560, "y": 250, "r": 106, "radios": 36, "pestana": 9}
    if p["id"] == "9": p["p"] = {"cabeza": 5, "largo": 16, "d": 7, "x": 590, "y": 256, "copias": [[round(40*math.cos(a*math.pi/3)-40, 1), round(40*math.sin(a*math.pi/3), 1)] for a in range(1, 6)]}
    if p["id"] == "10": p["p"] = {"r": 8, "x": 590, "y": 240, "copias": [[26*i, 0] for i in range(1, 6)]}
for p in pz:
    if p["id"] == "4": p["anc"] = [p["anc"][0] + 4, p["anc"][1] + 14]
M0["26"] = M0.pop("26a", [-60, 0]); M0["27"] = M0.pop("26b", [60, 0])
def ins(antes, p):
    i = next(i for i, q in enumerate(pz) if q["id"] == antes); pz.insert(i, p)
ins("6", {"id": "1", "n": "1", "comun": "buje", "p": {"x": 560, "y": 250, "r": 24, "ri": 8, "largo": 40}, "anc": [560, 250], "et": [-70, -70], "vis": "arm"})
ins("6", {"id": "25", "n": "25", "comun": "oring", "p": {"x": 560, "y": 250, "r": 97, "g": 4}, "anc": [560, 153], "et": [-40, -30], "vis": "exp", "oculto": True})
ins("6", {"id": "7", "n": "7", "comun": "pasador", "p": {"x": 640, "y": 150, "r": 2, "largo": 60, "cuerpo": "lateral", "cabeza": 4, "copias": [[8, 6], [16, 12]]}, "anc": [640, 150], "et": [40, -40], "vis": "exp"})
ins("16", {"id": "17", "n": "17", "comun": "reten", "p": {"x": 585, "y": 214, "r": 8, "ri": 4, "ancho": 4}, "anc": [585, 214], "et": [-50, -30], "vis": "exp", "oculto": True})
ins("16", {"id": "18", "n": "18", "comun": "oring", "p": {"x": 588, "y": 210, "r": 6, "g": 2}, "anc": [588, 210], "et": [-50, -50], "vis": "exp", "oculto": True})
ins("16", {"id": "19", "n": "19", "comun": "arandela", "p": {"x": 591, "y": 206, "r": 8, "ri": 4, "e": 1.5}, "anc": [591, 206], "et": [50, -50], "vis": "exp"})
M0.update({"1": [-100, 170], "25": [0, 0], "7": [60, -70], "17": [-34, -74], "18": [-22, -56], "19": [20, -36]})
d["sujeta"] = {"31": ["30"], "30": ["28", "29", "11", "26", "27", "6"], "21": ["20"], "20": ["15"], "15": ["22", "19", "16"], "16": ["18", "17"], "13": ["12"], "14": ["12"], "10": ["8"], "3": ["2"]}
d["ocultas"] = sorted(set([x for x in d.get("ocultas", []) if not x.startswith("x")] + ["17", "18", "25"]), key=int)
d["refsFigura"] = [str(i) for i in range(1, 33)]; d["ordenChips"] = [str(i) for i in range(1, 33)]
d["kits"] = {}
# ---- pasos ----
def paso(t, ids, extra=None):
    m = {k: M0.get(k, [0, 30]) for k in ids}; m.update(extra or {}); return {"t": t, "m": m}
d["pasos"] = [
    paso("<b>Freno suelto, cadena y eje.</b> Rueda en el aire sobre un soporte firme, en neutro. Quita la tuerca de ajuste y saca la varilla de la [[15|leva]]; afloja la [[31|tuerca]] y los [[26|tensores]], adelanta la rueda, saca la [[32|cadena]] de la corona y el [[30|eje]] del lado del freno.", ["31", "32", "30", "26", "27"]),
    paso("<b>Bujes y rueda.</b> Con la cadena ya fuera de la corona, baja la rueda. Salen los bujes [[28|izquierdo]] y [[29|derecho]]: no los cambies de lado al armar.", ["28", "29"]),
    paso("<b>Plato y bandas.</b> Saca el [[11|plato]]; limpia el polvo con trapo húmedo, sin soplarlo. Quita las [[12|bandas]] abriéndolas en V y salen sus [[13|dos]] [[14|resortes]].", ["11", "12", "13", "14"]),
    paso("<b>Leva y eje abrebandas.</b> Marca [[15|leva]] y [[16|eje abrebandas]] antes de aflojar [[21|tuerca]] y [[20|tornillo]]. Salen el [[22|indicador]], la [[19|arandela ondulada]], el [[18|O-ring]] y el [[17|retén]], y el [[16|eje abrebandas]] sale por dentro. Al armar: marcas alineadas, retén y O-ring nuevos con grasa.",
         ["21", "20", "15", "22", "19", "16", "18", "17"]),
    paso("<b>Corona.</b> Quita en cruz las seis [[10|tuercas]] y sale la [[8|corona]]. Los [[9|espárragos]] se quedan en el cubo: solo salen si están dañados. Al armar: tuercas en cruz con el torque del manual de servicio.", ["10", "8", "9"]),
    paso("<b>Retén y rodamiento de la corona.</b> Saca el [[3|retén]] con una palanca, sin rayar el cubo, y bota el [[2|rodamiento]] desde el otro lado con botador o extractor. Al armar: los dos nuevos, empujados por la pista de afuera, y grasa en el labio.", ["3", "2"]),
    paso("<b>Rodamiento del freno y buje.</b> Bota el [[5|rodamiento]] del lado del freno y sale el [[4|buje separador]]. Al armar: rodamiento nuevo, empujado por la pista de afuera.", ["5", "4"]),
    paso("<b>Llanta, rayos y cubo.</b> [[23|Llanta]], [[24|neumático]] y [[25|banda del rin]] salen con desmontadora. Los [[7|rayos]], el [[6|rin]] y el [[1|cubo]] solo se separan en taller: la rueda hay que centrarla al armar.", ["23", "24", "25", "7", "6", "1"])]
d["v2"]["grupos"] = [
    {"id": "eje", "nombre": "Eje, bujes y tensores", "corto": "Eje", "piezas": ["30", "28", "29", "26", "27"], "torn": [{"nombre": "Tuerca del eje", "corto": "Tuerca", "ids": ["31"], "cant": 1}]},
    {"id": "freno", "nombre": "Freno de tambor", "corto": "Freno", "piezas": ["11", "12", "13", "14", "15", "16", "22", "17", "18"], "torn": [{"nombre": "Arandela, tornillo y tuerca de la leva", "corto": "Leva", "ids": ["19", "20", "21"], "cant": 3}]},
    {"id": "arrastre", "nombre": "Cadena y corona", "corto": "Arrastre", "piezas": ["32", "8"], "torn": [{"nombre": "Espárragos y tuercas de la corona", "corto": "Espárragos", "ids": ["9", "10"], "cant": 12}]},
    {"id": "rueda", "nombre": "Rueda, llanta y rodamientos", "corto": "Rueda", "piezas": ["1", "6", "7", "23", "24", "25", "2", "3", "5", "4"], "torn": []}]
viejos = {g["id"]: g for g in json.load(open(os.path.join(M, "datos", "xtz150-rueda-trasera.remap.json"), encoding="utf8"))["v2"]["grupos"]}
for g in d["v2"]["grupos"]:
    if g["id"] in viejos and "marca" in viejos[g["id"]]: g["marca"] = viejos[g["id"]]["marca"]
    ids = set(g["piezas"]) | {x for t in g["torn"] for x in t["ids"]}
    g["pasos"] = [i for i, p in enumerate(d["pasos"]) if ids & set(p["m"])]
d["v2"]["con3d"] = ["6"]
d.update(moto="xtz150-bbl1", figura=27, catalogo="xtz150-bbl1", intervalos="yamaha_xtz_150")
cat_de(d, e, CIT)
for f in d["fichas"].values():
    if isinstance(f.get("certeza"), list): f["certeza"] = [c for c in f["certeza"] if not re.search(r"Crypton|manual de taller|p\. 6-", c[1])]
def nueva(ref, nombre, **kw):
    kw.setdefault("certeza", [["ok", CIT], ["ap", TC]]); ficha(d, ref, nombre=nombre, **kw)
    d["fichas"][ref]["cat"] = e["fichas"][ref]["cat"]; d["fichas"][ref]["codigo"] = e["fichas"][ref].get("codigo", "")
nueva("1", "Cubo trasero", que="La pieza de aluminio del centro de la rueda: lleva el tambor del freno, los rodamientos, los [[9|espárragos]] de la corona y las cabezas de los [[7|rayos]].",
      sirve="Une todo: recibe la fuerza de la [[8|corona]] y la pasa a los rayos y al rin; por dentro es el tambor donde frenan las [[12|bandas]].",
      sintomas=["La rueda frena con pulsos aunque las bandas estén nuevas.", "Los rodamientos quedan flojos en su asiento."],
      fallas=[["desgaste", "El tambor se gasta y se ovala con los años."], ["golpe", "El asiento del rodamiento se agranda si se bota mal."]],
      decision="repara", porque="Se cambia solo si el tambor pasó su límite (manual de servicio) o el asiento quedó flojo; cambiarlo obliga a volver a enrayar la rueda.", dif="taller",
      cuando="Mide el tambor cuando cambies las bandas.", conecta=["7", "8", "12", "2", "5"], arrastra=["Tambor ovalado → el freno pulsa → las bandas se gastan disparejo."])
nueva("7", "Rayos", que="El juego de rayos de acero que unen el [[1|cubo]] con el [[6|rin]], cada uno con su niple.",
      sirve="Sostienen el rin centrado y redondo, y llevan la fuerza del cubo al rin.",
      sintomas=["Un rayo suena distinto al golpearlo con una llave.", "La rueda bambolea o roza el plato al girarla con la mano."],
      fallas=[["desgaste", "Se aflojan con los huecos y la carga."], ["golpe", "Un hueco fuerte parte un rayo en la cabeza."]],
      decision="repara", porque="Un rayo flojo se templa; uno partido se cambia y la rueda se vuelve a centrar en taller.", dif="taller",
      cuando="Golpea los rayos con una llave en cada servicio: todos deben sonar parecido.", conecta=["1", "6"], arrastra=["Rayos flojos → el rin se descentra → la rueda bambolea."])
nueva("17", "Retén del eje abrebandas", que="El retén pequeño del [[11|plato]] por donde sale el [[16|eje abrebandas]].", sirve="No deja entrar agua ni polvo al tambor por el eje.",
      sintomas=["El eje abrebandas se pone duro u oxidado.", "Entra agua al tambor y el freno chilla."], fallas=[["desgaste", "El labio se endurece con el tiempo."]],
      decision="cambia", porque="El caucho no se repara: va nuevo cada vez que sacas el eje.", dif="media", cuando="Cámbialo cuando saques el eje abrebandas.", conecta=["16", "11"],
      arrastra=["Retén seco → entra agua → el eje se oxida y el freno no regresa."])
nueva("18", "O-ring del eje abrebandas", que="El anillo de caucho del [[16|eje abrebandas]], junto al [[17|retén]].", sirve="Ayuda a sellar el eje contra el agua.",
      sintomas=["Óxido en el eje abrebandas."], fallas=[["desgaste", "Se aplasta y se endurece."]], decision="cambia", porque="Barato: va nuevo cada vez que sacas el eje.", dif="media",
      cuando="Cámbialo con el retén.", conecta=["16", "17"], arrastra=["O-ring endurecido → entra agua → el eje se pega."])
nueva("19", "Arandela ondulada de la leva", que="La arandela ondulada entre el [[11|plato]] y la [[15|leva]].", sirve="Quita el juego de lado de la leva para que no traquetee.",
      sintomas=["La leva traquetea en el destapado."], fallas=[["desgaste", "Pierde la onda y queda plana."]], decision="reutiliza", porque="Si quedó plana, va nueva.", dif="media",
      cuando="Mírala cuando desarmes la leva.", conecta=["15", "11"], arrastra=["Arandela plana → la leva queda con juego → traquetea."])
nueva("25", "Banda del rin", que="La cinta de caucho que va por dentro del [[6|rin]], sobre las puntas de los [[7|rayos]].", sirve="Protege el [[24|neumático]] de las puntas de los rayos.",
      sintomas=["Pinchazos repetidos por dentro de la cámara, del lado del rin."], fallas=[["desgaste", "Se corre o se corta con los años."]], decision="cambia", porque="Si está corrida o cortada, va nueva con el cambio de llanta.", dif="taller",
      cuando="Mírala cada vez que desmontes la llanta.", conecta=["6", "24"], arrastra=["Banda corrida → la punta de un rayo toca la cámara → pinchazo."])
F = d["fichas"]
ficha(d, "27", nombre="Tensor derecho de la cadena", que="La platina con marcas en la punta derecha del basculante, del lado del freno.",
      sirve="Corre el eje del lado del freno al ajustar la cadena; sus marcas deben quedar iguales a las del [[26|izquierdo]].",
      sintomas=["La rueda no va derecha aunque la cadena tenga buen juego."], fallas=[["maluso", "Se corre distinto al izquierdo."], ["desgaste", "Se oxida y se pega."]],
      decision="reutiliza", porque="Se cambia solo si está doblado o la rosca no sirve.", dif="facil", cuando="Míralo cada vez que ajustes la cadena.", conecta=["30", "26"],
      arrastra=["Marcas distintas → la rueda va cruzada → la cadena se come la corona de lado."], certeza=[["ok", CIT], ["ap", TC]])
F["27"]["cat"] = e["fichas"]["27"]["cat"]; F["27"]["codigo"] = e["fichas"]["27"].get("codigo", "")
ficha(d, "26", nombre="Tensor izquierdo de la cadena", que="La platina con marcas en la punta izquierda del basculante, del lado de la cadena; ahí va la [[31|tuerca]] del eje.",
      corto="Corre el eje hacia atrás para templar la cadena. Es la platina con marcas de la punta izquierda del basculante.",
      sirve="Corre el eje hacia atrás para templar la cadena; sus marcas deben quedar iguales a las del [[27|derecho]].",
      cuando="Ajústalo cuando el juego de la cadena pase del que pide el manual de servicio.")
ficha(d, "6", nombre="Rin trasero", que="El aro de acero de 2.15 × 17 donde se monta la [[23|llanta]]; los [[7|rayos]] lo unen al [[1|cubo]].",
      porque="Torcido, rajado o golpeado en la pestaña, va nuevo; un descentrado leve se corrige templando rayos en taller.",
      sintomas=["La rueda bambolea al girarla con la mano.", "La llanta pierde aire por un golpe en la pestaña."])
ficha(d, "4", que="El tubo que va adentro del [[1|cubo]], entre los rodamientos [[5|del freno]] y [[2|de la corona]], por donde pasa el [[30|eje]].")
ficha(d, "2", que="El rodamiento sellado del [[1|cubo]] del lado de la cadena, detrás de su [[3|retén]].",
      fallas=[["humedad", "Entra agua si el [[3|retén]] está roto."], ["desgaste", "Una cadena muy tensa lo carga de más."]])
ficha(d, "5", sintomas=["Zumbido que sube con la velocidad.", "La rueda tiene juego de lado con la rueda en el aire."], que="El rodamiento sellado del [[1|cubo]] del lado del [[11|plato del freno]].")
ficha(d, "3", nombre="Retén del cubo (lado de la corona)", que="El retén de caucho del [[1|cubo]] del lado de la cadena, delante del [[2|rodamiento]].",
      corto="Tapa el rodamiento del lado de la corona contra el agua y el polvo.", sirve="Tapa el [[2|rodamiento]] contra el agua y el polvo.",
      arrastra=["Retén roto → el agua oxida el [[2|rodamiento]]."])
ficha(d, "8", que="La corona de 45 dientes atornillada al [[1|cubo]] con seis [[9|espárragos]] y sus [[10|tuercas]].")
ficha(d, "9", nombre="Espárragos de la corona", que="Los seis tornillos sin cabeza fijos en el [[1|cubo]], que pasan por la [[8|corona]].",
      sintomas=["La corona se mueve sobre el cubo."], sirve="Sujetan la corona al cubo.", decision="reutiliza", porque="Se quedan en el cubo; solo se cambian si la rosca está dañada.")
ficha(d, "10", que="Las seis tuercas con brida que cierran los [[9|espárragos]] de la [[8|corona]].", corto="Aprietan la corona contra el cubo para que no se afloje. Son seis tuercas con brida.",
      sirve="Aprietan la [[8|corona]] contra el [[1|cubo]].")
ficha(d, "11", sirve="Sostiene las [[12|bandas]] y el [[16|eje abrebandas]]; su anclaje al basculante no lo deja girar con la rueda.",
      fallas=[["humedad", "El agua entra y oxida el eje abrebandas."], ["golpe", "Se raja si el anclaje queda suelto."]])
ficha(d, "12", porque="Se cambian en juego cuando el forro llega al límite del manual de servicio o el indicador sale de su zona.",
      cuando="Revisa el indicador cada 3.000 km (manual del propietario).")
ficha(d, "20", cuando="Apriétalo con la leva en su marca y el torque del manual de servicio, cada vez que cambies las bandas.")
ficha(d, "23", nombre="Llanta trasera", que="La cubierta 110/90-17 de tacos, montada en el [[6|rin]] con el [[24|neumático]] adentro.",
      corto="Agarra el piso y le entrega la fuerza del motor. Es el caucho de la rueda de atrás, con la cámara adentro.",
      cuando="Revisa la presión en frío antes de salir, con el dato de la etiqueta o del manual del propietario, y cámbiala cuando el labrado llegue al testigo.")
ficha(d, "24", que="La cámara 3.75/4.00-17 que va adentro de la [[23|llanta]], con su válvula.", corto="Guarda el aire que sostiene la llanta. Es la cámara que va por dentro, con su válvula.")
ficha(d, "28", que="El collar del lado de la cadena, entre el [[26|tensor]] y el [[3|retén]] del cubo.")
ficha(d, "29", que="El collar del lado del freno, entre el [[27|tensor derecho]] y el [[11|plato]].")
ficha(d, "30", que="La varilla de acero que atraviesa los [[26|tensores]], los bujes, la rueda y el [[11|plato del freno]]. Entra por el lado del freno.")
ficha(d, "31", cuando="Apriétala con el torque del manual de servicio cada vez que ajustes la cadena; si el nailon ya no agarra, va nueva.")
ficha(d, "32", que="La cadena 428 con O-rings de 124 eslabones que une el piñón del motor con la [[8|corona]].",
      sintomas=["Ruido de cadena seca.", "Golpea el basculante al soltar el acelerador.", "Juego de más del que pide el manual."],
      cuando="Lubrícala cada 500 km y después de lavar o rodar con lluvia (manual del propietario), con lubricante para cadenas con O-ring.")
for k, f in F.items():
    for c in ("certeza",):
        if k in ("32",): f["certeza"] = [["ok", CIT], ["ok", "Lubricar cada 500 km, con lluvia o tras lavar, con lubricante para cadenas con O-ring: " + MP + ", fila 14."], ["ap", TC]]
        if k in ("12",): f["certeza"] = [["ok", CIT], ["ok", "Revisar el freno trasero cada 3.000 km: " + MP + ", fila 7."], ["ap", "Límite del forro: manual de servicio (sin dato aquí)."]]
        if k in ("23",): f["certeza"] = [["ok", CIT], ["ok", "Medida 110/90-17: manual del propietario XTZ150, Especificaciones p. 8-1."], ["ap", TC]]
# ---- textos, Cómo funciona, cadenas, cuándo ----
d = reemplazar(d, [("re:,? ?\\d+[,.]?\\d* N·m", " con el torque del manual de servicio"), ("re:30[–-]40 mm", "el juego del manual"), ("Crypton FI 115 (BF24)", "XTZ150 (BBL1)"), ("Crypton FI 115", "XTZ 150"),
    ("de 131 mm por dentro", "pasado de su límite"), ("en el gato", "con la rueda en el aire"), ("rin de aleación", "rin de rayos")])
FP = d["funciona"]["pasos"]
FT = ["<b>1 · Motor en neutro.</b> El piñón del motor está quieto aunque el motor esté prendido: la cadena y la rueda no se mueven. La cadena cuelga un poco por abajo: ese es su juego.",
      "<b>2 · Arrancas en primera.</b> El piñón del motor jala la cadena por el tramo de arriba, que se tensa; la corona de 45 dientes, atornillada al cubo, gira más despacio y con más fuerza, y con ella toda la rueda.",
      "<b>3 · Andando con buen juego.</b> Con el juego del manual y las marcas de los dos tensores iguales, la cadena entra derecha en la corona y se gasta poco.",
      "<b>4 · Cadena floja.</b> Al soltar y acelerar, la cadena floja da latigazos y golpea el basculante. Si sigue así, se come los dientes de la corona y puede saltar.",
      "<b>5 · Ajustas con los tensores.</b> Moto apagada, en neutro: aflojas la tuerca del eje, corres igual los dos tensores hasta el juego del manual y marcas iguales, y aprietas el eje al torque del manual. Luego reajustas el pedal."]
for i, p in enumerate(FP[:5]):
    p["t"] = FT[i]; s = p.get("s", {}); s["cauchos"] = "ok"
    if "caucho" in s.get("estado", ""): s["estado"] = {1: "Tira: la corona arrastra la rueda", 3: "Latigazos de la cadena"}.get(i, "Cadena floja")
d["funciona"]["pasos"] = FP[:5]
d["cadenas"] = [
    {"t": "Cadena sin lubricar", "p": [["32", "Seca, la cadena se estira y su juego pasa del límite."], ["26", "Corres los tensores hasta que ya no alcanzan."], ["8", "Con la cadena estirada, los dientes de la corona se afilan y la cadena salta."]]},
    {"t": "Tensores desiguales", "p": [["26", "Corres un tensor más que el otro."], ["30", "El eje queda cruzado y la rueda no va en línea con el piñón."], ["32", "La cadena se come los costados de la corona y se puede salir."], ["2", "El rodamiento del lado de la corona recibe carga de lado y toma juego."]]},
    {"t": "Rayos flojos", "p": [["7", "Nunca revisas la tensión de los rayos."], ["6", "El rin se descentra y pierde su redondez."], ["23", "La llanta bambolea y la moto vibra atrás."]]}]
for c in d["cadenas"]: c["titulo"] = c["t"]
d["cuando"] = [
    {"que": "Lubricar cadena", "cuando": "<b>Cada 500 km</b>. Y el mismo día si llueve o la lavas.", "tarea": "cadena-lubricar", "plazo": "Cada 500 km", "detalle": "Y el mismo día si llueve o la lavas.",
     "fuente": "Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6, fila 14. <span class=\"esq-s-ok\">Seguro</span>"},
    {"que": "Revisar freno trasero", "cuando": "<b>Cada 3.000 km</b>. Mira el indicador con el pedal pisado.", "tarea": "bandas-tras", "plazo": "Cada 3.000 km", "detalle": "Mira el indicador con el pedal pisado.",
     "fuente": "Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6, fila 7. <span class=\"esq-s-ok\">Seguro</span>"},
    {"que": "Revisar juego de la cadena", "cuando": "<b>En cada lubricación</b>. Con el juego que pide el manual de servicio.", "plazo": "En cada lubricación", "detalle": "Con el juego que pide el manual de servicio.",
     "fuente": "Frecuencia: práctica de taller; juego: manual de servicio (sin dato aquí). <span class=\"esq-s-ap\">Aprox.</span>"}]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · XTZ 150 · fig. 27", "titulo": "Rueda trasera y arrastre · XTZ 150",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 27 del catálogo de partes XTZ150 (BBL1, 2019, Colombia): rueda de rayos, freno de tambor y corona de 45 dientes sobre el cubo."}
d["visor"]["sub"] = "Figura 27 · 32 números · visto desde la izquierda"
d["textos"]["laminaAria"] = "Dibujo de la rueda trasera de rayos de la XTZ 150 con su freno de tambor, la corona de 45 dientes, la cadena, el eje y los tensores. Cada número abre la ficha de su pieza."
d["pie"] = "TallerYa · piloto de esquema · 30-nov-2026 · solo local"
d["fuentes"] = {"seguro": ["Catálogo de partes Yamaha XTZ150 BBL1 (Colombia, 2019), fig. 27 «Rueda trasera» (pp. 32-33): números, nombres, cantidades, códigos, corona de 45 dientes, cadena 428 de 124 eslabones, rin 2.15-17.",
                           "Lubricar la cadena cada 500 km y revisar el freno trasero cada 3.000 km: " + MP + ".", "Llanta 110/90-17: manual del propietario XTZ150, Especificaciones p. 8-1."],
                "aproximado": ["Proporciones del dibujo: adaptadas de otra lámina de rueda trasera de TallerYa; no se midió una pieza real.", "Lados (cadena a la izquierda; eje por el lado del freno): por el plano de la fig. 27.",
                               "Torques, juego de la cadena, límites del tambor y de las bandas, presión de la llanta: sin dato (no hay manual de servicio de la XTZ150 en texto)."],
                "lista": ["Catálogo de partes Yamaha XTZ150 BBL1 (Colombia, 2019), fig. 27. Copia local.", "Manual del propietario y garantía Yamaha XTZ150 (Incolmotos, rev. may-2025). Copia local escaneada."]}
d["pendientes"] = ["Torques (eje, corona, leva), juego de la cadena, límites de tambor y bandas, presión de la llanta: manual de servicio XTZ150.",
                   "El anclaje del plato al basculante y los pernos de ajuste de los tensores van en la lámina del basculante."]
d["v2"].pop("deriva", None)
F = d["fichas"]; F["6"]["conecta"] = ["23", "7", "1", "25"]; F["12"]["conecta"] = [("1" if x == "6" else x) for x in F["12"].get("conecta", [])]
d["fuentes"]["aproximado"] = [x for x in d["fuentes"]["aproximado"] if not x.startswith("Lados")]
d["fuentes"]["seguro"].append("Lados (cadena, tensor y corona a la izquierda; eje por el lado del freno): plano de la fig. 27 y fotos de la XTZ150.")
for p in d["funciona"]["pasos"]: p.get("s", {}).pop("cauchos", None)
d = reemplazar(d, [("Yamaha XTZ150", "XTZ150"), ("Yamaha ", "")])
guardar(L, d)
r = subprocess.run([PY, os.path.join(M, "plantillas_ficha.py"), os.path.join(M, "datos", L + ".json"), "--escribir"], capture_output=True, text=True, encoding="utf8", errors="replace")
print("plantillas:", (r.stdout + r.stderr).strip().splitlines()[-1:])
final(L)
