# normal (PCA) de cada llanta del corte: dice si Tripo la dejo girada (en y) o ladeada (en x)
import sys, json, numpy as np
T=sys.argv[1]; V=np.fromfile(f"{T}/c_pos.bin",np.float32).reshape(-1,3); F=np.fromfile(f"{T}/c_idx.bin",np.uint32).reshape(-1,3); L=np.fromfile(f"{T}/c_lab.bin",np.int32)
nom=[p["nombre"] for p in json.load(open(f"{T}/c_partes.json"))["partes"]]
for n in ("caucho.llanta_del","caucho.llanta_tras","rin.rin_del","rin.rin_tras"):
    i=nom.index(n); P=V[np.unique(F[L==i])]; P=P-P.mean(0); w,v=np.linalg.eigh(P.T@P); nn=v[:,0]*np.sign(v[2,0])
    print(n, 'normal', nn.round(3), 'giro en y (steer) %.1f°'%np.degrees(np.arctan2(nn[0],nn[2])), 'ladeo en x %.1f°'%np.degrees(np.arctan2(nn[1],nn[2])))
