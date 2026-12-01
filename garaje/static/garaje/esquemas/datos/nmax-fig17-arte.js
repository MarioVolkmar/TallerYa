/* Arte de la figura 17 de la Yamaha NMAX 155 (brazo trasero y amortiguadores): dibujos propios de TallerYa.
   Vista como en el plano del catálogo, en «caballera»: el soporte del motor a la izquierda, la punta del eje a la derecha y la
   profundidad hacia arriba a la derecha (vector B): el amortiguador del lado del motor queda detrás. Posiciones en datos/nmax-fig17.json. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig17"]=(function(){
"use strict";
const B=[0.5,-0.32];
const f=n=>Math.round(n*10)/10;
function extruir(d,t,fill){const n=Math.max(2,Math.round(t/4));let r=`<path d="${d}" fill-rule="evenodd" transform="translate(${f(B[0]*t)} ${f(B[1]*t)})" fill="${fill}" stroke="#1b2023" stroke-width="1"/>`;
  for(let i=n-1;i>=1;i--)r+=`<path d="${d}" fill-rule="evenodd" transform="translate(${f(B[0]*t*i/n)} ${f(B[1]*t*i/n)})" fill="${fill}"/>`;return r}
function resorte(x1,y1,x2,y2,n,a,col,w=6){ // resorte de lado entre dos puntos
  const dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy),nx=-dy/L,ny=dx/L;let d="";
  for(let i=0;i<=n*2;i++){const t=i/(n*2),s=(i%2?1:-1)*a;d+=(i?"L":"M")+f(x1+dx*t+nx*s)+" "+f(y1+dy*t+ny*s)+" "}
  return `<path d="${d}" fill="none" stroke="${col}" stroke-width="${w}" stroke-linejoin="round"/>`;
}
function circ(x,y,r1,r2){return `M${f(x-r1)} ${y} A${r1} ${r1} 0 1 0 ${f(x+r1)} ${y} A${r1} ${r1} 0 1 0 ${f(x-r1)} ${y} Z`+(r2?` M${f(x-r2)} ${y} A${r2} ${r2} 0 1 1 ${f(x+r2)} ${y} A${r2} ${r2} 0 1 1 ${f(x-r2)} ${y} Z`:"")}

const DEFS=`
<linearGradient id="saAlum" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9dde0"/><stop offset=".55" stop-color="#9aa3a8"/><stop offset="1" stop-color="#5f676c"/></linearGradient>
<linearGradient id="saAcero" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef0f1"/><stop offset=".5" stop-color="#a7aeb2"/><stop offset="1" stop-color="#6c7479"/></linearGradient>
<linearGradient id="saCromo" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5d656a"/><stop offset=".4" stop-color="#f6f8f9"/><stop offset="1" stop-color="#6c7479"/></linearGradient>
<linearGradient id="saNegro" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#16191b"/><stop offset=".45" stop-color="#4a5256"/><stop offset="1" stop-color="#16191b"/></linearGradient>
<linearGradient id="saLado" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d666b"/><stop offset="1" stop-color="#262c30"/></linearGradient>
<filter id="saSombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

/* ---------- contexto: rueda (fig. 23) y motor (caja de la transmisión, fig. 11) ---------- */
function arteCtx(){
  return `<g opacity=".5"><circle cx="668" cy="470" r="170" fill="none" stroke="#3c464b" stroke-width="26"/>
    <circle cx="668" cy="470" r="134" fill="none" stroke="#2c3438" stroke-width="5"/>
    <text x="736" y="668" fill="#7c878c" font-size="15" font-family="Barlow, sans-serif" text-anchor="middle">Rueda (fig. 23)</text>
    <path d="M70 380 Q70 352 100 350 L300 360 Q330 364 330 396 L330 590 Q328 620 296 622 L100 616 Q70 614 70 586 Z" fill="#1b2124" stroke="#3a4246" stroke-width="1.5"/>
    <text x="92" y="650" fill="#7c878c" font-size="15" font-family="Barlow, sans-serif">Motor (fig. 11)</text>
    <path d="M150 70 L780 70 L780 92 L150 92 Z" fill="#1b2124" stroke="#3a4246"/>
    <text x="560" y="62" fill="#7c878c" font-size="15" font-family="Barlow, sans-serif">Chasis</text></g>`;
}
/* ---------- brazo trasero (1): fundido, del soporte del motor (dos pernos) a la punta del eje ---------- */
function arteBrazo(){
  const out=`M214 418 Q216 404 232 404 L446 384 Q466 382 476 392 L622 424 Q660 420 694 438 Q716 470 700 504 Q676 526 640 516 L270 580 Q248 586 236 576 Q218 566 220 548 L226 450 Q214 440 214 418 Z`;
  const hue=`M262 452 L420 418 L380 500 Z M300 540 L420 516 L392 470 Z M450 430 L590 452 L470 494 Z M480 508 L600 474 L606 498 Z`;
  return `<g filter="url(#saSombra)">${extruir(out,16,"#3a4246")}
    <path d="${out}" fill="url(#saAlum)" stroke="#c3cacd" stroke-width="1.4"/><path d="${hue}" fill="#14181a" stroke="#5f676c" stroke-width="1.2"/>
    <path d="${circ(232,428,17,8)}" fill-rule="evenodd" fill="#b9c0c4" stroke="#3a4246"/>
    <path d="${circ(248,558,17,8)}" fill-rule="evenodd" fill="#b9c0c4" stroke="#3a4246"/>
    <path d="${circ(454,404,20,9)}" fill-rule="evenodd" fill="#b9c0c4" stroke="#3a4246"/>
    <path d="${circ(668,470,44,20)}" fill-rule="evenodd" fill="#c9cfd2" stroke="#3a4246"/>
    <path d="M300 470 C420 446 520 440 712 398" fill="none" stroke="#111416" stroke-width="5" opacity=".9"/>
    <text x="520" y="430" fill="#7c878c" font-size="13" font-family="Barlow, sans-serif">manguera del freno</text></g>`;
}
/* ---------- amortiguador (14): ojo de arriba, cuerpo con depósito, resorte con aro de precarga y horquilla de abajo ---------- */
function arteAmort(x1,y1,x2,y2,atras){
  const dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy),ux=dx/L,uy=dy/L,nx=-uy,ny=ux;
  const P=t=>[x1+dx*t,y1+dy*t], [cx,cy]=P(.42), [sx,sy]=P(.2), [ex,ey]=P(.86);
  const op=atras?' opacity=".8"':"";
  const ring=(t,c)=>{const [px,py]=P(t);return `<path d="M${f(px+nx*20)} ${f(py+ny*20)} L${f(px-nx*20)} ${f(py-ny*20)}" stroke="${c}" stroke-width="7" stroke-linecap="round"/>`};
  return `<g filter="url(#saSombra)"${op}>
    <rect x="${f(x1+nx*22+ux*16-9)}" y="${f(y1+ny*22+uy*16)}" width="18" height="70" rx="8" fill="url(#saNegro)" stroke="#5a6266" transform="rotate(${f(Math.atan2(dy,dx)*180/Math.PI-90)} ${f(x1+nx*22+ux*16)} ${f(y1+ny*22+uy*16)})"/>
    <line x1="${f(x1)}" y1="${f(y1)}" x2="${f(cx)}" y2="${f(cy)}" stroke="url(#saNegro)" stroke-width="26" stroke-linecap="round"/>
    <line x1="${f(cx)}" y1="${f(cy)}" x2="${f(ex)}" y2="${f(ey)}" stroke="url(#saCromo)" stroke-width="10"/>
    ${resorte(sx,sy,ex,ey,8,17,"#c9cfd2",5)}
    ${ring(.2,"#8a9398")}${ring(.86,"#5d666b")}
    <path d="${circ(x1,y1,14,6)}" fill-rule="evenodd" fill="#262c30" stroke="#6c7479" stroke-width="2"/>
    <path d="M${f(x2+nx*12-ux*14)} ${f(y2+ny*12-uy*14)} L${f(x2+nx*12+ux*6)} ${f(y2+ny*12+uy*6)} L${f(x2-nx*12+ux*6)} ${f(y2-ny*12+uy*6)} L${f(x2-nx*12-ux*14)} ${f(y2-ny*12-uy*14)} Z" fill="#30373b" stroke="#6c7479"/>
    <circle cx="${f(x2)}" cy="${f(y2)}" r="5" fill="#0d1012"/></g>`;
}

/* ---------- cómo funciona: motor y brazo giran juntos sobre el soporte; los amortiguadores los sostienen ---------- */
const RD="#f08a24", QU="#4aa3d8";
const PV=[80,250], TOP=[330,64], LOW=[360,252], WH=[380,300];
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Vista de lado: el motor y el brazo trasero forman un bloque que gira sobre el soporte del motor; los amortiguadores lo sostienen desde el chasis. A la derecha, el amortiguador de cerca con el aro de precarga y el recorrido de la rueda.</title>
  <style>
    #fn .esq-sa-t{transition:transform .6s ease}
    #fn .esq-sa-c{transition:fill .4s,opacity .4s}
    @media(max-width:700px){#sa-der{transform:translate(-470px,440px)}}
    @media(prefers-reduced-motion:reduce){#fn .esq-sa-t{transition:none}}
  </style>
  <text class="esq-fn-et esq-claro" x="14" y="28">De lado</text>
  <rect x="150" y="44" width="300" height="20" fill="#2a3135" stroke="#4b555a"/>
  <text class="esq-fn-et" x="150" y="96">Chasis</text>
  <line x1="20" y1="392" x2="470" y2="392" stroke="#4b555a" stroke-width="3"/>
  <g id="sa-bloque" class="esq-sa-t" style="transform-origin:${PV[0]}px ${PV[1]}px">
    <path d="M60 236 Q60 216 84 216 L250 224 Q272 228 272 250 L272 310 Q270 330 248 330 L84 326 Q60 324 60 304 Z" fill="#2a3135" stroke="#5a6266"/>
    <text class="esq-fn-et" x="96" y="290">Motor</text>
    <path id="sa-brazo" class="esq-sa-c" d="M250 262 L370 240 Q392 250 392 290 Q388 312 366 312 L262 304 Z" fill="#9aa3a8" stroke="#3a4246"/>
    <circle cx="${WH[0]}" cy="${WH[1]}" r="90" fill="none" stroke="#3c464b" stroke-width="18"/>
    <circle id="sa-rod" class="esq-sa-c" cx="${WH[0]}" cy="${WH[1]}" r="14" fill="#6c7479" stroke="#e3e7e9" stroke-width="2"/>
    <text id="sa-rodT" class="esq-fn-et esq-sa-c" x="290" y="372" opacity="0">Rodamiento</text>
  </g>
  <circle cx="${PV[0]}" cy="${PV[1]}" r="10" fill="${QU}" stroke="#0d1012" stroke-width="2"/>
  <text class="esq-fn-et" x="20" y="200">Soporte</text>
  <g id="sa-amort"></g>
  <g id="sa-der">
    <rect x="490" y="12" width="400" height="420" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="40">Amortiguador</text>
    <g id="sa-cerca"></g>
    <text class="esq-fn-et" x="700" y="120">Precarga</text>
    <text id="sa-pre" class="esq-fn-et esq-claro" x="700" y="150">Posición 1</text>
    <text class="esq-fn-et" x="700" y="230">Recorrido</text>
    <rect x="700" y="246" width="160" height="16" rx="4" fill="#0f1315" stroke="#5a6266"/>
    <rect id="sa-barra" class="esq-sa-c" x="700" y="246" width="0" height="16" rx="4" fill="${RD}"/>
    <text id="sa-pct" class="esq-fn-et esq-claro" x="700" y="296">0 %</text>
    <text id="sa-aceite" class="esq-fn-et esq-sa-c" x="504" y="410" opacity="0">El aceite frena el regreso</text>
  </g>
</svg>`;
function rot(p,g){const a=-g*Math.PI/180,dx=p[0]-PV[0],dy=p[1]-PV[1];return [PV[0]+dx*Math.cos(a)-dy*Math.sin(a),PV[1]+dx*Math.sin(a)+dy*Math.cos(a)]}
function amortSVG(x1,y1,x2,y2,col){
  const [cx,cy]=[x1+(x2-x1)*.45,y1+(y2-y1)*.45];
  return `<line x1="${x1}" y1="${y1}" x2="${f(cx)}" y2="${f(cy)}" stroke="#30373b" stroke-width="22" stroke-linecap="round"/>
    <line x1="${f(cx)}" y1="${f(cy)}" x2="${f(x2)}" y2="${f(y2)}" stroke="#c9cfd2" stroke-width="8"/>
    ${resorte(x1+(x2-x1)*.15,y1+(y2-y1)*.15,x2-(x2-x1)*.08,y2-(y2-y1)*.08,7,15,col,5)}
    <circle cx="${x1}" cy="${y1}" r="9" fill="#262c30" stroke="#6c7479" stroke-width="2"/><circle cx="${f(x2)}" cy="${f(y2)}" r="9" fill="#262c30" stroke="#6c7479" stroke-width="2"/>`;
}
function fnAplicar(s,$){
  const svg=$("sa-amort")&&$("sa-amort").ownerSVGElement; if(!svg)return;
  const g=s.giro||0, col=s.lados?RD:"#c9cfd2";
  $("sa-bloque").style.transform=`rotate(${-g}deg)`;
  const lo=rot(LOW,g); $("sa-amort").innerHTML=amortSVG(TOP[0],TOP[1],lo[0],lo[1],col);
  const L=200-g*8; $("sa-cerca").innerHTML=amortSVG(600,90,600,90+L,s.pre?RD:"#c9cfd2")+(s.pre?`<path d="M578 ${f(90+L*.15)} L622 ${f(90+L*.15)}" stroke="${RD}" stroke-width="8"/>`:"");
  const pc=Math.round(g/9*100); $("sa-barra").setAttribute("width",f(160*pc/100)); $("sa-pct").textContent=pc+" %";
  $("sa-pre").textContent=s.pre?"Posición 2: dura":"Posición 1: estándar";
  $("sa-aceite").style.opacity=s.rebote?1:0;
  const rd=$("sa-rod"); if(!rd.dataset.f)rd.dataset.f=rd.getAttribute("fill"); rd.setAttribute("fill",s.rod?RD:rd.dataset.f); $("sa-rodT").style.opacity=s.rod?1:0;
}
return {defs:DEFS,arteCtx,arteBrazo,arteAmort,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
