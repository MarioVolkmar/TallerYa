/* Arte de la figura 21 de la Yamaha NMAX 155 (rueda delantera): dibujos propios de TallerYa, desde la rueda delantera de la Crypton.
   Vista en «caballera»: la profundidad del eje va hacia arriba a la derecha (vector B); la cabeza del eje queda adelante y la tuerca, atrás. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig21"]=(function(){
"use strict";
const B=[0.5,-0.32];
const BL=Math.hypot(B[0],B[1]), N=[-B[1]/BL,B[0]/BL];
const f=n=>Math.round(n*10)/10;
const atras=(x,y,d)=>[x+B[0]*d,y+B[1]*d];
const rad=g=>g*Math.PI/180;

/* ---------- ayudas ---------- */
function cil(x,y,r,d,cara,lado,extra=""){
  const [bx,by]=atras(x,y,d), nx=N[0]*r, ny=N[1]*r;
  return `<circle cx="${f(bx)}" cy="${f(by)}" r="${r}" fill="${lado}" stroke="#1b2023" stroke-width=".8"/>
  <path d="M${f(x+nx)} ${f(y+ny)} L${f(bx+nx)} ${f(by+ny)} L${f(bx-nx)} ${f(by-ny)} L${f(x-nx)} ${f(y-ny)} Z" fill="${lado}"/>
  <circle cx="${f(x)}" cy="${f(y)}" r="${r}" fill="${cara}" ${extra}/>`;
}
function dentado(x,y,n,r1,r2){
  let d="";for(let i=0;i<n;i++){const a=rad(i*360/n), da=rad(360/n);
    const p=[[r1,a],[r2,a+da*.2],[r2,a+da*.48],[r1,a+da*.68]];
    p.forEach(([r,t],k)=>{d+=(i===0&&k===0?"M":"L")+f(x+r*Math.cos(t))+" "+f(y+r*Math.sin(t))+" "})}
  return d+"Z";
}
function aro(x,y,r1,r2){ // anillo (dona) que no tapa su centro
  return `M${f(x-r2)} ${y} A${r2} ${r2} 0 1 0 ${f(x+r2)} ${y} A${r2} ${r2} 0 1 0 ${f(x-r2)} ${y} Z M${f(x-r1)} ${y} A${r1} ${r1} 0 1 1 ${f(x+r1)} ${y} A${r1} ${r1} 0 1 1 ${f(x-r1)} ${y} Z`;
}
function extruir(d,t,fill){const n=Math.max(2,Math.round(t/4));let r=`<path d="${d}" fill-rule="evenodd" transform="translate(${f(B[0]*t)} ${f(B[1]*t)})" fill="${fill}" stroke="#1b2023" stroke-width="1"/>`;
  for(let i=n-1;i>=1;i--)r+=`<path d="${d}" fill-rule="evenodd" transform="translate(${f(B[0]*t*i/n)} ${f(B[1]*t*i/n)})" fill="${fill}"/>`;return r}

const DEFS=`
<radialGradient id="gFondo" cx="48%" cy="48%" r="70%"><stop offset="0" stop-color="#232c2f"/><stop offset="1" stop-color="#111517"/></radialGradient>
<linearGradient id="ntLado" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d666b"/><stop offset="1" stop-color="#262c30"/></linearGradient>
<linearGradient id="ntAcero" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef0f1"/><stop offset=".5" stop-color="#a7aeb2"/><stop offset="1" stop-color="#6c7479"/></linearGradient>
<linearGradient id="ntCromo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6f8f9"/><stop offset=".35" stop-color="#a3abb0"/><stop offset=".55" stop-color="#eef1f2"/><stop offset="1" stop-color="#5d656a"/></linearGradient>
<linearGradient id="ntNegro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a6266"/><stop offset=".5" stop-color="#2c3236"/><stop offset="1" stop-color="#16191b"/></linearGradient>
<radialGradient id="ntCaucho" cx="40%" cy="38%" r="70%"><stop offset="0" stop-color="#4a4f52"/><stop offset="1" stop-color="#1a1d1f"/></radialGradient>
<linearGradient id="ntPlast" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0e2c4"/><stop offset="1" stop-color="#a8977a"/></linearGradient>
<linearGradient id="ntDorado" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3d27a"/><stop offset=".5" stop-color="#c4952f"/><stop offset="1" stop-color="#7a5a17"/></linearGradient>
<pattern id="ntFric" width="7" height="7" patternUnits="userSpaceOnUse"><rect width="7" height="7" fill="#6b5442"/><circle cx="1.6" cy="2" r=".9" fill="#9a8068"/><circle cx="5" cy="5.2" r=".8" fill="#3c2f25"/></pattern>
<pattern id="ntRosca" width="3" height="3" patternUnits="userSpaceOnUse"><rect width="3" height="3" fill="#2a3034"/><line x1="0" y1="0" x2="3" y2="3" stroke="#59646a" stroke-width=".8"/></pattern>
<pattern id="ntEstrias" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="4" fill="#5d666b"/><rect width="2" height="4" fill="#2f363a"/></pattern>
<linearGradient id="ntAlumP" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9dde0"/><stop offset="1" stop-color="#5f676c"/></linearGradient>
<filter id="ntSombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;
/* ---------- llanta (25): la de afuera, con el labrado ---------- */
function arteLlanta(x,y){
  let s=`<g filter="url(#ntSombra)">${extruir(aro(x,y,106,128),14,"#151819")}<path d="${aro(x,y,106,128)}" fill-rule="evenodd" fill="url(#ntCaucho)" stroke="#5a6064" stroke-width="1.2"/>`;
  for(let k=0;k<40;k++){const a=rad(k*9);s+=`<line x1="${f(x+120*Math.cos(a))}" y1="${f(y+120*Math.sin(a))}" x2="${f(x+128*Math.cos(a+.05))}" y2="${f(y+128*Math.sin(a+.05))}" stroke="#0a0b0c" stroke-width="3"/>`}
  return s+`</g>`;
}

/* ---------- contexto: barra izquierda de la horquilla (fig. 21), detrás de la rueda ---------- */
function arteHorquilla(){
  return `<g opacity=".8"><path d="M527 52 L561 56 L556 262 Q545 276 532 262 Z" fill="#20272b" stroke="#4b555a" stroke-width="1.5"/>
    <path d="M533 60 L545 61 L541 250" stroke="#4b555a" stroke-width="2" fill="none"/>
    <text x="568" y="112" fill="#7c878c" font-size="15" font-family="Barlow, sans-serif">Horquilla (fig. 18)</text></g>`;
}
/* ---------- eje de la rueda (8): la cabeza adelante (lado izquierdo); la rosca sale atrás ---------- */
function arteEje(x,y){
  const [bx,by]=atras(x,y,140), [rx,ry]=atras(x,y,112);
  return `<g filter="url(#ntSombra)"><line x1="${x}" y1="${y}" x2="${f(bx)}" y2="${f(by)}" stroke="url(#ntCromo)" stroke-width="12" stroke-linecap="round"/>
    <line x1="${f(x+N[0]*3)}" y1="${f(y+N[1]*3)}" x2="${f(bx+N[0]*3)}" y2="${f(by+N[1]*3)}" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>
    <line x1="${f(rx)}" y1="${f(ry)}" x2="${f(bx)}" y2="${f(by)}" stroke="url(#ntRosca)" stroke-width="12"/>
    ${cil(x,y,11,6,"url(#ntAcero)","url(#ntLado)",'stroke="#2b3135"')}
    <path d="M${x-6} ${y-3.5} L${x} ${y-7} L${x+6} ${y-3.5} L${x+6} ${y+3.5} L${x} ${y+7} L${x-6} ${y+3.5} Z" fill="#9aa3a8" stroke="#2b3135" stroke-width=".8"/></g>`;
}
/* ---------- rotor del sensor del ABS (5): anillo de acero con ventanas, atornillado al cubo ---------- */
function arteRotor(x,y){
  let s=`<g filter="url(#ntSombra)">${extruir(aro(x,y,30,42),2,"#3a4246")}<path d="${aro(x,y,30,42)}" fill-rule="evenodd" fill="url(#ntAcero)" stroke="#2b3135" stroke-width=".8"/>`;
  for(let k=0;k<36;k++){const a=rad(k*10);s+=`<rect x="${f(x+36*Math.cos(a)-1.6)}" y="${f(y+36*Math.sin(a)-3)}" width="3.2" height="6" fill="#1b2023" transform="rotate(${k*10+90} ${f(x+36*Math.cos(a))} ${f(y+36*Math.sin(a))})"/>`}
  [90,210,330].forEach(g=>{const a=rad(g);s+=`<circle cx="${f(x+30*Math.cos(a))}" cy="${f(y+30*Math.sin(a))}" r="4" fill="#9aa3a8" stroke="#2b3135" stroke-width=".8"/>`});
  return s+`</g>`;
}
/* ---------- válvula de la llanta sin cámara (8) ---------- */
function arteValvula(x,y){
  return `<g filter="url(#ntSombra)"><path d="M${x-4} ${y} L${x-3} ${y-16} L${x+3} ${y-16} L${x+4} ${y} Z" fill="#2c3236" stroke="#5a6266" stroke-width=".8"/>
    <rect x="${x-3.5}" y="${y-24}" width="7" height="9" rx="1.5" fill="#9aa3a8" stroke="#2b3135" stroke-width=".8"/></g>`;
}
const RD="#f08a24", QU="#4aa3d8";
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Corte de la rueda delantera por el eje: el eje, el collar, las pistas de adentro de los rodamientos, el separador y los collares quedan quietos y apretados entre las barras de la horquilla; el cubo, las pistas de afuera, la rueda y el retén giran. A la derecha, el rotor del sensor gira con el cubo y el sensor le manda al ABS la velocidad de la rueda.</title>
  <style>
    @keyframes esqrdgira{to{transform:rotate(360deg)}}
    @keyframes esqrdflujo{to{stroke-dashoffset:-24}}
    .esq-rd-gira{transform-box:fill-box;transform-origin:center;animation:esqrdgira 2.4s linear infinite}
    .esq-rd-gira2{transform-box:fill-box;transform-origin:center;animation:esqrdgira .8s linear infinite reverse}
    .esq-rd-flujo{stroke-dasharray:10 14;animation:esqrdflujo .7s linear infinite}
    .esq-rd-quieto .esq-rd-gira,.esq-rd-quieto .esq-rd-gira2,.esq-rd-quieto .esq-rd-flujo{animation-play-state:paused}
    #fn .esq-rd-gc{transition:fill .4s,opacity .4s}
    @media(max-width:700px){#rd-der{transform:translate(-470px,440px)}}
    @media(prefers-reduced-motion:reduce){.esq-rd-gira,.esq-rd-gira2,.esq-rd-flujo{animation:none!important}}
  </style>
  <text class="esq-fn-et esq-claro" x="14" y="28">Corte por el eje</text>
  <!-- barras de la horquilla (contexto) -->
  <rect x="40" y="60" width="40" height="190" rx="6" fill="#2a3135" stroke="#4b555a"/>
  <rect x="410" y="60" width="40" height="190" rx="6" fill="#2a3135" stroke="#4b555a"/>
  <!-- rueda: brazos, rin y llanta en corte (giran) -->
  <g id="rd-gira-rueda" class="esq-rd-gc" opacity=".85">
    <rect x="228" y="70" width="34" height="84" fill="#7d868b"/><rect x="228" y="286" width="34" height="84" fill="#7d868b"/>
    <path d="M200 70 L290 70 L298 52 L192 52 Z M200 370 L290 370 L298 388 L192 388 Z" fill="#9aa3a8" stroke="#3a4246"/>
    <path d="M192 52 Q245 2 298 52 Z M192 388 Q245 438 298 388 Z" fill="#1d2123" stroke="#4a4f52"/>
  </g>
  <!-- cubo (gira) -->
  <path id="rd-cubo" class="esq-rd-gc" d="M110 152 L370 152 L370 192 L330 192 L330 248 L370 248 L370 288 L110 288 L110 248 L150 248 L150 192 L110 192 Z" fill="#8a9398" stroke="#2e3538" stroke-width="1.5"/>
  <path id="rd-flujo" class="esq-rd-flujo" d="M118 160 L362 160 M118 280 L362 280" stroke="${RD}" stroke-width="4" fill="none" opacity="0"/>
  <!-- eje y lo que aprieta (quieto) -->
  <rect id="rd-eje" class="esq-rd-gc" x="34" y="213" width="446" height="14" rx="4" fill="#c9cfd2" stroke="#3a4246"/>
  <rect id="rd-collar" class="esq-rd-gc" x="80" y="204" width="30" height="32" fill="#a7aeb2" stroke="#3a4246"/>
  <g id="rd-reten"><path class="esq-rd-gc" id="rd-retenC" d="M110 190 L124 190 L124 204 L116 210 L110 204 Z M110 250 L124 250 L124 236 L116 230 L110 236 Z" fill="#2c3236" stroke="#5a6266"/></g>
  <g id="rd-rodI"><rect class="esq-rd-gc esq-rd-pext" x="124" y="192" width="26" height="8" fill="#6c7479"/><rect class="esq-rd-gc esq-rd-pext" x="124" y="240" width="26" height="8" fill="#6c7479"/>
    <rect class="esq-rd-gc esq-rd-pint" x="124" y="205" width="26" height="8" fill="#b9c0c4"/><rect class="esq-rd-gc esq-rd-pint" x="124" y="227" width="26" height="8" fill="#b9c0c4"/>
    <circle cx="137" cy="202.5" r="4.5" fill="#e3e7e9"/><circle cx="137" cy="237.5" r="4.5" fill="#e3e7e9"/></g>
  <rect id="rd-sep" class="esq-rd-gc" x="150" y="205" width="180" height="8" fill="#9aa3a8" stroke="#3a4246" stroke-width=".8"/>
  <rect class="esq-rd-gc esq-rd-sep2" x="150" y="227" width="180" height="8" fill="#9aa3a8" stroke="#3a4246" stroke-width=".8"/>
  <g id="rd-rodD"><rect class="esq-rd-gc esq-rd-pext" x="330" y="192" width="26" height="8" fill="#6c7479"/><rect class="esq-rd-gc esq-rd-pext" x="330" y="240" width="26" height="8" fill="#6c7479"/>
    <rect class="esq-rd-gc esq-rd-pint" x="330" y="205" width="26" height="8" fill="#b9c0c4"/><rect class="esq-rd-gc esq-rd-pint" x="330" y="227" width="26" height="8" fill="#b9c0c4"/>
    <circle cx="343" cy="202.5" r="4.5" fill="#e3e7e9"/><circle cx="343" cy="237.5" r="4.5" fill="#e3e7e9"/></g>
  <rect id="rd-caja" class="esq-rd-gc" x="370" y="204" width="40" height="32" fill="#a7aeb2" stroke="#3a4246"/>
  <path class="esq-rd-gc" d="M370 190 L356 190 L356 204 L364 210 L370 204 Z M370 250 L356 250 L356 236 L364 230 L370 236 Z" fill="#2c3236" stroke="#5a6266"/>
  <rect id="rd-pest" class="esq-rd-gc" x="102" y="150" width="8" height="40" fill="#7d868b"/>
  <rect x="450" y="206" width="6" height="28" fill="#b9c0c4" stroke="#3a4246"/>
  <path d="M456 204 L476 204 L476 236 L456 236 Z" fill="#9aa3a8" stroke="#3a4246"/>
  <!-- apriete: flechas que empujan hacia el centro -->
  <g id="rd-apriete" opacity="0"><path d="M486 220 L500 220 M486 220 L494 213 M486 220 L494 227" stroke="${QU}" stroke-width="4" fill="none"/>
    <path d="M28 220 L14 220 M28 220 L20 213 M28 220 L20 227" stroke="${QU}" stroke-width="4" fill="none"/></g>
  <!-- agua que el retén ataja -->
  <g id="rd-agua" opacity="0">${[0,1,2].map(i=>`<path d="M${88+i*8} ${168+i*9} q4 7 0 10 q-4 -3 0 -10 Z" fill="#4aa3d8"/>`).join("")}
    <path d="M104 196 L104 244" stroke="${RD}" stroke-width="3" stroke-dasharray="4 4"/></g>
  <text class="esq-fn-et" x="94" y="318">Gira</text><rect x="64" y="304" width="22" height="16" fill="${RD}"/>
  <text class="esq-fn-et" x="94" y="350">Quieto</text><rect x="64" y="336" width="22" height="16" fill="${QU}"/>
  <text class="esq-fn-et" x="300" y="318">Eje</text>
  <text class="esq-fn-et" x="300" y="350">Separador</text>
  <g id="rd-der">
    <rect x="490" y="12" width="400" height="420" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="40">Sensor del ABS</text>
    <!-- rotor con ventanas que gira con el cubo -->
    <g class="esq-rd-gira" id="rd-anillo"><circle cx="590" cy="150" r="58" fill="none" stroke="#7d868b" stroke-width="14"/>
      ${Array.from({length:24},(_,k)=>{const t=rad(k*15);return `<rect x="${f(590+58*Math.cos(t)-3)}" y="${f(150+58*Math.sin(t)-5)}" width="6" height="10" fill="#1b2023" transform="rotate(${k*15+90} ${f(590+58*Math.cos(t))} ${f(150+58*Math.sin(t))})"/>`}).join("")}</g>
    <!-- piñón que mueve el cable -->
    <g id="rd-pinon"><rect x="652" y="128" width="40" height="44" rx="6" fill="#2c3236" stroke="#9aa3a8"/><circle cx="660" cy="150" r="5" fill="#f08a24"/></g>
    <path id="rd-cable" class="esq-rd-flujo" d="M668 172 C668 260 720 300 760 318" stroke="#c9cfd2" stroke-width="5" fill="none"/>
    <circle cx="800" cy="330" r="72" fill="#0f1315" stroke="#5a6266" stroke-width="3"/>
    ${[0,1,2,3,4,5,6].map(i=>{const a=(210-i*40)*Math.PI/180;return `<line x1="${f(800+58*Math.cos(a))}" y1="${f(330-58*Math.sin(a))}" x2="${f(800+66*Math.cos(a))}" y2="${f(330-66*Math.sin(a))}" stroke="#c9cfd2" stroke-width="2"/>`}).join("")}
    <line id="rd-aguja" x1="800" y1="330" x2="800" y2="272" stroke="${RD}" stroke-width="4" stroke-linecap="round" transform="rotate(-120 800 330)"/>
    <circle cx="800" cy="330" r="6" fill="#c9cfd2"/>
    <text class="esq-fn-et esq-claro" id="rd-kmh" x="504" y="300">0 km/h</text>
    <text class="esq-fn-et" x="504" y="338">Señal al ABS</text>
    <text class="esq-fn-et" x="504" y="410">Las ventanas giran con el cubo</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const svg=$("rd-aguja")&&$("rd-aguja").ownerSVGElement; if(!svg)return;
  svg.classList.toggle("esq-rd-quieto",!s.vel);
  const on=(id,c,v)=>{const e=$(id);if(e)e.setAttribute("fill",v?c:e.dataset.f||(e.dataset.f=e.getAttribute("fill"),e.getAttribute("fill")))};
  ["rd-eje","rd-collar","rd-caja"].forEach(id=>{const e=$(id);if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",s.quieto?QU:e.dataset.f)});
  svg.querySelectorAll(".esq-rd-pint").forEach(e=>{if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",s.quieto?QU:e.dataset.f)});
  svg.querySelectorAll(".esq-rd-pext").forEach(e=>{if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",s.gira?RD:e.dataset.f)});
  ["rd-sep"].forEach(id=>{const e=$(id);if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",s.sep?QU:e.dataset.f)});
  svg.querySelectorAll(".esq-rd-sep2").forEach(e=>{if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",s.sep?QU:e.dataset.f)});
  ["rd-cubo","rd-pest"].forEach(id=>{const e=$(id);if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",s.gira?"#c98a4a":e.dataset.f)});
  const rc=$("rd-retenC");if(!rc.dataset.f)rc.dataset.f=rc.getAttribute("fill");rc.setAttribute("fill",s.reten?RD:rc.dataset.f);
  $("rd-flujo").style.opacity=s.gira?1:0; $("rd-apriete").style.opacity=s.quieto?1:0; $("rd-agua").style.opacity=s.reten?1:0;
  const v=s.vel||0; $("rd-aguja").setAttribute("transform",`rotate(${f(-120+v*2)} 800 330)`); $("rd-kmh").textContent=v+" km/h";
}
return {defs:DEFS,arteHorquilla,arteEje,arteRotor,arteValvula,arteLlanta,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
