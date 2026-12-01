"""Hero Hunk 150 · freno delantero (cáliper F-8). Parte de datos/hunk-freno.remap.json (remapeo de cb125f-freno)."""
import sys, json, os, re
sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import M, quitar, reemplazar, ficha, guardar, final
L = "hunk-freno"
d = json.load(open(os.path.join(M, "datos", L + ".remap.json"), encoding="utf8"))
cat = json.load(open(os.path.join(M, "catalogo", "hero-hunk150.json"), encoding="utf8"))["figuras"]["F8"]
CITA = "Catálogo de piezas Hero Hunk (ago-2012), grupo F-8, p. 37 del catálogo (p. 39 del PDF)"

# --- arte: quitar la unidad ABS de «Cómo funciona» (la Hunk 150 no tiene ABS) y la grapa del pasador ---
pa = os.path.join(M, "datos", L + "-arte.js")
a = open(os.path.join(M, "datos", L + "-arte.remap.js"), encoding="utf8").read()
a = a.replace('ESQ_ARTE["cb125f-freno"]', 'ESQ_ARTE["hunk-freno"]')
a = a.replace("manguera, unidad ABS y caliper", "manguera y cáliper")
a = re.sub(r'<rect x="398" y="64" width="94" height="56"[^>]*/>', '<rect x="398" y="78" width="94" height="28" rx="8" fill="#2b3135" stroke="#59646a"/>', a)
a = a.replace('>Unidad ABS</text>', '>Guía en la tija</text>').replace('data-ym="111" text-anchor="middle">(otra lámina)</text>', 'data-ym="111" text-anchor="middle"></text>')
a = a.replace(">Manguera 1</text>", ">Manguera</text>").replace(">Manguera 2</text>", ">Manguera</text>")
a = a.replace("«(fig. F-8)»", "").replace(">(fig. F-8)<", ">(fig. F-7)<").replace(">(fig. F-4)<", ">(fig. F-3A)<")
if "arteGrapa3" not in a:
    a = a.replace("const arteGrapaB=", "const arteGrapa3=()=>`<g transform=\"${LOC} translate(-44 -64) rotate(90)\" filter=\"url(#fSombra)\">${grapa()}</g>`;\nconst arteGrapaB=")
    a = a.replace("arteGrapaB,arteLamina", "arteGrapa3,arteGrapaB,arteLamina")
open(pa, "w", encoding="utf8").write(a)

# --- piezas: un solo pasador (9) con su grapa (3); sin tapones ---
quitar(d, "9b"); quitar(d, "xb")
for p in d["piezas"]:
    if p["id"] == "x":
        p.update({"id": "3", "n": "3", "arte": "arteGrapa3"})
d["fichas"]["3"] = d["fichas"].pop("x"); d["nombres"]["3"] = d["nombres"].pop("x", "")
d = reemplazar(d, [('"x"', '"3"')]) if False else d
def ren(o):
    if isinstance(o, dict): return {("3" if k == "x" else k): ren(v) for k, v in o.items()}
    if isinstance(o, list): return [ren(v) for v in o]
    return "3" if o == "x" else o
for k in ("ordenChips", "refsFigura", "ocultas", "sujeta", "v2", "pasos", "contexto"):
    if k in d: d[k] = ren(d[k])
d["refsFigura"] = [str(i) for i in range(1, 15) if i != 8]
d["kits"] = {"8": ["1", "2", "3", "4", "5", "6", "7", "9", "10", "11", "12", "13"]}
d["sujeta"] = {"14": ["11", "10"], "3": ["9"], "9": ["2a", "2b"]}

# --- catálogo: códigos, cat y certeza ---
porref = {p["ref"]: p for p in cat["partes"]}
for k, f in d["fichas"].items():
    p = porref.get(k)
    if not p: continue
    f["codigo"] = p["codigo"]
    n = p["cantidad"]; f["cat"] = f"{p['descripcion']} · {n} pieza{'s' if n > 1 else ''}" + (" · también en el kit ref. 8 (cáliper completo, 45200-KCC-841)" if k in d["kits"]["8"] else "")
    c = f.setdefault("certeza", [])
    c[:] = [x for x in c if not re.search(r"F-10|honda|cb125f|fig\. 10", str(x), re.I)]
    c.insert(0, ["ok", CITA])

ficha(d, "3", nombre="Grapa del pasador",
      que="Un alambre de acero doblado en forma de R que atraviesa la punta del [[9|pasador]] y no lo deja salirse.",
      sirve="Asegura el pasador que sostiene las [[2|pastillas]]. Si se pierde, el pasador se corre con la vibración y las pastillas pueden soltarse.",
      sintomas=["Pasador corrido hacia afuera", "Grapa abierta, oxidada o sin presión", "Traqueteo de las pastillas"],
      decision="cambia", porque="Es barata y pierde la presión al abrirla varias veces; si está oxidada o floja va nueva.",
      cuando="Revísala en cada cambio de pastillas.")
ficha(d, "9", nombre="Pasador de las pastillas",
      que="Una varilla de acero que atraviesa el [[10|cáliper]] y las orejas de las dos [[2|pastillas]]; la [[3|grapa]] la traba por la punta.",
      sirve="Cuelga las pastillas para que se deslicen hacia el disco sin girar ni caerse.",
      sintomas=["Pastillas que se traban y no regresan", "Pasador oxidado, doblado o con escalones de desgaste", "Ruido metálico al frenar suave"],
      decision="cambia", porque="Si solo está sucio se limpia y se engrasa apenas con grasa de silicona para frenos; doblado, oxidado o con escalones va nuevo.",
      cuando="Revísalo en cada cambio de pastillas.")
d = reemplazar(d, [
    ("En la CB 125F es flotante", "En la Hunk 150 es flotante"),
    ("catálogo de partes Honda CB 125F, figura F-10 «Front brake caliper»", "catálogo de piezas Hero Hunk (ago-2012), grupo F-8 «Mordaza, ensamble delantera derecha»"),
    ("falta el manual de servicio Honda (el PDF «manual-cb125f» es el del propietario)", "no hay manual de servicio ni del propietario de la Hunk 150 a la mano"),
    ("manual del propietario Honda", "manual de la Hero Hunk 125R, a falta del de la 150"),
    ("del purgador y del tapón", "del purgador"),
    ("empuja un pistón pequeño dentro de la bomba", "empuja el pistón pequeño de la bomba"),
])
d["fichas"]["9"]["conecta"] = ["2", "3", "10"]
d["cuando"][0]["cuando"] = "Cada <b>30.000 km o 2 años</b>, lo que llegue primero: el líquido absorbe agua. Usa DOT3 o DOT4 de envase sellado, sin mezclarlos. Si no tienes experiencia purgando, hazlo en el taller."
d["cuando"][0]["fuente"] = "Manual de usuario Hero Hunk 125R (Hero Motos Perú, may-2025), nota 5 del cuadro de mantenimiento: 2 años o 30.000 km, DOT3 o DOT4; no hay manual de la Hunk 150. <span class=\"esq-s-ap\">Aproximado</span>"
d["visor"]["sub"] = "Fig. F-8 · 13 piezas · dibujo TallerYa"
d["textos"]["laminaAria"] = "Dibujo del freno delantero de la Hunk 150. Cada número abre la ficha de su pieza."
d["fuentes"]["aproximado"] = [x.replace("fig. F-11-3 de la rueda", "grupo F-9 de la rueda") for x in d["fuentes"]["aproximado"]]
d["fuentes"]["seguro"] = [x.replace(" (catálogo).", " (catálogo de piezas, grupo F-8).") for x in d["fuentes"]["seguro"]]
d["cuando"][1]["cuando"] = "Revisa el nivel antes de rodar y las pastillas en cada servicio (cada 3.000 km). Cambia las dos cuando una llegue al indicador de desgaste; si el nivel baja de la marca LOWER, revísalas."
d["cuando"][1]["fuente"] = "Manual de usuario Hero Hunk 125R (Hero Motos Perú, may-2025), servicios periódicos cada 3.000 km, p. 106 del PDF: inspeccionar pastillas y disco; no hay manual de la Hunk 150. <span class=\"esq-s-ap\">Aproximado</span>"
d["fuentes"]["aproximado"] = [d["fuentes"]["aproximado"][0], "El disco y la barra son contexto (el disco va en el grupo F-9 de la rueda y la barra en el F-7).", "Torques: no hay manual de servicio de la Hunk 150 a la mano («sin dato»).", "Intervalos: del manual de la Hero Hunk 125R, a falta del de la 150."]
for fa in d["fichas"]["3"].get("fallas", []):
    if isinstance(fa, list) and fa and fa[0] == "rosca": fa[0] = "maluso"
d["fichas"]["10"]["cat"] += " · se vende como conjunto (cuerpo con pistones, sellos, pasador, grapa y purgador)"
# pasos 2 y 3: grapa y un solo pasador
for p in d["pasos"]:
    if p["t"].startswith("<b>Tapones"):
        p["t"] = "<b>Grapa del pasador.</b> Sácala con un alicate de punta, sin abrirla de más. Guárdala donde no se pierda: si quedó floja, va nueva."
        p["m"] = {"3": [-300, -185]}
    elif p["t"].startswith("<b>Pasadores"):
        p["t"] = "<b>Pasador de las pastillas.</b> Sácalo hacia afuera: al salir, las pastillas quedan sueltas. Si está oxidado o doblado, va nuevo."
        p["m"] = {"9": [-222, -112]}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · fig. F-8", "titulo": "Freno delantero · Hero Hunk 150",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números del grupo F-8 del catálogo de piezas Hero Hunk (ago-2012), versión con disco adelante."}
d["moto"] = "hero-hunk150"; d["catalogo"] = "hero-hunk150"; d["figura"] = "F8"; d["intervalos"] = "hero_hunk_150"; d["lamina"] = L
d["arte"] = L if isinstance(d.get("arte"), str) else d.get("arte")
d.setdefault("pendientes", [])
for t in ["Torques del soporte y del purgador: sin manual de servicio de la Hunk 150 (sin dato).",
          "Intervalos tomados del manual de la Hunk 125R (misma marca): no hay manual de la 150."]:
    if t not in d["pendientes"]: d["pendientes"].append(t)
d["pendientes"] = [x for x in d["pendientes"] if "Honda" not in x and "CB" not in x]
guardar(L, d)
final(L, rapido=False)
# después de reaplicar los hallazgos (2.ª revisora): retoques que no son reemplazos simples
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
f4 = d["fichas"]["4"]
f4["certeza"] = [["ok", x[1]] if "26 mm" in x[1] else x for x in f4["certeza"]]
f4["que"] = f4["que"].replace("Un cilindro metálico de 26 mm, hueco", "Un cilindro metálico de 26 mm según el catálogo de piezas, hueco")
for p in d["pasos"]:
    if p["t"].startswith("<b>Pistones.") and "purgador puesto" not in p["t"]:
        p["t"] = p["t"].replace("Sácalos con aire comprimido", "Con el purgador puesto y cerrado, sácalos con aire comprimido")
# 3.ª revisora: el purgador sale DESPUÉS de los pistones (el aire necesita el purgador cerrado)
ip = next(i for i, p in enumerate(d["pasos"]) if p["t"].startswith("<b>Purgador."))
ii = next(i for i, p in enumerate(d["pasos"]) if p["t"].startswith("<b>Pistones."))
if ip < ii:
    d["pasos"][ip], d["pasos"][ii] = d["pasos"][ii], d["pasos"][ip]
for p in d["pasos"]:
    t = p["t"]
    if t.startswith("<b>Purgador."):
        p["t"] = ("<b>Purgador.</b> Sale después de los pistones: el aire necesita el purgador cerrado. "
                  "Quita la tapa y desenróscalo con cuidado: es de acero y el cáliper de aluminio. Si está pegado, no lo fuerces.")
        p["dif"] = "taller"
    elif t.startswith("<b>Tornillos del soporte."):
        p["t"] = t.replace("Moto firme en su gato y freno frío. Cubre pintura y plásticos: el líquido de frenos los daña.",
                           "Moto en su gato, freno frío, pintura cubierta. Si vas a sacar los pistones, afloja ya el racor.")
    elif t.startswith("<b>Separar el cuerpo"):
        p["t"] = t.replace("Si vas a desarmar los pistones, afloja el racor en el paso 1, con el cáliper montado, y aquí drena el líquido en un recipiente (no se reutiliza).",
                           "Si vas a sacar los pistones, quita ahora el racor (arandelas nuevas al armar) y drena el líquido en un recipiente (no se reutiliza).")
    elif t.startswith("<b>Pastillas."):
        p["t"] = t.replace("Salen las dos. Mira", "Salen las dos. Mira").replace("limpia los pistones antes de empujarlos", "limpia los pistones y empújalos")
    elif t.startswith("<b>Sellos."):
        p["t"] = t.replace("Van siempre nuevos.", "Van siempre nuevos, untados con líquido limpio.")
for n, a, b in [("10", "Los sellos de adentro se revisan cada 2 años, al cambiar el líquido (manual de la Hunk 125R, aprox.), o antes si hay fuga o el freno queda pegado.",
                 "Al cambiar el líquido, cada 2 años (manual de la Hunk 125R, aprox.), mira si hay fuga junto a los pistones; con fuga o freno pegado, se abre y lleva sellos nuevos."),
                ("1", "Revísalos al cambiar el líquido, cada 2 años (manual de la Hunk 125R, aprox.), o antes si hay fuga o el freno no suelta.",
                 "Se cambian si hay fuga junto a los pistones o el freno no suelta; mira eso al cambiar el líquido, cada 2 años (manual de la Hunk 125R, aprox.).")]:
    d["fichas"][n]["cuando"] = d["fichas"][n]["cuando"].replace(a, b)
d["pendientes"] = [x for x in d["pendientes"] if not x.startswith(("Torques del soporte y del purgador", "Intervalos tomados del manual"))]
for p in d["pasos"]:
    assert len(p["t"]) <= 250, (len(p["t"]), p["t"][:40])
guardar(L, d)
final(L)
