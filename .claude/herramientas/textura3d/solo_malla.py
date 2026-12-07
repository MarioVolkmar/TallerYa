"""Deja solo posición, normal e índices de un Tripo de una malla, soldado por posición: sin las costuras de su UV el
simplificado llega al peso con menos error.  python -I solo_malla.py <weld.glb> <salida.glb>"""
import sys, json, struct
import numpy as np
d = open(sys.argv[1], "rb").read(); n = struct.unpack("<I", d[12:16])[0]; g = json.loads(d[20:20 + n]); b = 28 + n
def at(i, t, c):
    a = g["accessors"][i]; v = g["bufferViews"][a["bufferView"]]; s = np.dtype(t).itemsize
    return np.ndarray((a["count"], c), t, d, b + v.get("byteOffset", 0) + a.get("byteOffset", 0), (v.get("byteStride", s * c), s)).copy()
P, N, I, o = [], [], [], 0
for m in g["meshes"]:
    for p in m["primitives"]:
        x = at(p["attributes"]["POSITION"], np.float32, 3); P.append(x); N.append(at(p["attributes"]["NORMAL"], np.float32, 3))
        I.append(at(p["indices"], {5125: np.uint32, 5123: np.uint16}[g["accessors"][p["indices"]]["componentType"]], 1).reshape(-1, 3).astype(np.int64) + o); o += len(x)
P, N, I = np.vstack(P), np.vstack(N), np.vstack(I)
Q, inv = np.unique(np.round(P, 5), axis=0, return_inverse=True); inv = inv.ravel(); J = inv[I]; J = J[(J[:, 0] != J[:, 1]) & (J[:, 1] != J[:, 2]) & (J[:, 2] != J[:, 0])]
NQ = np.stack([np.bincount(inv, N[:, c], len(Q)) for c in range(3)], 1); NQ /= np.maximum(np.linalg.norm(NQ, axis=1, keepdims=True), 1e-9)
us, J = np.unique(J, return_inverse=True); J = J.reshape(-1, 3)
A, B, C = Q[us].astype(np.float32), NQ[us].astype(np.float32), J.astype(np.uint32); bs = [A.tobytes(), B.tobytes(), C.tobytes()]; of = np.cumsum([0] + [len(x) for x in bs])
G = {"asset": {"version": "2.0"}, "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"mesh": 0}], "meshes": [{"primitives": [{"attributes": {"POSITION": 0, "NORMAL": 1}, "indices": 2}]}],
     "accessors": [{"bufferView": 0, "componentType": 5126, "count": len(A), "type": "VEC3", "min": A.min(0).tolist(), "max": A.max(0).tolist()}, {"bufferView": 1, "componentType": 5126, "count": len(A), "type": "VEC3"},
                   {"bufferView": 2, "componentType": 5125, "count": C.size, "type": "SCALAR"}], "bufferViews": [{"buffer": 0, "byteOffset": int(of[i]), "byteLength": len(bs[i])} for i in range(3)], "buffers": [{"byteLength": int(of[3])}]}
js = json.dumps(G).encode(); js += b" " * (-len(js) % 4); bb = b"".join(bs)
open(sys.argv[2], "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(bb)) + struct.pack("<II", len(js), 0x4E4F534A) + js + struct.pack("<II", len(bb), 0x004E4942) + bb)
