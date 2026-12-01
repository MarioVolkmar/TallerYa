# |z| por radio (abajo del eje) con centro fijo dado: cx,cy
import sys; sys.path.insert(0, sys.argv[1])
import rend, numpy as np
P,N,C,I=rend.cargar(sys.argv[2]); x,y,z=P.T.astype(float); az=abs(z)
for arg in sys.argv[3:]:
    cx,cy=map(float,arg.split(',')); r=np.hypot(x-cx,y-cy); bajo=y<cy-0.05
    print(arg,' '.join(f'{a:.2f}:{np.percentile(az[bajo&(r>a)&(r<a+0.01)],50):.3f}/{np.percentile(az[bajo&(r>a)&(r<a+0.01)],90):.3f}' for a in np.arange(0.14,0.30,0.01) if (bajo&(r>a)&(r<a+0.01)).sum()))
