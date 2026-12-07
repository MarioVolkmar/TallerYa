// Mide la cara del portaplaca del GLB y propone la "placa" de la ficha (c, incl). Se inyecta con PRE en capturar_qs.py:
//   PRE="const Y0=0.5,Y1=0.68,YC=0.6,SEP=0.008; $(cat placa_portaplaca.js)"
// Y0-Y1: alto de la cara plana del portaplaca (sin bloques ni reflector), YC: centro de la placa, SEP: separación (m).
// Rayos horizontales desde atrás en z -0,03/0/0,03 sin la placa; ajusta x = a + b·y; sale en userData.glb (línea "ok").
{ const R=v._moto.raiz, pl=v._moto.placa; R.updateMatrixWorld(true);
  const T=await import(JSON.parse(document.querySelector('script[type=importmap]').textContent).imports.three);
  const rc=new T.Raycaster(), P=[]; if(pl) pl.traverse(o=>o.visible=false);
  for(const z of [-0.03,0,0.03]) for(let y=Y0;y<=Y1+1e-6;y+=0.01){
    const o=R.localToWorld(new T.Vector3(-2,y,z)), d=R.localToWorld(new T.Vector3(0,y,z)).sub(o).normalize(); rc.set(o,d);
    const h=rc.intersectObject(R,true).find(q=>q.object.visible&&!/caucho|rin/.test(q.object.name||''));
    if(h) P.push([y,R.worldToLocal(h.point.clone()).x]); }
  if(pl) pl.traverse(o=>o.visible=true);
  const n=P.length, my=P.reduce((s,p)=>s+p[0],0)/n, mx=P.reduce((s,p)=>s+p[1],0)/n;
  const b=P.reduce((s,p)=>s+(p[0]-my)*(p[1]-mx),0)/P.reduce((s,p)=>s+(p[0]-my)**2,0), a=mx-b*my, ang=Math.atan(b);
  const err=Math.max(...P.map(p=>Math.abs(p[1]-(a+b*p[0])))), a2=Math.min(...P.map(p=>p[1]-b*p[0])); // a2: envolvente (lo más saliente)
  // la cara de atrás de la placa queda a SEP de lo más saliente del portaplaca, medida en perpendicular (+3 mm de media caja)
  const x=a2+b*YC-(SEP+0.003)/Math.cos(ang);
  R.userData.glb=JSON.stringify({placa:{c:[+x.toFixed(3),YC,0],incl:+(-ang).toFixed(2)},puntos:n,desvio_max_mm:+(err*1000).toFixed(1)}); }
