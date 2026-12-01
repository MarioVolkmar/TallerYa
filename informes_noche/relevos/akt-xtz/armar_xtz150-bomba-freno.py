import sys, json, copy, subprocess; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "xtz150-bomba-freno"; d = cargar(L); e = esq(L)
CIT = "Nombre, código y cantidad: catálogo Yamaha XTZ150 BBL1 (2019, Colombia), fig. 29 (p. 35)."
MP = "manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6"
# ---- arte ----
A = open(os.path.join(M, "datos", L + "-arte.remap.js"), encoding="utf8").read()
A = A.replace(">DOT 4</text>", "></text>").replace("Al cáliper (fig. 25)", "Al cáliper (fig. 26)")
A = re.sub(r"Crypton FI 115|Crypton", "XTZ 150", A)
A = "/* Arte de la fig. 29 de la XTZ 150 (BBL1), adaptado de otra lámina de bomba de freno: dibujos propios de TallerYa.\n" + A.split("\n", 1)[1]
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(A)
# ---- piezas nuevas ----
pz = d["piezas"]
i2 = next(i for i, p in enumerate(pz) if p["id"] == "2")
pz.insert(i2 + 1, {"id": "4", "n": "4", "comun": "buje", "p": {"x": 742, "y": 104, "r": 7, "ri": 3, "largo": 8}, "anc": [742, 104], "et": [-64, 40], "vis": "exp", "oculto": True})
pz.insert(i2 + 2, {"id": "5", "n": "5", "comun": "seguro", "p": {"x": 742, "y": 96, "r": 7}, "anc": [742, 96], "et": [-70, 10], "vis": "exp", "oculto": True})
i17 = next(i for i, p in enumerate(pz) if p["id"] == "17")
nuevos = [{"id": "21", "n": "21", "comun": "abrazadera", "p": {"x": 617, "y": 228, "r": 8, "giro": 0}, "anc": [617, 228], "et": [-56, -6], "vis": "arm"},
          {"id": "23", "n": "23", "comun": "tornillo", "p": {"x": 644, "y": 236, "cabeza": 6, "largo": 12, "d": 5}, "anc": [644, 236], "et": [52, -10], "vis": "exp"},
          {"id": "20", "n": "20", "comun": "abrazadera", "p": {"x": 611, "y": 345, "r": 8, "giro": 0}, "anc": [611, 345], "et": [-56, 0], "vis": "arm"},
          {"id": "22", "n": "22", "comun": "tornillo", "p": {"x": 632, "y": 345, "cabeza": 6, "largo": 12, "d": 5}, "anc": [632, 345], "et": [52, 6], "vis": "exp"}]
for k, p in enumerate(nuevos): pz.insert(i17 + k, p)  # antes de la manguera: su círculo no tapa el toque del tubo
d["contexto"] = [{"arte": "arteManubrio", "alPrincipio": True}]
d["kits"] = {"1": [str(i) for i in range(2, 17)]}
d["refsFigura"] = [str(i) for i in range(2, 24)]
d["ordenChips"] = [str(i) for i in range(2, 24)]
d["ocultas"] = sorted(set(d.get("ocultas", []) + ["4", "5"]), key=lambda x: int(x))
d["sujeta"].update({"5": ["4"], "23": ["21"], "22": ["20"], "21": ["17"], "20": ["17"]})
# ---- pasos ----
ps = d["pasos"]
ik = next(i for i, p in enumerate(ps) if p["t"].startswith("<b>Kit de adentro"))
ps.insert(ik + 1, {"t": "<b>Separador del depósito.</b> En el banco y con el depósito limpio: sacas el seguro con pinzas de punta y sale el separador del fondo. Míralo solo si hay mugre o un trozo de copa en el depósito.",
                   "m": {"5": [-40, -60], "4": [-80, -40]}})
im = next(i for i, p in enumerate(ps) if p["t"].startswith("<b>Manguera al cáliper"))
ps.insert(im, {"t": "<b>Soportes de la manguera.</b> Sueltas el perno del soporte de arriba y el tornillo del de abajo, y abres los dos soportes. Así la manguera queda libre para salir sin doblarla.",
               "m": {"23": [70, -10], "21": [-70, -10], "22": [70, 0], "20": [-70, 0]}})
for g in d["v2"]["grupos"]:
    if g["id"] == "bomba":
        g["piezas"] = ["2", "3", "4", "5", "6", "7", "8", "13"]
    if g["id"] == "manguera":
        g["piezas"] = ["17", "21", "20"]
        g["torn"].append({"nombre": "Perno y tornillo de los soportes", "corto": "Soportes", "ids": ["23", "22"], "cant": 2})
# índices de pasos por grupo: por las piezas que mueve cada paso
for g in d["v2"]["grupos"]:
    ids = set(g["piezas"]) | {x for t in g["torn"] for x in t["ids"]}
    g["pasos"] = [i for i, p in enumerate(ps) if ids & set(p.get("m", {}))]
d.update(moto="xtz150-bbl1", figura=29, catalogo="xtz150-bbl1", intervalos="yamaha_xtz_150")
cat_de(d, e, CIT)
for k in [str(i) for i in range(2, 17)]:
    f = d["fichas"].setdefault(k, {})
    if k in e["fichas"]: f.setdefault("cat", e["fichas"][k]["cat"])
    f["cat"] = f["cat"].split(" · también")[0] + " · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00)"
# quitar certezas de otra moto
for f in d["fichas"].values():
    if isinstance(f.get("certeza"), list): f["certeza"] = [c for c in f["certeza"] if not re.search(r"Crypton|NM-X", c[1])]
F = d["fichas"]
ficha(d, "7", nombre="Placa del diafragma", que="Una placa delgada entre la [[6|tapa]] y el [[8|diafragma]].")
ficha(d, "4", nombre="Separador del depósito",
      que="Una pieza pequeña que va en el fondo del depósito de la [[2|bomba]], sobre el paso hacia el cilindro. La retiene su [[5|seguro]].",
      sirve="Separa el depósito del cilindro: calma el líquido que regresa cuando sueltas la manigueta para que no salpique ni arrastre burbujas.",
      sintomas=["Con el depósito abierto, el líquido salta al bombear la manigueta.", "Hay trozos sueltos en el fondo del depósito."],
      fallas=[["desgaste", "Se tapa con mugre o con restos de líquido viejo."], ["maluso", "Se pierde o se daña al limpiar el depósito con herramientas."]],
      decision="cambia", porque="No se repara: si está roto o falta, va nuevo; si solo está sucio, se lava con líquido de frenos nuevo.", dif="taller",
      cuando="Míralo cuando abras la bomba para cambiar el [[3|kit de adentro]].", conecta=["2", "5"],
      arrastra=["Separador tapado → el líquido no vuelve bien al depósito → el freno puede quedar pegado."],
      certeza=[["ok", CIT], ["ap", "Función del separador: práctica de taller, por su lugar en el plano (no hay manual de servicio en texto)."]])
ficha(d, "5", nombre="Seguro del separador",
      que="El anillo de resorte que retiene el [[4|separador]] en el fondo del depósito.", sirve="No deja que el separador se suelte con el movimiento del líquido.",
      sintomas=["El separador está suelto en el depósito."], fallas=[["maluso", "Se deforma o se pierde al sacarlo sin pinzas."]],
      decision="cambia", porque="Si quedó flojo o abierto, va nuevo: es barato.", dif="taller", cuando="Míralo cuando saques el [[4|separador]].", conecta=["4", "2"],
      arrastra=["Seguro flojo → el separador se suelta dentro del depósito."],
      certeza=[["ok", CIT], ["ap", "Función del seguro: práctica de taller, por su lugar en el plano."]])
ficha(d, "21", nombre="Soporte de arriba de la manguera",
      que="La grapa que sujeta la [[17|manguera]] arriba, cerca de la dirección. Va con su [[23|perno]].",
      sirve="Guía la manguera para que no roce ni se doble al girar el manubrio.",
      sintomas=["La manguera roza el guardabarros o la dirección al girar.", "La manguera baila y suena en el destapado."],
      fallas=[["desgaste", "El caucho de la grapa se cuartea con el sol."], ["maluso", "Se rompe si se tira de la manguera sin abrirla."]],
      decision="cambia", porque="Si está rota o floja, va nueva: una manguera que roza termina rota.", dif="facil",
      cuando="Revísalo en cada servicio, girando el manubrio de lado a lado.", conecta=["17", "23"],
      arrastra=["Soporte roto → la manguera roza → se pela y puede reventar al frenar."],
      certeza=[["ok", CIT], ["ap", "Ubicación: por el plano; función: práctica de taller."]])
ficha(d, "20", nombre="Soporte de abajo de la manguera",
      que="La grapa que sujeta la [[17|manguera]] en el tramo de abajo, antes del cáliper. Va con su [[22|tornillo]].",
      sirve="Mantiene la manguera lejos de la llanta y del guardabarros cuando la suspensión trabaja.",
      sintomas=["La manguera toca la llanta o el guardabarros al hundir la suspensión."],
      fallas=[["desgaste", "Se cuartea o se afloja con la vibración."], ["maluso", "Se rompe si se tira de la manguera sin abrirla."]],
      decision="cambia", porque="Si está rota o floja, va nueva.", dif="facil",
      cuando="Revísalo en cada servicio, hundiendo la suspensión delantera.", conecta=["17", "22"],
      arrastra=["Soporte suelto → la manguera toca la llanta → se corta."],
      certeza=[["ok", CIT], ["ap", "Ubicación: por el plano; función: práctica de taller."]])
ficha(d, "23", nombre="Perno del soporte de arriba", que="El perno de brida que fija el [[21|soporte de arriba]] de la manguera.",
      sirve="Fija el soporte en su sitio.", decision="cambia", porque="Si está barrido, va nuevo. Al armar: firme, sin pasarse (torque del manual de servicio).", dif="facil",
      cuando="Revísalo cuando sueltes el soporte.", conecta=["21"], certeza=[["ok", CIT]])
ficha(d, "22", nombre="Tornillo del soporte de abajo", que="El tornillo de brida que fija el [[20|soporte de abajo]] de la manguera.",
      sirve="Fija el soporte en su sitio.", decision="cambia", porque="Si está barrido, va nuevo. Al armar: firme, sin pasarse (torque del manual de servicio).", dif="facil",
      cuando="Revísalo cuando sueltes el soporte.", conecta=["20"], certeza=[["ok", CIT]])
F["3"]["cuando"] = "Revísalo cada 2 años, cuando cambies el [[liquido|líquido]] (manual del propietario). Cámbialo si la manigueta se hunde o la bomba gotea."
F["3"]["que"] = "Las piezas de adentro de la [[2|bomba]]: pistón, copas de caucho, resorte, seguro y guardapolvo."
F["2"]["certeza"] = [["ok", CIT], ["ok", "Qué trae la bomba completa: piezas con punto debajo de «MASTER CYLINDER ASSY» en el catálogo (refs. 2 a 16)."], ["ap", "Cómo se raya y cómo se oxida: práctica de taller."]]
F["9"]["cuando"] = "Revísalos cada vez que abras el depósito. Al armar: suaves, con el torque del manual de servicio; la rosca es pequeña."
F["12"]["cuando"] = "Cámbiala cada vez que desarmes la manigueta: el anillo de nailon pierde agarre. Torque: manual de servicio."
F["13"]["corto"] = "Sostiene la bomba del freno firme en el manubrio. Es la media luna que la abraza por detrás."
F["13"]["sirve"] = "Fija la bomba al manubrio con sus dos [[14|tornillos]]. Si trae una marca de posición, va como estaba."
F["14"]["cuando"] = "Al armar: primero el de arriba y luego el de abajo, con el torque del manual de servicio; la abrazadera como estaba."
F["17"]["cuando"] = "Cámbiala cada 4 años. Revísala en cada servicio, girando el manubrio de lado a lado."
F["17"]["certeza"] = [["ok", CIT], ["ok", "Manguera cada 4 años: " + MP + "."]]
F["17"]["que"] = "La manguera de caucho reforzado que lleva el líquido de la bomba al cáliper delantero, a la izquierda. La guían dos [[21|soportes]]."
F["18"]["cuando"] = "Al armar: arandelas de cobre nuevas y el torque del manual de servicio."
F["19"]["certeza"] = [c for c in F["19"].get("certeza", [])] + [["ap", "Arandelas nuevas: práctica de taller (el cobre aplastado no vuelve a sellar)."]]
F["liquido"]["nombre"] = "Líquido de frenos"; d["nombres"]["liquido"] = "Líquido de frenos"
F["liquido"]["certeza"] = [["ok", "Cambio cada 2 años: " + MP + ", fila 9."], ["ap", "Tipo (DOT 3 o DOT 4): el que marca la tapa del depósito; el manual del propietario está escaneado."]]
d = reemplazar(d, [("Crypton FI 115 (BF24)", "XTZ150 (BBL1)"), ("Crypton FI 115", "XTZ 150"), ("figura 28", "figura 29"), ("fig. 28", "fig. 29"),
    ("(lámina del freno delantero, fig. 25)", "(lámina del freno delantero, fig. 26)"), ("fig. 25", "fig. 26"),
    ("El DOT 4 pasa de 2 años", "El líquido pasa de 2 años"), ("líquido de frenos DOT 4 nuevo", "líquido de frenos nuevo"), ("DOT 4", "del tipo de la tapa"),
    ("tornillos allen", "tornillos"), ("Su pistón es mucho más grande que el de la bomba", "Sus dos pistones suman mucha más área que el de la bomba"),
    ("el pistón del cáliper sale más", "los pistones del cáliper salen más")])
d = reemplazar(d, [("re:,? ?\\d+[,.]?\\d* N·m", " con el torque del manual de servicio"), ("re:la marca «UP» de la abrazadera hacia arriba, ?", "la abrazadera como estaba, ")])
for p in d["pasos"]:
    t = p["t"]
    if t.startswith("<b>Manigueta."): p["t"] = "<b>Manigueta.</b> Primero la tuerca de abajo, después el perno, y la manigueta sale hacia adelante. Al armar: grasa en el perno, tuerca autoblocante nueva y torque del manual de servicio."
    if t.startswith("<b>Unión de la manguera."): p["t"] = "<b>Unión de la manguera.</b> Con el depósito vacío y un trapo debajo, sueltas el perno hueco: salen el perno y sus dos arandelas de cobre. Tapa la punta de la manguera con una bolsa. Al armar: arandelas nuevas y torque del manual de servicio."
    if t.startswith("<b>Abrazadera y bomba."): p["t"] = "<b>Abrazadera y bomba.</b> Sueltas los dos tornillos de la abrazadera y la bomba sale del manubrio. Al montarla: la abrazadera como estaba, primero el tornillo de arriba y torque del manual de servicio."
    if t.startswith("<b>Manguera al cáliper."): p["t"] = "<b>Manguera al cáliper.</b> Sueltas la unión en el cáliper (lámina del freno delantero, fig. 26) y la manguera sale. Tapa las puntas para que no entre mugre. Al armar: arandelas nuevas, torque del manual de servicio y purgar."
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · XTZ 150 · fig. 29", "titulo": "Bomba del freno delantero · XTZ 150",
               "aviso": "Prototipo local. Dibujos propios; números de la fig. 29 del catálogo de partes XTZ150 (BBL1, 2019, Colombia). El cáliper, de dos pistones y a la izquierda, tiene su propia lámina; el freno trasero es de tambor."}
d["textos"]["laminaAria"] = "Dibujo de la bomba del freno delantero de la XTZ 150 en el manubrio derecho, con su manigueta, su interruptor y la manguera que baja al cáliper por dos soportes. Cada número abre la ficha de su pieza."
d["pie"] = "TallerYa · piloto de esquema · 30-nov-2026 · solo local"
d["cuando"] = [
    {"que": "Cambiar líquido de frenos", "cuando": "<b>Cada 2 años</b>. Aunque ruedes poco.", "tarea": "liquido-frenos", "plazo": "Cada 2 años", "detalle": "Aunque ruedes poco.",
     "fuente": "Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6, fila 9. <span class=\"esq-s-ok\">Seguro</span>"},
    {"que": "Cambiar la manguera del freno", "cuando": "<b>Cada 4 años</b>.", "plazo": "Cada 4 años",
     "fuente": "Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6 (tubo del freno). <span class=\"esq-s-ok\">Seguro</span>"}]
d["fuentes"] = {"seguro": ["Catálogo de partes Yamaha XTZ150 BBL1 (Colombia, 2019), fig. 29 «Cilindro maestro delantero» (p. 35): números, nombres, cantidades y códigos.",
                           "Líquido de frenos cada 2 años y manguera cada 4 años: " + MP + "."],
                "aproximado": ["Proporciones del dibujo: adaptadas de otra lámina de bomba de freno de TallerYa; no se midió una pieza real.",
                               "Función del separador y de los soportes: práctica de taller, por su lugar en el plano.",
                               "Torques: sin dato (no hay manual de servicio de la XTZ150 en texto)."],
                "lista": ["Catálogo de partes Yamaha XTZ150 BBL1 (Colombia, 2019), fig. 26 y fig. 29. Copia local.",
                          "Manual del propietario y garantía Yamaha XTZ150 (Incolmotos, rev. may-2025): cuadro de mantenimiento pp. 6-4 a 6-6. Copia local escaneada."]}
d["pendientes"] = ["Torques (pernos de unión, abrazadera, manigueta, tapa y soportes): manual de servicio Yamaha XTZ150.",
                   "Tipo de líquido (DOT 3 o DOT 4): confirmar en la tapa del depósito.",
                   "Cambio de manguera cada 4 años: sin tarea en garaje/intervalos/yamaha_xtz_150.json (solo en la nota de liquido-frenos)."]
d["v2"].pop("deriva", None)
for k in ("20", "21", "22", "23"): d["fichas"][k]["cat"] = e["fichas"][k]["cat"]; d["fichas"][k]["codigo"] = e["fichas"][k].get("codigo", "")
d["visor"]["sub"] = "Figura 29 · 22 números · visto desde el asiento"
d["funciona"]["pasos"][5]["t"] = "<b>6 · Las pastillas se gastan.</b> Con pastillas delgadas, los pistones del cáliper salen más y guardan más líquido del depósito: el nivel y el diafragma bajan juntos, sin dejar entrar aire. No rellenes hasta arriba con pastillas gastadas."
d = reemplazar(d, [("Yamaha XTZ150", "XTZ150"), ("manual de servicio Yamaha", "manual de servicio"), ("Yamaha ", "")])
# orden de la 1.ª revisora: lo de rutina (manigueta, interruptor) antes de abrir el circuito
for p in d["pasos"]:
    if p["t"].startswith("<b>Tapa del depósito"):
        p["t"] = p["t"].replace("Quitas carenado del manubrio, faro e instrumentos (otra lámina) y dejas el manubrio recto", "Dejas el manubrio recto, con el depósito nivelado").replace("tapa, soporte y diafragma", "tapa, placa y diafragma")
ORD = ["Manigueta", "Interruptor", "Tapa del depósito", "Unión de la manguera", "Abrazadera y bomba", "Kit de adentro", "Separador", "Soportes", "Manguera al cáliper"]
ps = d["pasos"]; ps.sort(key=lambda p: next(i for i, o in enumerate(ORD) if p["t"].startswith("<b>" + o)))
for g in d["v2"]["grupos"]:
    ids = set(g["piezas"]) | {x for t in g["torn"] for x in t["ids"]}
    g["pasos"] = [i for i, p in enumerate(ps) if ids & set(p.get("m", {}))]
d["fichas"]["23"]["fallas"] = [["maluso", "Se barre si se aprieta de más."], ["desgaste", "Se oxida y cuesta sacarlo sin barrer la rosca."]]
for k in ("9", "14", "16", "22", "23"): d["fichas"][k]["decision"] = "reutiliza"
ficha(d, "liquido", decision="cambia", porque="No se repara ni se rellena encima de líquido viejo: se cambia todo y se purga.", dif="taller",
      cuando="Cámbialo cada 2 años aunque ruedes poco (manual del propietario). Mira el nivel del depósito antes de salir.",
      sintomas=["La manigueta se siente blanda o llega cerca del puño.", "El líquido se ve oscuro en el depósito."],
      fallas=[["desgaste", "Chupa humedad del aire con el tiempo y hierve antes en una bajada larga."], ["maluso", "Se mezcla con otro tipo o se rellena con un frasco abierto hace meses."]],
      arrastra=["Líquido viejo → hierve al frenar mucho → la manigueta se va al fondo."], conecta=["2", "17"])
d["fichas"]["liquido"].setdefault("certezaDe", {})["cuando"] = "ok"
d["fichas"]["3"].setdefault("certezaDe", {})["cuando"] = "ap"
d["fuentes"]["seguro"].append("Cáliper de dos pistones: plano de la fig. 26 (dos pistones y cuatro retenes en el conjunto 4).")
guardar(L, d)
r = subprocess.run([PY, os.path.join(M, "plantillas_ficha.py"), os.path.join(M, "datos", L + ".json"), "--hermana", "crypton-bomba-freno", "--escribir"], capture_output=True, text=True, encoding="utf8", errors="replace")
print("plantillas:", (r.stdout + r.stderr).strip().splitlines()[-1:])
final(L)
