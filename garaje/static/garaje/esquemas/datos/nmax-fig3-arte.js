/* Arte de la lámina 3 de la NMAX 155 (válvulas y balancines): dibujos propios de TallerYa.
   Vista simplificada de lado de la culata, con las válvulas de pie: admisión a la izquierda, escape a la derecha y
   el árbol de levas (fig. 4) arriba al centro como contexto. Cada balancín gira en su eje (ejes de frente, hacia el
   lector) y empuja su válvula con el tornillo de ajuste. Resortes, platillos, seguros, retenes, tornillos y tuercas
   salen de piezas-comunes.js con el eje en el plano del dibujo. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig3"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const VI=220, VE=580, K=[400,176];
const PA=[290,128], RA=[364,160], AA=[VI,176];   // balancín de admisión: eje, rodillo, punta del tornillo
const PE=[510,128], RE=[436,160], AE=[VE,176];   // balancín de escape

const DEFS=`
<linearGradient id="v3Acero" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef1f2"/><stop offset=".45" stop-color="#a3abb0"/><stop offset=".75" stop-color="#c9cfd2"/><stop offset="1" stop-color="#5d656a"/></linearGradient>
<linearGradient id="v3AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9aa2a7"/><stop offset="1" stop-color="#3d4448"/></linearGradient>
<linearGradient id="v3Vastago" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6d767b"/><stop offset=".45" stop-color="#e3e7e9"/><stop offset="1" stop-color="#6d767b"/></linearGradient>
<linearGradient id="v3Escape" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6b5d4e"/><stop offset=".45" stop-color="#cdbfae"/><stop offset="1" stop-color="#5e5145"/></linearGradient>
<linearGradient id="v3Bal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c3c9cc"/><stop offset="1" stop-color="#626b70"/></linearGradient>
<linearGradient id="v3Plast" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5b6268"/><stop offset=".5" stop-color="#33383d"/><stop offset="1" stop-color="#191c1f"/></linearGradient>
<filter id="v3Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="6" stdDeviation="4" flood-color="#000" flood-opacity=".55"/></filter>
`;
/* ---------- contexto: culata en corte y árbol de levas (fig. 4) ---------- */
function leva(c,r,alto,ang,fill){const a=ang*Math.PI/180,tip=[c[0]+Math.cos(a)*(r+alto),c[1]+Math.sin(a)*(r+alto)];
  const p1=[c[0]+Math.cos(a+1.25)*r,c[1]+Math.sin(a+1.25)*r],p2=[c[0]+Math.cos(a-1.25)*r,c[1]+Math.sin(a-1.25)*r];
  return `<path d="M${f(p2[0])} ${f(p2[1])} A${r} ${r} 0 1 0 ${f(p1[0])} ${f(p1[1])} Q${f(tip[0]+Math.cos(a+1.57)*9)} ${f(tip[1]+Math.sin(a+1.57)*9)} ${f(tip[0])} ${f(tip[1])} Q${f(tip[0]+Math.cos(a-1.57)*9)} ${f(tip[1]+Math.sin(a-1.57)*9)} ${f(p2[0])} ${f(p2[1])} Z" fill="${fill}" stroke="#23282b" stroke-width="1.2"/>`;}
function arteCtx(){
  return `<g opacity=".55" pointer-events="none">
    <path d="M130 90 L670 90 L690 330 L620 330 L620 470 L520 470 L500 360 L300 360 L280 470 L180 470 L180 330 L110 330 Z" fill="#1d2326" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>
    <path d="M170 470 Q220 430 270 470 M530 470 Q580 430 630 470" fill="none" stroke="#4b555b" stroke-width="2"/>
    ${leva(K,30,12,150,"#3a4246")}<circle cx="${K[0]}" cy="${K[1]}" r="9" fill="#23282b"/>
  </g>
  <text class="esq-ctx-et" x="352" y="238" fill="#8d979d" font-size="16">Árbol de levas</text>
  <text class="esq-ctx-et" x="375" y="258" fill="#8d979d" font-size="16">(fig. 4)</text>
  <text class="esq-ctx-et" x="126" y="500" fill="#8d979d" font-size="16">Admisión</text>
  <text class="esq-ctx-et" x="560" y="500" fill="#8d979d" font-size="16">Escape</text>`;
}
/* ---------- válvulas (1 admisión, 2 escape): vástago largo y cabeza en tulipa ---------- */
function valvula(x,cab,fill){
  return `<g filter="url(#v3Sombra)"><rect x="${x-3.5}" y="190" width="7" height="${cab-190}" fill="${fill}" stroke="#23282b" stroke-width=".8"/>
    <path d="M${x-3.5} ${cab} Q${x-6} ${cab+10} ${x-30} ${cab+14} L${x-31} ${cab+19} L${x+31} ${cab+19} L${x+30} ${cab+14} Q${x+6} ${cab+10} ${x+3.5} ${cab} Z" fill="${fill}" stroke="#23282b" stroke-width="1"/>
    <path d="M${x-2} 192 h4 M${x-2} 197 h4" stroke="#23282b" stroke-width="1"/></g>`;
}
function arteValvulaAdm(){return valvula(VI,440,"url(#v3Vastago)");}
function arteValvulaEsc(){return valvula(VE,436,"url(#v3Escape)");}
/* ---------- balancines (8 admisión con VVA, 13 escape) ---------- */
function brazo(A,P,R,doble){
  const d=`M${A[0]} ${A[1]} L${P[0]} ${P[1]} L${R[0]} ${R[1]}`;
  const ojo=`<circle cx="${P[0]}" cy="${P[1]}" r="16" fill="url(#v3Bal)" stroke="#23282b"/><circle cx="${P[0]}" cy="${P[1]}" r="10" fill="#20262a"/>`;
  const rod=`<circle cx="${R[0]}" cy="${R[1]}" r="11" fill="url(#v3AceroOsc)" stroke="#23282b"/><circle cx="${R[0]}" cy="${R[1]}" r="4" fill="#23282b"/>`;
  const cab=`<rect x="${A[0]-13}" y="${A[1]-14}" width="26" height="14" rx="4" fill="url(#v3Bal)" stroke="#23282b"/>`;
  const sec=doble?`<path d="M${P[0]} ${P[1]} L${R[0]+6} ${R[1]+16}" stroke="#23282b" stroke-width="16" stroke-linecap="round"/><path d="M${P[0]} ${P[1]} L${R[0]+6} ${R[1]+16}" stroke="#7d868b" stroke-width="12" stroke-linecap="round"/><circle cx="${R[0]+6}" cy="${R[1]+16}" r="8" fill="#4d555a" stroke="#23282b"/>`:"";
  return `<g filter="url(#v3Sombra)">${sec}<path d="${d}" stroke="#23282b" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
    <path d="${d}" stroke="url(#v3Bal)" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/>${cab}${ojo}${rod}</g>`;
}
function arteBalAdm(){return brazo(AA,PA,RA,true);}
function arteBalEsc(){return brazo(AE,PE,RE,false);}
/* ---------- ejes de los balancines (16): las dos puntas, de frente ---------- */
function arteEjes(){
  return [PA,PE].map(P=>`<g filter="url(#v3Sombra)"><circle cx="${P[0]}" cy="${P[1]}" r="9.5" fill="url(#v3Acero)" stroke="#23282b"/><circle cx="${P[0]}" cy="${P[1]}" r="3.5" fill="#3d4448"/></g>`).join("");
}
/* ---------- placa del eje (12): plaquita con oreja en la punta del eje de admisión ---------- */
function artePlaquita(){
  const [x,y]=PA;
  return `<g filter="url(#v3Sombra)"><path d="M${x-15} ${y-6} Q${x-15} ${y-18} ${x} ${y-18} Q${x+15} ${y-18} ${x+15} ${y-6} L${x+15} ${y+10} Q${x+15} ${y+18} ${x} ${y+18} Q${x-15} ${y+18} ${x-15} ${y+10} Z M${x-5} ${y} a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0 Z" fill="url(#v3AceroOsc)" fill-rule="evenodd" stroke="#23282b"/>
    <path d="M${x+15} ${y-4} l12 -4 l0 10 l-12 4 Z" fill="#6d767b" stroke="#23282b"/></g>`;
}

/* ================= «Cómo funciona»: leva → balancín → válvula, con VVA ================= */
const FK=[150,70], FP=[90,70], FV=[44,0];
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Cómo abre una válvula: la leva gira, levanta el rodillo del balancín, el balancín gira en su eje y empuja la válvula, que comprime el resorte; con el VVA un pasador une el rodillo de la leva alta al balancín (recuadro «De frente»: dos levas una al lado de la otra y sus dos rodillos). A la derecha, el ángulo del cigüeñal, el levante de la válvula y el estado del VVA</title>
  <text class="esq-fn-et esq-claro" x="14" y="28">Una válvula, de lado</text>
  <g transform="translate(40 40)">
    <path d="M0 230 L120 230 L120 250 L0 250 Z" fill="#2a3034" transform="translate(0 -24)"/>
    <g id="fn3-leva" style="transform-origin:${FK[0]}px ${FK[1]}px;transition:transform .8s">
      ${leva(FK,26,16,180,"#59636a")}
      <g id="fn3-alta" opacity=".25" style="transition:opacity .4s">${leva(FK,26,21,180,"rgba(224,160,58,.35)").replace('stroke="#23282b"','stroke="#e0a03a" stroke-dasharray="5 4"')}</g>
      <circle cx="${FK[0]}" cy="${FK[1]}" r="6" fill="#23282b"/>
    </g>
    <g id="fn3-bal" style="transform-origin:${FP[0]}px ${FP[1]}px;transition:transform .8s">
      <path d="M${FV[0]-4} 72 L${FP[0]} ${FP[1]} L${FK[0]-2} ${FK[1]-34}" stroke="#23282b" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
      <path d="M${FV[0]-4} 72 L${FP[0]} ${FP[1]} L${FK[0]-2} ${FK[1]-34}" stroke="#aeb5b9" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
      <circle cx="${FK[0]-2}" cy="${FK[1]-34}" r="8" fill="#6d767b" stroke="#23282b"/>
      <rect x="${FV[0]-6.3}" y="68" width="6" height="12" fill="#c9cfd2" stroke="#23282b"/>
      <circle id="fn3-pin" cx="${FK[0]-2}" cy="${FK[1]-34}" r="4" fill="#e0a03a" opacity="0" style="transition:opacity .4s"/>
    </g>
    <circle cx="${FP[0]}" cy="${FP[1]}" r="7" fill="#c9cfd2" stroke="#23282b"/>
    <g transform="translate(0 -24)">
    <g id="fn3-val" style="transition:transform .8s">
      <rect x="${FV[0]-3}" y="106" width="6" height="128" fill="#d9dee0" stroke="#23282b" stroke-width=".8"/>
      <rect x="${FV[0]-14}" y="112" width="28" height="6" fill="#9aa2a7" stroke="#23282b"/>
      <path d="M${FV[0]-3} 232 Q${FV[0]-5} 240 ${FV[0]-24} 244 L${FV[0]+24} 244 Q${FV[0]+5} 240 ${FV[0]+3} 232 Z" fill="#d9dee0" stroke="#23282b"/>
    </g>
    <g id="fn3-res" style="transform-origin:${FV[0]}px 202px;transition:transform .8s">
      ${[0,1,2,3,4,5,6].map(i=>`<path d="M${FV[0]-12} ${118+i*13} L${FV[0]+12} ${124+i*13}" stroke="#c9cfd2" stroke-width="3" stroke-linecap="round"/>`).join("")}
    </g>
    <path id="fn3-flujo" d="M-30 262 Q20 262 ${FV[0]} 250" fill="none" stroke="#5fb0e8" stroke-width="5" stroke-dasharray="8 6" opacity="0" style="transition:opacity .4s"/>
    </g>
  </g>
  <g id="fn3-frente">
    <rect x="300" y="150" width="170" height="150" rx="8" fill="#1b2023" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="312" y="176">De frente</text>
    <rect x="316" y="250" width="140" height="10" rx="4" fill="#4d555a" stroke="#23282b"/>
    <path id="fn3-lb" d="M338 252 L372 252 L372 226 Q355 216 338 226 Z" fill="#59636a" stroke="#23282b" style="transition:fill .4s"/>
    <path id="fn3-la" d="M392 252 L426 252 L426 216 Q409 204 392 216 Z" fill="#59636a" stroke="#e0a03a" stroke-width="2" style="transition:fill .4s"/>
    <circle cx="355" cy="206" r="11" fill="#c9cfd2" stroke="#23282b"/><circle cx="355" cy="206" r="4" fill="#23282b"/>
    <circle cx="409" cy="194" r="11" fill="#9aa2a7" stroke="#23282b"/><circle cx="409" cy="194" r="4" fill="#23282b"/>
    <rect id="fn3-pin2" x="355" y="197" width="54" height="7" rx="3" fill="#e0a03a" opacity=".15" style="transition:opacity .4s"/>
    <text class="esq-fn-et" x="330" y="288">baja</text><text class="esq-fn-et" x="396" y="288">alta</text>
  </g>
  <text class="esq-fn-et" x="210" y="114" data-xm="200" data-ym="282">Leva</text>
  <text class="esq-fn-et" x="96" y="98" data-xm="96" data-ym="236">Balancín</text>
  <text class="esq-fn-et" x="98" y="176" data-xm="10" data-ym="282">Resorte</text>
  <text class="esq-fn-et" x="98" y="268" data-xm="110" data-ym="300">Válvula</text>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="76">Cigüeñal</text><text class="esq-fn-et esq-claro" id="fn3-ang" x="690" y="76">0°</text>
    <text class="esq-fn-et esq-claro" x="504" y="116">Árbol de levas</text><text class="esq-fn-et esq-claro" id="fn3-ang2" x="690" y="116">0°</text>
    <text class="esq-fn-et esq-claro" x="504" y="156">Válvula</text><text class="esq-fn-et esq-claro" id="fn3-est" x="690" y="156">cerrada</text>
    <text class="esq-fn-et esq-claro" x="504" y="196">Levante</text><text class="esq-fn-et esq-claro" id="fn3-lev" x="690" y="196">0 mm</text>
    <rect x="504" y="214" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn3-bl" x="504" y="214" width="0" height="12" rx="6" fill="#e0703a" style="transition:width .6s"/>
    <text class="esq-fn-et esq-claro" x="504" y="270">VVA</text><text class="esq-fn-et esq-claro" id="fn3-vva" x="690" y="270">leva baja</text>
    <circle id="fn3-luz" cx="860" cy="264" r="10" fill="#2b3135" stroke="#555" style="transition:fill .4s"/>
    <text class="esq-fn-et" x="504" y="330">Holgura en frío:</text><text class="esq-fn-et" id="fn3-hol" x="504" y="362">el espacio entre tornillo y válvula.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const lev=s.lev||0, alta=!!s.vva;
  /* cinemática real: el rodillo toca la leva y el tornillo empuja la válvula */
  const L=alta?21:Math.min(16,lev*16/6), rot=(v,t)=>{const a=t*Math.PI/180;return [v[0]*Math.cos(a)+v[1]*Math.sin(a),-v[0]*Math.sin(a)+v[1]*Math.cos(a)]};
  const R=t=>{const v=rot([FK[0]-2-FP[0],FK[1]-34-FP[1]],t);return [FP[0]+v[0],FP[1]+v[1]]};
  let lo=0,hi=45;for(let i=0;i<30;i++){const m=(lo+hi)/2,r=R(m);(Math.hypot(r[0]-FK[0],r[1]-FK[1])<34+L)?lo=m:hi=m}
  const th=L>0?lo:0, rr=R(th), dir=Math.atan2(rr[1]-FK[1],rr[0]-FK[0])*180/Math.PI;
  /* giro de la leva: con su perfil real (puntos del trazo) que justo toque el rodillo */
  const perf=document.querySelector(alta?"#fn3-alta path":"#fn3-leva > path"), n=perf.getTotalLength(), pts=[];
  for(let i=0;i<=360;i++){const q=perf.getPointAtLength(n*i/360);pts.push([q.x-FK[0],q.y-FK[1]])}
  const hueco=g=>{const a=-g*Math.PI/180,c=[rr[0]-FK[0],rr[1]-FK[1]],u=[c[0]*Math.cos(a)-c[1]*Math.sin(a),c[0]*Math.sin(a)+c[1]*Math.cos(a)];let m=1e9;for(const q of pts)m=Math.min(m,Math.hypot(q[0]-u[0],q[1]-u[1]));return m-8};
  let giro=dir+90;                                /* cerrada: la punta va 90° antes del rodillo (sobre el círculo base) */
  if(L>0){let a=dir-180,b=dir-270;for(let i=0;i<40;i++){const m=(a+b)/2;(hueco(m)<0)?a=m:b=m}giro=L>=(alta?21:16)-.01?dir-180:b}
  const T=Math.max(rot([FV[0]-6.3-FP[0],80-FP[1]],th)[1],rot([FV[0]-0.3-FP[0],80-FP[1]],th)[1]), d=Math.max(0,FP[1]+T-82);
  /* la leva solo gira hacia adelante: suma vueltas en vez de devolverse */
  const prev=window.__fn3giro, g0=prev==null?giro:prev; while(giro<g0-30)giro+=360; window.__fn3giro=giro;
  $("fn3-leva").style.transform=`rotate(${giro.toFixed(1)}deg)`;
  $("fn3-bal").style.transform=`rotate(${(-th).toFixed(2)}deg)`;
  $("fn3-val").style.transform=`translateY(${d.toFixed(1)}px)`;
  $("fn3-res").style.transform=`scaleY(${(1-d/84).toFixed(3)})`;
  $("fn3-alta").style.opacity=alta?1:.1; $("fn3-pin").style.opacity=alta?1:0; $("fn3-pin2").style.opacity=alta?1:.15;
  $("fn3-lb").setAttribute("fill",!alta&&lev>0?"#e0703a":"#59636a"); $("fn3-la").setAttribute("fill",alta&&lev>0?"#e0703a":"#59636a");
  $("fn3-flujo").style.opacity=lev>0?1:0;
  $("fn3-ang").textContent=`${s.ang||0}°`; $("fn3-ang2").textContent=`${Math.round((s.ang||0)/2)}°`;
  $("fn3-est").textContent=lev>0?"abierta":"cerrada";
  $("fn3-lev").textContent=lev?`${s.levTxt} aprox.`:"0 mm";
  $("fn3-bl").setAttribute("width",Math.round(372*Math.min(1,lev/10)));
  $("fn3-vva").textContent=alta?"leva alta":"leva baja";
  $("fn3-luz").setAttribute("fill",alta?"#e0a03a":"#2b3135");
  $("fn3-hol").textContent=s.hol||"el espacio entre tornillo y válvula.";
}
return {defs:DEFS,arteCtx,arteValvulaAdm,arteValvulaEsc,arteBalAdm,arteBalEsc,arteEjes,artePlaquita,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
