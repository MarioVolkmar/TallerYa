# sectores.py T regla cx cy : radio max y p50 de la parte por sector de 15 grados
import sys, json, numpy as np
T,reg=sys.argv[1],sys.argv[2]; cx,cy=float(sys.argv[3]),float(sys.argv[4])
V=np.fromfile(f'{T}/c_pos.bin',np.float32).reshape(-1,3); F=np.fromfile(f'{T}/c_idx.bin',np.uint32).reshape(-1,3); L=np.fromfile(f'{T}/c_lab.bin',np.int32)
nom=[p['nombre'] for p in json.load(open(f'{T}/c_partes.json'))['partes']]; p=V[np.unique(F[L==nom.index(reg)])]
a=np.degrees(np.arctan2(p[:,1]-cy,p[:,0]-cx)); d=np.hypot(p[:,0]-cx,p[:,1]-cy)
print(reg,' '.join(f'{s}:{d[(a>=s)&(a<s+15)].max():.3f}' if ((a>=s)&(a<s+15)).any() else f'{s}:-' for s in range(-180,180,15)))
