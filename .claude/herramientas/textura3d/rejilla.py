import sys
from PIL import Image,ImageDraw
# Rejilla en metros del visor sobre una vista de ver.py (para leer los polígonos de las zonas de la ficha).
#   RW=2400 blender -b --factory-startup --python ver.py -- C:/…/modelo.glb C:/…/v 0/0,90/0,180/0,270/0 flat > log   (el log trae CAJA)
#   python rejilla.py v_270_0.png <az 0|90|180|270> salida.jpg x0 x1 y0 y1 <ESC> <CX> <y0> <xmin xmax ymin ymax zmin zmax de CAJA, ejes de Blender>
# En frente y atrás (az 0 y 180) el eje horizontal es la z del visor (izquierda de la moto = +).
src,az,out,x0,x1,y0,y1,E,CX,Y0=sys.argv[1],int(sys.argv[2]),sys.argv[3],*map(float,sys.argv[4:11]); B=list(map(float,sys.argv[11:17]))
im=Image.open(src).convert('RGB').point([int(255*(i/255)**.45) for i in range(256)]*3);W,H=im.size
ce=((B[0]+B[1])/2,(B[4]+B[5])/2-Y0);s=1.05*max(B[1]-B[0],B[3]-B[2],B[5]-B[4])*E; px=W/s
def u(m): # m: x (lados) o z visor (frente/atras)
  if az in(270,90):
    d=(m/E+CX-ce[0])*E; return W/2+(d if az==270 else -d)*px
  # z visor = -z gltf ; blender Y = -z gltf = z visor; az 0 camara +X: derecha imagen = +Y
  return W/2+(m if az==0 else -m)*px
def v(m): return H/2-(m-ce[1]*E)*px
a,b=sorted((u(x0),u(x1)));c,d=sorted((v(y0),v(y1)))
K=1100/(b-a);im=im.crop((int(a),int(c),int(b),int(d))).resize((1100,int((d-c)*K)),Image.LANCZOS);D=ImageDraw.Draw(im)
def rg(p,q):
  k=round(p/.05);return [i*.05 for i in range(k,round(q/.05)+1)]
for m in rg(x0,x1):
  t=(u(m)-a)*K;D.line((t,0,t,im.height),fill=(255,0,0) if round(m*20)%2==0 else (255,170,60));D.text((t+1,0),f'{m:.2f}',fill=(200,0,0))
for m in rg(y0,y1):
  t=(v(m)-c)*K;D.line((0,t,1100,t),fill=(255,0,0) if round(m*20)%2==0 else (255,170,60));D.text((0,t+1),f'{m:.2f}',fill=(255,255,0))
im.save(out,quality=85)
