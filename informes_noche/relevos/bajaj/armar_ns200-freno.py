import sys; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "ns200-freno"; d = cargar(L); e = esq(L)
CAT = "catálogo de partes Pulsar NS 200 FI (Auteco, 2020), fig. 33 «Caliper delantero» (p. 37)"
MAN = "Owner's Manual Pulsar NS 200 BS VI (versión india, no la colombiana)"
for r in ("x2", "x8"): quitar(d, r)
for p in d["piezas"]:
    if p["id"] == "x11": p["id"] = "1s"; p["n"] = "1"
d["fichas"].pop("x11", None); d.get("nombres", {}).pop("x11", None)
d["ordenChips"] = [x for x in d["ordenChips"] if not x.startswith("x")]
d["refsFigura"] = [x for x in d.get("refsFigura", []) if not x.startswith("x")]
for p in d["pasos"]:
    if "x11" in p["m"]: p["m"]["1s"] = p["m"].pop("x11")
d["contexto"] = [dict(c, despuesDe="1s") if c.get("despuesDe") == "x11" else c for c in d["contexto"]]
d.update(moto="ns200", catalogo="ns200", figura=33, intervalos="auteco_bajaj_pulsar_ns_200")
d["kits"] = {"7": ["6", "3", "4"]}
d["sujeta"] = {"1": ["5a", "5b"]}
d["v2"]["con3d"] = ["1"]
# textos: figuras (disco aparte, bomba fig. 32, esta fig. 33)
G = [("rueda (fig. 32)", "rueda (otra figura)"), ("disco (fig. 32)", "disco (otra figura)"), ("(fig. 32)", "(otra figura)"),
     ("fig. 33", "fig. 32"), ("fig. 34", "fig. 33"), ("Discover 125", "Pulsar NS 200"), ("Discover", "Pulsar NS 200"), ("DOT 3 o DOT 4", "DOT 4"),
     ("kit ref. 10", "kit ref. 7"), ("cáliper ref. 1", "cáliper completo ref. 1"), ("los dos pasadores", "los pasadores"), ("dos pasadores", "pasadores"),
     ("re:\\[\\[x\\d+\\|([^\\]]+)\\]\\]", "\\1")]
for k in ("funciona", "cadenas", "fichas", "pasos", "textos", "cabeza", "visor"): d[k] = reemplazar(d[k], G)
d["cabeza"].update(cinta="TallerYa · esquema piloto · fig. 33", titulo="Freno delantero · Pulsar NS 200",
  aviso="Prototipo local. Dibujos propios de TallerYa; números de la fig. 33 del catálogo de partes de la Pulsar NS 200 FI (2020, Colombia): cáliper flotante, dibujado con un pistón como en el plano. El disco va en otra figura y la bomba con la manguera en la fig. 32.")
d["visor"]["sub"] = "Lámina 33 · 8 números"
d["textos"].update(laminaAria="Dibujo del freno delantero de la Pulsar NS 200: cáliper con su soporte, pastillas, resorte, purgador, guardapolvo y sellos del pistón. Cada número abre la ficha de su pieza.",
  introCuando="Lo que pide el plan de mantenimiento de TallerYa para la Pulsar NS 200, tomado del manual del propietario.")
d["textoArmado"] = "<b>Armado.</b> El [[1|cáliper]] abraza el borde del disco y su soporte se atornilla a la barra. Lo de adentro (pistón, pastillas, resorte) no se ve: elige «Transparente» bajo el dibujo o tócalo en la lista. Toca una pieza para abrir su ficha."
d["pie"] = "Dibujo propio de TallerYa a partir del catálogo de partes de la Pulsar NS 200 FI de Auteco (fig. 33). Prototipo local."
d["fuentes"] = {"seguro": [f"Números, nombres, códigos y cantidades: {CAT}. Contenido de los kits 6 (retenedor y sello del pistón) y 7 (lo del kit 6, capuchón, guardapolvo, aislante y pistón): recuadros del plano.",
   f"Líquido DOT 4, nivel siempre sobre la marca mínima (pp. 29 y 38 del PDF); pastillas: cambiar a los 15.000 km; líquido y sellos de la bomba y del cáliper: cambiar a los 30.000 km (cuadro de mantenimiento, pp. 42-45 del PDF): {MAN}."],
  "aproximado": ["Dibujo propio de TallerYa, adaptado de otro cáliper flotante del piloto: proporciones aproximadas; el disco de la moto es ondulado y aquí va redondo.",
   "El soporte y los pasadores de las pastillas no tienen número propio: vienen con el cáliper completo (ref. 1). En el dibujo llevan el número 1.",
   "Torques, espesor mínimo del disco y límite de las pastillas: no están en el manual del propietario («manual de servicio»)."],
  "lista": ["Catálogo de partes Pulsar NS 200 FI, Auteco, 2020 (manual_despiece/auteco-bajaj-pulsar-ns-200, solo local).", f"{MAN} (manual_despiece/auteco-bajaj-pulsar-ns-200, solo local)."]}
pa = d["pasos"]
p0 = dict(pa[1]); p0["t"] = "<b>Sacar el cáliper.</b> Con la moto firme en su soporte, saca los dos tornillos del soporte a la barra (no salen en esta figura) y desliza el cáliper fuera del disco. Para pastillas no sueltes la manguera: déjala colgando sin estirarla."
p4 = dict(pa[5]); p4["t"] = "<b>Guardapolvo del pasador del soporte.</b> Es un caucho que protege el pasador del agua y del polvo. Si está roto, el pasador se oxida y el cáliper deja de flotar."
p4["m"] = {k: v for k, v in p4["m"].items() if k == "4"}
d["pasos"] = [p0, pa[2], pa[3], pa[4], p4, pa[6], pa[7]]
d["pasos"][6]["t"] = d["pasos"][6]["t"].replace("DOT 4 sellado", "DOT 4 de envase sellado")
for p in d["pasos"]: p["m"] = {k: v for k, v in p["m"].items() if not k.startswith("x")}
for g in d["v2"]["grupos"]:
    g["piezas"] = [x if x != "x11" else "1s" for x in g["piezas"] if not x.startswith("x") or x == "x11"]
    g["pasos"] = list(range(len(d["pasos"]))); g["torn"] = []
f = d["fichas"]
ficha(d, "1", nombre="Cáliper (cuerpo y soporte)", que="La «pinza» del freno: un cuerpo de aluminio con el cilindro del pistón, que flota sobre su soporte. El catálogo lo vende completo (ref. 1, con soporte y pasadores); el pistón, que en el despiece sale aparte con este número, viene en el kit ref. 7.",
      cuando="Límpialo y revísalo en cada cambio de pastillas. Los sellos se cambian siempre que lo abras y con el líquido (30.000 km).")
ficha(d, "6", nombre="Sellos del pistón (kit de retenes)", que="El kit trae el sello del pistón (adentro, el que lo regresa) y el retenedor o guardapolvo del pistón (afuera), según el recuadro del plano. También vienen en el kit ref. 7.",
      cuando="Cámbialos siempre que abras el cáliper y con el líquido: el manual los cambia a los 30.000 km.")
ficha(d, "4", nombre="Guardapolvo del pasador", que="Un fuelle de caucho que protege el pasador deslizante del soporte, sobre el que flota el cuerpo del [[1|cáliper]]. También viene en el kit ref. 7.")
ficha(d, "5", que="El juego (una sola referencia) trae la pastilla de adentro y la de afuera: placas de acero con el material de fricción y una ranura que avisa el desgaste.",
      cuando="Míralas en cada servicio; el manual las cambia a los 15.000 km, o antes si la ranura casi desapareció.")
ficha(d, "8", que="Una lámina de acero doblada que hace de resorte sobre las [[5|pastillas]]; también viene en el kit ref. 7.")
ficha(d, "2", cuando="Se usa en cada cambio de líquido (30.000 km) y en cada purga. Al cerrarlo, no lo aprietes de más.")
ficha(d, "liquido", nombre="Líquido de frenos DOT 4", cuando="Revisa el nivel en cada servicio: siempre sobre la marca mínima. Cámbialo a los 30.000 km junto con los sellos de la bomba y del cáliper. No mezcles tipos y rellena solo de envase sellado.")
ficha(d, "barra", que="La barra donde va atornillado el soporte del [[1|cáliper]] (fig. 39).")
ficha(d, "manguera", que="La manguera que llega al [[1|cáliper]] con un perno hueco (de unión) y dos arandelas.", cuando="Revísala en cada servicio (fig. 32): sin grietas, sin bombas y sin fugas en el perno de unión.")
ficha(d, "rueda", que="El rin donde va atornillado el disco (otra figura).")
if f["4"].get("arrastra"): f["4"]["arrastra"] = ["Roto, entra agua: el pasador se oxida, el cáliper deja de flotar y la pastilla del pistón se gasta sola."]
cat_de(d, e, f"Nombre, código y cantidad: {CAT}.")
for r in d["kits"]["7"]: f[r]["cat"] += " · también en el kit ref. 7 (Kit empaquetadura caliper, JL131830)"
TALLER = "Cómo trabaja y cómo falla: práctica de taller en cálipers flotantes."
for fx in f.values():
    for c in fx.get("certeza", []):
        if any(w in c[1] for w in ("Discover", "Pulsar NS 200 (", "manual de taller", "Libero")) and not c[1].startswith("Nombre"): c[0] = "ap"; c[1] = TALLER
    if isinstance(fx.get("porque"), str): fx["porque"] = fx["porque"].replace("se cambia por tiempo, no por kilómetros", "se cambia también por tiempo, porque absorbe agua aunque la moto no ruede")
d["cuando"] = [dict(e["cuando"][0], que="Pastillas del freno delantero", cuando="Míralas en cada servicio; cámbialas a los <b>15.000 km</b> o antes si la ranura casi desaparece."),
  dict(e["cuando"][1], que="Líquido de frenos", cuando="Nivel sobre la marca mínima en cada servicio; cámbialo a los <b>30.000 km</b> con los sellos de la bomba y del cáliper (DOT 4).")]
d["pendientes"] = ["Torques del soporte y del purgador; espesor mínimo de pastillas y disco: manual de servicio (no está en la carpeta).",
  "Número de pistones del cáliper: el plano dibuja uno (kit 7: un pistón); confirmar con una foto de la moto.",
  "El plano pone un segundo «2» abajo, junto a las pastillas; la tabla trae un solo purgador: se tomó como el pasador de las pastillas, sin número propio."]
d["v2"].pop("deriva", None)
# restos del soporte y tornillos de la hermana
d["carcasas"] = [dict(c, id="1s") if c["id"] == "x11" else c for c in d.get("carcasas", []) if c["id"] != "x8"]
for c in d["cadenas"]:
    c["p"] = [[{"x11": "1", "x2": "1"}.get(x[0], x[0]), {"Quedan flojos.": "Los tornillos del soporte quedan flojos.", "El soporte se mueve y golpea al frenar.": "El cáliper entero se mueve y golpea al frenar."}.get(x[1], x[1].replace("El pasador del soporte se oxida y se tra", "Se oxida y se tra"))] for x in c["p"]]
for fx in f.values():
    if isinstance(fx.get("conecta"), list): fx["conecta"] = [x for x in fx["conecta"] if not (isinstance(x, list) and str(x[0]).startswith("x")) and not str(x).startswith("x")]
d["pasos"][4]["t"] = d["pasos"][4]["t"].replace("<b>Guardapolvo del pasador del soporte.</b> Es un caucho", "<b>Fuelle del pasador.</b> Es el [[4|caucho]]")
d["pasos"][1]["t"] = "<b>Pastillas.</b> Saca los pasadores que las cruzan (vienen con el cáliper completo ref. 1) y saca las pastillas. Si la ranura casi desapareció, cambia el juego. Al armar: mete el pistón y bombea hasta que la manigueta quede firme."
f["6"]["que"] = "El kit trae el sello del pistón (adentro, el que lo regresa) y el guardapolvo del pistón (afuera), según el recuadro del plano. También vienen en el kit ref. 7."
guardar(L, d); final(L)
# revisora 1 (3,3/3,4)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
f = d["fichas"]; pa = d["pasos"]
pa[5]["t"] = pa[5]["t"].replace("Con el purgador cerrado, saca el pistón", "Drena y suelta la manguera; con el purgador cerrado, saca el pistón")
pa[1]["t"] = pa[1]["t"].replace("Al armar: mete el pistón", "Al armar: limpia el pistón, mételo")
d = reemplazar(d, [("Barra derecha", "Barra izquierda"), ("barra derecha", "barra izquierda")])
f = d["fichas"]
for c in d["cuando"]:
    c["fuente"] = re.sub(r"Owner's Manual Bajaj Pulsar NS200", "Manual del propietario Pulsar NS 200", c["fuente"]).replace(", Bajaj Auto India,", " (versión india),").replace("Bajaj ", "").replace("consultado el 14-nov-2026", "consultado el 29-nov-2026").replace("esq-s-ap\">Aproximado", "esq-s-ok\">Seguro")
d["kits"] = {"7": ["6", "3", "4"]}
f["8"]["que"] = "Una lámina de acero doblada que hace de resorte sobre las [[5|pastillas]]. No viene en los kits: se pide aparte (ref. 8)."
f["8"]["cat"] = re.sub(r" · también en el kit ref\. 7[^·]*", "", f["8"]["cat"])
f["6"]["que"] = "El kit trae el sello del pistón (adentro, el que lo regresa), el guardapolvo del pistón (afuera), el capuchón del purgador, el guardapolvo del pasador y su aislante, según el recuadro del plano. El kit ref. 7 trae lo mismo más el pistón."
f["4"]["que"] = f["4"]["que"].replace("También viene en el kit ref. 7.", "También viene en los kits ref. 6 y 7.")
for r in ("3", "4"):
    if "kit ref. 6" not in f[r]["cat"]: f[r]["cat"] += " · también en el kit ref. 6 (Kit retenes caliper, JL131831)"
d["fuentes"]["seguro"][0] = d["fuentes"]["seguro"][0].replace("Contenido de los kits 6 (retenedor y sello del pistón) y 7 (lo del kit 6, capuchón, guardapolvo, aislante y pistón)", "Contenido de los kits 6 (retenedor, sello del pistón, capuchón, guardapolvo y aislante) y 7 (lo del kit 6 más el pistón)")
d["fuentes"]["aproximado"].append("El cáliper va en la barra izquierda (foto de la moto); el dibujo es el mismo de la otra lámina, sin espejar: la vista es esquemática.")
for k, a, b in (("barra", "Fig. 22 (horquilla delantera)", "Fig. 39 (suspensión delantera)"), ("manguera", "Fig. 29", "Fig. 32"), ("liquido", "Fig. 29", "Fig. 32"), ("rueda", "Fig. 25", "Fig. 31")):
    f[k]["cat"] = f[k].get("cat", "").replace(a, b)
f["rueda"]["que"] = "El rin donde va atornillado el disco (fig. 31)."
d = reemplazar(d, [("Líquido y empaques de más de 2 años", "Líquido y empaques viejos (más de 30.000 km)"), ("se cambia también por tiempo, porque absorbe agua aunque la moto no ruede", "absorbe agua aunque la moto no ruede: si lleva años sin cambio, cámbialo antes de los 30.000 km (aprox.)")])
guardar(L, d); final(L)
