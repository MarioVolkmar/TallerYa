import sys, json; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "cr4-freno"; d = cargar(L); e = esq(L)
for r in ("xa", "xb", "x"): quitar(d, r)
d["refsFigura"] = ["1","2","3","4","5","6","7","8"]; d["ordenChips"] = ["2","3","4","5","6","7","8"]
d["kits"] = {"1": ["2","3","4","5","6","7"]}
d.update(moto="akt-cr4", figura="F6", catalogo="akt-cr4", intervalos="akt_cr4_125")
cat_de(d, e, "Nombre, código y cantidad: catálogo AKT 125 CR4 CBS, fig. F-6 (p. 19 del PDF).")
d["pasos"] = [p for p in d["pasos"] if p.get("m")]
for p in d["pasos"]:
    if p["t"].startswith("<b>Manguera."):
        p["t"] = ("<b>Manguera.</b> Solo si la cambias. Trapo sobre la pintura y saca el líquido del depósito con una jeringa. Afloja sus dos uniones "
                  "(bomba y cáliper): las arandelas de cobre van nuevas. Si tiene grietas o se infla, va nueva.")
# grupos: manguera sin tornillería; pasos reindexados
pas = {p["t"][:30]: i for i, p in enumerate(d["pasos"])}
def idx(pref): return [i for i, p in enumerate(d["pasos"]) if p["t"].startswith(pref)]
for g in d["v2"]["grupos"]:
    g["torn"] = []
    g["pasos"] = {"mando": idx("<b>Interruptor") + idx("<b>Manigueta") + idx("<b>Bomba"), "cable": idx("<b>Cable"),
                  "manguera": idx("<b>Manguera"), "caliper": idx("<b>Cáliper") + idx("<b>Pastillas")}[g["id"]]
d["v2"]["con3d"] = [x for x in d["v2"].get("con3d", []) if x in d["fichas"]]
d["sujeta"] = {}
d = reemplazar(d, [
    ("[[x|tornillo de unión]]", "tornillo de unión hueco (no sale numerado en esta figura)"),
    ("Freno delantero · AKT NKD 125", "Freno delantero · AKT CR4 125"),
    ("lámina F-5", "lámina F-6"), ("Lámina F-5 · 9 números", "Lámina F-6 · 8 números"),
    ("Figura F-5 del catálogo (2025)", "Figura F-6 del catálogo (125 CR4 CBS)"), ("el disco va en la F-6", "el disco va en la lámina de la rueda delantera"),
    ("Fig. F-6 (rueda delantera)", "Lámina de la rueda delantera"), ("Disco en la fig. F-6 del catálogo", "Disco en la lámina de la rueda delantera del catálogo"),
    ("AKT NKD 125 2025 (fig. F-5)", "AKT 125 CR4 CBS (fig. F-6)"), ("fig. F-5 «Sistema freno delantero» (p. 18)", "fig. F-6 «Sistema freno CBS» (p. 17)"),
    ("AKT NKD 125 2025", "AKT 125 CR4 CBS"), ("AKT NKD 125", "AKT CR4 125"), ("de la NKD", "de la CR4"),
    ("propietario NKD", "propietario CR4"), ("akt_nkd_125.json", "akt_cr4_125.json"),
    ("de 127 cm", "de 125 cm"), ("Largo de 127 cm: nota del catálogo, fig. F-5.", "Largo de 125 cm: nota del catálogo, fig. F-6."),
    ("(solo el tornillo de unión, de la biblioteca)", "(los tornillos de unión no salen numerados en esta figura)"),
])
d["pendientes"] = [x for x in d.get("pendientes", []) if "3D propio" not in x] + ["Sin 3D propio para bomba y cáliper."]
for c in d.get("cadenas", []):
    c["p"] = [x for x in c.get("p", []) if x != "x"] if "p" in c else c.get("p")
for c in d["cadenas"]:
    if c["t"].startswith("Arandelas de cobre"):
        c["p"] = [["5", "La unión de la manguera (tornillo hueco) queda sin sellar: sale líquido por la punta."], ["2", "Entra aire al sistema y la bomba empuja burbujas."], ["3", "La manigueta se va al fondo y casi no frena."]]
for k in d["kits"]["1"]:
    f = d["fichas"][k]
    if "kit ref. 1" not in f["cat"]: f["cat"] += " · también en el kit ref. 1 (Freno Delantero Cto 125CR4 CBS, 291410290-0001)"
d["sujeta"] = {"8": ["2"], "6": ["7a", "7b"]}
guardar(L, d); final(L)
