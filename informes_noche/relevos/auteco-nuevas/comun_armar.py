"""Ayudantes para armar láminas Auteco desde una hermana remapeada."""
import json, re, subprocess, os, copy
R = r"C:\dev\TallerYa"; M = os.path.join(R, "informes_noche", "piloto-esquema", "motor"); PY = os.path.join(R, "venv", "Scripts", "python.exe")
def cargar(l): return json.load(open(os.path.join(M, "datos", l + ".remap.json"), encoding="utf8"))
def esq(l): return json.load(open(os.path.join(M, "datos", l + ".esqueleto.json"), encoding="utf8"))
def guardar(l, d): json.dump(d, open(os.path.join(M, "datos", l + ".json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
def quitar(d, ref):
    d["piezas"] = [p for p in d["piezas"] if p["id"] != ref]
    for k in ("fichas", "nombres"): d.get(k, {}).pop(ref, None)
    for k in ("ordenChips", "refsFigura", "ocultas"): d[k] = [x for x in d.get(k, []) if x != ref]
    for p in d["pasos"]: p.get("m", {}).pop(ref, None)
    for f in d["fichas"].values():
        for k in ("conecta", "efectos"):
            if isinstance(f.get(k), list): f[k] = [x for x in f[k] if not (isinstance(x, list) and x and x[0] == ref) and x != ref]
    d["sujeta"] = {a: [x for x in b if x != ref] for a, b in d.get("sujeta", {}).items() if a != ref}
    def lim(o):
        if isinstance(o, dict):
            for k in list(o):
                if isinstance(o[k], list): o[k] = [x for x in o[k] if x != ref]
                lim(o[k])
        elif isinstance(o, list):
            for x in o: lim(x)
    lim(d["v2"])
def cat_de(d, e, cita):
    """cat, código y certeza de catálogo desde el esqueleto."""
    for k, f in d["fichas"].items():
        if k in e["fichas"]:
            ef = e["fichas"][k]; f["cat"] = ef["cat"]; f["codigo"] = ef.get("codigo", "")
            c = f.setdefault("certeza", [])
            if c and c[0][1].startswith("Nombre"): c[0] = ["ok", cita]
            else: c.insert(0, ["ok", cita])
def reemplazar(o, pares):
    if isinstance(o, dict): return {k: reemplazar(v, pares) for k, v in o.items()}
    if isinstance(o, list): return [reemplazar(v, pares) for v in o]
    if isinstance(o, str):
        for a, b in pares: o = o.replace(a, b) if not a.startswith("re:") else re.sub(a[3:], b, o)
    return o
def ficha(d, ref, **kw):
    f = d["fichas"].setdefault(ref, {}); f.update(kw)
    if "nombre" in kw: d.setdefault("nombres", {})[ref] = kw["nombre"]
def final(l, rapido=True):
    out = subprocess.run([PY, os.path.join(M, "separar_numeros.py"), os.path.join(M, "datos", l + ".json"), "--escribir"], capture_output=True, text=True, encoding="utf8", errors="replace")
    print("separar:", (out.stdout + out.stderr).strip().splitlines()[-1:] )
    if os.path.exists(os.path.join(M, "datos", l + ".hallazgos.json")):
        out = subprocess.run([PY, os.path.join(M, "aplicar_hallazgos.py"), "--reaplicar", l], capture_output=True, text=True, encoding="utf8", errors="replace"); print("reaplicar:", (out.stdout+out.stderr).strip()[-300:])
    if rapido:
        out = subprocess.run([PY, os.path.join(M, "autocontrol.py"), l, "--rapido"], capture_output=True, text=True, encoding="utf8", errors="replace")
        print((out.stdout + out.stderr)[-3000:])
