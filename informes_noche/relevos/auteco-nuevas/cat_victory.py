"""Extrae figuras del catálogo Victory One (formato: ref, código, cant, SAP y luego las descripciones). uso: pdf salida moto figs(coma)|--lista"""
import sys, re, json, os, warnings; warnings.filterwarnings("ignore")
import fitz
pdf, sal, moto, figs = sys.argv[1:5]
d = fitz.open(pdf); pags = {}
for i in range(d.page_count):
    t = d[i].get_text()
    m = re.search(r"FIGURA\s*N[^\d\s]*\s*(\d+)\s+([^\n]+)", t)
    if m: pags.setdefault(m.group(1), [re.sub(r"\s*\d/\d$", "", m.group(2).strip()), []])[1].append((i+1, t, m.end()))
if figs == "--lista":
    for k,(tt,ps) in sorted(pags.items(), key=lambda x:int(x[0])): print(k, tt, [p for p,_,_ in ps])
    sys.exit()
out = json.load(open(sal, encoding="utf8")) if os.path.exists(sal) else {"moto": moto, "fuente": pdf + " (extraído con cat_victory.py)", "figuras": {}}
pat = re.compile(r"^(\d+[A-Z]?)\n([A-Z0-9][A-Z0-9\-/._]{4,})\n(\d+)\n(\d{1,9})$", re.M)  # SAP «0» en algunas filas: no saltarlas (corre las descripciones)
for f in figs.split(","):
    tt, ps = pags[f]; partes = []
    for p, t, fin in ps:
        filas = pat.findall(t[:fin])
        desc = [x.strip() for x in t[fin:].split("\n") if x.strip()]
        desc = [x for x in desc if x not in ("DESCRIPCIÓN", "DESCRIPCI�N") and not x.startswith("DESCRIPCI")]
        if len(desc) < len(filas): print("¡ojo! pág", p, len(filas), "filas y", len(desc), "descripciones")
        for (ref, cod, q, sap), ds in zip(filas, desc):
            partes.append({"ref": ref, "descripcion": " ".join(ds.split()).capitalize(), "cantidad": int(q), "codigo": cod, "sap": sap})
    out["figuras"][f] = {"titulo": tt.title(), "paginas": [p for p,_,_ in ps], "partes": partes}
    print(f, tt, len(partes), [x["ref"] for x in partes])
json.dump(out, open(sal, "w", encoding="utf8"), ensure_ascii=False, indent=1)
