# radio maximo de la banda (plano medio) por sector de 15 grados, para cada rueda (cx,cy,R)
import sys; sys.path.insert(0, sys.argv[1])
import rend, numpy as np
P,N,C,I=rend.cargar(sys.argv[2]); x,y,z=P.T.astype(float); az=abs(z)
for arg in sys.argv[3:]:
    cx,cy,R=map(float,arg.split(','))
    r=np.hypot(x-cx,y-cy); a=np.degrees(np.arctan2(y-cy,x-cx))
    m=(az<0.03)&(r>R-0.04)&(r<R+0.06)
    out=[]
    for s in range(-180,180,15):
        mm=m&(a>=s)&(a<s+15)
        out.append(f'{s}:{np.percentile(r[mm],50):.3f}/{r[mm].max():.3f}' if mm.sum() else f'{s}:-')
    print(arg,' '.join(out))
