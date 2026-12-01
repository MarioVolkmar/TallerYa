"""Extrae figuras de catálogos Auteco (Sport 100 / Victory One). uso: pdf salida moto figs(coma) [--col 0|1] [--lista]"""
import sys, re, json, os, warnings; warnings.filterwarnings("ignore")
import fitz
pdf, sal, moto, figs = sys.argv[1:5]; col = int(sys.argv[sys.argv.index("--col")+1]) if "--col" in sys.argv else 1
d = fitz.open(pdf)
pags = {}
for i in range(d.page_count):
    t = d[i].get_text()
    m = re.search(r"FIGURA\s*N\S*\s*(\d+)\s*:\s*([^\n]+)", t)
    if m: pags.setdefault(m.group(1), [m.group(2).strip(), []])[1].append((i+1, t))
if "--lista" in sys.argv:
    for k,(tt,ps) in sorted(pags.items(), key=lambda x:int(x[0])): print(k, tt, [p for p,_ in ps])
    sys.exit()
out = json.load(open(sal, encoding="utf8")) if os.path.exists(sal) else {"moto": moto, "fuente": pdf + " (extraído a mano con cat_auteco.py; columna de versión %d)" % col, "figuras": {}}
pat = re.compile(r"^(\d+[A-Z]?)\s*\n?\s*([A-Z0-9][A-Z0-9\-]{4,})\s*\n(.+?)\s*\n((?:\d+\s*\n)+?)(\d{7,9})\s*$", re.M)
for f in figs.split(","):
    tt, ps = pags[f]; partes = []
    for p, t in ps:
        for m in pat.finditer(t):
            ref, cod, desc, qs, sap = m.groups(); q = [int(x) for x in qs.split()]
            qty = q[min(col, len(q)-1)]
            if qty == 0: continue
            partes.append({"ref": ref, "descripcion": " ".join(desc.split()).title(), "cantidad": qty, "codigo": cod, "sap": sap})
    out["figuras"][f] = {"titulo": tt, "paginas": [p for p,_ in ps], "partes": partes}
    print(f, tt, len(partes), [x["ref"] for x in partes])
json.dump(out, open(sal, "w", encoding="utf8"), ensure_ascii=False, indent=1)
