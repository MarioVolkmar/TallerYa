"""Honda CB 125F · rueda trasera y arrastre (F-13-1). Parte de datos/cb125f-rueda-trasera.remap.json (remapeo de crypton-rueda-trasera)."""
import sys, json, os, re
sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import M, quitar, reemplazar, ficha, guardar, final
L = "cb125f-rueda-trasera"
d = json.load(open(os.path.join(M, "datos", L + ".remap.json"), encoding="utf8"))
cat = json.load(open(os.path.join(M, "catalogo", "honda-cb125f.json"), encoding="utf8"))["figuras"]["F13-1"]
CITA = "Catálogo de partes Honda CB 125F (GLH125SH), figura F-13-1 «Rear wheel», columna C (pp. 136-137)"
MP = "Manual del propietario Honda CB125F (español)"

# --- arte ---
a = open(os.path.join(M, "datos", L + "-arte.remap.js"), encoding="utf8").read()
a = a.replace("Transmisión final de la Crypton FI 115", "Transmisión final de la CB 125F").replace("Basculante (fig. 19)", "Basculante (fig. F-22-1)")
if "ctxPlato" not in a:
    a = a.replace("\n/* ---------- «Cómo funciona» ---------- */",
                  "\nconst ctxPlato=()=>`<g class=\"esq-ctx esq-ctx-plato\" pointer-events=\"none\">${artePortaBandas(585,234)}</g>`;\n"
                  "const ctxCadena=()=>`<g class=\"esq-ctx esq-ctx-cadena\" pointer-events=\"none\">${arteCadena(550,256.4,250,236)}</g>`;\n"
                  "\n/* ---------- «Cómo funciona» ---------- */")
    a = a.replace("funciona:{svg:FN_SVG", "ctxPlato,ctxCadena,funciona:{svg:FN_SVG")
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(a)

# --- piezas: el buje del lado de la corona es el 5; el segundo rodamiento de la rueda es 18b ---
piezas = []
for p in d["piezas"]:
    if p["id"] == "5": continue                      # buje del lado del freno (crypton 31): no está en F-13-1
    if p["id"] == "x" and p.get("comun") == "buje" and p["p"]["x"] == 546.0: p.update({"id": "5", "n": "5"})
    elif p["id"] == "x" and p.get("comun") == "rodamiento": p.update({"id": "18b", "n": "18"})
    piezas.append(p)
d["piezas"] = piezas
for r in ("x", "xa", "xb"):
    quitar(d, r)
d["contexto"] = [{"arte": "arteTijera", "alPrincipio": True}, {"arte": "ctxPlato", "alPrincipio": True, "clase": "esq-ctx-plato"},
                 {"arte": "ctxCadena", "alPrincipio": True, "clase": "esq-ctx-cadena"}]
d["refsFigura"] = [str(i) for i in range(1, 20)]
d["kits"] = {}
G = {g["id"]: g for g in d["v2"]["grupos"]}
G["eje"].update({"nombre": "Eje y tensores", "piezas": ["4", "5", "2a", "2b"]})
G["eje"]["torn"] = [t for t in G["eje"].get("torn", []) if t["ids"] and "x" not in t["ids"]]
G["arrastre"].update({"nombre": "Corona y porta sprocket", "piezas": ["3", "6", "15", "1", "8", "19", "14"]})
G["arrastre"]["torn"] = [{"nombre": "Tuercas y espárragos de la corona", "corto": "Tuercas", "ids": ["16", "13"], "cant": 8}]
G["rueda"].update({"nombre": "Rueda, llanta y rodamientos", "piezas": ["9", "10", "11", "18", "18b", "7"]})
G["eje"]["pasos"] = [1]; G["arrastre"]["pasos"] = [2, 3]; G["rueda"]["pasos"] = [4]
d["v2"]["grupos"] = [G["eje"], G["arrastre"], G["rueda"]]
d["sujeta"] = {"17": ["12"], "4": ["5", "6", "2a", "2b"], "13": ["16", "3"], "6": ["8", "19", "14"], "14": ["19"]}
d["v2"]["con3d"] = ["6", "1"]

# --- catálogo ---
porref = {p["ref"]: p for p in cat["partes"]}
CANT = {"13": 4, "16": 4, "18": 2}
for k, f in list(d["fichas"].items()):
    p = porref.get(k)
    if not p: continue
    n = CANT.get(k, 1)
    f["codigo"] = p["codigo"]; f["cat"] = f"{p['descripcion']} · {n} pieza{'s' if n > 1 else ''}"
    c = f.setdefault("certeza", [])
    c[:] = [x for x in c if not re.search(r"Yamaha|Crypton|BF2|fig\. 26", str(x))]
    c.insert(0, ["ok", CITA])

ficha(d, "18", nombre="Rodamientos de la rueda",
      que="Dos rodamientos de bolas sellados, metidos a presión en el cubo, uno a cada lado del [[7|buje separador]].",
      sirve="Dejan girar la rueda sobre el [[4|eje]] sin juego ni roce.",
      sintomas=["Juego de lado a lado en la rueda", "Zumbido que sube con la velocidad", "Rueda que no gira libre con la cadena suelta"],
      decision="cambia", porque="Sellados: no se engrasan ni se reparan. Si uno tiene juego, cambia los dos.",
      cuando="Revísalos cada vez que saques la rueda.")
ficha(d, "5", nombre="Buje izquierdo del eje",
      que="Un collar de acero que va en el [[4|eje]], entre el [[14|retén]] del porta sprocket y el basculante, del lado de la cadena.",
      sirve="Centra la rueda en el basculante para que la [[3|corona]] quede alineada con el piñón del motor.",
      sintomas=["Corona desalineada con el piñón", "Retén del porta sprocket rayado", "Buje gastado o con escalón"],
      decision="cambia", porque="Si está gastado o rayado, el retén pierde y la corona se ladea: va nuevo.",
      cuando="Revísalo cada vez que saques la rueda.")
ficha(d, "8", nombre="Buje del porta sprocket",
      que="Un collar de acero que va dentro del [[19|rodamiento]] del [[6|porta sprocket]], por donde pasa el [[4|eje]].",
      sirve="Hace que el apriete de la tuerca del eje caiga sobre el rodamiento y no lo aplaste.",
      sintomas=["Porta sprocket con juego", "Rodamiento que se daña seguido"],
      decision="cambia", porque="Si está gastado o con escalón va nuevo; si está bien se reutiliza.",
      cuando="Revísalo cuando cambies el rodamiento del porta sprocket.")
ficha(d, "7", nombre="Buje separador de la rueda",
      que="Un tubo de acero dentro del cubo, entre los dos [[18|rodamientos]].",
      sirve="Mantiene la distancia entre los rodamientos: al apretar el eje, la fuerza pasa por el tubo y no por las bolas.",
      sintomas=["Rodamientos que se dañan seguido", "Rueda dura después de apretar el eje"],
      decision="cambia", porque="Casi nunca falla; si está doblado o corto va nuevo.",
      cuando="Revísalo cuando cambies los rodamientos.")
ficha(d, "16", nombre="Espárragos de la corona",
      que="Cuatro tornillos sin cabeza (10 × 25 mm) roscados al [[6|porta sprocket]]; la [[3|corona]] entra en ellos.",
      sirve="Sostienen la corona junto con las [[13|tuercas]].",
      sintomas=["Espárrago flojo o con rosca dañada", "Corona que se mueve en el porta sprocket"],
      decision="cambia", porque="Con la rosca dañada o doblado va nuevo.",
      cuando="Revísalos cada vez que cambies la corona.")
ficha(d, "13", nombre="Tuercas de la corona",
      que="Cuatro tuercas con brida que aprietan la [[3|corona]] contra el [[6|porta sprocket]].",
      sirve="Mantienen la corona firme y centrada.",
      sintomas=["Corona floja: «clac» al soltar el acelerador", "Tuercas sin brida o redondeadas"],
      decision="cambia", porque="Si están redondeadas o perdieron el seguro de la rosca, nuevas.",
      cuando="Revísalas cada vez que cambies la corona; apriétalas en cruz.")

d = reemplazar(d, [("corona de 41 dientes", "corona de 45 dientes"), ("30–40 mm", "25–35 mm"), ("pasa de 40 mm", "pasa de 35 mm"),
                   ("eje a 60 N·m", "eje a 88 N·m (manual del propietario)"), ("pase de 40 mm", "pase de 35 mm (manual del propietario)"), ("Apriétalas a 7 N·m cada vez que tenses la cadena.", "Apriétalas firme cada vez que tenses la cadena (el torque está en el manual de servicio)."), ("33 psi hasta 90 kg y 41 psi con más carga", "29 psi solo el piloto y 33 psi con pasajero (manual del propietario)"), ("Crypton FI 115", "CB 125F"), ("Crypton", "CB 125F")])
for c in d.get("cadenas", []):
    c["p"] = [e for e in c["p"] if e[0] not in ("x", "xa", "xb")]
d["pasos"] = [
    {"t": "<b>Moto firme y freno suelto.</b> Motor apagado, en neutro y en el gato central. Quita la tuerca de ajuste de la varilla del freno y saca la varilla del brazo. El plato y su brazo van en la lámina F-12.", "m": {}},
    {"t": "<b>Eje y cadena.</b> Afloja [[17|contratuercas]] y [[12|tuercas de ajuste]] de los [[2|tensores]]. Quita la tuerca del eje, saca el [[4|eje]] y el [[5|buje izquierdo]], empuja la rueda adelante, saca la cadena de la [[3|corona]] y baja la rueda.",
     "m": {"17": [-465, 164], "12": [-483, 223], "4": [-380, 337], "5": [268, 213], "2a": [-405, 225], "2b": [198, 298]}},
    {"t": "<b>Porta sprocket y corona.</b> El [[6|porta sprocket]] sale del cubo con la corona; revisa el [[15|O-ring]] y los [[1|cauchos]]. Para cambiar la [[3|corona]], quita en cruz las [[13|tuercas]]; los [[16|espárragos]] quedan puestos.",
     "m": {"15": [-101, 286], "13": [132, 416], "6": [-56, 357], "1": [-110, 202], "3": [-190, 304], "16": [124, 307]}},
    {"t": "<b>Rodamiento del porta sprocket.</b> Saca el [[14|retén]] y el [[8|buje]]; bota el [[19|rodamiento]] desde adentro con botador. Al armar: rodamiento y retén nuevos, empujado por la pista de afuera y grasa en el labio.",
     "m": {"14": [-41, 252], "8": [27, 251], "19": [82, 222]}},
    {"t": "<b>Rueda.</b> El plato del freno sale por el otro lado. Cambiar la [[10|llanta]] o el [[11|neumático]] es trabajo de desmontadora. Saca un [[18|rodamiento]], el [[7|buje separador]] y el otro con extractor. Al armar: rodamientos nuevos.",
     "m": {"18b": [92, 156], "7": [236, 200], "18": [166, 161], "10": [-382, 99], "11": [-241, 49], "9": [0, 0]}},
    {"t": "<b>Al armar.</b> Eje con su buje y la cadena en la corona. Juego de 25–35 mm con las marcas de los dos tensores iguales; aprieta la tuerca del eje a 88 N·m (manual del propietario), luego las contratuercas. Ajusta el juego del pedal del freno.", "m": {}},
]
d["cuando"] = [
    {"que": "Cadena: limpiar y lubricar", "cuando": "Cada <b>500 km</b>; si llueve o la lavas, ese mismo día.",
     "fuente": f"{MP}, cuadro de mantenimiento (págs. impresas 36-37; 45-46 del PDF): cadena cada 500 km. <span class=\"esq-s-ok\">Seguro</span>", "tarea": "cadena-lubricar"},
    {"que": "Revisar el juego de la cadena", "cuando": "Cada vez que la lubricas: <b>25–35 mm</b> en el centro del tramo de abajo, con la moto en el gato central y en neutro.",
     "fuente": f"{MP}, «Inspección de la tensión de la cadena de transmisión» (pp. 79-82 del PDF). <span class=\"esq-s-ok\">Seguro</span>"},
    {"que": "Presión de la llanta trasera", "cuando": "Cada semana, en frío: <b>200 kPa (29 psi)</b> solo el piloto y <b>225 kPa (33 psi)</b> con pasajero.",
     "fuente": f"{MP}, «Especificaciones» (p. 115 del PDF). <span class=\"esq-s-ok\">Seguro</span>"},
]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · fig. F-13-1", "titulo": "Rueda trasera y arrastre · Honda CB 125F",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la figura F-13-1 del catálogo de partes Honda (GLH125SH). El freno de tambor va en la figura F-12."}
d["visor"]["sub"] = "Fig. F-13-1 · 19 piezas · dibujo TallerYa"
d["textos"]["laminaAria"] = "Dibujo de la rueda trasera y el kit de arrastre de la CB 125F. Cada número abre la ficha de su pieza."
d["moto"] = "honda-cb125f"; d["catalogo"] = "honda-cb125f"; d["figura"] = "F13-1"; d["intervalos"] = "honda_cb_125f"; d["lamina"] = L
d["fuentes"]["aproximado"] = ["Dibujo propio de TallerYa, adaptado de la rueda trasera de otra lámina del esquema: vista de lado, proporciones aproximadas.",
                              "El plato del freno (fig. F-12), la cadena y el basculante (fig. F-22-1) son contexto, sin número.",
                              "Torque de las tuercas de la corona: el manual del propietario no lo trae («manual de servicio»)."]
d["funciona"]["pasos"][4]["t"] = "<b>5 · Ajustas con los tensores.</b> Moto apagada y en neutro: aflojas la tuerca del eje y las contratuercas y giras igual las tuercas de ajuste hasta 25–35 mm de juego. Aprietas el eje a 88 N·m (manual del propietario) y luego las contratuercas."
d["fuentes"]["seguro"] = ["Números, nombres y cantidades: catálogo de partes Honda CB 125F (GLH125SH), figura F-13-1, columna C (pp. 136-137 del PDF).", "Juego de la cadena 25–35 mm, tuerca del eje 88 N·m y presión 200/225 kPa: manual del propietario CB125F (pp. 79-82 y 115 del PDF)."]
d["pendientes"] = ["Torque de las tuercas de la corona (13): falta el manual de servicio."]
d = reemplazar(d, [(r"re:\[\[x[ab]?\|([^\]]+)\]\]", r"\1")])
# 1.ª revisora (30-nov): barra de torsión, orden eje/cadena, fuentes Honda, cadena vacía, datos sin fuente
for p in d["pasos"]:
    t = p["t"]
    if t.startswith("<b>Moto firme"):
        p["t"] = t.replace("El plato y su brazo van en la lámina F-12.", "Suelta la barra de torsión del plato: chaveta, tuerca y perno (láminas F-12 y F-22-1).")
    elif t.startswith("<b>Eje y cadena."):
        p["t"] = t.replace("saca el [[4|eje]] y el [[5|buje izquierdo]], empuja la rueda adelante, saca la cadena de la [[3|corona]] y baja la rueda.",
                           "empuja la rueda adelante, saca la cadena de la [[3|corona]], saca el [[4|eje]] y el [[5|buje izquierdo]] y baja la rueda.")
    elif t.startswith("<b>Al armar."):
        p["t"] = t.replace("Ajusta el juego del pedal del freno.", "Chaveta nueva en la barra; ajusta el pedal.")
    assert len(p["t"]) <= 250, (len(p["t"]), t[:30])
f15 = d["fichas"]["15"]
for k in ("sirve",):
    f15[k] = f15[k].replace("ni al rodamiento.", "ni al [[18|rodamiento]] de ese lado.")
f15["arrastra"] = [a.replace("se oxida el rodamiento.", "se oxida el [[18|rodamiento]] de la rueda.") for a in f15.get("arrastra", [])]
d["fichas"]["18"]["porque"] = d["fichas"]["18"]["porque"].replace("Sellados: no se engrasan ni se reparan.", "Llevan tapa de goma de un lado (6302U): no se engrasan ni se reparan.")
d["fichas"]["9"]["porque"] = d["fichas"]["9"]["porque"].replace("con el tambor de más de 131 mm por dentro", "con el tambor gastado más allá del límite del manual de servicio")
d["fuentes"]["lista"] = ["Catálogo de partes Honda CB 125F (GLH125SH), fig. F-13-1 (y F-12, F-22-1 para el contexto).",
                         "Manual del propietario Honda CB125F (español)."]
d["fuentes"]["seguro"] = [x.replace("(pp. 136-137 del PDF)", "(págs. impresas 136-137; 75-76 del PDF)") for x in d["fuentes"]["seguro"]]
for f in d["fichas"].values():
    if isinstance(f.get("certeza"), list):
        f["certeza"] = [[c[0], c[1].replace("pp. 136-137 del PDF", "págs. impresas 136-137; 75-76 del PDF")] if isinstance(c, list) and len(c) > 1 and isinstance(c[1], str) else c for c in f["certeza"]]
d["cadenas"] = [c for c in d.get("cadenas", []) if c.get("p")]
_s = json.dumps(d, ensure_ascii=False)
assert "\\u0001" not in _s and "Yamaha" not in _s, "rastros"

guardar(L, d)
final(L)
