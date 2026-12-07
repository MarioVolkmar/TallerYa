"""Arma el GLB «textura pintable» de una moto en un comando (skill moto-3d-textura).
  venv/Scripts/python.exe -I .claude/skills/moto-3d-textura/correr.py <moto> <tripo_con_textura.glb> <glb_actual_del_visor.glb> <salida.glb> [--quitar 0] [--vista carpeta]
<moto>: nombre de la ficha de moto-3d-blender (fichas/<moto>.json); de su bloque «ruedas» salen las partes de malla fina.
Sin etiquetas (Tripo de UNA malla con textura): correr.py <moto> <tripo_con_textura.glb> - <salida.glb> --sin-etiquetas [--ratio 0.05 --error 0.001 --zonas carpeta]
  usa fichas/<moto>.json de ESTA skill y el Python global (numpy, scipy, Pillow): solo_malla.py -> simplify -> sin_etiquetas.py -> validate.
Pasos: weld -> simplify 0.25/0.002 (cuerpo) y 0.36/0.0006 (ruedas) -> armar_textura.py -> validate. Intermedios en una carpeta temporal."""
import sys, os, json, subprocess, tempfile, argparse

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ap = argparse.ArgumentParser()
ap.add_argument("moto"); ap.add_argument("tripo"); ap.add_argument("actual"); ap.add_argument("salida")
ap.add_argument("--quitar", default="0"); ap.add_argument("--vista", default=""); ap.add_argument("--zonas", default="", help="carpeta: hoja de zonas con rejilla (segundos) y termina; sin hornear")
ap.add_argument("--sin-etiquetas", action="store_true"); ap.add_argument("--ratio", default=""); ap.add_argument("--error", default="0.001")
A = ap.parse_args()
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
def correr(args, shell=False):
    r = subprocess.run(args, shell=shell, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode: sys.exit("FALLO: %s\n%s" % (args, (r.stdout + r.stderr)[-1500:]))
    return r.stdout + r.stderr


def validar():
    v = correr(CLI + ["validate", A.salida])
    print("validate:", "sin errores ni avisos" if "No errors found" in v and "No warnings found" in v else v[-800:])
    print("listo:", A.salida, round(os.path.getsize(A.salida) / 1e6, 2), "MB")


CLI = ["node", os.path.join(RAIZ, "node_modules", "@gltf-transform", "cli", "bin", "cli.js")]     # (sin npx: ~2 s menos por paso)
T = tempfile.mkdtemp(prefix="textura3d_")
w, cuerpo, fino = (os.path.join(T, n) for n in ("weld.glb", "cuerpo.glb", "fino.glb"))
if A.sin_etiquetas:
    os.environ["PYTHONIOENCODING"] = "utf-8"; H = os.path.join(RAIZ, ".claude", "herramientas", "textura3d"); PY = os.environ.get("PYTHON_GLOBAL", "python")
    import hashlib, time
    A.ratio = A.ratio or str(json.load(open(os.environ.get("FICHA") or os.path.join(RAIZ, ".claude", "skills", "moto-3d-textura", "fichas", A.moto + ".json"), encoding="utf-8")).get("ratio", "0.05"))
    h = hashlib.blake2b(open(A.tripo, "rb").read(), digest_size=10).hexdigest(); C = os.path.join(tempfile.gettempdir(), "textura3d_cache", "malla"); os.makedirs(C, exist_ok=True); t0 = time.time()
    for f in os.scandir(C):
        if time.time() - f.stat().st_mtime > 15 * 86400: os.remove(f.path)
    w, cuerpo, fino = (os.path.join(C, h + n) for n in ("_weld.glb", "_cuerpo.glb", "_%s_%s.glb" % (A.ratio, A.error)))
    def paso(salida, args):     # (se guarda por el contenido del Tripo: repetir con otra ficha no vuelve a soldar ni a simplificar)
        if not os.path.exists(salida): tmp = salida[:-4] + ".tmp.glb"; correr([x if x != "@" else tmp for x in args]); os.replace(tmp, salida)
    paso(w, CLI + ["weld", A.tripo, "@"]); paso(cuerpo, [PY, "-I", os.path.join(H, "solo_malla.py"), w, "@"]); paso(fino, CLI + ["simplify", cuerpo, "@", "--ratio", A.ratio, "--error", A.error])
    print("malla lista en %.1f s" % (time.time() - t0))
    ficha = os.environ.get("FICHA") or os.path.join(RAIZ, ".claude", "skills", "moto-3d-textura", "fichas", A.moto + ".json")  # (FICHA=<ruta>: ficha fuera de la skill, p. ej. desde una sesión sin permiso en .claude/)
    print(correr([PY, "-I", os.path.join(H, "sin_etiquetas.py"), w, fino, ficha, A.salida] + (["--vista", A.vista] if A.vista else []) + (["--zonas", A.zonas] if A.zonas else [])))
    if A.zonas: sys.exit()
    if json.load(open(ficha, encoding="utf-8")).get("comprimir"): print(correr(["node", os.path.join(H, "comprimir.mjs"), A.salida, A.salida]))
    print("armado en %.1f s" % (time.time() - t0))
    validar(); sys.exit()
ficha = json.load(open(os.path.join(RAIZ, ".claude", "skills", "moto-3d-blender", "fichas", A.moto + ".json"), encoding="utf-8"))
finas = sorted({int(p) for r in (ficha.get("ruedas") or {}).values() for v in r.values() if isinstance(v, list) for p in v})
print("partes finas (ruedas):", finas)
correr('npx gltf-transform weld "%s" "%s"' % (A.tripo, w), shell=True)
correr('npx gltf-transform simplify "%s" "%s" --ratio 0.25 --error 0.002' % (w, cuerpo), shell=True)
correr('npx gltf-transform simplify "%s" "%s" --ratio 0.36 --error 0.0006' % (w, fino), shell=True)
cmd = [sys.executable, "-I", os.path.join(RAIZ, ".claude", "herramientas", "textura3d", "armar_textura.py"), cuerpo, A.actual, A.salida,
       "--fino", fino, "--partes-finas", ",".join(map(str, finas)), "--quitar", A.quitar]
if A.vista: cmd += ["--vista", A.vista]
print(correr(cmd)[-1200:])
validar()
