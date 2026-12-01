# ajuste de circulo con toda la vuelta (sin sectores contaminados) y redondez resultante
import sys; sys.path.insert(0, sys.argv[1])
import rend, numpy as np
P,N,C,I=rend.cargar(sys.argv[2]); x,y,z=P.T.astype(float); az=abs(z)
cx,cy,R=map(float,sys.argv[3].split(',')); excl=[tuple(map(float,e.split(':'))) for e in sys.argv[4:]]
for _ in range(4):
    r=np.hypot(x-cx,y-cy); a=np.degrees(np.arctan2(y-cy,x-cx))
    m=(az<0.02)&(abs(r-R)<0.025)
    for a0,a1 in excl: m&=~((a>=a0)&(a<a1))
    A=np.c_[2*x[m],2*y[m],np.ones(m.sum())]; s=np.linalg.lstsq(A,x[m]**2+y[m]**2,rcond=None)[0]
    cx,cy,R=s[0],s[1],np.sqrt(s[2]+s[0]**2+s[1]**2)
r=np.hypot(x-cx,y-cy); a=np.degrees(np.arctan2(y-cy,x-cx)); m=(az<0.03)&(abs(r-R)<0.03)
mx=[r[m&(a>=s)&(a<s+15)].max() for s in range(-180,180,15) if (m&(a>=s)&(a<s+15)).sum()]
print(f'centro ({cx:.4f},{cy:.4f}) R={R:.4f}  max por sector min {min(mx):.3f} max {max(mx):.3f}')
print(' '.join(f'{v:.3f}' for v in mx))
