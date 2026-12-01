"""Arma el GLB «textura pintable» de una moto en un comando (skill moto-3d-textura).
  venv/Scripts/python.exe -I .claude/skills/moto-3d-textura/correr.py <moto> <tripo_con_textura.glb> <glb_actual_del_visor.glb> <salida.glb> [--quitar 0] [--vista carpeta]
<moto>: nombre de la ficha de moto-3d-blender (fichas/<moto>.json); de su bloque «ruedas» salen las partes de malla fina.
Pasos: weld -> simplify 0.25/0.002 (cuerpo) y 0.36/0.0006 (ruedas) -> armar_textura.py -> validate. Intermedios en una carpeta temporal."""
import sys, os, json, subprocess, tempfile, argparse

ap = argparse.ArgumentParser()
ap.add_argument("moto"); ap.add_argument("tripo"); ap.add_argument("actual"); ap.add_argument("salida")
ap.add_argument("--quitar", default="0"); ap.add_argument("--vista", default="")
A = ap.parse_args()
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
ficha = json.load(open(os.path.join(RAIZ, ".claude", "skills", "moto-3d-blender", "fichas", A.moto + ".json"), encoding="utf-8"))
finas = sorted({int(p) for r in (ficha.get("ruedas") or {}).values() for v in r.values() if isinstance(v, list) for p in v})
print("partes finas (ruedas):", finas)


def correr(args, shell=False):
    r = subprocess.run(args, shell=shell, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode: sys.exit("FALLO: %s\n%s" % (args, (r.stdout + r.stderr)[-1500:]))
    return r.stdout + r.stderr


T = tempfile.mkdtemp(prefix="textura3d_")
w, cuerpo, fino = (os.path.join(T, n) for n in ("weld.glb", "cuerpo.glb", "fino.glb"))
correr('npx gltf-transform weld "%s" "%s"' % (A.tripo, w), shell=True)
correr('npx gltf-transform simplify "%s" "%s" --ratio 0.25 --error 0.002' % (w, cuerpo), shell=True)
correr('npx gltf-transform simplify "%s" "%s" --ratio 0.36 --error 0.0006' % (w, fino), shell=True)
cmd = [sys.executable, "-I", os.path.join(RAIZ, ".claude", "herramientas", "textura3d", "armar_textura.py"), cuerpo, A.actual, A.salida,
       "--fino", fino, "--partes-finas", ",".join(map(str, finas)), "--quitar", A.quitar]
if A.vista: cmd += ["--vista", A.vista]
print(correr(cmd)[-1200:])
v = correr('npx gltf-transform validate "%s"' % A.salida, shell=True)
print("validate:", "sin errores ni avisos" if "No errors found" in v and "No warnings found" in v else v[-800:])
print("listo:", A.salida, round(os.path.getsize(A.salida) / 1e6, 2), "MB")
