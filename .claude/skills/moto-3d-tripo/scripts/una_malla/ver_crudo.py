import sys; sys.path.insert(0, sys.argv[1])
import rend, numpy as np
T=sys.argv[2]; P,N,C,I=rend.cargar(T)
col=np.full((len(I),3),0.7,np.float32)
ims=[rend.vista(P,N,I,col,v,float(e),eval(c)) for v,e,c in [x.split(';') for x in sys.argv[4].split('+')]]
rend.lamina(ims, sys.argv[3], cols=2)
