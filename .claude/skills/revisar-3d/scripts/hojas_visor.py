"""(skill revisar-3d) Una hoja de 6 vistas del visor real por moto (luces encendidas), achicada para mirarla barata.
Uso (raíz, servidor en 8001): venv/Scripts/python.exe .claude/skills/revisar-3d/scripts/hojas_visor.py carpeta moto=pk [moto=pk ...]
Vistas: lateral izq, lateral der, frente, atrás, 3/4 delantera izq, 3/4 trasera der alta (vistas_revision.json).
Deja carpeta/<moto>.png (1440x720) y carpeta/<moto>.jpg (960x480, la que se mira). Antes: color vivo en la moto de prueba."""
import os, subprocess, sys
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__))
CAP = os.path.join(AQUI, "..", "..", "moto-3d-blender", "scripts", "capturar.py")
dest = sys.argv[1]; os.makedirs(dest, exist_ok=True)
for par in sys.argv[2:]:
    moto, pk = par.split("=")
    png = os.path.join(dest, moto + ".png")
    if os.path.exists(png): os.remove(png)
    r = subprocess.run([sys.executable, CAP, png, pk, "1", os.path.join(AQUI, "vistas_revision.json"), "480", "360"],
                       capture_output=True, text=True, timeout=180)
    if not os.path.exists(png): print(moto, "SIN CAPTURA", r.stdout[-300:], r.stderr[-300:]); continue
    Image.open(png).convert("RGB").resize((960, 480)).save(os.path.join(dest, moto + ".jpg"), quality=80)
    print(moto, "ok")
