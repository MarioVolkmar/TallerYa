# renumerar_ficha.py ficha_blender.json etiquetas_antes.json etiquetas_despues.json
# Tras volver a correr despiezar.py con una regla nueva o movida, los números de parte cambian. Reescribe en la ficha de
# moto-3d-blender ruedas, luces, placa, forzar, forzar_cara y pantalla, emparejando las partes por su «regla» (estable).
import json, sys
fi, a, d = sys.argv[1:4]
reg = lambda p: {x["regla"]: int(x["parte"].rsplit("_", 1)[1]) for x in json.load(open(p, encoding="utf-8"))["partes"]}
A, D = reg(a), reg(d); inv = {v: k for k, v in A.items()}
def n(k):
    r = inv.get(int(k))
    if r not in D: raise SystemExit(f"la parte {k} ({r}) ya no existe: revisar a mano")
    return D[r]
F = json.load(open(fi, encoding="utf-8"))
for lado in F.get("ruedas", {}).values():
    for k, v in lado.items():
        if isinstance(v, list): lado[k] = [n(x) for x in v]
for l in F.get("luces", []): l["de"][0] = n(l["de"][0])
if "placa" in F: F["placa"]["parte"] = n(F["placa"]["parte"])
for k in ("forzar", "forzar_cara"):
    if k in F: F[k] = {str(n(p)): v for p, v in F[k].items()}
if "pantalla" in F: F["pantalla"] = [[n(p), z] for p, z in F["pantalla"]]
json.dump(F, open(fi, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("renumerada:", fi, {k: v for k, v in zip(A, A.values()) if D.get(k) != v})
