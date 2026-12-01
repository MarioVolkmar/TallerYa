"""Arma motor/datos/crypton-admision.json (Crypton FI 115, fig. 6: admisión, inyector y filtro de aire).
Parte de datos/crypton-admision.remap.json (nmax-fig8 remapeada) y del .esqueleto.json; nunca de su propia salida.
El arte parte de relevos/arte_crypton-admision.base.js (copia de la NMAX)."""
import copy, json, re, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-admision"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.remap.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = e[k]
x = lambda i: str(i).startswith("x")
MAN = "manual de taller Crypton FI 115, «Cuerpo del acelerador e inyector» (PDF p. 79-82, impresas 5-23 a 5-26)"
PROP = "manual del propietario Crypton FI, cuadro de mantenimiento (p. 41) y «Filtro de aire» (p. 49-50)"

# ---------- piezas ----------
d["piezas"] = [p for p in d["piezas"] if not x(p["id"])]
P = {p["id"]: p for p in d["piezas"]}
# 19: el segundo marco de caucho (sello de la tapa) sale del arte de los sellos
d["piezas"].insert(d["piezas"].index(P["18"]) + 1, {"id": "19", "n": "19", "arte": "arteSello19", "anc": [795, 380], "et": [40, 30], "vis": "exp"})
P["18"]["anc"] = [505, 340]
# 24: presilla del tubo de drenaje 2; 26: segundo ducto (amortiguador 3) con su presilla 29
d["piezas"].append({"id": "24", "n": "24", "comun": "abrazadera", "p": {"x": 803, "y": 446, "r": 7, "giro": 0}, "anc": [803, 446], "et": [40, 20], "vis": "exp"})
d["piezas"].append({"id": "26", "n": "26", "comun": "ducto", "p": {"x": 560, "y": 424, "puntos": [[0, 0], [6, 26]], "r0": 12, "r1": 14}, "anc": [563, 437], "et": [30, 40], "vis": "arm"})
d["piezas"].append({"id": "29", "n": "29", "comun": "abrazadera", "p": {"x": 560, "y": 424, "r": 8, "giro": 0}, "anc": [560, 424], "et": [-20, 46], "vis": "exp"})
d["nombres"] = {k: v for k, v in d.get("nombres", {}).items() if not x(k)}
for k in ("ocultas", "ordenChips"):
    if k in d:
        d[k] = [i for i in d[k] if not x(i)]
if "ordenChips" in d:
    d["ordenChips"] = [str(i) for i in range(1, 30)]
d["carcasas"] = [c for c in d.get("carcasas", []) if not x(c["id"])]
d["sujeta"] = {k: [i for i in v if not x(i)] for k, v in d.get("sujeta", {}).items() if not x(k)}
d["sujeta"].update({"24": ["23"], "29": ["26"]})
d["fichas"] = {k: v for k, v in d["fichas"].items() if not x(k)}

# ---------- fichas ----------
NOM = {"1": "Múltiple de admisión", "2": "O-ring del múltiple", "3": "Pernos del múltiple", "4": "Cuerpo de aceleración",
       "5": "Pernos del cuerpo de aceleración", "6": "Conjunto del inyector", "7": "Inyector", "8": "O-ring del inyector",
       "9": "Sello de la punta del inyector", "10": "Tubo de combustible", "11": "Grapa del tubo", "12": "Perno del inyector",
       "13": "Abrazadera de la unión", "14": "Caja del filtro", "15": "Filtro de aire", "16": "Tapa de la caja del filtro",
       "17": "Unión de la caja al cuerpo", "18": "Sello del filtro", "20": "Tornillos de la tapa", "21": "Manguera de drenaje",
       "22": "Grapa de la manguera de drenaje", "23": "Tubo de drenaje de la tapa", "25": "Ducto de entrada", "27": "Bujes de la caja",
       "28": "Tornillos de la caja"}
REP = [("NMAX", "Crypton"), ("los [[2|empaques]]", "el [[2|o-ring del múltiple]]"), ("Los empaques se cocinan", "El o-ring se cocina"), ("un empaque que sopla", "un o-ring que sopla"),
       ("Empaque que sopla", "O-ring que sopla"), ("Empaque roto → entra aire o sale líquido por la unión.", "O-ring roto → entra aire falso por la unión."),
       ("sus O-rings y su grapa", "su o-ring, su sello y su grapa"), ("los O-rings se endurecen", "el o-ring y el sello se endurecen"),
       ("cambiar los O-rings", "cambiar el o-ring y el sello"), ("Los [[9|O-rings]] van nuevos siempre.", "El [[8|o-ring del inyector]] y el [[9|sello]] van nuevos siempre."),
       (" También recibe el respiradero del motor.", ""), ("reiniciar el ralentí con el escáner", "ajustar el ralentí con su tornillo (manual de taller)"),
       ("El motor de ralentí retira su vástago y abre un paso chico al lado", "El tornillo de ralentí deja abierto un paso chico al lado"),
       ("Nadie lo vacía y se llena de aceite y agua.", "Nadie lo vacía y se llena de agua y mugre."),
       ("El aceite del respiradero se devuelve a la caja.", "El agua y la mugre vuelven a subir a la caja."),
       ("El filtro se empapa de aceite y se tapa.", "El filtro se moja y se tapa."),
        ("las mangueras de esta parte", "la pieza que sujeta"), ("los nueve [[20|tornillos]]", "los siete [[20|tornillos]]"), ("nueve tornillos", "siete tornillos"),
       ("el [[2|empaque]]", "el [[2|o-ring]]"), ("El [[2|empaque]]", "El [[2|o-ring]]"), ("empaque del múltiple", "o-ring del múltiple"),
       ("Los dos marcos de caucho que cierran el filtro contra la caja y la tapa.", "El marco de caucho que cierra el borde del filtro contra la caja."),
       ("[[x30|cauchos]]", "cauchos"), ("[[x32|espuma]]", "espuma"), ("[[x34|manguera del respiradero]]", "manguera del respiradero"),
       ("[[x16|motor de ralentí]]", "motor de ralentí"), ("[[x37|soporte]]", "soporte")]
def limpiar(s):
    s = re.sub(r"\[\[x\d+\|([^\]]+)\]\]", r"\1", s)
    for a, b in REP:
        s = s.replace(a, b)
    return re.sub(r"\[\[x\d+\|([^\]]+)\]\]", r"\1", s)
def recorrer(o):
    if isinstance(o, str):
        return limpiar(o)
    if isinstance(o, list):
        return [recorrer(i) for i in o]
    if isinstance(o, dict):
        return {k: recorrer(v) for k, v in o.items()}
    return o
CATCERT = ["ok", "Nombre, código y cantidad: catálogo Crypton FI 115 (BF24), fig. 6."]
MALO = re.compile(r"NMAX|nmax|BBE4|B6Y|sin dato|fig\. 8", re.I)
for k, f in d["fichas"].items():
    for c in list(f):
        if c not in ("nombre", "cat", "codigo", "certeza", "certezaDe", "forma3d", "rodar", "hazlo"):
            f[c] = recorrer(f[c])
    f["certeza"] = [CATCERT] + [c for c in f.get("certeza", []) if not MALO.search(c[1])]
    f["conecta"] = [i for i in f.get("conecta", []) if not x(i)]
    if k in e["fichas"]:
        f["codigo"] = e["fichas"][k]["codigo"]
        f["cat"] = e["fichas"][k]["cat"]
    if k in NOM:
        f["nombre"] = NOM[k]
F = d["fichas"]
def nueva(k, base, **kw):
    f = copy.deepcopy(F[base])
    f.update(kw)
    f["codigo"], f["cat"] = e["fichas"][k]["codigo"], e["fichas"][k]["cat"]
    f["certeza"] = [CATCERT] + [c for c in kw.get("certeza", [])]
    F[k] = f
nueva("19", "18", nombre="Sello de la tapa", que="El marco de caucho que cierra la [[16|tapa]] contra la [[14|caja]].",
      sirve="Sella la unión de la tapa: así no entra aire sin filtrar por el borde.", conecta=["16", "14"],
      arrastra=["Sello duro → aire con polvo que entra por el borde de la tapa."])
nueva("24", "22", nombre="Grapa del tubo de drenaje de la tapa", que="La grapa que sujeta el [[23|tubo de drenaje de la tapa]].", conecta=["23"])
F["22"]["que"] = "La grapa que sujeta la [[21|manguera de drenaje]] de la caja."
F["22"]["conecta"] = ["21"]
nueva("26", "25", nombre="Segundo tramo del ducto", que="El tramo corto de caucho que sigue al [[25|ducto de entrada]] (el catálogo lo llama «amortiguador 3»).",
      sirve="Lleva el aire a la caja y apaga el ruido de la entrada.", conecta=["25", "14"],
      certeza=[["ap", "Función y forma: aproximadas; se dibuja como un tramo de ducto."]])
F["26"]["certezaDe"] = {"que": "ap", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap"}
nueva("29", "22", nombre="Grapa del segundo tramo", que="La grapa que sujeta el [[26|segundo tramo del ducto]].", conecta=["26"])
F["25"]["que"] = "La boca de caucho por donde entra el aire a la caja (el catálogo la llama «amortiguador 2»)."
F["2"].update(que="El anillo de caucho que sella el [[1|múltiple]] contra la culata.",
              porque="Se cambia cada vez que sueltes el múltiple: aplastado, ya no sella y entra aire falso.")
F["12"]["cuando"] = "Al armar: o-ring y sello nuevos, y el perno a 10 N·m."
F["12"]["certeza"].append(["ok", f"10 N·m: {MAN}."])
F["15"]["cuando"] = "Cámbialo cada 15.000 km; antes si andas mucho en polvo o con lluvia."
F["15"]["certeza"].append(["ok", f"Cambio cada 15.000 km: {PROP}."])
F["23"]["cuando"] = "Límpialo en cada mantenimiento del cuadro: si tiene mugre o agua, vacíalo y revisa el filtro."
F["23"]["certeza"] = [c for c in F["23"]["certeza"] if "1.000" not in c[1]] + [["ok", f"Limpieza del tubo en cada mantenimiento: {PROP}."]]
F["20"]["que"] = "Los siete tornillos que cierran la [[16|tapa]] contra la [[14|caja]]."
for k in ("3", "5"):
    F[k]["cuando"] = "Al armar: torque del manual de taller (no aparece en las páginas de la admisión)."

# ---------- grupos y pasos ----------
G = {g["id"]: g for g in d["v2"]["grupos"]}
G["tapa"].update(piezas=["16", "25", "26", "23", "15", "18", "19"], pasos=[0, 1])
G["tapa"]["torn"] = [G["tapa"]["torn"][0], {"nombre": "Grapas de los ductos", "ids": ["24", "29"], "cant": 2, "ancla": [803, 446], "corto": "Grapas"}]
G["caja"].update(piezas=["14", "21"], pasos=[2, 4])
G["caja"]["torn"] = [t for t in G["caja"]["torn"] if t["ids"]]
for t in G["caja"]["torn"]:
    t["ids"] = [i for i in t["ids"] if not x(i)]
G["cuerpo"].update(piezas=["4"], pasos=[6])
G["cuerpo"]["torn"] = [t for t in G["cuerpo"]["torn"] if not any(x(i) for i in t["ids"])]
G["multiple"].update(piezas=["1", "2"], pasos=[7])
G["union"]["pasos"] = [3]
G["inyector"]["pasos"] = [5]
d["v2"]["grupos"] = [G[k] for k in ("tapa", "caja", "union", "inyector", "cuerpo", "multiple")]
d["v2"]["con3d"] = ["13", "14"]
d["v2"].pop("deriva", None)

d["pasos"] = [
    {"t": "<b>Tapa de la caja.</b> Con la moto apagada y fría, quitas el guardapiernas (otra lámina) y sueltas los siete [[20|tornillos]] de la [[16|tapa]]. Bájala recta, sin forzarla, y sacas sus [[24|grapas]] y [[23|tubo de drenaje]].",
     "m": {"20": [0, 236], "16": [0, 226], "25": [0, 226], "26": [0, 226], "29": [0, 226], "23": [0, 226], "24": [0, 226]}},
    {"t": "<b>Filtro y sellos.</b> Sacas el [[15|filtro]] sin sacudirlo dentro de la caja, para que la mugre no caiga hacia la unión. Revisa los [[18|sellos]]: si están duros o partidos, van nuevos.",
     "m": {"15": [0, 116], "18": [0, -281], "19": [0, -170]}},
    {"t": "<b>Manguera de drenaje.</b> Sueltas la [[22|grapa]] con un alicate y sacas la [[21|manguera de drenaje]] para vaciarla y limpiarla.",
     "m": {"22": [30, -30], "21": [40, -50]}},
    d["pasos"][3],
    {"t": "<b>Caja del filtro.</b> Sacas los dos [[28|tornillos]] de montaje y salen sus [[27|bujes]]. Retira la [[14|caja]] hacia afuera.",
     "m": {k: v for k, v in d["pasos"][4]["m"].items() if not x(k)}},
    {"t": "<b>Inyector.</b> Motor frío, sin chispas ni llamas y un trapo listo: el tubo guarda gasolina con presión. Desconectas el conector y sacas [[12|perno]], [[11|grapa]] e [[7|inyector]] con su [[10|tubo]]. Al armar: o-ring y sello nuevos, 10 N·m; da contacto y mira que no gotee.",
     "m": d["pasos"][5]["m"]},
    {"t": "<b>Cuerpo de aceleración.</b> Desconectas sus conectores y el cable del acelerador, sueltas los dos [[5|pernos]] y separas el [[4|cuerpo]] del [[1|múltiple]]. Tapa la boca con un trapo limpio.",
     "m": {k: v for k, v in d["pasos"][6]["m"].items() if not x(k)}},
    {"t": "<b>Múltiple de admisión.</b> Sacas los dos [[3|pernos]] y separas el [[1|múltiple]] de la culata. El [[2|o-ring del múltiple]] va nuevo. Al armar, sin trapos adentro y con el torque del manual de taller.",
     "m": {k: v for k, v in d["pasos"][8]["m"].items() if not x(k)}},
]
d["pasos"] = recorrer(d["pasos"])
# inyector: el perno a 10 N·m (manual) en el cierre del paso
pi = d["pasos"][5]
pi["m"] = {k: v for k, v in pi["m"].items() if not x(k)}

# ---------- textos de la página ----------
d["funciona"] = recorrer(d["funciona"])
d["cadenas"] = recorrer([c for c in d["cadenas"] if not any(x(p[0]) for p in c["p"])])
d["textoArmado"] = recorrer(d["textoArmado"])
OKS = '<span class="esq-s-ok">Seguro</span>'
d["cuando"] = [
    {"que": "Cambiar el filtro de aire", "cuando": "Cada <b>15.000 km</b>; antes si andas mucho en polvo o con lluvia.", "tarea": "filtro-aire",
     "fuente": f"Manual del propietario Crypton FI (T115FL-5), cuadro de mantenimiento (p. 41). {OKS}"},
    {"que": "Limpiar el tubo de drenaje de la caja", "cuando": "En <b>cada mantenimiento</b> del cuadro; más seguido si llueve o hay polvo.",
     "fuente": f"Manual del propietario Crypton FI, cuadro de mantenimiento (p. 41: «tubo colector del filtro de aire, limpiar»). {OKS}"},
    {"que": "Revisar la unión y su abrazadera", "cuando": "Con cada cambio de filtro: que el caucho no esté rajado y la abrazadera esté firme.",
     "fuente": 'Práctica de taller. <span class="esq-s-ap">Aproximado</span>'},
]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 6", "titulo": "Admisión y filtro de aire · Yamaha Crypton FI 115",
               "aviso": "Prototipo local. Dibujos propios; números de la figura 6 del catálogo Crypton FI 115 (BF24). El cuerpo de aceleración va completo (sus piezas internas no se venden aparte en esta figura)."}
d["visor"] = {"titulo": "Admisión y filtro de aire", "sub": "Figura 6 · 29 números"}
d["textos"].update(laminaAria="Dibujo de la admisión de la Crypton FI 115: caja y filtro de aire, unión, cuerpo de aceleración, inyector y múltiple. Cada número abre la ficha de su pieza.",
                   laminaTit="Admisión de la Crypton FI 115")
d["fuentes"] = {"seguro": ["Catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia 2019), fig. 6 «Admisión»: números, nombres, cantidades y códigos.",
                           f"Perno del inyector 10 N·m: {MAN}.", f"Filtro cada 15.000 km y limpieza del tubo de drenaje: {PROP}."],
                "aproximado": ["Forma de las piezas: dibujos propios de TallerYa, no a escala (parten de la admisión de otra Yamaha con inyección).",
                               "Funcionamiento, fallas y orden del desarme: práctica de taller y manual del propietario."],
                "lista": ["Catálogo de partes Crypton FI 115 BF24 (uso local).", "Manual de taller Crypton FI 115 (uso local).", "Manual del propietario Crypton FI (uso local)."]}
d["pendientes"] = ["Torques de los pernos del múltiple (3) y del cuerpo (5): no aparecen en las páginas de la admisión del manual de taller.",
                   "Amortiguadores 2 y 3 (25, 26): se dibujan como ducto de entrada y segundo tramo; el catálogo no dice más.",
                   "La unión (17) se dibuja lisa con la biblioteca; la real es corrugada.",
                   "El guardapiernas que se quita primero va en otra lámina."]
d["pie"] = "TallerYa · piloto de esquema · 28-nov-2026 · solo local"
# ---------- revisora 28-nov: 25 y 26 son cauchos de apoyo de la caja (no ductos) ----------
for p in d["piezas"]:
    if p["id"] == "25":
        p.update(comun="placa", p={"x": 560, "y": 214, "contorno": [[-40, -8], [40, -8], [40, 10], [30, 10], [30, 2], [-30, 2], [-30, 10], [-40, 10]], "material": "caucho"}, anc=[560, 214], vis="arm")
        p.pop("arte", None)
    if p["id"] == "26":
        p.update(comun="buje", p={"x": 745, "y": 214, "r": 9, "ri": 3, "largo": 10, "material": "caucho"}, anc=[745, 214], et=[-70, -60], vis="arm")
    if p["id"] == "29":
        p["p"].update(x=745, y=200)
        p["anc"] = [745, 200]
F["25"].update(nombre="Caucho de apoyo (tira)", sirve="Apoya la [[14|caja]] contra el chasis sin que vibre ni suene; no lleva aire.", conecta=["14"])
F["26"].update(nombre="Caucho de apoyo (taco)", sirve="Apoya la [[14|caja]] contra el chasis sin que vibre ni suene; no lleva aire.", conecta=["14"])
F["29"].update(nombre="Presilla de la caja", que="La presilla que va en la [[14|caja]] junto al [[26|taco de caucho]] (aprox.: el catálogo no dice qué sujeta).", conecta=["14", "26"])
gt, gc = G["tapa"], G["caja"]
gt["piezas"] = [i for i in gt["piezas"] if i not in ("25", "26")]
gt["torn"] = [t for t in gt["torn"] if "24" not in t["ids"]] + [{"nombre": "Grapa del drenaje de la tapa", "ids": ["24"], "cant": 1, "ancla": [803, 446], "corto": "Grapa"}]
gc["piezas"] = gc["piezas"] + ["25", "26"]
gc["torn"] = gc["torn"] + [{"nombre": "Presilla de la caja", "ids": ["29"], "cant": 1, "ancla": [745, 200], "corto": "Presilla"}]
for k in ("25", "26", "29"):
    d["pasos"][0]["m"].pop(k, None)
d["pasos"][4]["m"].update({"25": [0, -70], "26": [0, -70], "29": [0, -90]})
F["6"]["arrastra"] = ["Punta tapada → cono de gasolina pobre y la moto se ahoga al acelerar."]
d["nombres"] = {p["n"]: F[p["n"]]["nombre"] for p in d["piezas"] if p["n"] in F}
out = M / "datos" / f"{L}.json"
out.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------- arte ----------
a = (R / "arte_crypton-admision.base.js").read_text(encoding="utf-8")
a = a.replace("const arteSellos=()=>`<g class=\"esq-oculto-arm\">${sello(-10)}${sello(10)}</g>`;",
              "const arteSellos=()=>`<g class=\"esq-oculto-arm\">${sello(-10)}</g>`;\nconst arteSello19=()=>`<g class=\"esq-oculto-arm\">${sello(10)}</g>`;")
a = a.replace("arteSellos,arteUnion4", "arteSello19,arteSellos,arteUnion4")
a = a.replace("<text class=\"esq-fn-et\"", "<text class=\"esq-fn-et\"")  # sin cambios de rótulos por ahora
a = re.sub(r"^/\*.*?\*/", "/* Arte de la fig. 6 de la Crypton FI 115 (admisión, inyector y filtro de aire): dibujos propios de TallerYa (parten de la admisión de la NMAX). */", a, count=1, flags=re.S)
a = a.replace("Culata (lámina 3)", "Culata (fig. 1)").replace(">Motor de ralentí<", ">Tornillo de ralentí<").replace('$("fn8-plunger").style.transform=s.ralenti?"translateY(-8px)":"none";', "")
a = a.replace('const sello=dy=>`<rect x="505" y="${312+dy}" width="290" height="98" rx="16" fill="none" stroke="#050505" stroke-width="7"/>',
              'const sello=dy=>`<rect x="505" y="${312+dy}" width="290" height="98" rx="16" fill="none" stroke="transparent" stroke-width="28" pointer-events="stroke"/><rect x="505" y="${312+dy}" width="290" height="98" rx="16" fill="none" stroke="#050505" stroke-width="7"/>')
assert "stroke-width=\"28\"" in a
assert "arteSello19" in a
(M / "datos" / f"{L}-arte.js").write_text(a, encoding="utf-8")

for c in ([PY, str(M / "separar_numeros.py"), str(out), "--escribir"],
          [PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L] if (M / "datos" / f"{L}.hallazgos.json").exists() else None,
          [PY, str(M / "autocontrol.py"), L, "--rapido"]):
    if c:
        r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8", errors="replace")
        print((r.stdout + r.stderr).strip()[-1500:])
