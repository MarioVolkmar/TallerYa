# Modo «despiece» (piloto CB 125F, 28-nov-2026): deja el corte de ciclo.py (--hasta cortar) como un GLB de Tripo
# DESPIEZADO, igual al que Tripo entrega cuando sí despieza: un nodo por parte llamado tripo_part_N, en los ejes de
# Tripo (z adelante, y arriba, escape en -x), float32 sin cuantizar, sin materiales. Así lo leen la página
# /garaje/etiquetar-3d/ y armar.py de moto-3d-blender. Escribe también las pre-etiquetas (ETIQUETAS de la ficha).
# No mueve ni agrega geometría: solo reparte las caras del corte (los bordes ya vienen partidos por el motor).
#   python -I despiezar.py S T ficha.py salida.glb etiquetas.json
import importlib.util
import json
import struct
import sys

import numpy as np

S, T, ruta_ficha, salida, ruta_et = sys.argv[1:6]
sys.argv = [sys.argv[0], S]   # (comp.py lee sys.argv[1])
sys.path.insert(0, S)
sys.path.insert(0, "garaje")
from deduccion_3d import deducir  # noqa: E402

spec = importlib.util.spec_from_file_location("ficha", ruta_ficha)
ficha = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ficha)
ET = getattr(ficha, "ETIQUETAS", {})

V = np.fromfile(f"{T}/c_pos.bin", np.float32).reshape(-1, 3)
N = np.fromfile(f"{T}/c_nor.bin", np.float32).reshape(-1, 3)
F = np.fromfile(f"{T}/c_idx.bin", np.uint32).reshape(-1, 3)
L = np.fromfile(f"{T}/c_lab.bin", np.int32)
nombres = [p["nombre"] for p in json.load(open(f"{T}/c_partes.json"))["partes"]]


def a_tripo(p):   # moto (x adelante, y arriba, z escape) -> Tripo (x = -z, y, z = x): rotación, no espeja
    return np.stack([-p[:, 2], p[:, 1], p[:, 0]], 1).astype(np.float32)


nodos, mallas, accs, vistas, datos = [], [], [], [], bytearray()


def agregar(arr, comp, tipo, destino, minmax=False):
    while len(datos) % 4:
        datos.append(0)
    off = len(datos)
    datos.extend(arr.tobytes())
    vistas.append({"buffer": 0, "byteOffset": off, "byteLength": arr.nbytes, **({"target": destino} if destino else {})})
    a = {"bufferView": len(vistas) - 1, "componentType": comp, "count": len(arr), "type": tipo}
    if minmax:
        a["min"], a["max"] = arr.min(0).tolist(), arr.max(0).tolist()
    accs.append(a)
    return len(accs) - 1


partes, k = [], 0
for i, nombre in enumerate(nombres):
    sel = F[L == i]
    if not len(sel):
        continue
    k += 1
    u, inv = np.unique(sel, return_inverse=True)
    pos, nor = a_tripo(V[u]), a_tripo(N[u])
    idx = inv.reshape(-1).astype(np.uint32)
    ip = agregar(pos, 5126, "VEC3", 34962, True)
    inn = agregar(nor, 5126, "VEC3", 34962)
    ii = agregar(idx, 5125, "SCALAR", 34963)
    mallas.append({"primitives": [{"attributes": {"POSITION": ip, "NORMAL": inn}, "indices": ii}]})
    parte = f"tripo_part_{k}"
    nodos.append({"name": parte, "mesh": len(mallas) - 1})
    corto = nombre.split(".", 1)[-1]
    texto, pieza, acabado = ET.get(corto, ("", "otra", "plastico_mate"))
    d = deducir(texto) if texto else {}
    partes.append({"parte": parte, "texto": texto, "zonas": [], "mezclada": False, "por_revisar": not texto,
                   "pieza": d.get("pieza") or pieza, "acabado": d.get("acabado") or acabado, "pos": None, "tam": None,
                   "confirmada": False, "regla": nombre})
    print(f"{parte:15s} {nombre:28s} {len(idx) // 3:6d} caras  -> {texto}")

g = {"asset": {"version": "2.0", "generator": "TallerYa despiezar.py (Tripo de una malla)"}, "scene": 0,
     "scenes": [{"nodes": list(range(len(nodos)))}], "nodes": nodos, "meshes": mallas, "accessors": accs,
     "bufferViews": vistas, "buffers": [{"byteLength": len(datos)}]}
js = json.dumps(g, separators=(",", ":")).encode()
js += b" " * ((4 - len(js) % 4) % 4)
while len(datos) % 4:
    datos.append(0)
total = 12 + 8 + len(js) + 8 + len(datos)
with open(salida, "wb") as f:
    f.write(struct.pack("<III", 0x46546C67, 2, total))
    f.write(struct.pack("<II", len(js), 0x4E4F534A) + js)
    f.write(struct.pack("<II", len(datos), 0x004E4942) + bytes(datos))
modelo = salida.replace("\\", "/").rsplit("/", 1)[-1][:-4].lower()
json.dump({"modelo": modelo, "partes": partes}, open(ruta_et, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{k} partes -> {salida} ({total / 1e6:.2f} MB); pre-etiquetas -> {ruta_et}")
