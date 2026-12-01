"""Lee y escribe los GLB del visor de TallerYa (nodos "material.pieza", un primitivo por malla, sin texturas).
leer(ruta) -> (escena_extras, [pieza]); pieza = {nombre, extras, P (n,3 float64 en metros), N (n,3), I (m,3 int)}
escribir(ruta, escena_extras, piezas): posiciones int16 y normales int8 normalizadas (KHR_mesh_quantization)."""
import json, struct
import numpy as np

_T = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
_C = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}


def leer(ruta):
    d = open(ruta, "rb").read()
    lj = struct.unpack("<I", d[12:16])[0]
    g = json.loads(d[20:20 + lj])
    base = 20 + lj + 8

    def acc(i):
        a = g["accessors"][i]; bv = g["bufferViews"][a["bufferView"]]
        T = np.dtype(_T[a["componentType"]]); c = _C[a["type"]]
        paso = bv.get("byteStride") or T.itemsize * c
        ini = base + bv.get("byteOffset", 0) + a.get("byteOffset", 0)
        crudo = np.frombuffer(d, dtype=np.uint8, count=paso * (a["count"] - 1) + T.itemsize * c, offset=ini)
        idx = (np.arange(a["count"])[:, None] * paso + np.arange(T.itemsize * c)[None, :]).ravel()
        v = crudo[idx].view(T).reshape(a["count"], c).astype(np.float64)
        if a.get("normalized"):
            v = np.maximum(v / {1: 127.0, 2: 32767.0}[T.itemsize], -1.0) if T.kind == "i" else v / (2 ** (8 * T.itemsize) - 1)
        return v

    piezas = []
    for n in g["nodes"]:
        if "mesh" not in n: continue
        pr = g["meshes"][n["mesh"]]["primitives"][0]
        P = acc(pr["attributes"]["POSITION"]) * np.array(n.get("scale", [1, 1, 1])) + np.array(n.get("translation", [0, 0, 0]))
        N = acc(pr["attributes"]["NORMAL"]) if "NORMAL" in pr["attributes"] else None
        I = (acc(pr["indices"]).astype(np.int64).reshape(-1, 3) if "indices" in pr else np.arange(len(P)).reshape(-1, 3))
        piezas.append({"nombre": n["name"], "extras": n.get("extras", {}), "P": P, "N": N, "I": I})
    esc = g.get("scenes", [{}])[g.get("scene", 0)].get("extras", {})
    return esc, piezas


def escribir(ruta, escena_extras, piezas, generador="TallerYa pulir3d"):
    bins, vistas, accs, mallas, nodos = [], [], [], [], []
    pos = 0

    def vista(b, stride=None, target=None):
        nonlocal pos
        relleno = (-pos) % 4
        if relleno: bins.append(b"\0" * relleno); pos += relleno
        v = {"buffer": 0, "byteOffset": pos, "byteLength": len(b)}
        if stride: v["byteStride"] = stride
        if target: v["target"] = target
        bins.append(b); pos += len(b); vistas.append(v)
        return len(vistas) - 1

    for p in piezas:
        P, N, I = p["P"], p["N"], p["I"]
        if len(I) == 0 or len(P) == 0: continue
        mn, mx = P.min(0), P.max(0)
        t = (mn + mx) / 2; s = np.full(3, max(float((mx - mn).max()) / 2, 1e-9))  # escala uniforme, como el formato original
        q = np.zeros((len(P), 4), dtype=np.int16); q[:, :3] = np.round((P - t) / s * 32767).clip(-32767, 32767)
        nn = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
        qn = np.zeros((len(P), 4), dtype=np.int8); qn[:, :3] = np.round(nn * 127).clip(-127, 127)
        ti = np.uint16 if len(P) < 65535 else np.uint32
        vp = vista(q.tobytes(), 8, 34962); vn = vista(qn.tobytes(), 4, 34962); vi = vista(I.astype(ti).tobytes(), None, 34963)
        a0 = len(accs)
        accs.append({"bufferView": vp, "componentType": 5122, "normalized": True, "count": len(P), "type": "VEC3",
                     "min": [int(x) for x in q[:, :3].min(0)], "max": [int(x) for x in q[:, :3].max(0)]})
        accs.append({"bufferView": vn, "componentType": 5120, "normalized": True, "count": len(P), "type": "VEC3"})
        accs.append({"bufferView": vi, "componentType": 5123 if ti is np.uint16 else 5125, "count": int(I.size), "type": "SCALAR"})
        mallas.append({"name": p["nombre"], "primitives": [{"attributes": {"POSITION": a0, "NORMAL": a0 + 1}, "indices": a0 + 2}]})
        n = {"name": p["nombre"], "mesh": len(mallas) - 1, "translation": [float(x) for x in t], "scale": [float(x) for x in s]}
        if p.get("extras"): n["extras"] = p["extras"]
        nodos.append(n)
    esc = {"nodes": list(range(len(nodos)))}
    if escena_extras: esc["extras"] = escena_extras
    g = {"asset": {"version": "2.0", "generator": generador}, "extensionsUsed": ["KHR_mesh_quantization"],
         "extensionsRequired": ["KHR_mesh_quantization"], "scene": 0, "scenes": [esc], "nodes": nodos, "meshes": mallas,
         "accessors": accs, "bufferViews": vistas, "buffers": [{"byteLength": pos}]}
    j = json.dumps(g, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    j += b" " * ((-len(j)) % 4)
    b = b"".join(bins); b += b"\0" * ((-len(b)) % 4)
    g["buffers"][0]["byteLength"] = len(b)
    j = json.dumps(g, separators=(",", ":"), ensure_ascii=False).encode("utf-8"); j += b" " * ((-len(j)) % 4)
    with open(ruta, "wb") as f:
        f.write(struct.pack("<III", 0x46546C67, 2, 12 + 8 + len(j) + 8 + len(b)))
        f.write(struct.pack("<II", len(j), 0x4E4F534A)); f.write(j)
        f.write(struct.pack("<II", len(b), 0x004E4942)); f.write(b)
