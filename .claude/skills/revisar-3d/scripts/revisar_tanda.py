"""(skill revisar-3d) Revisión automática de una tanda de motos «modelo completo» y tabla clasificada.
Uso (raíz del proyecto): venv/Scripts/python.exe -I .claude/skills/revisar-3d/scripts/revisar_tanda.py salida.md moto1 moto2 ...
  (moto = nombre de la ficha en moto-3d-blender/fichas/<moto>.json; sin motos = todas las fichas con .armado.json)
Corre moto-3d-blender/scripts/revisar.py sobre el GLB de cada ficha y clasifica cada falla:
  GEOMETRÍA  = de la malla de Tripo (ruedas torcidas, achatadas, fundidas): no se corrige, se anota con su opción.
  PROBABLE-FALSO = rin de rayos o de brazos que no pasa la prueba de revolución (gira bien a la vista).
  CORREGIBLE = luces, placa, flotantes, translúcidas, tonos, nombres, peso, validación: se arregla con la ficha."""
import json, os, re, subprocess, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
FICHAS = os.path.join(RAIZ, ".claude", "skills", "moto-3d-blender", "fichas")
REV = os.path.join(RAIZ, ".claude", "skills", "moto-3d-blender", "scripts", "revisar.py")
salida, motos = sys.argv[1], sys.argv[2:]
if not motos:
    motos = sorted(f[:-len(".armado.json")] for f in os.listdir(FICHAS) if f.endswith(".armado.json"))

def clase(f, rayos):
    if re.search(r"no es redonda|inclinado|rin no está centrado|fuera del rin|fuera del ancho|vértices del nodo que gira", f):
        return "GEOMETRÍA"
    if "de revolución" in f:
        if "rin." in f and rayos: return "PROBABLE-FALSO"
        return "GEOMETRÍA"
    if "falta llanta o rin" in f: return "GEOMETRÍA"  # rin dejado fijo porque a Tripo le falta un pedazo
    return "CORREGIBLE"

filas = []
for m in motos:
    F = json.load(open(os.path.join(FICHAS, m + ".json"), encoding="utf-8"))
    glb = os.path.join(RAIZ, F["salida"])
    r = subprocess.run([sys.executable, "-I", REV, glb], capture_output=True, text=True, encoding="cp1252", errors="replace", cwd=RAIZ)
    fallas = [l[7:].strip() for l in r.stdout.splitlines() if l.startswith("FALLA:")]
    info = next((l for l in r.stdout.splitlines() if " MB, " in l), "")
    rayos = bool(F.get("rines_rayos")) or bool(re.search(r"rayos|radios|brazos", json.dumps(F.get("notas_forzar", ""), ensure_ascii=False), re.I))
    c = {"GEOMETRÍA": [], "PROBABLE-FALSO": [], "CORREGIBLE": []}
    for f in fallas: c[clase(f, rayos)].append(f)
    filas.append((m, info.split(": ", 1)[-1], c))
    print(f"{m}: {len(fallas)} fallas (geom {len(c['GEOMETRÍA'])}, falso {len(c['PROBABLE-FALSO'])}, corregible {len(c['CORREGIBLE'])})")

with open(salida, "w", encoding="utf-8") as fo:
    fo.write("| Moto | GLB | Corregible | Geometría de Tripo | Probable falso |\n|---|---|---|---|---|\n")
    for m, info, c in filas:
        j = lambda L: "<br>".join(L) or "-"
        fo.write(f"| {m} | {info} | {j(c['CORREGIBLE'])} | {j(c['GEOMETRÍA'])} | {j(c['PROBABLE-FALSO'])} |\n")
print("tabla:", salida)
