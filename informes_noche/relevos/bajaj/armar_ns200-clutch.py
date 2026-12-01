import sys, math; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "ns200-clutch"; d = cargar(L); e = esq(L)
CAT = "catálogo de partes Pulsar NS 200 FI (Auteco, 2020), fig. 17 «Clutch» (p. 20)"
MAN = "Owner's Manual Pulsar NS 200 BS VI (versión india, no la colombiana)"
X = ["x1", "x11", "x8", "x9", "x18", "x19", "x20"]
for r in X: quitar(d, r)
d["v2"]["grupos"] = [g for g in d["v2"]["grupos"] if g["id"] != "mando"]
d.update(moto="ns200", catalogo="ns200", figura=17, intervalos="auteco_bajaj_pulsar_ns_200")
d["kits"] = {"1": ["3", "4", "5", "6", "6A", "7", "8", "9", "10", "11"]}
# cuatro resortes y cuatro tornillos (la hermana tenía tres), en los huecos de la placa 10 (centro 447,344.5; radio 32)
P = {p["id"]: p for p in d["piezas"]}
for k in ("9", "11"):
    P[k]["p"]["copias"] = [[-32, 32], [-64, 0], [-32, -32]]
cont = []
for i in range(72):
    t = math.radians(i * 5); r = 24 + 20 * max(0.0, math.cos(2 * t)) ** 6
    cont.append([round(r * math.cos(t), 1), round(r * math.sin(t), 1)])
P["10"]["p"]["contorno"] = cont
# piñón primario (15): en el cigüeñal, abajo a la izquierda, engranado con la corona de la campana
q15 = next((p for p in e["piezas"] if p["id"] == "15"), None)
if q15 and "15" not in P:
    q15 = copy.deepcopy(q15); q15["p"].update(x=345, y=440); q15["anc"] = [345, 440]; q15["et"] = [-52, 8]; q15["vis"] = "arm"
    d["piezas"].append(q15)
d["ordenChips"] = [x for x in d["ordenChips"] if not x.startswith("x")] + (["15"] if "15" not in d["ordenChips"] else [])
if "15" not in d["refsFigura"]: d["refsFigura"].append("15")
d["sujeta"] = {"11": ["10", "9"], "13": ["8"], "12": ["8"], "8": ["3"]}
pa = d["pasos"]
p0 = dict(pa[1]); p0["m"] = {k: v for k, v in pa[1]["m"].items()}
p0["t"] = "<b>Tapa y resortes.</b> Motor frío: drena el aceite y quita la tapa del clutch (otra figura). Afloja los cuatro [[11|tornillos]] en cruz, media vuelta cada uno, y saca los [[9|resortes]] y la [[10|placa]] con su [[14|balinera]]. Al armar: en cruz y parejo."
p2 = dict(pa[3]); p2["m"] = {k: v for k, v in pa[3]["m"].items() if not k.startswith("x")}
p2["t"] = "<b>Manzana y discos.</b> Saca la [[8|manzana]], los [[6|discos de fricción]] (en las puntas van los dos del [[6A|otro tipo]]), los [[7|separadores]] y la [[5|placa de presión]]. Fotografía el orden. Al armar: discos remojados en aceite del motor."
p3 = dict(pa[4]); p3["m"] = {k: v for k, v in pa[4]["m"].items() if not k.startswith("x")}
p3["t"] = "<b>Campana.</b> Saca la [[3|campana]] con su [[2|buje]] y la [[4|arandela]]. Revisa las ventanas y los dientes de la corona: si las ventanas tienen escalones, los discos se traban."
p4 = {"t": "<b>Piñón primario.</b> Va en el cigüeñal y mueve la corona de la campana. Para sacarlo hay que trabar el cigüeñal: trabajo de taller. Se cambia junto con la corona: el catálogo los vende como kit (ref. 3).", "m": {"15": [-120, 90]}}
d["pasos"] = [p0, pa[2], p2, p3, p4]
gs = d["v2"]["grupos"]
for g in gs:
    if g["id"] == "resortes": g["piezas"] = ["10", "9", "14"]; g["nombre"] = "Resortes, placa y balinera"; g["pasos"] = [0]; g["torn"][0]["cant"] = 4
    if g["id"] == "discos": g["piezas"] = ["8", "6", "6A", "7", "5"]; g["pasos"] = [1, 2]
    if g["id"] == "campana": g["piezas"] = ["3", "2"]; g["torn"] = [{"nombre": "Arandela de la corona", "corto": "Arandela", "ids": ["4"], "cant": 1}]; g["pasos"] = [3]
if not any(g["id"] == "pinon" for g in gs):
    gs.append({"id": "pinon", "nombre": "Piñón primario (cigüeñal)", "corto": "Piñón", "piezas": ["15"], "torn": [], "pasos": [4], "marca": [345, 470]})
d["v2"]["con3d"] = ["3", "5"]
G = [("Apache RTR 160 4V", "Pulsar NS 200"), ("Apache", "Pulsar NS 200"), ("TVS", "la marca"), ("re:\\[\\[x\\d+\\|([^\\]]+)\\]\\]", "\\1"),
     ("los tres", "los cuatro"), ("Los tres", "Los cuatro"), ("tres torres", "cuatro torres"), ("tres orejas", "cuatro orejas")]
for k in ("funciona", "cadenas", "fichas", "textos"): d[k] = reemplazar(d[k], G)
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · fig. 17", "titulo": "Clutch · Pulsar NS 200",
  "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 17 del catálogo de partes de la Pulsar NS 200 FI (2020, Colombia). La tapa del clutch y la varilla que lo empuja van en otras figuras."}
d["visor"]["sub"] = "Lámina 17 · 16 números"
d["textos"]["laminaAria"] = "Dibujo del clutch de la Pulsar NS 200: campana con su corona, placa de presión, discos, manzana, cuatro resortes con su placa y el piñón primario del cigüeñal. Cada número abre la ficha de su pieza."
d["textos"]["introCuando"] = "Lo que pide el plan de mantenimiento de TallerYa para la Pulsar NS 200, tomado del manual del propietario."
d["textoArmado"] = "El clutch va en la punta derecha del eje de la caja, bañado en aceite, detrás de la tapa derecha del motor; el [[15|piñón primario]] del cigüeñal mueve su corona. Toca un grupo para ver sus piezas."
d["pie"] = "Dibujo propio de TallerYa a partir del catálogo de partes de la Pulsar NS 200 FI de Auteco (fig. 17). Prototipo local."
d["fuentes"] = {"seguro": [f"Números, nombres, códigos y cantidades: {CAT}. Hay dos versiones del clutch completo y del kit corona-piñón (sin y con buje bimetálico); se dibuja una sola.",
   f"Aceite SAE 20W-50 JASO MA2, API SN (alterno 10W-50 sintético): {MAN}, p. 31 del PDF; ajuste del juego libre del cable en cada servicio: cuadro de mantenimiento (p. 44 del PDF)."],
  "aproximado": ["Dibujo propio de TallerYa, adaptado de otro clutch del piloto con la misma disposición (placa de presión adentro, manzana afuera y resortes con su placa): proporciones aproximadas.",
   "Contenido del clutch completo (ref. 1): por el recuadro del plano y las fotos de las dos versiones.",
   "Cambio de aceite a los 5.000 km con aceite corriente: el manual indio da 10.000 km solo con el aceite de su garantía.",
   "Torques, juego de la palanca, espesor de los discos y largo de los resortes: manual de servicio."],
  "lista": ["Catálogo de partes Pulsar NS 200 FI, Auteco, 2020 (manual_despiece/auteco-bajaj-pulsar-ns-200, solo local).", f"{MAN} (misma carpeta, solo local)."]}
f = d["fichas"]
ficha(d, "1", nombre="Clutch completo", ctx=False) if "1" in f else None
ficha(d, "3", nombre="Campana con corona", que="La canasta donde entran las orejas de los [[6|discos de fricción]], con la corona dentada atrás. El catálogo la vende en kit con el [[15|piñón primario]] (ref. 3) y también viene en el clutch completo (ref. 1).")
ficha(d, "5", que="La placa de adentro, con cuatro torres que pasan por la [[8|manzana]] y por dentro de los [[9|resortes]]; en ellas enroscan los [[11|tornillos]].",
      sirve="Aprieta los discos contra la manzana con la fuerza de los resortes; al apretar la palanca se aleja y los suelta.",
      fallas=[["calor", "Se azula y se tuerce cuando el clutch patina mucho."], ["desgaste", "La cara que toca los discos se marca o queda dispareja."]])
ficha(d, "6", que="Los discos con forro y orejas por fuera. Van cuatro de este tipo y, en las dos puntas, los del [[6A|otro tipo]].",
      porque="Gastados, o brillantes y duros (vitrificados), van nuevos: el juego completo de los dos tipos.")
ficha(d, "6", cuando="Revísalos cuando el clutch patine con el juego libre bien ajustado; espesor mínimo: manual de servicio.")
ficha(d, "6A", que="El otro tipo de disco de fricción (código distinto); van dos, uno en cada punta del paquete, como los dibuja el plano.")
ficha(d, "8", que="El cubo con estrías por fuera y por dentro: por fuera engranan los [[7|separadores]] y por dentro el eje de la caja.")
ficha(d, "9", que="Los cuatro resortes que van entre la [[10|placa de los resortes]] y la [[8|manzana]]; por dentro de cada uno pasa una torre de la [[5|placa de presión]].",
      porque="Si están más cortos que el límite del manual de servicio, van nuevos los cuatro.")
ficha(d, "10", que="La placa de afuera con cuatro orejas: lleva la [[14|balinera]] en el centro y los cuatro [[11|tornillos]].",
      sirve="Recibe el empuje de la varilla del clutch (otra figura) y aleja la [[5|placa de presión]] para soltar los discos.", conecta=["14", "11", "9"])
ficha(d, "11", que="Los cuatro tornillos (6 × 22 en el catálogo) que sujetan la [[10|placa de los resortes]] y comprimen los [[9|resortes]].")
ficha(d, "14", nombre="Balinera de la placa de los resortes", que="La balinera de bolas que va en el centro de la [[10|placa de los resortes]].",
      sirve="Deja que la placa gire con el clutch mientras la varilla la empuja sin girar.", arrastra=["Balinera trabada → la punta de la varilla se gasta y el clutch suena al apretar la palanca."], conecta=["10"])
ficha(d, "4", nombre="Arandela de la corona", conecta=["3"])
for k in ("2", "3"):
    if isinstance(f[k].get("conecta"), list): f[k]["conecta"] = [x for x in f[k]["conecta"] if not str(x).startswith("x")]
ficha(d, "15", nombre="Piñón primario", que="El piñón pequeño en la punta derecha del cigüeñal: engrana con la corona de la [[3|campana]] y le pasa el giro del motor.",
      sirve="Mueve la campana, que gira más despacio que el cigüeñal (reducción primaria).",
      sintomas=["Zumbido o chillido que sube con las rpm, aun en neutro.", "Golpeteo al acelerar y soltar."],
      fallas=[["desgaste", "Dientes gastados o picados por aceite viejo o con limalla."], ["juego", "Juego entre piñón y corona por desgaste de los dos."]],
      decision="cambia", porque="Se cambia junto con la corona: el catálogo los vende en kit (ref. 3).", dif="taller",
      cuando="Revísalo cuando abras el clutch: dientes sin picaduras ni brillo dispar.", conecta=["3"],
      certezaDe={"que": "ok", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ok", "cuando": "ap"},
      certeza=[["ap", "Cómo trabaja y cómo falla: práctica de taller."]])
cat_de(d, e, f"Nombre, código y cantidad: {CAT}.")
for r in d["kits"]["1"]: f[r]["cat"] += " · también en el kit ref. 1 (Clutch completo, DT551400 sin buje bimetálico o DT551409 con él)"
TALLER = "Cómo trabaja y cómo falla: práctica de taller en clutch de este tipo (placa de presión adentro, resortes con placa afuera)."
for fx in f.values():
    for c in fx.get("certeza", []):
        if not c[1].startswith("Nombre") and any(w in c[1] for w in ("Pulsar NS 200", "pin", "la marca")): c[0] = "ap"; c[1] = TALLER
d["cadenas"] = [c for c in d["cadenas"] if not c["p"] or not str(c["p"][0][0]).startswith("x")] + [
  {"t": "Cable sin juego libre", "p": [["10", "La palanca queda pisando: la varilla empuja la placa de los resortes todo el tiempo."], ["5", "La placa de presión no aprieta del todo."], ["6", "Los discos patinan, se calientan y se queman."], ["7", "Los separadores se azulan y se tuercen."]]}]
for c in d["cadenas"]:
    if c.get("t", "").startswith("Cable"): c.setdefault("titulo", c.get("t"))
d["cuando"] = [dict(e["cuando"][0], que="Cambiar el aceite del motor (baña el clutch)", cuando="Cada <b>5.000 km</b> con aceite corriente: <b>SAE 20W-50</b> JASO MA2. El filtro, cada 10.000 km.")]
fp = d["funciona"]["pasos"]
fp[4]["t"] = "<b>5 · Palanca suelta y aceleras.</b> Los cuatro resortes aprietan los discos y todo gira junto. Si los discos están gastados o los resortes cansados, el motor sube de vueltas y la moto no avanza igual: el clutch patina."
d["funciona"]["pasos"] = fp[:5]
d["pendientes"] = ["Juego libre de la palanca, torques de la tuerca de la manzana y de los tornillos, espesor de discos y largo de resortes: manual de servicio (no está en la carpeta).",
  "Contenido exacto del clutch completo (ref. 1) en cada versión (sin y con buje bimetálico).",
  "El piñón primario va dibujado como contexto de posición: su tuerca y su arandela del cigüeñal no están en esta figura."]
d["v2"].pop("deriva", None)
# 2.ª revisora: la arandela 4 va dentro de la campana, entre ella y la placa 5 (plano p. 20): se dibuja delante de la campana
_pz = d["piezas"]; _a = next(p for p in _pz if p["id"] == "4"); _pz.remove(_a)
_pz.insert(next(i for i, p in enumerate(_pz) if p["id"] == "3") + 1, _a)
guardar(L, d); final(L)
