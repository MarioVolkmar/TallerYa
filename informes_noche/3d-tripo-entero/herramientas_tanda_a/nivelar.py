# nivelar.py T grados : gira la moto entera alrededor del eje x (alabeo) sobre s_pos/s_nor (Tripo la dejo inclinada).
# Rotacion rigida de todo el modelo: no cambia la geometria.  y' = y cos a - z sen a ; z' = y sen a + z cos a
import sys, numpy as np
T=sys.argv[1]; a=np.radians(float(sys.argv[2])); c,s=np.cos(a),np.sin(a); R=np.array([[1,0,0],[0,c,-s],[0,s,c]],np.float32)
for f in ('pos','nor'):
    P=np.fromfile(f'{T}/w_{f}.bin',np.float32).reshape(-1,3)@R.T
    if f=='pos': P[:,1]-=P[:,1].min()
    P.astype(np.float32).tofile(f'{T}/s_{f}.bin')
print('nivelado', sys.argv[2])
