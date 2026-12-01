import sys, copy, re; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "victory-freno"; d = cargar(L); e = esq(L)
CAT = "catálogo de partes Victory One MP 2026 (Auteco), fig. 30 «Bomba de freno - cáliper delantero» (p. 36)"
MAN = "Manual de garantía y mantenimiento Victory ONE MP (Auteco, sep. 2025)"
quitar(d, "cbs")
d["v2"]["grupos"] = [g for g in d["v2"]["grupos"] if g["id"] != "cable"]
d["pasos"] = d["pasos"][1:]
d.update(moto="victory-one", catalogo="victory-one", figura=30, intervalos="victory_one", hermana="nkd-freno")
d["kits"] = {"1": ["6", "8", "7"]}
d["refsFigura"] = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
d["ordenChips"] = ["6", "9", "10", "8", "7", "4", "3", "5", "2"]
d["cabeza"].update(cinta="TallerYa · esquema piloto · lámina 30", titulo="Freno delantero · Victory One MP",
  aviso="Prototipo local. Dibujos propios. Figura 30 del catálogo: bomba, manguera y cáliper del freno de disco. El disco y la guaya que llega del pedal van en otras figuras.")
d["visor"]["sub"] = "Lámina 30 · 10 números"
d["textos"].update(laminaAria="Dibujo del freno delantero de la Victory One MP. Cada número abre la ficha de su pieza.",
  introCuando="Lo que pide el manual de la Victory One MP y lo que conviene revisar en el taller.")
d["pie"] = "Dibujos propios de TallerYa a partir del catálogo de partes Victory One MP 2026 (fig. 30). Datos sin fuente marcados como aproximados."
d["textoArmado"] = "El freno delantero armado: la bomba con la manigueta y el interruptor en el manubrio, la manguera y el cáliper en la barra."
d = reemplazar(d, [("catálogo de partes AKT NKD 125 2025, fig. F-5 «Sistema freno delantero» (p. 18)", CAT),
    ("catálogo AKT NKD 125 2025, fig. F-5 (p. 18)", CAT), ("manual de servicio AKT", "manual de servicio Auteco"),
    ("freno de la AKT NKD 125 de TallerYa", "freno de otra moto de TallerYa"), ("AKT NKD 125", "Victory One MP"), ("la NKD", "la Victory One"), ("re:\bNKD\b", "Victory One"), ("fig. F-6", "otra figura"), ("F-6", "otra figura")])

# --- piezas: tornillos del cáliper (5), pasadores (4) y tapones (3) ---
P = {p["id"]: p for p in d["piezas"]}
P["5a"].update(p={"x": 512, "y": 300, "cabeza": 9, "brida": 11, "largo": 26, "d": 8}, anc=[512, 300], et=[46, -10], vis="arm")
P["5b"].update(p={"x": 470, "y": 455, "cabeza": 9, "brida": 11, "largo": 26, "d": 8}, anc=[470, 455], et=[50, 16], vis="arm")
d["piezas"] += [
  {"id": "4a", "n": "4", "comun": "pasador", "p": {"x": 436, "y": 287, "r": 6, "largo": 34}, "anc": [436, 287], "et": [-30, -46], "vis": "exp", "oculto": True},
  {"id": "4b", "n": "4", "comun": "pasador", "p": {"x": 398, "y": 428, "r": 6, "largo": 34}, "anc": [398, 428], "et": [-56, 40], "vis": "exp", "oculto": True},
  {"id": "3a", "n": "3", "comun": "reten", "p": {"x": 446, "y": 290, "r": 8, "ri": 3, "ancho": 6}, "anc": [446, 290], "et": [10, -56], "vis": "exp", "oculto": True},
  {"id": "3b", "n": "3", "comun": "reten", "p": {"x": 408, "y": 431, "r": 8, "ri": 3, "ancho": 6}, "anc": [408, 431], "et": [-20, 62], "vis": "exp", "oculto": True}]
d["sujeta"] = {"5a": ["7"], "5b": ["7"], "3a": ["4a"], "3b": ["4b"], "4a": ["2a", "2b"], "4b": ["2a", "2b"]}
d["v2"]["grupos"] = [
  {"id": "mando", "nombre": "Bomba, manigueta e interruptor", "corto": "Bomba", "piezas": ["6", "9", "10"], "torn": [], "pasos": [3, 4, 5]},
  {"id": "manguera", "nombre": "Manguera", "piezas": ["8"], "torn": [], "pasos": [2]},
  {"id": "caliper", "nombre": "Cáliper, pasadores y pastillas", "corto": "Cáliper", "piezas": ["7", "4a", "4b", "3a", "3b", "2a", "2b"],
   "torn": [{"nombre": "Tornillos del cáliper", "corto": "Tornillos", "ids": ["5a", "5b"], "cant": 2}], "pasos": [0, 1]}]
d["v2"]["con3d"] = ["4"]
def paso(t, m): return {"t": t, "m": m}
d["pasos"] = [
  paso("<b>Cáliper.</b> Saca los dos [[5|tornillos del cáliper]] que lo sujetan a la barra y sácalo del disco con la manguera puesta: déjalo colgando sin estirarla. No aprietes la manigueta con el cáliper fuera: sacarías el pistón.",
       {"5a": [90, -30], "5b": [90, 20], "7": [-150, 40], "2a": [-150, 40], "2b": [-150, 40], "4a": [-150, 40], "4b": [-150, 40], "3a": [-150, 40], "3b": [-150, 40]}),
  paso("<b>Pastillas.</b> Quita los [[3|tapones]] y saca los [[4|pasadores]]: el cuerpo se separa y salen las dos [[2|pastillas]]. Van siempre por pares; limpia el pistón antes de empujarlo. Al armar: grasa de frenos en los pasadores, nunca en las pastillas.",
       {"3a": [-150, -40], "3b": [-190, 100], "4a": [-170, -10], "4b": [-220, 70], "2a": [-80, 150], "2b": [40, 165]}),
  paso("<b>Manguera.</b> Solo si la cambias. Trapo sobre la pintura y saca el líquido del depósito con una jeringa. Afloja las uniones de las dos puntas y saca sus arandelas de cobre (van nuevas). Sácala de sus guías sin doblarla.",
       {"8": [-40, 60]}),
  paso("<b>Interruptor del freno.</b> Desconecta sus cables y sácalo de debajo de la manigueta.", {"10": [20, 80]}),
  paso("<b>Manigueta.</b> Saca el perno del pivote y la manigueta. Al armar: grasa en el pivote y que regrese sola.", {"9": [70, -60]}),
  paso("<b>Bomba.</b> Afloja la abrazadera y saca la bomba. Al armar: depósito nivelado, líquido DOT 3 o DOT 4 nuevo, purgar y probar los frenos con la moto quieta antes de rodar.", {"6": [-20, -70]})]

# --- fichas nuevas o cambiadas ---
CERT = [["ok", "Nombre, código y cantidad: " + CAT + "."]]
ficha(d, "5", nombre="Tornillos del cáliper", que="Los dos tornillos con brida que sujetan el [[7|cáliper]] a la barra derecha de la suspensión.",
  sirve="Aguantan todo el esfuerzo de frenado: el cáliper quiere girar con el disco y ellos lo detienen.",
  sintomas=["Golpeteo o ruido metálico al frenar.", "El cáliper se mueve con la mano."],
  fallas=[["maluso", "Dejarlos flojos o sin el apriete del manual: el cáliper se mueve y puede soltarse."], ["desgaste", "Rosca dañada por apretar y soltar muchas veces."]],
  decision="reutiliza", porque="Se reutilizan si la rosca y la brida están sanas. Al armar: limpios y con el apriete del manual de servicio Auteco (aquí no hay dato); si traían fijador de rosca, ponlo nuevo.",
  dif="facil", cuando="Revísalos cada vez que saques el cáliper o cambies las pastillas.",
  arrastra=["Tornillo flojo → el cáliper vibra y se tuerce → las pastillas frenan solo de un lado."], conecta=["7"],
  certeza=CERT + [["ok", "Medida 8 × 25 mm: descripción del catálogo."], ["ap", "Función y apriete: práctica de taller."]],
  certezaDe={"que": "ok", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap"})
ficha(d, "4", nombre="Pasadores del cáliper", que="Dos pines de acero sobre los que se desliza el cuerpo del [[7|cáliper]].",
  sirve="Dejan que el cáliper flote: al frenar se corre y prensa el disco con las dos [[2|pastillas]].",
  sintomas=["El freno queda pegado o suelta despacio.", "Las pastillas se gastan disparejas o chillan."],
  fallas=[["desgaste", "Se oxidan o se rayan y las pastillas dejan de deslizar."], ["maluso", "Sin grasa de frenos, o con grasa común que se seca."]],
  decision="reutiliza", porque="Se reutilizan si están lisos y rectos: límpialos y ponles grasa de frenos (nunca grasa común). Con óxido picado, escalón o torcidos, van nuevos.",
  dif="facil", cuando="Revísalos y engrásalos en cada cambio de pastillas.",
  arrastra=["Pasador oxidado → el cáliper no desliza → frena solo la pastilla del pistón y se gasta dispareja."], conecta=["2", "3", "7"],
  certeza=CERT + [["ap", "El catálogo solo dice «PIN»: que sean los pasadores deslizantes es por el plano (dos, cada uno con su tapón, en el cuerpo del cáliper) y por práctica de taller."]],
  certezaDe={"que": "ap", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap"})
ficha(d, "3", nombre="Tapones de los pasadores", que="Dos tapones que cubren la cabeza de los [[4|pasadores]] en el cuerpo del [[7|cáliper]].",
  sirve="No dejan entrar agua ni barro a los pasadores, que si se oxidan traban las pastillas.",
  sintomas=["Pasadores con óxido o barro al desarmar.", "Falta un tapón a la vista."],
  fallas=[["desgaste", "Se endurecen o se pierden al desarmar."]],
  decision="reutiliza", porque="Se reutilizan si no están rotos ni flojos; si se perdió uno, ponlo nuevo: sin él, el pasador se oxida.",
  dif="facil", cuando="Revísalos en cada cambio de pastillas.",
  arrastra=["Tapón perdido → entra agua → el [[4|pasador]] se oxida → el freno queda pegado."], conecta=["4", "7"],
  certeza=CERT + [["ap", "Función: por el plano y práctica de taller; el catálogo solo dice «TAPÓN»."]],
  certezaDe={"que": "ap", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap"})

# --- «Cuándo», cadenas y fuentes ---
iv = json.load(open(r"C:\dev\TallerYa\garaje\intervalos\victory_one.json", encoding="utf8"))["tareas"]
d["cuando"] = [
  {"que": "Pastillas: revisar el desgaste", "cuando": "Cada <b>5.000 km</b>; cámbialas cuando desaparezca la ranura indicadora de desgaste.", "tarea": "pastillas-del", "fuente": MAN + ", tabla p. 41; indicador en el manual del propietario p. 33."},
  {"que": "Líquido de frenos: cambiar", "cuando": "Cada <b>20.000 km</b>; solo DOT 3 o DOT 4, sin mezclar marcas.", "tarea": "liquido-frenos", "fuente": MAN + ", tabla p. 42; tipo de líquido en el manual del propietario p. 34."},
  {"que": "Disco: revisar el espesor", "cuando": "En cada cambio de pastillas; con menos de <b>3 mm</b> va nuevo.", "fuente": "Manual del propietario Victory One MP, p. 34."},
  {"que": "Manguera del freno: revisar", "cuando": "En cada servicio: grietas, abultamientos o humedad en las uniones.", "fuente": "Práctica de taller. <span class=\"esq-s-ap\">Práctica de taller</span>"}]
d["cadenas"] = [c for c in d["cadenas"] if "CBS" not in c["t"]]
for c in d["cadenas"]:
    if c["t"].startswith("Arandelas"):
        c["p"][0] = ["8", "Las arandelas de cobre de las uniones de la manguera se reutilizan: la unión queda sin sellar."]
        c["p"][1] = ["8", "Sale líquido por la punta de la manguera y entra aire."]
    if c["t"].startswith("Líquido de más"): c["t"] = "Líquido sin cambiar"
d["cadenas"].append({"t": "Pasadores sin grasa", "p": [["3", "Se pierde un tapón y entra agua."], ["4", "El pasador se oxida y la pastilla ya no desliza."], ["2", "La pastilla queda rozando y se gasta sola."], ["disco", "El disco se recalienta y la moto se siente frenada."]]})
d["fuentes"] = {"seguro": ["Números, nombres, códigos y cantidades: " + CAT + ".", "Plazos de pastillas y líquido: " + MAN + ", tabla pp. 41-42.", "Líquido DOT 3 o DOT 4, indicador de las pastillas y disco de 3 mm mínimo: manual del propietario Victory One MP, pp. 33-34."],
  "aproximado": ["Vista desde el lado derecho: bomba arriba en el manubrio y cáliper abajo en la barra; proporciones a ojo.", "Bomba, cáliper y pastillas adaptados de otra lámina de freno de TallerYa (bomba de manubrio y cáliper flotante).", "Contenido del kit ref. 1: por el plano (la llave abarca bomba, manguera y cáliper).", "Pasadores (4) y tapones (3): el catálogo solo dice «PIN» y «TAPÓN»; su función es por el plano.", "Orden del desarme, fallas y síntomas: práctica de taller."],
  "lista": ["Catálogo de partes Victory One MP 2026 (local).", "Manual del propietario Victory One MP (local).", MAN + "."]}
d["pendientes"] = ["Torques de los tornillos del cáliper y de las uniones de la manguera: sin dato; confirmar con el manual de servicio Auteco.",
  "Contenido exacto del kit ref. 1 y si trae la manigueta y el interruptor: confirmar con Auteco.",
  "Función exacta de los pines 4 y tapones 3 (pasadores deslizantes, por el plano): confirmar con la pieza.",
  "La guaya del freno combinado que llega del pedal va en otra figura; su ajuste (manual del propietario p. 35) no se dibuja aquí.",
  "Sin 3D propio para bomba y cáliper (solo el pasador, de la biblioteca)."]
cat_de(d, e, "Nombre, código y cantidad: " + CAT + ".")
for r in ("6", "7", "8"): d["fichas"][r]["cat"] += " · también en el kit ref. 1 (freno delantero completo, XGE56010A0B03)"
OK = ' <span class="esq-s-ok">Seguro</span>'
for c in d["cuando"][:3]: c["fuente"] += OK
f6 = d["fichas"]["6"]
f6["que"] = f6["que"].replace(" Esta trae abajo una palanca para el [[cbs|cable]] del pedal.", "")
f6["porque"] = f6["porque"].replace("Pide la de freno combinado: la normal no trae la palanca del cable.", "Pídela con el código del catálogo: hay bombas parecidas que no calzan.")
f6["certeza"] = [c for c in f6["certeza"] if "CBS" not in c[1]]
d["funciona"]["pasos"][4]["t"] = d["funciona"]["pasos"][4]["t"].replace("Si los pasadores están oxidados, frena una sola pastilla.", "Con los pasadores oxidados, frena solo la del pistón.")
d["fichas"]["7"]["fallas"][2][1] = d["fichas"]["7"]["fallas"][2][1].replace("trabaja una sola pastilla", "trabaja solo la pastilla del pistón")
d["remapeo"]["mapa"].pop("9", None)
for c in d["cadenas"]:
    for e_ in c["p"]: e_[1] = e_[1].replace("Una pastilla queda rozando y se gasta sola.", "Las pastillas quedan rozando y se gastan solas.")
# revisión 1: restos del remapeo y lado
for r in ("6", "8"): d["fichas"][r]["conecta"] = [x for x in d["fichas"][r]["conecta"] if x != "5"]
d["fichas"]["2"]["certeza"] = [c for c in d["fichas"]["2"]["certeza"] if "1 mm" not in c[1]]
d["fichas"]["5"]["certeza"].append(["ok", "Lado derecho: el disco y la mordaza salen en la vista derecha del manual del propietario (p. 18)."])
d["fuentes"]["seguro"].append("Cáliper en el lado derecho: vista derecha del manual del propietario Victory One MP (p. 18).")
d["fuentes"]["aproximado"][0] = "Vista desde el lado derecho (bomba arriba en el manubrio, cáliper abajo en la barra); proporciones a ojo."
d["fichas"]["liquido"].setdefault("certezaDe", {})["cuando"] = "ok"
d["fichas"]["liquido"].setdefault("certeza", []).append(["ok", "Cambio cada 20.000 km o 2 años y solo DOT 3 o DOT 4: manual del propietario Victory One MP, p. 34."])
guardar(L, d); final(L)
