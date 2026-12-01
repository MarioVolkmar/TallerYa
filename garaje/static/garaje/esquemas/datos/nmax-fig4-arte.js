/* Arte de la lámina 4 de la NMAX 155 (árbol de levas y cadena de distribución): dibujos propios de TallerYa.
   Vista de lado, con el cilindro acostado (la culata a la izquierda y el cigüeñal a la derecha, como en el plano):
   los piñones de frente, la cadena en el plano del dibujo, las guías a lo largo de sus tramos y el tensor encima.
   El árbol de levas sale hacia «atrás» desde el piñón, así se ven sus tres levas. Cadena, tornillería, rodamiento,
   o-ring y empaque salen de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig4"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const AT=[0.5,-0.32];
function extruir(d,t,pasos,fill){pasos=Math.max(pasos,Math.round(t/4));let r=`<path d="${d}" transform="translate(${f(AT[0]*t)} ${f(AT[1]*t)})" fill="${fill}" stroke="#23282b" stroke-width="1.2"/>`;for(let i=pasos-1;i>=1;i--)r+=`<path d="${d}" transform="translate(${f(AT[0]*t*i/pasos)} ${f(AT[1]*t*i/pasos)})" fill="${fill}"/>`;return r}
/* contorno dentado (piñón de cadena) centrado en x,y */
function dientes(x,y,r,n,h){let d="";for(let i=0;i<n;i++){const a0=i/n*2*Math.PI,a1=(i+.3)/n*2*Math.PI,a2=(i+.55)/n*2*Math.PI,a3=(i+.85)/n*2*Math.PI;
  const P=[[a0,r-h],[a1,r],[a2,r],[a3,r-h]];d+=P.map(([a,rr],k)=>(i===0&&k===0?"M":"L")+f(x+rr*Math.cos(a))+" "+f(y+rr*Math.sin(a))).join(" ")}return d+" Z"}
const circ=(x,y,r)=>`M${f(x+r)} ${f(y)} A${r} ${r} 0 1 0 ${f(x-r)} ${f(y)} A${r} ${r} 0 1 0 ${f(x+r)} ${f(y)} Z`;

const DEFS=`
<linearGradient id="c4Alum" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e6e8"/><stop offset=".45" stop-color="#a7afb4"/><stop offset=".75" stop-color="#c6ccd0"/><stop offset="1" stop-color="#626a6f"/></linearGradient>
<linearGradient id="c4AlumOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#40474b"/></linearGradient>
<linearGradient id="c4Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9ecee"/><stop offset=".5" stop-color="#9aa2a7"/><stop offset="1" stop-color="#5a6166"/></linearGradient>
<linearGradient id="c4Eje" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f3f4"/><stop offset=".35" stop-color="#b9c0c4"/><stop offset="1" stop-color="#4d555a"/></linearGradient>
<linearGradient id="c4Guia" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a5257"/><stop offset="1" stop-color="#1f2427"/></linearGradient>
<linearGradient id="c4Patin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9c79a"/><stop offset="1" stop-color="#8f7c4f"/></linearGradient>
<linearGradient id="c4Negro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6a7177"/><stop offset=".5" stop-color="#3a3f44"/><stop offset="1" stop-color="#1b1e21"/></linearGradient>
<filter id="c4Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

/* ---------- contexto: silueta de la culata y el cilindro (fig. 1) y el piñón del cigüeñal (fig. 2) ---------- */
const CP=[230,300], CC=[710,340];
function arteMotor(){
  return `<g opacity=".5" pointer-events="none">
    <path d="M120 170 Q120 150 140 150 L380 150 L380 450 L140 450 Q120 450 120 430 Z" fill="#1d2326" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>
    <path d="M380 180 L640 200 L640 420 L380 430 Z" fill="#181d20" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>
    <circle cx="${CC[0]}" cy="${CC[1]}" r="74" fill="#181d20" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>
    <path d="${dientes(CC[0],CC[1],26,17,4)}" fill="#59636a" stroke="#2a3034"/><circle cx="${CC[0]}" cy="${CC[1]}" r="9" fill="#14181a"/>
  </g>
  <text class="esq-ctx-et" x="132" y="472" fill="#8d979d" font-size="17">Culata (fig. 1)</text>
  <text class="esq-ctx-et" x="430" y="452" fill="#8d979d" font-size="17">Cilindro</text>
  <text class="esq-ctx-et" x="652" y="440" fill="#8d979d" font-size="17">Cigüeñal (fig. 2)</text>`;
}
/* ---------- árbol de levas (1): eje que entra hacia «atrás» desde el piñón, con tres levas y el apoyo del fondo ---------- */
function arteArbol(){
  const [x,y]=CP, at=(t)=>[x+AT[0]*t,y+AT[1]*t];
  const [x1,y1]=at(40),[x2,y2]=at(236);
  const ang=Math.atan2(AT[1],AT[0])*180/Math.PI;
  const leva=(t,giro,col)=>{const [cx,cy]=at(t);return `<g transform="translate(${f(cx)} ${f(cy)}) rotate(${giro})"><path d="M-15 0 A15 15 0 0 1 15 0 L7 27 A7 7 0 0 1 -7 27 Z" fill="${col}" stroke="#23282b" stroke-width="1.2"/><circle r="15" fill="${col}" stroke="#23282b" stroke-width="1.2"/></g>`};
  return `<g filter="url(#c4Sombra)">
    <g transform="translate(${f(x1)} ${f(y1)}) rotate(${f(ang)})"><rect x="0" y="-11" width="${f(Math.hypot(x2-x1,y2-y1))}" height="22" rx="6" fill="url(#c4Eje)" stroke="#23282b" stroke-width="1.2"/></g>
    ${leva(96,200,"url(#c4Acero)")}${leva(130,-20,"url(#c4Acero)")}${leva(164,150,"url(#c4Acero)")}
    ${(()=>{const [cx,cy]=at(222);return `<ellipse cx="${f(cx)}" cy="${f(cy)}" rx="17" ry="19" fill="url(#c4Eje)" stroke="#23282b" stroke-width="1.2"/>`})()}
  </g>`;
}
/* ---------- piñón del árbol con el descompresor (4): piñón de cadena con el contrapeso y su resorte en la cara ---------- */
function artePinon(){
  const [x,y]=CP, D=dientes(x,y,64,34,6)+circ(x,y,14);
  const ali=[0,1,2].map(i=>{const a=(i/3+.17)*2*Math.PI;return circ(x+40*Math.cos(a),y+40*Math.sin(a),8)}).join("");
  return `<g filter="url(#c4Sombra)">
    ${extruir(D+ali,8,3,"#4a5358")}
    <path d="${D}${ali}" fill="url(#c4Acero)" fill-rule="evenodd" stroke="#1b2023" stroke-width="1"/>
    <circle cx="${x}" cy="${y}" r="52" fill="none" stroke="#5d666b" stroke-width="1.4"/>
    <path d="M${x-30} ${y-30} Q${x-6} ${y-44} ${x+16} ${y-34} L${x+10} ${y-22} Q${x-6} ${y-28} ${x-22} ${y-20} Z" fill="url(#c4AlumOsc)" stroke="#23282b"/>
    <path d="M${x+18} ${y-30} q6 6 0 12 q-6 6 0 12" fill="none" stroke="#c9ced1" stroke-width="2"/>
    <path d="M${x} ${y-64} l-5 -9 l10 0 Z" fill="#f2e6c8"/>
  </g>`;
}
/* ---------- leva del descompresor (5): pieza chica con el pasador que levanta la válvula al arrancar ---------- */
function arteLevaDesc(){
  const [x,y]=[CP[0]-28,CP[1]+30];
  return `<g><path d="M${x-11} ${y-6} L${x+9} ${y-10} Q${x+15} ${y-4} ${x+10} ${y+4} L${x-8} ${y+8} Q${x-15} ${y+2} ${x-11} ${y-6} Z" fill="url(#c4Alum)" stroke="#23282b" stroke-width="1.2"/>
    <circle cx="${x-4}" cy="${y}" r="3.4" fill="#2b3135"/></g>`;
}
/* ---------- guía fija (8): patín recto bajo el tramo de abajo de la cadena ---------- */
function arteGuiaFija(){
  const P="M300 380 Q470 392 640 382 L640 396 Q470 408 300 396 Z";
  return `<g filter="url(#c4Sombra)">${extruir(P,10,3,"#262c30")}<path d="${P}" fill="url(#c4Guia)" stroke="#9aa2a7" stroke-width="1.2"/>
    <path d="M304 380 Q470 392 636 382" fill="none" stroke="url(#c4Patin)" stroke-width="4"/>
    <circle cx="318" cy="390" r="4" fill="#14181a"/><circle cx="624" cy="390" r="4" fill="#14181a"/></g>`;
}
/* ---------- guía móvil (9): patín curvo sobre el tramo de arriba, que gira en su perno al lado del cigüeñal ---------- */
function arteGuiaMovil(){
  const P="M292 236 Q470 238 668 290 L668 306 Q470 256 292 250 Z";
  return `<g filter="url(#c4Sombra)">${extruir(P,10,3,"#262c30")}<path d="${P}" fill="url(#c4Guia)" stroke="#9aa2a7" stroke-width="1.2"/>
    <path d="M296 250 Q470 256 664 304" fill="none" stroke="url(#c4Patin)" stroke-width="4"/>
    <circle cx="656" cy="296" r="9" fill="#2b3135" stroke="#9aa2a7"/>
    <rect x="388" y="232" width="28" height="7" rx="2" fill="#5d666b"/></g>`;
}
/* ---------- tensor (11): cuerpo con brida de dos tornillos, tapón arriba y émbolo que baja hasta la guía ---------- */
function arteTensor(){
  const x=402,y=196;
  return `<g filter="url(#c4Sombra)">
    <rect x="${x-6}" y="${y+30}" width="12" height="14" fill="url(#c4Acero)" stroke="#23282b"/>
    <path d="M${x-44} ${y+18} L${x+44} ${y+18} L${x+44} ${y+30} L${x-44} ${y+30} Z" fill="url(#c4AlumOsc)" stroke="#23282b"/>
    <rect x="${x-17}" y="${y-36}" width="34" height="56" rx="5" fill="url(#c4Alum)" stroke="#23282b" stroke-width="1.3"/>
    <rect x="${x-11}" y="${y-48}" width="22" height="14" rx="3" fill="url(#c4Acero)" stroke="#23282b"/>
    <path d="M${x-14} ${y-28} L${x+14} ${y-28}" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>
  </g>`;
}

/* ================= «Cómo funciona»: la cadena, los piñones, el tensor y una válvula con su leva ================= */
const K1=[110,150],R1=48,K2=[380,250],R2=24;
function vuelta(c1,r1,c2,r2){const dx=c2[0]-c1[0],dy=c2[1]-c1[1],d=Math.hypot(dx,dy),th=Math.atan2(dy,dx),al=Math.acos((r1-r2)/d);
  const p=(c,r,a)=>[c[0]+r*Math.cos(a),c[1]+r*Math.sin(a)],a1=th-al,a2=th+al;
  const A1=p(c1,r1,a1),B1=p(c2,r2,a1),B2=p(c2,r2,a2),A2=p(c1,r1,a2);
  return `M${f(A1[0])} ${f(A1[1])} L${f(B1[0])} ${f(B1[1])} A${r2} ${r2} 0 0 1 ${f(B2[0])} ${f(B2[1])} L${f(A2[0])} ${f(A2[1])} A${r1} ${r1} 0 1 1 ${f(A1[0])} ${f(A1[1])} Z`}
const CAD=vuelta(K1,R1,K2,R2);
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">La distribución de lado: el piñón del cigüeñal arrastra la cadena, el piñón del árbol de levas gira a la mitad, el tensor empuja la guía móvil y, a la derecha, el ángulo del cigüeñal y del árbol, el émbolo del tensor y una válvula de escape con su leva, el balancín y el descompresor</title>
  <style>@media(prefers-reduced-motion:reduce){#fn *{transition:none!important}}</style>
  <text class="esq-fn-et esq-claro" x="14" y="30">La distribución, de lado</text>
  <path d="M40 70 L300 70 L300 300 L40 300 Z" fill="#1a2023" stroke="#3b454b" stroke-dasharray="6 5"/>
  <path d="${CAD}" fill="none" stroke="#14181a" stroke-width="12"/>
  <path id="fn4-cad" d="${CAD}" fill="none" stroke="#9aa3a8" stroke-width="8" stroke-dasharray="5 4" style="transition:stroke-dashoffset .05s"/>
  <g id="fn4-p1" style="transform-origin:${K1[0]}px ${K1[1]}px"><path d="${dientes(K1[0],K1[1],R1,30,5)}" fill="#b9c0c4" stroke="#2a3034"/><circle cx="${K1[0]}" cy="${K1[1]}" r="10" fill="#2a3034"/><circle cx="${K1[0]}" cy="${K1[1]-34}" r="5" fill="#f08a24"/></g>
  <g id="fn4-p2" style="transform-origin:${K2[0]}px ${K2[1]}px"><path d="${dientes(K2[0],K2[1],R2,15,4)}" fill="#b9c0c4" stroke="#2a3034"/><circle cx="${K2[0]}" cy="${K2[1]}" r="7" fill="#2a3034"/><circle cx="${K2[0]}" cy="${K2[1]-15}" r="4" fill="#f08a24"/></g>
  <path d="M150 92 Q260 98 372 214" fill="none" stroke="#3a4247" stroke-width="10" stroke-linecap="round"/>
  <path d="M150 210 Q260 228 360 270" fill="none" stroke="#3a4247" stroke-width="10" stroke-linecap="round"/>
  <g id="fn4-tens"><rect x="196" y="40" width="30" height="40" rx="4" fill="#a7afb4" stroke="#2a3034"/><rect id="fn4-emb" x="205" y="80" width="12" height="16" fill="#e9ecee" stroke="#2a3034"/></g>
  <text class="esq-fn-et" x="16" y="236" data-ym="240">Piñón del árbol</text>
  <text class="esq-fn-et" x="300" y="300" data-xm="250" data-ym="292">Cigüeñal</text>
  <text class="esq-fn-et" x="236" y="58">Tensor</text>
  <text class="esq-fn-et" x="300" y="128" data-xm="292">Guía móvil</text>
  <text class="esq-fn-et" x="158" y="264">Guía fija</text>
  <text class="esq-fn-et" x="228" y="166">Cadena</text>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="160" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="68">Cigüeñal</text><text class="esq-fn-et esq-claro" id="fn4-a1" x="660" y="68">0°</text>
    <text class="esq-fn-et esq-claro" x="504" y="100">Árbol de levas</text><text class="esq-fn-et esq-claro" id="fn4-a2" x="660" y="100">0°</text>
    <text class="esq-fn-et esq-claro" x="504" y="132">Arranque</text><text class="esq-fn-et esq-claro" id="fn4-rpm" x="660" y="132">motor en marcha</text>
    <text class="esq-fn-et esq-claro" x="504" y="164">Émbolo del tensor</text><text class="esq-fn-et esq-claro" id="fn4-mm" x="720" y="164">nuevo</text>
    <rect x="504" y="178" width="372" height="10" rx="5" fill="#2b3135"/><rect id="fn4-barra" x="504" y="178" width="60" height="10" rx="5" fill="#4aa3d8"/>
    <rect x="490" y="212" width="400" height="220" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="238">Válvula de escape</text>
    <g id="fn4-leva" style="transform-origin:600px 258px"><path d="M585 258 A15 15 0 0 1 615 258 L607 286 A8 8 0 0 1 593 286 Z" fill="#b9c0c4" stroke="#2a3034"/><circle cx="600" cy="258" r="15" fill="#b9c0c4" stroke="#2a3034"/></g>
    <g id="fn4-bal" style="transform-origin:676px 300px"><rect x="586" y="292" width="96" height="14" rx="7" fill="#8d979d" stroke="#2a3034"/><circle cx="676" cy="299" r="5" fill="#2a3034"/></g>
    <circle id="fn4-desc" cx="600" cy="244" r="5" fill="#f08a24" opacity="0" style="transition:opacity .3s"/>
    <g id="fn4-val"><rect x="596" y="312" width="8" height="80" fill="#c9ced1"/><path d="M580 398 L620 398 L608 390 L592 390 Z" fill="#c9ced1" stroke="#40474c"/></g>
    <path d="M560 404 L586 404 M614 404 L640 404" stroke="#59646a" stroke-width="5"/>
    <text class="esq-fn-et" x="624" y="262">Leva</text><text class="esq-fn-et" x="690" y="300">Balancín</text>
    <text class="esq-fn-et" x="660" y="340" id="fn4-vtxt">cerrada</text>
    <text class="esq-fn-et" x="660" y="400">Asiento</text>
  </g>
</svg>`;
let est={ang:0,anim:0};
function dibujar(s,ang){
  const $=id=>document.getElementById(id); if(!$("fn4-p1"))return;
  const a=((ang%720)+720)%720, cam=a/2;
  $("fn4-p2").style.transform=`rotate(${f(ang)}deg)`;$("fn4-p1").style.transform=`rotate(${f(ang/2)}deg)`;
  $("fn4-cad").style.strokeDashoffset=f(-ang/360*2*Math.PI*R2);
  $("fn4-leva").style.transform=`rotate(${f(cam+90)}deg)`;
  const lift=a>=540?10*Math.sin(Math.PI*(a-540)/180):0, dl=s.desc&&a>=200&&a<=350?2.5:0, L=Math.max(lift,dl);
  $("fn4-val").setAttribute("transform",`translate(0 ${f(L)})`);$("fn4-bal").style.transform=`rotate(${f(-L/76*57.3)}deg)`;
  $("fn4-desc").style.opacity=s.desc?1:0;
  $("fn4-vtxt").textContent=dl>lift&&dl>0?"un poco abierta":L>1?"abierta":"cerrada";
  $("fn4-a1").textContent=Math.round(a)+"°";$("fn4-a2").textContent=Math.round(cam)+"°";
}
function fnAplicar(s,$){
  const quieto=matchMedia("(prefers-reduced-motion:reduce)").matches;
  const t=s.tens||0;$("fn4-emb").setAttribute("height",f(16+14*t));$("fn4-barra").setAttribute("width",f(60+300*t));
  $("fn4-mm").textContent=t>.9?"al final: cambiar":t>.3?"salió más":"nuevo";
  $("fn4-rpm").textContent=s.desc?"dando arranque":"motor en marcha";
  clearTimeout(est.anim);
  const ini=est.ang, fin=s.ang, t0=performance.now(), dur=quieto?0:Math.min(1800,300+Math.abs(fin-ini)*2.5);
  const paso=()=>{const p=dur?Math.min(1,(performance.now()-t0)/dur):1, e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;est.ang=ini+(fin-ini)*e;dibujar(s,est.ang);
    if(p<1)est.anim=setTimeout(paso,16)};
  paso();
}
return {defs:DEFS,arteMotor,arteArbol,artePinon,arteLevaDesc,arteGuiaFija,arteGuiaMovil,arteTensor,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
