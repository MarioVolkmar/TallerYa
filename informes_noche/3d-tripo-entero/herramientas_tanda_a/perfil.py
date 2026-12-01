# perfil.py T xd yd xt yt : radio de llanta y perfil |z| por radio (mitad baja)
import sys, numpy as np
T=sys.argv[1]; P=np.fromfile(f'{T}/s_pos.bin',np.float32).reshape(-1,3); x,y,z=P.T; az=abs(z)
for nom,cx,cy,R0 in (("del",*map(float,sys.argv[2:5])),("tras",*map(float,sys.argv[5:8]))):
    R=R0
    for ven in (0.03,0.02,0.015):
        m=(az<0.02)&(y<cy)&(abs(np.hypot(x-cx,y-cy)-R)<ven); A=np.c_[2*x[m],2*y[m],np.ones(m.sum())]; s=np.linalg.lstsq(A,x[m]**2+y[m]**2,rcond=None)[0]
        cx,cy,R=s[0],s[1],np.sqrt(s[2]+s[0]**2+s[1]**2)
    r=np.hypot(x-cx,y-cy); b=y<cy-0.03
    print(nom,'centro',round(cx,3),round(cy,3),'R',round(R,3))
    print('  r:azp90', ' '.join(f'{a:.2f}:{np.percentile(az[b&(r>a)&(r<a+0.01)],90):.3f}' for a in np.arange(0.04,R+0.01,0.01) if (b&(r>a)&(r<a+0.01)).sum()>5))
    for lado,sg in (('+z',1),('-z',-1)):
        mm=b&(sg*z>0.025)&(r<0.16)
        h=np.histogram(r[mm],bins=8,range=(0,0.16))[0]; print('  ',lado,'r<0.16 hist',h.tolist(), 'zmed',np.round(np.median(sg*z[mm]),3) if mm.any() else '-')
