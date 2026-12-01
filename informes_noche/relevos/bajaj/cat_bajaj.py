"""Extrae figuras de catálogos Auteco/Bajaj de una sola cantidad (Discover 125 UG, Pulsar NS 200 FI: REFERENCIA|DESCRIPCIÓN|CANT.|OBSERVACIÓN).
uso: cat_bajaj.py <pdf> <salida.json> <moto> <figs,coma> [--lista]   (agrega figuras al archivo; solo lee el PDF)"""
import sys, re, json, os, warnings; warnings.filterwarnings("ignore")
import fitz
pdf, sal, moto, figs = sys.argv[1:5]
d = fitz.open(pdf); pags = {}
for i in range(d.page_count):
    t = d[i].get_text()
    m = re.search(r"FIGURA\s*N\S*\s*(\d+)\s*:\s*([^\n]+)", t)
    if m: pags.setdefault(m.group(1), [m.group(2).strip(), []])[1].append((i + 1, t))
if "--lista" in sys.argv:
    for k, (tt, ps) in sorted(pags.items(), key=lambda x: int(x[0])): print(k, tt, [p for p, _ in ps])
    sys.exit()
out = json.load(open(sal, encoding="utf8")) if os.path.exists(sal) else {"moto": moto, "fuente": pdf + " (extraído con informes_noche/relevos/bajaj/cat_bajaj.py)", "figuras": {}}
REF = re.compile(r"^\d{1,3}[A-Z]?$"); COD = re.compile(r"^(?=.*\d)[A-Z0-9][A-Z0-9\-/]{4,}$")
for f in figs.split(","):
    tt, ps = pags[f]; partes = []
    for p, t in ps:
        tok = [x.strip() for x in t.split("\n") if x.strip()]
        if "OBSERVACIÓN" in tok: tok = tok[tok.index("OBSERVACIÓN") + 1:]
        i = 0
        while i < len(tok) - 3:
            if REF.match(tok[i]) and COD.match(tok[i + 1]) and re.match(r"^\d+$", tok[i + 3]):
                ref, cod, desc, q = tok[i], tok[i + 1], tok[i + 2], int(tok[i + 3]); j = i + 4; obs = []
                while j < len(tok) and not (REF.match(tok[j]) and j + 1 < len(tok) and COD.match(tok[j + 1])) and not tok[j].startswith("FIGURA"):
                    obs.append(tok[j]); j += 1
                x = {"ref": ref, "descripcion": " ".join(desc.split()), "cantidad": q, "codigo": cod}
                if obs: x["nota"] = " ".join(obs)
                partes.append(x); i = j
            else: i += 1
    out["figuras"][f] = {"titulo": tt.title(), "paginas": [p for p, _ in ps], "partes": partes}
    print(f, tt, len(partes), " ".join(f"{x['ref']}:{x['descripcion'][:22]}×{x['cantidad']}" for x in partes))
json.dump(out, open(sal, "w", encoding="utf8"), ensure_ascii=False, indent=1)
