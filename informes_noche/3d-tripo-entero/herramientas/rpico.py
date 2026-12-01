import sys; sys.path.insert(0, sys.argv[1])
import rend, numpy as np
P,N,C,I=rend.cargar(sys.argv[2]); x,y,z=P.T.astype(float)
cx,cy=map(float,sys.argv[3].split(','))
r=np.hypot(x-cx,y-cy)
for zz in sys.argv[4:]:
    a,b=map(float,zz.split(':')); m=(z>a)&(z<b)&(r<0.25)
    h,e=np.histogram(r[m],bins=np.arange(0,0.25,0.01)); print(zz,' '.join(f'{ee:.2f}:{hh}' for ee,hh in zip(e,h) if hh))
