import sys, copy; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "boxer-rueda-trasera"; d = cargar(L); e = esq(L)
CAT = "catálogo de partes Bajaj Boxer CT 100 (Auteco, 2017), fig. 28 «Campana trasera» (pp. 66-67), columna TEC (desde marzo de 2006)"
MAN = "Owner's Manual Bajaj CT 100 BS VI (Bajaj Auto India; versión india, no la colombiana)"
for r in ("x32", "x38", "x39", "x5", "x10", "x24", "x25", "x26", "x32a", "x32b", "x33", "x34", "x36", "x37", "x38a", "x39a", "x41", "x38b", "x39b", "23b"):
    quitar(d, r)
d["v2"]["grupos"] = [g for g in d["v2"]["grupos"] if g["id"] != "barra"]
# revisora 1: en el plano 9 es el collar del eje (lado de la tuerca) y 12 el tubo dentro de la campana; 27 es el eje roscado del porta sprocket y 25 el collar junto a la tuerca 8
SW = {"9": "12", "12": "9", "25": "27", "27": "25"}
def swap(o):
    if isinstance(o, dict): return {SW.get(k, k): swap(v) for k, v in o.items()}
    if isinstance(o, list): return [swap(v) for v in o]
    if isinstance(o, str): return SW.get(o, re.sub(r"\[\[(9|12|25|27)\|", lambda m: "[[" + SW[m.group(1)] + "|", o))
    return o
RM = d.pop("remapeo"); d = swap(d); RM["mapa"] = {k: SW.get(v, v) for k, v in RM["mapa"].items()}; d["remapeo"] = RM
d.update(moto="boxer-ct100", catalogo="boxer-ct100", figura=28, intervalos="auteco_bajaj_boxer_ct_100")
d["kits"] = {"1": ["28", "32"], "7": ["30", "31"]}
d["cabeza"].update(cinta="TallerYa · esquema piloto · fig. 28", titulo="Rueda trasera y arrastre · Bajaj Boxer CT 100",
  aviso="Prototipo local. Dibujos propios de TallerYa; números de la fig. 28 del catálogo de partes (columna TEC): campana con freno de tambor, porta sprocket aparte y kit de arrastre. Rin, radios y llanta van en su propia figura; tensores y basculante, en la fig. 23.")
d["visor"]["sub"] = "Lámina 28 · 31 números"
d["textos"].update(laminaAria="Dibujo de la rueda trasera de la Bajaj Boxer CT 100 desde el lado de la cadena: corona, cadena, porta sprocket con su buje y tuerca, campana, eje y, detrás, el freno de tambor. Cada número abre la ficha de su pieza.",
  introCuando="Lo que pide el manual del propietario de la CT 100 y lo que conviene revisar en la rueda trasera.")
d["textoArmado"] = "La rueda trasera vista desde el lado de la cadena. El porta sprocket va montado en su propio buje al basculante: la rueda sale sin tocar la cadena. El freno de tambor va del otro lado. Toca un grupo para ver sus piezas."
d["pie"] = "Dibujo propio de TallerYa a partir del catálogo de partes Bajaj Boxer CT 100 de Auteco (fig. 28). Prototipo local."
d["fuentes"] = {"seguro": [f"Números, nombres, códigos y cantidades: {CAT}. Las refs. 29, 30 y 31 se leyeron a mano de la tabla (p. 67).",
   "Corona de 44 dientes (ref. 32) y piñón de salida de 14 (fig. 6): descripción del catálogo.",
   f"Juego de la cadena 20 - 30 mm con las marcas de los tensores iguales (p. 25), juego del pedal del freno 25 - 30 mm (p. 16), presión trasera 28 psi (p. 6): {MAN}.",
   "Bandas: revisar en cada servicio y cambiar a los 15.000 km; cadena: lubricar cada 600 km (garaje/intervalos, unificado por TallerYa)."],
  "aproximado": ["Proporciones, vista y orden del dibujo: deducidos del plano del catálogo, desde el lado de la cadena; el arte parte de otra rueda trasera de tambor de TallerYa.",
   "Que el porta sprocket quede en el basculante al sacar la rueda: deducido del plano (buje y tuerca propios, refs. 25 y 8) y de la práctica de taller en la Boxer.",
   "Torques del eje, de la tuerca del buje y de la corona: no están en el manual del propietario; van como «manual de servicio»."],
  "lista": ["Catálogo de partes Bajaj Boxer CT 100, Auteco, 2017 (manual_despiece/auteco-bajaj-boxer-ct-100, solo local).", f"{MAN} (solo local)."]}
# piezas
P = {p["id"]: p for p in d["piezas"]}
P["11"]["p"] = {"x": 560, "y": 250, "r": 62, "radios": 0, "pestana": 6, "ri": 16}; P["11"]["anc"] = [616, 228]
P["25"]["p"].update(x=548, y=258, r=12, ri=7, largo=6); P["25"]["anc"] = [548, 258]
p23 = P["23a"]; p23["id"] = p23["n"] = "23"; p23["p"].update(x=548, y=262); p23["anc"] = [548, 262]
nuevas = []
for ep in e["piezas"]:
    if ep["id"] == "8": q = copy.deepcopy(ep); q["p"] = {"r": 11, "x": 553, "y": 254}; q["anc"] = [553, 254]; q["et"] = [-40, -30]; nuevas.append((q, "25"))
    if ep["id"] == "17": q = copy.deepcopy(ep); q.update(comun="seguro"); q["p"] = {"r": 7, "x": 600, "y": 214}; q["anc"] = [600, 214]; q["et"] = [30, -30]; nuevas.append((q, "15"))
q33 = {"id": "33", "n": "33", "comun": "placa", "p": {"x": 430, "y": 206, "contorno": [[-10, -5], [10, -5], [10, 5], [-10, 5]], "huecos": [[-6, 0, 2.5], [6, 0, 2.5]], "e": 2, "material": "acero"},
       "anc": [430, 206], "et": [0, -30], "vis": "exp"}
nuevas.append((q33, "28"))
for q, junto in nuevas:
    d["piezas"].insert([p["id"] for p in d["piezas"]].index(junto) + 1, q)
    d["ordenChips"].insert(d["ordenChips"].index(junto) + 1 if junto in d["ordenChips"] else len(d["ordenChips"]), q["id"])
    if q["id"] not in d["refsFigura"]: d["refsFigura"].append(q["id"])
for k in ("ordenChips", "refsFigura"): d[k] = ["23" if x == "23a" else x for x in d[k]]
P["13"]["p"]["copias"] = [[0, 26]]
# grupos
for g in d["v2"]["grupos"]:
    if g["id"] == "eje": g.update(nombre="Eje y collar", corto="Eje"); g["ids"] = ["20", "9"]; g["torn"] = [{"nombre": "Tuerca, arandela y chaveta del eje", "corto": "Tuerca del eje", "ids": ["22", "21", "23"], "cant": 3}]
    if g["id"] == "arrastre": g.update(nombre="Cadena, corona y porta sprocket"); g["ids"] = ["28", "33", "32", "26", "27", "25", "5", "29"]; g["torn"] = [{"nombre": "Tornillos, tuercas y platinas de la corona", "corto": "Tornillería de la corona", "ids": ["2", "4", "3"], "cant": 10}, {"nombre": "Tuerca del eje del porta sprocket", "corto": "Tuerca del porta sprocket", "ids": ["8"], "cant": 1}]
    if g["id"] == "freno": g["ids"] = ["16", "14", "13", "18", "24", "15", "17"]
    if g["id"] == "rueda": g.update(nombre="Campana, cauchos y rodamientos", corto="Campana"); g["ids"] = ["11", "10", "30", "31", "12"]
for g in d["v2"]["grupos"]:
    for t in g.get("torn", []): t["ids"] = ["23" if x == "23a" else x for x in t["ids"]]
d["v2"]["con3d"] = ["26", "11"]
d["sujeta"] = {"23": ["22"], "22": ["21", "20"], "20": ["9", "16", "11"], "6": ["19"], "19": ["18"], "18": ["24", "15"], "17": ["15"], "13": ["14"],
               "33": ["28"], "8": ["25", "26"], "26": ["27", "29", "5"], "27": ["5"], "29": ["5"], "4": ["3", "2"]}
# pasos
pa = d["pasos"]
m1 = pa[1]["m"]; m1.pop("23a", None)
nuevo = [
 {"t": "<b>Moto firme y varilla suelta.</b> Motor apagado, en neutro y en el gato central. Quita la tuerca de ajuste de la varilla del freno y pisa el pedal para sacarla de la [[18|leva]].", "m": {}},
 {"t": "<b>Eje y rueda.</b> Saca la [[23|chaveta]], la [[22|tuerca]] y la [[21|arandela]]; saca el [[20|eje]] y el [[9|collar]] del lado del plato. La rueda sale hacia atrás con el plato; la cadena se queda puesta. Al armar: chaveta nueva y tuerca al torque del manual de servicio.",
  "m": {"23": [-478, 250], "22": m1["22"], "21": m1["21"], "20": m1["20"], "9": m1["9"]}},
 dict(pa[3], t="<b>Freno de tambor.</b> Saca el [[16|plato]]; limpia el polvo con trapo húmedo, sin soplarlo. Quita las [[14|bandas]] y sus [[13|resortes]]. Marca [[18|leva]] y [[15|leva interna]] antes de aflojar [[6|tuerca]] y [[19|tornillo]] y sacar el [[17|seguro]]. Al armar: marcas alineadas."),
 {"t": "<b>Cadena y porta sprocket.</b> Afloja los tensores (fig. 23), abre la [[33|unión]] y saca la [[28|cadena]]. Quita la [[8|tuerca]] y el [[25|collar]]; saca el [[26|porta sprocket]] con su [[27|eje propio]] y la [[32|corona]]. Al armar: el gancho de la grapa de la unión mira hacia donde avanza la cadena.",
  "m": {"33": [-60, -90], "28": m1["28"], "8": [-290, 120], "25": [-250, 170], "26": pa[4]["m"]["26"], "32": pa[4]["m"]["32"]}},
 {"t": "<b>Corona.</b> Para cambiarla, endereza las [[3|platinas]] y quita en cruz las [[4|tuercas]] y los [[2|tornillos]]. Al armar: platinas nuevas dobladas sobre las tuercas, apriete en cruz; corona, piñón y cadena se cambian juntos.",
  "m": {k: pa[4]["m"][k] for k in ("3", "4", "2")}},
 dict(pa[5], t="<b>Rodamiento del porta sprocket.</b> Saca el [[27|eje del porta sprocket]] con prensa y el [[29|retén]]; bota el [[5|rodamiento]] desde el otro lado con botador. Al armar: rodamiento y retén nuevos, el rodamiento empujado por la pista de afuera y grasa en el labio."),
 {"t": "<b>Campana.</b> Saca los [[10|cauchos]]. Bota un [[30|rodamiento]], saca el [[12|buje de adentro]] y el [[31|otro]] con extractor. Al armar: rodamientos nuevos, empujados por la pista de afuera. Radios y llanta van en la lámina del rin.",
  "m": {"10": pa[4]["m"]["10"], "31": pa[6]["m"]["31"], "12": pa[6]["m"]["12"], "30": pa[6]["m"]["30"], "11": [0, 0]}},
]
nuevo[2]["m"] = dict(pa[3]["m"]); nuevo[2]["m"].pop("x10", None); nuevo[2]["m"]["17"] = [300, -120]
for i, p in enumerate(nuevo):
    for k in ("dif",):
        if k in pa[min(i, len(pa) - 1)]: p.setdefault(k, pa[min(i, len(pa) - 1)][k])
d["pasos"] = nuevo
# textos heredados
G = [("Crypton FI 115", "Boxer CT 100"), ("Crypton", "Boxer"), ("Yamaha", "Bajaj"), ("41 dientes", "44 dientes"), ("30–40 mm", "20–30 mm"), ("30 - 40 mm", "20 - 30 mm"),
     ("[[15|eje abrebandas]]", "[[15|leva interna]]"), ("eje abrebandas", "leva interna"), ("[[11|rin]]", "[[11|campana]]"), ("[[3|arandelas]]", "[[3|platinas]]"), ("el [[15|leva interna]]", "la [[15|leva interna]]"), ("del [[15|leva interna]]", "de la [[15|leva interna]]"), ("el leva interna", "la leva interna"), ("del leva interna", "de la leva interna"),
     ("del [[11|campana]]", "de la [[11|campana]]"), ("el [[11|campana]]", "la [[11|campana]]"), ("Entra agua si el O-ring está roto.", "El agua del lavado a presión lo oxida."), ("Se raja si la barra queda suelta.", "Se raja si se aprieta el eje con la pestaña del plato fuera de su tope en el basculante."),
     ("re:\\[\\[x\\d+\\|([^\\]]+)\\]\\]", "\\1")]
for k in ("funciona", "cadenas", "fichas"): d[k] = reemplazar(d[k], G)
F = d["funciona"]["pasos"]
F[1]["t"] = "<b>2 · Arrancas en primera.</b> El piñón de 14 dientes del motor jala la cadena por el tramo de arriba, que se tensa; la corona de 44 dientes gira unas tres veces más despacio y con más fuerza. Los cauchos se aprietan y suavizan el tirón."
F[2]["t"] = "<b>3 · Andando con buen juego.</b> Con 20–30 mm de juego y las marcas de los dos tensores iguales, la cadena entra derecha en la corona y se gasta poco."
F[4]["t"] = "<b>5 · Ajustas con los tensores.</b> Moto apagada, en neutro: aflojas la tuerca del eje y la del porta sprocket y giras igual los tensores hasta 20–30 mm y marcas iguales. Aprietas las dos (torque: manual de servicio), chaveta nueva y pedal a 25–30 mm."
d["cadenas"][0]["p"][0][1] = "Seca, la cadena se estira y su juego pasa de 30 mm."
d["cadenas"][2] = {"t": "Bandas sin revisar", "titulo": d["cadenas"][2].get("titulo", "Bandas sin revisar"),
  "p": [["14", "Las bandas se gastan y nadie mira el indicador."], ["18", "La leva gira de más y el pedal baja casi hasta el fondo."], ["11", "El metal de la banda raya el tambor de la campana."], ["16", "Frenas menos y toca cambiar bandas y campana."]]}
if "titulo" in d["cadenas"][2] and "t" not in d["cadenas"][1]: d["cadenas"][2].pop("t")
# cuando
d["cuando"] = [e["cuando"][1],
  {"que": "Revisar el juego de la cadena", "cuando": "Cada vez que la lubricas: <b>20–30 mm</b>, con las marcas de los dos tensores iguales.", "fuente": f"Juego: {MAN}, p. 25; frecuencia: práctica de taller. <span class=\"esq-s-ok\">Seguro</span>"},
  dict(e["cuando"][0], que="Bandas del freno trasero", cuando="Revísalas en cada servicio (indicador y juego del pedal <b>25–30 mm</b>); cámbialas a los <b>15.000 km</b>."),
  {"que": "Presión de la llanta trasera", "cuando": "Cada semana, en frío: <b>28 psi</b> (2 kgf/cm²).", "fuente": f"{MAN}, p. 6 (especificaciones). <span class=\"esq-s-ok\">Seguro</span>"}]
ficha(d, "11", nombre="Campana trasera", que="El cubo de la rueda: por dentro es el tambor del freno, por fuera lleva las pestañas de los radios y del lado de la cadena los asientos de los [[10|cauchos]].",
      sirve="Une la rueda con el freno y con el [[26|porta sprocket]].", sintomas=["Ruido de raspado al frenar.", "La rueda vibra o los radios se aflojan."],
      fallas=[["desgaste", "El tambor se raya o se ovala con bandas gastadas."], ["golpe", "Las pestañas de los radios se rajan."]], decision="repara",
      porque="Se le cambian rodamientos y cauchos; con el tambor fuera de medida o rajada, va nueva.", dif="taller")
ficha(d, "14", que="Las bandas con forro que se abren adentro del tambor de la [[11|campana]] (el catálogo las vende como un juego).")
ficha(d, "15", nombre="Leva interna del freno", que="El eje que atraviesa el [[16|plato]]: adentro tiene una leva plana que separa las [[14|bandas]]; afuera lleva la [[18|leva]] y el [[24|indicador]].")
ficha(d, "18", nombre="Leva del freno", que="El brazo en la punta de la [[15|leva interna]], donde llega la varilla del pedal.")
ficha(d, "17", nombre="Seguro de la leva interna", que="El anillo de seguro que mantiene la [[15|leva interna]] en su sitio en el [[16|plato]].", sirve="Que la leva no se salga ni juegue de lado.",
      sintomas=["La leva tiene juego de lado.", "El indicador se mueve solo."], fallas=[["desgaste", "Pierde tensión si se abre de más al sacarlo."]], decision="cambia", porque="Es barato y se deforma al sacarlo.", dif="facil",
      cuando="Cámbialo cada vez que desarmes el plato.")
ficha(d, "26", nombre="Porta sprocket", que="La pieza que lleva la [[32|corona]] atornillada y entra en la [[11|campana]] sobre los [[10|cauchos]]. Gira en su propio [[27|eje corto]], que se aprieta al basculante con la [[8|tuerca]].",
      porque="Se le cambian rodamiento y retén; rajado o con los asientos de los cauchos comidos, va nuevo.", conecta=["32", "10", "5", "27", "8"])
ficha(d, "27", nombre="Eje del porta sprocket", que="El eje corto, hueco y roscado del [[26|porta sprocket]]: gira adentro del [[5|rodamiento]], se aprieta al basculante con la [[8|tuerca]] y por dentro pasa el [[20|eje]]. Por eso la rueda sale sin quitar la cadena.",
      sirve="Sostiene el porta sprocket y la corona en el basculante cuando la rueda sale.", sintomas=["La corona bambolea.", "Ruido de rodamiento del lado de la cadena."], fallas=[["desgaste", "Se marca donde gira el rodamiento."], ["rosca", "La rosca se daña si se aprieta de más la tuerca."]],
      decision="repara", porque="Se limpia y se reusa; con la rosca o el asiento dañados, va nuevo.", dif="taller", cuando="Míralo cada vez que cambies el rodamiento del porta sprocket.", arrastra=["Con juego, el porta sprocket se ladea y la cadena se come la corona."])
ficha(d, "25", nombre="Collar del porta sprocket", que="El collar con pestaña entre el [[29|retén]] del porta sprocket y el basculante; por él pasa el [[27|eje del porta sprocket]] y la [[8|tuerca]] lo aprieta.",
      sirve="Centra el porta sprocket en el basculante.", sintomas=["La corona queda corrida.", "El retén se gasta de un lado."], fallas=[["desgaste", "Se marca donde roza el retén."]], decision="cambia", porque="Si está marcado, el retén nuevo bota grasa.", dif="medio",
      cuando="Míralo cada vez que saques el porta sprocket.", arrastra=["Si falta, la corona queda corrida y la cadena se cruza."])
ficha(d, "8", nombre="Tuerca del porta sprocket", que="La tuerca que aprieta el [[27|eje]] del porta sprocket al basculante, del lado de la cadena.", sirve="Sostiene el [[26|porta sprocket]] y la corona en su sitio cuando la rueda sale.",
      sintomas=["La corona bambolea.", "Golpe de lado al acelerar."], fallas=[["flojo", "Floja, el porta sprocket se ladea y la cadena se sale."]], decision="repara", porque="Se reaprieta; con la rosca dañada, va nueva.", dif="medio",
      cuando="Revisa que esté apretada cada vez que ajustes la cadena.")
ficha(d, "32", nombre="Corona", que="El sprocket de 44 dientes atornillado al [[26|porta sprocket]].")
ficha(d, "3", nombre="Platinas de la corona", que="Las dos platinas de seguro que se doblan sobre las [[4|tuercas]] de la [[32|corona]], una por cada par.")
ficha(d, "2", que="Los cuatro tornillos que pasan por la [[32|corona]] y el [[26|porta sprocket]].")
ficha(d, "20", que="La varilla de acero que atraviesa el basculante, el [[9|collar]], la [[11|campana]] y el [[16|plato del freno]].")
ficha(d, "22", que="La tuerca que cierra el [[20|eje]] trasero; la frena la [[23|chaveta]].", cuando="Apriétala (torque: manual de servicio) y chaveta nueva cada vez que ajustes la cadena; ese día afloja y aprieta también la [[8|tuerca del porta sprocket]].")
ficha(d, "23", nombre="Chaveta del eje", que="El pasador partido que atraviesa la punta del [[20|eje]] por encima de la [[22|tuerca]].", sirve="Que la tuerca del eje no se afloje con la vibración.",
      sintomas=["Falta la chaveta o está partida."], fallas=[["fatiga", "Reusada, se parte al doblarla."]], decision="cambia", porque="Va nueva cada vez que sacas el eje.", dif="facil", cuando="Nueva cada vez que sacas la rueda.")
ficha(d, "9", nombre="Collar del eje", que="El collar del [[20|eje]] entre el [[16|plato]] y el basculante, del lado de la [[22|tuerca]].")
ficha(d, "28", nombre="Cadena", que="La cadena que une el piñón del motor con la [[32|corona]] (en la TEC, 114 eslabones; el catálogo trae también otras marcas de 120).")
ficha(d, "33", nombre="Unión de la cadena", que="El eslabón desarmable que cierra la [[28|cadena]]: dos pasadores con una placa y una grapa de gancho.", sirve="Permite abrir la cadena sin cortarla.",
      sintomas=["La cadena suena con un clic por vuelta.", "Falta la grapa."], fallas=[["montaje", "Con la grapa al revés, se engancha y se sale."]], decision="cambia", porque="Va nueva con cada cadena y si la grapa se abrió.", dif="medio",
      cuando="Mírala cada vez que lubriques la cadena.")
ficha(d, "10", que="Los cuatro tacos de caucho que van entre la [[11|campana]] y el [[26|porta sprocket]].")
ficha(d, "12", nombre="Buje de la campana", que="El tubo que va adentro de la [[11|campana]], entre los rodamientos [[30|del freno]] y [[31|de la cadena]], por donde pasa el [[20|eje]].")
for k in ("30", "31"):
    ficha(d, k, que=d["fichas"][k]["que"].replace("del cubo", "de la campana").replace(", debajo del [[26|porta sprocket]]", ""))
cat_de(d, e, f"Nombre, código y cantidad: {CAT}.")
for k in ("28", "32"): d["fichas"][k]["cat"] += " · también en el kit ref. 1 (Kit sprocket y cadena, 36DU4017)"
for k in ("30", "31"): d["fichas"][k]["cat"] += " · también en el kit ref. 7 (Kit balineras campana trasera, 36DU1506)"
for k in ("8", "17", "33"): d["fichas"][k]["certezaDe"] = {"que": "ok", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap"}
for g in d["v2"]["grupos"]:
    g["piezas"] = g.pop("ids", g["piezas"]); g["pasos"] = {"eje": [1], "freno": [2], "arrastre": [3, 4, 5], "rueda": [6]}[g["id"]]
for c in d["cadenas"]:
    c["p"] = [["20", x[1].replace("Corres los tensores", "Corres el eje con los tensores").replace("Corres uno de los tensores más que el otro", "Corres un lado del eje más que el otro")] if x[0] == "x32" else x for x in c["p"]]
ficha(d, "14", cuando="Míralas en cada servicio por el indicador; cámbialas a los 15.000 km o antes si el indicador pasa la marca (forro mínimo: manual de servicio).")
ficha(d, "19", cuando="Apriétalo (torque: manual de servicio), con la leva en su marca, cada vez que cambies las bandas.", arrastra=["Flojo, la leva patina en las estrías y el freno pierde recorrido."])
d["fichas"]["28"] = reemplazar(d["fichas"]["28"], [("40 mm", "30 mm")])
TALLER = "Cómo trabaja y cómo falla: práctica de taller en ruedas traseras de tambor con porta sprocket y cauchos."
for f in d["fichas"].values():
    f.setdefault("certeza", [])
    for c in f["certeza"]:
        if "Crypton" in c[1] or "Yamaha" in c[1] or "manual de taller" in c[1]: c[1] = TALLER; c[0] = "ap"
d["pendientes"] = ["Códigos de las refs. 29, 30 y 31: leídos por el orden de la tabla (p. 67), sin confirmar.",
  "Torques del eje, de la tuerca del buje del porta sprocket y de la corona: manual de servicio Bajaj (no está en la carpeta).",
  "Tensores y anclaje del plato al basculante: fig. 23 (aún sin lámina)."]
d.pop("hermana", None); d["hermana"] = "crypton-rueda-trasera"
d["v2"].pop("deriva", None)
guardar(L, d)
final(L)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d["fichas"] = reemplazar(d["fichas"], [("[[24|indicador]]", "[[24|indicador de desgaste]]")])
guardar(L, d); final(L)
# revisora 2 (menores)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
f = d["fichas"]
f["31"]["fallas"][0][1] = "El agua del lavado a presión lo oxida."
f["16"]["sirve"] = "Sostiene las bandas; su pestaña, encajada en el tope del basculante, no lo deja girar con la rueda."
f["23"]["arrastra"] = ["Sin chaveta → la tuerca se afloja, el eje corre y la rueda queda cruzada."]
f["5"]["sirve"] = "Deja girar el porta sprocket sobre su [[27|eje corto]] con la rueda."
f["9"]["conecta"] = ["20", "16", "22"]; f["25"]["conecta"] = ["27", "29", "8", "26"]
f["9"]["fallas"][0][1] = "Se olvida al montar la rueda o se pone del lado de la cadena."
f["9"]["arrastra"] = ["Sin collar → la rueda queda corrida y la cadena se cruza."]
d = reemplazar(d, [("dla leva", "de la leva"), ("golpea la caja de la cadena", "golpea el guardacadena")])
guardar(L, d); final(L)
