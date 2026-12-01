import sys, copy; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "sport100-clutch"; d = cargar(L); e = esq(L)
CAT = "catálogo de partes TVS Sport 100 ELS/KLS (Auteco, nov. 2026), fig. 6 «Clutch» (p. 21), versión AHO"
MAN = "Manual de usuario TVS Sport 100 ELS (Auteco, V3)"
quitar(d, "x5")
d.update(moto="tvs-sport100", catalogo="tvs-sport100", figura=6, intervalos="tvs_sport_100")
d["cabeza"].update(cinta="TallerYa · esquema piloto · lámina 6", titulo="Clutch · TVS Sport 100",
  aviso="Prototipo local. Dibujos propios. Es la figura 6 del catálogo, versión AHO (la vigente; las piezas sin «A» son de la versión anterior): solo el clutch; la tapa derecha del motor, con el brazo del clutch, va en la figura 5.")
d["visor"]["sub"] = "Lámina 6 · 15 números"
d["textos"].update(laminaAria="Dibujo del clutch de la TVS Sport 100 en el eje de la caja: campana, portadiscos, discos, placa de presión, resortes, presionador y el empujador que los separa. Cada número abre la ficha de su pieza.",
  introCuando="Lo que pide el manual de usuario de la Sport 100 y lo que conviene revisar en el taller.")
d["pie"] = "Dibujo propio de TallerYa a partir del catálogo de partes TVS Sport 100 ELS/KLS de Auteco (fig. 6). Prototipo local."
d["fuentes"] = {"seguro": [f"Números, nombres, códigos y cantidades de las 15 piezas: {CAT}.",
   "Medida de la balinera (12 × 28 × 8 mm) y del tornillo (M6 × 25): descripción del catálogo, fig. 6.",
   f"Aceite SAE 20W-50 (JASO MA2, API SL), 900 ml al cambiarlo, cada 5.000 km; discos del clutch: revisar cada 5.000 km desde la segunda revisión y cambiar si hace falta a los 20.000 km; juego libre de la palanca 10 - 15 mm: {MAN}, pp. 35, 38, 42 y 43."],
  "aproximado": ["Proporciones, vista y orden del dibujo: deducidos del plano del catálogo, en vista caballera con el eje de la caja hacia ti; el arte parte de otro clutch TallerYa del mismo tipo.",
   "Orden interno (placa de presión adentro, portadiscos y presionador afuera, buje dentro de la campana y arandelas detrás de ella): deducido del plano y de la práctica de taller.",
   "Torques, largo libre de los resortes y espesor de los discos: no están en el manual de usuario; van como «manual de servicio»."],
  "lista": ["Catálogo de partes TVS Sport 100 ELS/KLS, Auteco, nov. 2026 (manual_despiece/tvs-sport-100, solo local).", f"{MAN}, 15-ago-2025 (solo local)."]}
d["textoArmado"] = "El clutch va en la punta derecha del eje de la caja, bañado en aceite, detrás de la tapa derecha del motor. Toca un grupo para ver sus piezas."
p16 = next(p for p in d["piezas"] if p["id"] == "16"); p15 = copy.deepcopy(p16); p15.update(id="15", n="15")
p15["p"] = dict(p16["p"], r=15, ri=9, x=p16["p"]["x"] - 6, y=p16["p"]["y"] - 4); p15["anc"] = [p16["anc"][0] - 30, p16["anc"][1] + 22]; p15["et"] = [-26, 22]
d["piezas"].insert(d["piezas"].index(p16) + 1, p15); d["ordenChips"].insert(d["ordenChips"].index("16") + 1, "15"); d["refsFigura"].append("15")
for g in d["v2"]["grupos"]:
    if g["id"] == "campana": g["torn"] = [{"nombre": "Arandelas detrás de la campana", "corto": "Arandelas", "ids": ["15", "16"], "cant": 2}]
    if g["id"] == "mando": g.update(nombre="Empujador y balinera", corto="Empujador")
    if g["id"] == "resortes": g.update(nombre="Resortes y presionador")
    if g["id"] == "discos": g.update(nombre="Portadiscos, discos y placa de presión"); g["torn"][0].update(nombre="Tuerca y arandela del portadiscos")
d["sujeta"] = {"2A": ["4", "7A"], "5": ["8A"], "6": ["8A"], "8A": ["14A", "10A", "10", "12A"], "1": ["4"], "14A": ["16", "15"]}
G = [("[[8A|manzana]]", "[[8A|portadiscos]]"), ("la [[8A|portadiscos]]", "el [[8A|portadiscos]]"), ("La [[8A|portadiscos]]", "El [[8A|portadiscos]]"),
     ("[[4|placa elevadora]]", "[[4|presionador]]"), ("la [[4|presionador]]", "el [[4|presionador]]"), ("[[1|varilla]]", "[[1|empujador]]"), ("la [[1|empujador]]", "el [[1|empujador]]"),
     ("placa elevadora", "presionador"), ("la presionador", "el presionador"), ("La presionador", "El presionador"), ("CB 125F", "Sport 100"), ("Honda", "TVS"), ("[[13A|guía]]", "[[13A|buje]]")]
for k in ("pasos", "cadenas", "funciona", "fichas"): d[k] = reemplazar(d[k], G)
d["pasos"][0]["t"] = "<b>Cable, tapa y empujador.</b> Afloja el cable y suéltalo del brazo del clutch. Con el motor frío, drena el aceite y quita la tapa derecha (fig. 5). Saca el [[1|empujador]]. Al armar: empaque nuevo, 900 ml de 20W-50 y revisa el nivel."
d["pasos"][1]["t"] = "<b>Resortes y presionador.</b> Afloja los [[2A|tornillos]] en cruz, media vuelta cada uno, hasta soltar los [[7A|resortes]]. Saca el [[4|presionador]] con su [[3|balinera]]. Al armar: en cruz y parejo (torque: manual de servicio)."
d["pasos"][2]["t"] = "<b>Tuerca del portadiscos.</b> Traba el [[8A|portadiscos]] con una herramienta de sujeción y afloja la [[5|tuerca]]; saca la [[6|arandela]]. Al armar: arandela en su lugar y tuerca al torque del manual de servicio."
d["pasos"][3]["t"] = "<b>Portadiscos y discos.</b> Saca el [[8A|portadiscos]], los [[10A|discos de fricción]], los [[10|separadores]] y la [[12A|placa de presión]]. Van alternados: un separador entre cada par de discos de fricción. Al armar: discos remojados en aceite del motor."
d["pasos"][4]["t"] = "<b>Campana.</b> Saca la [[14A|campana]] con su [[13A|buje]] y, detrás, las arandelas [[15|de seguridad]] y [[16|del eje]]. Revisa las ventanas y los dientes: si las ventanas tienen escalones, los discos se traban."
d["pasos"][4]["m"].update({"16": [-320, -215], "15": [-358, -240]})
d["funciona"]["pasos"][1]["t"] = "<b>2 · Aprietas la palanca.</b> El cable gira el brazo del clutch en la tapa, el empujador empuja el presionador y la placa de presión se aleja: los discos se separan y el eje de la caja se queda quieto."
d["cadenas"][0]["p"][0][1] = "El cable queda tenso y el empujador sigue empujando el presionador."
d["cadenas"][1]["p"][0][1] = "Con aceite para carro (sin JASO MA) o muy viejo, los discos resbalan y se vitrifican."
cat_de(d, e, f"Nombre, código y cantidad: {CAT}.")
TALLER = "Cómo trabaja y cómo falla: práctica de taller en clutch de este tipo (resortes, presionador y empujador)."
for f in d["fichas"].values():
    for c in f.get("certeza", []):
        if c[1].startswith("Cómo trabaja"): c[1] = TALLER
ficha(d, "14A", nombre="Campana del clutch", que="La canasta con la corona dentada atrás (el catálogo la llama «manzana clutch»): la mueve el piñón del cigüeñal y en sus ventanas entran las orejas de los [[10A|discos de fricción]].")
ficha(d, "13A", nombre="Buje de la campana")
ficha(d, "8A", nombre="Portadiscos del clutch")
ficha(d, "10A", nombre="Discos de fricción", que="Los discos con forro y orejas por fuera. El catálogo los vende en juego («set discos x4»); van alternados con los [[10|separadores]].",
  porque="Gastados, o brillantes y duros (vitrificados), va nuevo el juego completo.",
  sirve="Al apretarse contra los [[10|separadores]] pasan la fuerza de la [[14A|campana]] al [[8A|portadiscos]].")
ficha(d, "10", nombre="Discos separadores", que="Los discos lisos de acero con estrías por dentro, entre los de fricción. El catálogo los vende en juego («set disco separador x3»).",
  sirve="Hacen de cara de apoyo para los discos de fricción y giran con el [[8A|portadiscos]].")
ficha(d, "12A", nombre="Placa de presión", que="La placa de adentro con torres: ahí roscan los [[2A|tornillos]] que comprimen los [[7A|resortes]].",
  sirve="Aprieta el paquete de discos contra el [[8A|portadiscos]] con la fuerza de los resortes.")
ficha(d, "4", nombre="Presionador del clutch", que="La placa de afuera con orejas: lleva la [[3|balinera]] en el centro y los [[2A|tornillos]] en las orejas.",
  sirve="Recibe el empuje del [[1|empujador]] y aleja la [[12A|placa de presión]] para soltar los discos.")
ficha(d, "1", nombre="Empujador del clutch", que="La pieza corta de acero (el catálogo la vende completa) que va entre el brazo del clutch, en la tapa, y la [[3|balinera]].",
  sirve="Pasa el movimiento del cable al [[4|presionador]].", porque="Si está recto y con la punta sana, se vuelve a poner.",
  cuando="Revísalo cada vez que quites la tapa derecha.", arrastra=["Empujador gastado → falta recorrido y el clutch arrastra."])
ficha(d, "7A", nombre="Resortes del clutch", que="Los resortes que van entre el [[4|presionador]] y el [[8A|portadiscos]]; por dentro de cada uno pasa una torre de la [[12A|placa de presión]].",
  porque="Si están más cortos que el límite del manual de servicio, van nuevos todos.")
ficha(d, "2A", nombre="Tornillos de los resortes", que="Los tornillos M6 × 25 que sujetan el [[4|presionador]] y comprimen los [[7A|resortes]].")
ficha(d, "5", nombre="Tuerca del portadiscos", que="La tuerca que sujeta el [[8A|portadiscos]] en el eje de la caja.", sirve="Impide que el portadiscos se salga del eje.",
  cuando="Revísala cada vez que saques el portadiscos.")
ficha(d, "6", nombre="Arandela de la tuerca", que="La arandela que va debajo de la [[5|tuerca]].", sirve="Reparte el apriete de la tuerca sobre el [[8A|portadiscos]].")
ficha(d, "3", nombre="Balinera del presionador", que="La balinera de 12 × 28 × 8 mm que va en el centro del [[4|presionador]].",
  sirve="Deja que el presionador gire con el clutch mientras el [[1|empujador]] lo empuja sin girar.")
ficha(d, "16", nombre="Arandela del eje", que="La arandela plana que va en el eje de la caja, detrás de la [[14A|campana]] (el catálogo la llama «arandela piñón»; posición del plano).",
  sirve="Hace de apoyo para que la campana no roce contra lo que tiene detrás.", arrastra=["Arandela gastada → la [[14A|campana]] queda con juego y roza."],
  sintomas=["Campana con juego hacia adentro y hacia afuera."])
ficha(d, "15", nombre="Arandela de seguridad", cat=e["fichas"]["15"]["cat"], codigo=e["fichas"]["15"]["codigo"],
  que="La arandela que va junto a la [[16|arandela del eje]], detrás de la [[14A|campana]] (posición del plano).",
  sirve="Fija la posición de la campana en el eje para que no se corra.", sintomas=["Ruido metálico en el clutch y campana con juego."],
  fallas=[["desgaste", "Se gasta o se deforma y deja juego."]], decision="cambia", porque="Si está deformada o marcada, va nueva; es barata.",
  dif="taller", cuando="Revísala cada vez que saques la campana.", arrastra=["Arandela deformada → la [[14A|campana]] se corre y roza."],
  conecta=["14A", "16"], certeza=[["ok", f"Nombre, código y cantidad: {CAT}."], ["ap", "Posición y función: deducidas del plano y de la práctica de taller."]], certezaDe={"que": "ap", "sirve": "ap"})
d["cuando"] = [dict(e["cuando"][0], que="Cambiar el aceite del motor (baña el clutch)", cuando="Cada <b>5.000 km</b> (el primero, a los 1.000 km). Aceite para moto <b>20W-50</b>, 900 ml (JASO MA2, API SL)."),
  {"que": "Revisar el juego libre de la palanca", "cuando": "<b>10 - 15 mm</b> en la punta de la palanca, con el motor frío; ajústalo con la tuerca del cable.", "fuente": f"{MAN}, p. 43. <span class=\"esq-s-ok\">Seguro</span>"},
  {"que": "Revisar los discos del clutch", "cuando": "En cada servicio; el cronograma los cambia si hace falta a los <b>20.000 km</b>.", "fuente": f"{MAN}, cronograma (p. 35). <span class=\"esq-s-ok\">Seguro</span>"}]
d["pendientes"] = ["Juegos de discos: en la versión AHO la tabla pide 4 y 4 (la anterior, 3 y 3), aunque los nombres digan «x3» y «x4»; si el paquete empieza por uno de fricción o por un separador: manual de servicio.",
  "Función exacta de la arandela de seguridad (15) y posición de las arandelas 15 y 16: del plano; confirmar con el manual de servicio.",
  "Torques de los tornillos de los resortes y de la tuerca del portadiscos, largo libre de los resortes y espesor mínimo de los discos: manual de servicio.",
  "La tapa derecha del motor (fig. 5) y el brazo del clutch quedan para otra lámina."]
d["fichas"]["14A"].setdefault("conecta", []); d["fichas"]["14A"]["conecta"] += [x for x in ["15"] if x not in d["fichas"]["14A"]["conecta"]]
for a, b in (("7A", "8A"), ("8A", "7A")):
    c = d["fichas"][a].setdefault("conecta", [])
    if b not in c: c.append(b)
guardar(L, d); final(L)
