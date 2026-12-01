# Extrae catálogos Yamaha Colombia cuyo formato no reconoce extraer_catalogo.py (FZ 3.0 solo español; Libero con «FIG.» en la 2.ª línea)
# uso: cat_texto.py <pdf> <salida.json> <moto> <bilingue 0|1>
import sys, re, json, os
import pymupdf
pdf, sal, moto, bil = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] == "1"
COD = re.compile(r"^(?:(\d+[A-Z]?)\s+)?([0-9A-Z]{3,5}-[0-9A-Z]{5}-[0-9A-Z]{2}|\d{5}-\d{5})(?:\s+(.*))?$")
def limpiar(s): return re.sub(r"[‐-―\x96�]", "-", s).replace("\xa0", " ").strip()
doc = pymupdf.open(pdf)
figs = {}; actual = None
for pi in range(doc.page_count):
    ls = [limpiar(x) for x in doc[pi].get_text().split("\n")]
    ls = [x for x in ls if x]
    cab = " ".join(ls[:4])
    m = re.search(r"FIG\.\s*(\d+)\s+(.*)", cab)
    if m:
        n = m.group(1); tit = re.split(r"\s{2,}| REF\.", m.group(2))[0].strip()
        tit = re.sub(r"\s+[A-Z ,&]+$", "", tit) if bil and False else tit
        if n not in figs: figs[n] = {"titulo": tit.split("  ")[0], "paginas": [], "partes": []}
        actual = n
    elif actual is None: continue
    if not any(COD.match(x) for x in ls): continue
    figs[actual]["paginas"].append(pi + 1)
    idx = [i for i, x in enumerate(ls) if COD.match(x)]
    for k, i in enumerate(idx):
        mm = COD.match(ls[i]); ref = mm.group(1)
        if not ref and i > 0 and re.fullmatch(r"\d+[A-Z]?", ls[i-1]): ref = ls[i-1]
        fin = idx[k+1] if k+1 < len(idx) else len(ls)
        cuerpo = ([mm.group(3)] if mm.group(3) else []) + ls[i+1:fin]
        desc, cant, nota = [], "", []
        for j, x in enumerate(cuerpo):
            if cant == "" and re.fullmatch(r"\d+", x) and desc:
                cant = int(x); resto = cuerpo[j+1:]
                # la ref de la fila siguiente (Libero) es el último número suelto antes del código
                if k+1 < len(idx) and not COD.match(ls[idx[k+1]]).group(1) and resto and re.fullmatch(r"\d+[A-Z]?", resto[-1]): resto = resto[:-1]
                nota = [r for r in resto if not re.fullmatch(r"\d+", r)]
                break
            desc.append(x)
        if not ref: continue
        f = {"ref": ref, "descripcion": desc[0] if (bil and desc) else " ".join(desc)}
        if bil: f["descripcion_en"] = " ".join(desc[1:])
        f.update({"cantidad": cant, "codigo": mm.group(2), "nota": " ".join(nota)[:60]})
        figs[actual]["partes"].append(f)
res = {"moto": moto, "fuente": os.path.basename(pdf), "figuras": figs}
json.dump(res, open(sal, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(figs), "figuras", sum(len(f["partes"]) for f in figs.values()), "filas")
for n, f in figs.items(): print(n, f["titulo"][:30], len(f["partes"]), end=" | ")
