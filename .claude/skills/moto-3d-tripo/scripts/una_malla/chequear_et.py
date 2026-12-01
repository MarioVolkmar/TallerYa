# Comprueba que cada texto de ETIQUETAS se deduce a la pieza y acabado esperados
import sys, importlib.util; sys.path.insert(0, "garaje")
from deduccion_3d import deducir
spec = importlib.util.spec_from_file_location("f", sys.argv[1]); f = importlib.util.module_from_spec(spec)
sys.path.insert(0, ".claude/skills/moto-3d-tripo/scripts"); sys.argv=[sys.argv[0], ".claude/skills/moto-3d-tripo/scripts"]
spec.loader.exec_module(f)
mal = 0
for k, (t, p, a) in f.ETIQUETAS.items():
    d = deducir(t)
    dp, da = (d.get("pieza"), d.get("acabado")) if isinstance(d, dict) else (d[0], d[1]) if d else (None, None)
    if (dp, da) != (p, a): mal += 1; print("DIFIERE", k, repr(t), "->", dp, da, "esperado", p, a)
print("diferencias", mal)
