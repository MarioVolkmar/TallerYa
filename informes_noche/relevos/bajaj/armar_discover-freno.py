import sys, copy; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "discover-freno"; d = cargar(L); e = esq(L)
CAT = "catálogo de partes Discover 125 UG (Auteco, 2020), fig. 34 «Caliper delantero» (p. 50)"
MAN = "Owner's Manual Discover 125 (versión india, no la colombiana)"
for r in ("x1", "x2", "x4", "x10", "x13", "x14a", "x14b", "x14"):
    quitar(d, r)
for k in ("x1", "x2", "x4", "x10", "x13", "x14"): d["fichas"].pop(k, None); d.get("nombres", {}).pop(k, None)
d["v2"]["grupos"] = [g for g in d["v2"]["grupos"] if g["id"] != "disco"]
d["contexto"] = [{"arte": "arteDisco", "alPrincipio": True}] + [c for c in d.get("contexto", []) if c.get("despuesDe") != "1"] + [{"arte": "arteBarra", "alFrente": True, "clase": "esq-ctx-barra"}]
d.update(moto="discover125", catalogo="discover125", figura=34, intervalos="auteco_bajaj_discover_125")
d["kits"] = {"1": ["2", "3", "4", "5", "6", "7", "8", "9", "11", "12"], "10": ["3", "4", "5", "8"]}
d["cabeza"].update(cinta="TallerYa · esquema piloto · fig. 34", titulo="Freno delantero · Discover 125",
  aviso="Prototipo local. Dibujos propios de TallerYa; números de la fig. 34 del catálogo de partes de la Discover 125 UG (2020, Colombia): cáliper flotante de un pistón. El disco va en la fig. 32 y la bomba con la manguera en la fig. 33.")
d["visor"]["sub"] = "Lámina 34 · 10 números"
d["textos"].update(laminaAria="Dibujo del freno delantero de la Discover 125: cáliper, soporte, pastillas, resorte, purgador y sellos del pistón. Cada número abre la ficha de su pieza.",
  introCuando="Lo que pide el plan de mantenimiento de TallerYa para la Discover 125, tomado del manual del propietario.")
d["textoArmado"] = "<b>Armado.</b> El [[12|cáliper]] abraza el borde del disco y su [[11|soporte]] se atornilla a la barra. Lo de adentro (pistón, pastillas, resorte) no se ve: elige «Transparente» bajo el dibujo o tócalo en la lista. Toca una pieza para abrir su ficha."
d["pie"] = "Dibujo propio de TallerYa a partir del catálogo de partes de la Discover 125 UG de Auteco (fig. 34). Prototipo local."
d["fuentes"] = {"seguro": [f"Números, nombres, códigos y cantidades: {CAT}. Contenido de los kits 9 (sello y guardapolvo del pistón) y 10 (aislante, guardapolvo, capuchón, pistón, purgador y resorte): recuadros del plano.",
   f"Líquido DOT 3 o DOT 4 de envase sellado, nivel sobre la marca MIN de la mirilla (p. 25); pastillas: cambiar a los 15.000 km; líquido: cambiar a los 30.000 km (cuadro de mantenimiento, pp. 30-31): {MAN}."],
  "aproximado": ["Dibujo propio de TallerYa, adaptado de otro cáliper flotante de un pistón del piloto: proporciones aproximadas.",
   "Que las pastillas se sostengan en el soporte con el resorte, sin pasador: deducido del plano (la fig. 34 no trae pasador ni grapas).",
   "Torques, espesor mínimo del disco y límite de las pastillas: no están en el manual del propietario («manual de servicio»)."],
  "lista": ["Catálogo de partes Discover 125 UG, Auteco, 2020 (manual_despiece/auteco-bajaj-discover-125, solo local).", f"{MAN} (manual_despiece/bajaj-discover-125, solo local)."]}
P = {p["id"]: p for p in d["piezas"]}
q5 = {"id": "5", "n": "5", "comun": "buje", "p": {"x": 470, "y": 228, "r": 5, "ri": 1.5, "largo": 6, "material": "plast"}, "anc": [488, 212], "et": [34, -20], "vis": "arm"}
d["piezas"].insert([p["id"] for p in d["piezas"]].index("4") + 1, q5)
d["ordenChips"].insert(d["ordenChips"].index("4") + 1, "5")
if "5" not in d["refsFigura"]: d["refsFigura"].append("5")
for g in d["v2"]["grupos"]:
    if g["id"] == "cáliper": g["piezas"] = ["12", "9a", "9b", "7", "8", "4", "5", "11"]; g["pasos"] = [0, 1, 4, 5, 6, 7]
    if g["id"] == "pastillas": g["piezas"] = ["6a", "6b", "3"]; g["pasos"] = [1, 2, 3]
d["v2"]["con3d"] = ["12", "11"]
d["sujeta"] = {"2": ["11", "12"], "12": ["6a", "6b"]}
pa = d["pasos"]
m1 = {k: v for k, v in pa[1]["m"].items() if not k.startswith("x")}
m6 = {k: v for k, v in pa[6]["m"].items() if not k.startswith("x")}
SEG = "Líquido DOT 3 o DOT 4 de envase sellado, purga hasta que la manigueta quede firme y <b>prueba el freno con la moto quieta antes de rodar</b>."
d["pasos"] = [
 dict(pa[0]),
 dict(pa[1], m=m1),
 {"t": "<b>Pastillas.</b> Salen deslizándolas fuera del [[11|soporte]]: aquí no hay pasador, las sostiene el soporte. Si la ranura casi desapareció, cambia el juego completo. Al armar: bombea la manigueta hasta que quede firme antes de rodar.", "m": dict(pa[4]["m"])},
 {"t": "<b>Resorte.</b> Saca el [[3|resorte]] de las pastillas; las mantiene firmes para que no traqueteen. Hasta aquí llega un cambio de pastillas normal. Al armar: tornillos del soporte al torque del manual de servicio.", "m": dict(pa[5]["m"])},
 dict(pa[6], m=m6),
 dict(pa[7]),
 {"t": "<b>Purgador.</b> Quita el [[5|capuchón]] y desenrosca el [[4|purgador]] con cuidado: es de acero y el cáliper es de aluminio, así que la rosca se daña fácil si aprietas de más.", "m": dict(pa[8]["m"], **{"5": [p + 14 for p in pa[8]["m"]["4"]]})},
 {"t": "<b>Pistón y sellos.</b> Saca el pistón con aire a poca presión por la entrada del líquido, con un trapo delante y nunca con los dedos delante. Saca los [[9|sellos]] con un palillo de plástico: van nuevos. Al armar: " + SEG, "m": dict(pa[10]["m"])},
]
G = [("Libero 125", "Discover 125"), ("Libero", "Discover"), ("YBR125ED", "Discover 125"), ("Yamaha", "la marca"), ("DOT 4", "DOT 3 o DOT 4"), ("re:\\[\\[x\\d+\\|([^\\]]+)\\]\\]", "\\1")]
for k in ("funciona", "cadenas", "fichas"): d[k] = reemplazar(d[k], G)
ficha(d, "12", nombre="Cáliper (cuerpo)", que="La «pinza» del freno: un cuerpo de aluminio con un cilindro adentro. Es flotante y de un solo pistón; el pistón viene en el kit ref. 10.",
      cuando="Límpialo y revísalo en cada cambio de pastillas. Los sellos se cambian siempre que lo abras y cuando cambies el líquido (30.000 km).")
ficha(d, "9", nombre="Sellos del pistón (juego)", que="Dos anillos de caucho: el sello del pistón (adentro) y el guardapolvo (afuera). El catálogo los vende juntos como kit de retenes.",
      cuando="Cámbialos siempre que abras el cáliper y junto con el líquido: a los 30.000 km o cada 2 años (aprox.), lo que llegue primero.",
      )
ficha(d, "7", arrastra=["Roto, entra agua: el pasador se oxida y el cáliper deja de flotar."])
ficha(d, "8", arrastra=["Si falta, el pasador se traba y la pastilla de afuera se gasta sola."])
ficha(d, "7", nombre="Guardapolvo del pasador", que="Un fuelle de caucho entre el cuerpo del [[12|cáliper]] y uno de los pasadores del [[11|soporte]].")
ficha(d, "8", nombre="Guardapolvo del segundo pasador", que="El fuelle de caucho del otro pasador deslizante del [[11|soporte]]; también viene en el kit ref. 10.")
ficha(d, "4", que="Un tornillo hueco en la parte alta del [[12|cáliper]], tapado con el [[5|capuchón]].", cuando="Se usa en cada cambio de líquido (30.000 km) y en cada purga. Al cerrarlo, no lo aprietes de más.")
ficha(d, "5", nombre="Capuchón del purgador", que="La tapita de caucho que cubre la punta del [[4|purgador]].", sirve="Que no entren agua ni mugre al purgador.",
      sintomas=["Falta y la punta del purgador está oxidada.", "El purgador no abre."], fallas=[["perdida", "Se cae al purgar y nadie la vuelve a poner."]], decision="cambia", porque="Es barata; sin ella el purgador se tapa y se oxida.", dif="facil",
      cuando="Mírala en cada cambio de pastillas.", certezaDe={"que": "ok", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap"})
ficha(d, "6", que="El juego trae dos pastillas: placas de acero con un bloque de fricción pegado y ranuras que avisan el desgaste.",
      cuando="Míralas en cada servicio; el manual las cambia a los 15.000 km, o antes si la ranura casi desapareció.")
ficha(d, "3", nombre="Resorte de las pastillas", que="Una lámina de acero doblada que hace de resorte sobre las [[6|pastillas]]; viene también en el kit ref. 10.")
ficha(d, "11", que="Una pieza fundida que se atornilla a la barra con dos [[2|tornillos]]. En sus dos pasadores se desliza el cuerpo del [[12|cáliper]] y en ella se apoyan las [[6|pastillas]].")
ficha(d, "liquido", nombre="Líquido de frenos DOT 3 o DOT 4", cuando="Revisa el nivel en la mirilla (sobre MIN) y cámbialo a los 30.000 km. No mezcles tipos y rellena solo de envase sellado.")
ficha(d, "manguera", cuando="Revísala en cada servicio (fig. 33): sin grietas, sin bombas y sin fugas en los pernos de unión.")
ficha(d, "rueda", que="El rin donde va atornillado el disco (fig. 32).")
cat_de(d, e, f"Nombre, código y cantidad: {CAT}.")
d["fichas"]["5"].setdefault("certeza", [])
for k, kit in (("1", "Caliper delantero completo, DG151089"), ("10", "Kit empaquetadura, DJ191023")):
    for r in d["kits"][k]: d["fichas"][r]["cat"] += f" · también en el kit ref. {k} ({kit})"
d["fichas"]["5"]["certeza"].append(["ap", "Función y fallas: práctica de taller."])
TALLER = "Cómo trabaja y cómo falla: práctica de taller en cálipers flotantes de un pistón."
for f in d["fichas"].values():
    for c in f.get("certeza", []):
        if any(w in c[1] for w in ("Libero", "Discover 125 (2010", "manual de taller", "Yamaha", "Crypton")): c[0] = "ap"; c[1] = TALLER
    for k in list(f):
        if isinstance(f[k], str) and ("manual de taller" in f[k] or "Crypton" in f[k]):
            f[k] = f[k].replace(" (manual de taller, p. 6-27)", "").replace("Crypton", "otro cáliper")
d["cadenas"] = reemplazar(d["cadenas"], [("cada 2 años", "a los 30.000 km")])
for c in d["cadenas"]:
    c["p"] = [[{"x1": "rueda", "x4": "12"}.get(x[0], x[0]), x[1].replace("La placa de acero raya el disco", "La placa de acero raya el disco (fig. 32)")] for x in c["p"]]
d["cuando"] = [dict(e["cuando"][0], que="Pastillas del freno delantero", cuando="Míralas en cada servicio (cada 5.000 km); cámbialas a los <b>15.000 km</b> o antes si la ranura casi desaparece."),
  dict(e["cuando"][1], que="Líquido de frenos", cuando="Nivel sobre <b>MIN</b> en cada servicio; cámbialo a los <b>30.000 km</b> (DOT 3 o DOT 4).")]
d["pendientes"] = ["Torques del soporte, del purgador y espesor mínimo de pastillas y disco: manual de servicio de la marca (no está en la carpeta).",
  "Contenido exacto del kit 10 (aislante y guardapolvo): por el recuadro del plano; confirmar cuál de los dos guardapolvos (7 u 8) trae."]
d["v2"].pop("deriva", None)
guardar(L, d)
final(L)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
for c in d["cadenas"]:
    for x in c["p"]:
        if x[1].startswith("El pistón salió de más"): x[1] = "Dentro del cáliper, el pistón sale de más y se le pega mugre."
        if x[1].startswith("El agua oxida el pistón"): x[1] = "El agua oxida por dentro el pistón del cáliper."
d["pasos"][7]["t"] = "<b>Pistón y sellos.</b> Saca el pistón con aire a poca presión, con un trapo delante y sin los dedos enfrente. Saca los [[9|sellos]] con un palillo de plástico: van nuevos. Al armar: DOT 3 o DOT 4 sellado, purga y <b>prueba el freno quieto</b>."
gs = d["v2"]["grupos"]; cal = next(g for g in gs if g["id"] == "cáliper"); pas = next(g for g in gs if g["id"] == "pastillas")
cal.update(nombre="Cáliper y pastillas", corto="Cáliper"); cal["piezas"] += pas["piezas"]; cal["pasos"] = sorted(set(cal["pasos"] + pas["pasos"]))
d["v2"]["grupos"] = [g for g in gs if g["id"] != "pastillas"]
guardar(L, d); final(L)
# revisora 1 (textos); falta en el dibujo: pistón y los dos pasadores de pastillas (ver relevo)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
pa = d["pasos"]
pa[0]["t"] = pa[0]["t"].replace("afloja los dos tornillos que sujetan el soporte a la barra.", "saca los dos tornillos que sujetan el soporte a la barra.")
pa[2]["t"] = "<b>Pastillas.</b> Quita los dos pasadores que las cruzan (vienen con el cáliper ref. 1) y saca las pastillas. Si la ranura casi desapareció, cambia el juego. Al armar: limpia y mete el pistón, y bombea la manigueta hasta que quede firme antes de rodar."
pur, pis = pa[6], pa[7]
pis["t"] = "<b>Pistón y sellos.</b> Con el purgador cerrado, saca el pistón con aire a poca presión por la entrada de la manguera, con un trapo delante y sin los dedos enfrente. Saca los [[9|sellos]] con un palillo de plástico: van nuevos."
pur["t"] = pur["t"] + " Al armar: DOT 3 o DOT 4 sellado, purga y <b>prueba el freno quieto</b>."
d["pasos"] = pa[:6] + [pis, pur]
for g in d["v2"]["grupos"]: g["pasos"] = sorted(set(g["pasos"]))
d["fuentes"]["aproximado"][1] = "Las pastillas van colgadas de dos pasadores que cruzan el cuerpo del cáliper: el plano de la fig. 34 los dibuja sin número (vienen con el cáliper completo, ref. 1). No hay grapas."
f = d["fichas"]
f["3"]["sirve"] = f["3"]["sirve"].replace("contra el pasador", "contra los dos pasadores")
f["liquido"]["cuando"] = "Revisa el nivel en la mirilla (sobre MIN); cámbialo a los 30.000 km o cada 2 años, lo que llegue primero (manual, p. 25). No mezcles tipos y rellena solo de envase sellado."
f["9"]["cuando"] = "Cámbialos siempre que abras el cáliper y junto con el líquido: a los 30.000 km o cada 2 años, lo que llegue primero (lo que pide el manual para el líquido, p. 25)."
for c in d["cadenas"]:
    for x in c["p"]:
        if x[1].startswith("Los empaques"): x[1] = "Los sellos, que conviene cambiar junto con el líquido, se endurecen y ya no regresan el pistón."
d["cuando"][1]["cuando"] = d["cuando"][1]["cuando"].replace("cámbialo a los <b>30.000 km</b> (DOT 3 o DOT 4).", "cámbialo a los <b>30.000 km o cada 2 años</b>, lo que llegue primero (DOT 3 o DOT 4).")
d["pendientes"] += ["Dibujo: falta el pistón (kit 10; artePiston está en el -arte.js) y los dos pasadores de pastillas sin número del plano, con su marca en los pasos de pastillas y del pistón.",
  "CBS: confirmar si el pedal trasero también aplica este freno; si sí, una línea en «Cómo funciona» paso 2."]
guardar(L, d); final(L)
# ronda 2: pistón (dibujado con el número del cuerpo; viene en el kit 10) y cabezas de los pasadores en arteCaliper
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d["contexto"] = [c for c in d["contexto"] if c.get("despuesDe") != "x1"]
if not any(p["id"] == "12p" for p in d["piezas"]):
    i = [p["id"] for p in d["piezas"]].index("9b") + 1
    d["piezas"].insert(i, {"id": "12p", "n": "12", "arte": "artePiston", "anc": [415.5, 336.6], "et": [-22, 76], "vis": "exp", "oculto": True})
pa = d["pasos"]
pa[1]["m"]["12p"] = [-30, -40]; pa[4]["m"]["12p"] = [-83, -122]; pa[6]["m"]["12p"] = [113, -2]
for g in d["v2"]["grupos"]:
    if "12p" not in g["piezas"]: g["piezas"].insert(g["piezas"].index("9b") + 1, "12p")
f = d["fichas"]
f["12"]["que"] = "La «pinza» del freno: un cuerpo de aluminio con un cilindro adentro. Es flotante y de un solo pistón; el pistón (en el despiece sale aparte con este mismo número) viene en el kit ref. 10, y los dos pasadores de las pastillas, con el cáliper completo ref. 1."
pa[2]["t"] = "<b>Pastillas.</b> Saca los dos pasadores que las cruzan (se ven por fuera del cuerpo; vienen con el cáliper ref. 1) y saca las pastillas. Si la ranura casi desapareció, cambia el juego. Al armar: mete el pistón y bombea hasta que la manigueta quede firme."
d["pendientes"] = [x for x in d["pendientes"] if not x.startswith("Dibujo: falta el pistón")]
guardar(L, d); final(L)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d["fichas"]["9"]["que"] = d["fichas"]["9"]["que"].replace("como kit de retenes", "como un solo juego")
guardar(L, d); final(L)
# la barra (contexto alFrente) necesita estar insertada: despuesDe una pieza que exista (la del remapeo apuntaba a x1)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d["contexto"] = [c for c in d["contexto"] if c.get("arte") != "arteBarra"] + [{"arte": "arteBarra", "despuesDe": "11", "alFrente": True, "clase": "esq-ctx-barra"}]
guardar(L, d); final(L)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d["pendientes"] = [x for x in d["pendientes"] if not x.startswith("Contenido exacto del kit 10")]  # revisora 3: comprobado en el recuadro
guardar(L, d); final(L)
