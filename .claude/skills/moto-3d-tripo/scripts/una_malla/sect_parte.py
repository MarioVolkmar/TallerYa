# area por sector (24) de una parte del corte en la banda 60-99 % del radio, alrededor de cx,cy
import sys, json, numpy as np
T,n=sys.argv[1],sys.argv[2]; cx,cy=map(float,sys.argv[3].split(','))
V=np.fromfile(f"{T}/c_pos.bin",np.float32).reshape(-1,3); F=np.fromfile(f"{T}/c_idx.bin",np.uint32).reshape(-1,3); L=np.fromfile(f"{T}/c_lab.bin",np.int32)
nom=[p["nombre"] for p in json.load(open(f"{T}/c_partes.json"))["partes"]]; t=V[F[L==nom.index(n)]]; c=t.mean(1)
a=0.5*np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1); r=np.hypot(c[:,0]-cx,c[:,1]-cy); rm=np.percentile(r,99); b=(r>0.6*rm)&(r<rm)
s=((np.arctan2(c[:,1]-cy,c[:,0]-cx)+np.pi)/(2*np.pi)*24).astype(int)%24; h=np.bincount(s[b],a[b],24)
print('rmax %.3f'%rm, ' '.join(f'{v*1e4:.0f}' for v in h))
