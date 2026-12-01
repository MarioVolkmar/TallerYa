# zona.py T "expr numpy con x,y,z,nx,ny,nz,az" : caja y percentiles de lo seleccionado
import sys, numpy as np
T=sys.argv[1]; P=np.fromfile(f'{T}/s_pos.bin',np.float32).reshape(-1,3); N=np.fromfile(f'{T}/s_nor.bin',np.float32).reshape(-1,3)
x,y,z=P.T; nx,ny,nz=N.T; az=abs(z)
for e in sys.argv[2:]:
    m=eval(e); print(e,'n',m.sum())
    if m.sum(): print('  x',np.percentile(x[m],[0,5,50,95,100]).round(3),' y',np.percentile(y[m],[0,5,50,95,100]).round(3),' z',np.percentile(z[m],[0,5,50,95,100]).round(3))
