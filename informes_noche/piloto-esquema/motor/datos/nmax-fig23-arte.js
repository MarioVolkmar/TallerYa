/* Arte de la figura 23 de la Yamaha NMAX 155 (rueda trasera): dibujos propios de TallerYa, desde la rueda delantera (fig. 21).
   Vista desde el lado de la tuerca (derecho), en «caballera»: la profundidad va hacia arriba a la derecha (vector B); la caja de la transmisión queda detrás. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig23"]=(function(){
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
  return `<g opacity=".8"><path d="M340 196 Q340 168 372 166 L560 176 Q600 182 600 226 L600 290 Q598 318 566 320 L372 316 Q340 314 340 286 Z" fill="#20272b" stroke="#4b555a" stroke-width="1.5"/>
    <path d="M360 186 L560 194" stroke="#4b555a" stroke-width="2" fill="none"/>
    <text x="338" y="158" fill="#7c878c" font-size="15" font-family="Barlow, sans-serif">Caja (fig. 13)</text></g>`;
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
  <title id="fnTit">Corte de la rueda trasera por el eje: el eje sale de la caja de la transmisión y arrastra el cubo por las estrías; la tuerca aprieta el cubo y el rodamiento del brazo trasero sostiene la punta. A la derecha, el rotor del sensor gira con el cubo y el sensor le manda al ABS la velocidad de la rueda.</title>
  <style>
    @keyframes esqrdgira{to{transform:rotate(360deg)}}
    @keyframes esqrdflujo{to{stroke-dashoffset:-24}}
    .esq-rd-gira{transform-box:fill-box;transform-origin:center;animation:esqrdgira 2.4s linear infinite}
    .esq-rd-flujo{stroke-dasharray:10 14;animation:esqrdflujo .7s linear infinite}
    .esq-rd-quieto .esq-rd-gira,.esq-rd-quieto .esq-rd-flujo{animation-play-state:paused}
    #fn .esq-rd-gc{transition:fill .4s,opacity .4s}
    @media(max-width:700px){#rd-der{transform:translate(-470px,440px)}}
    @media(prefers-reduced-motion:reduce){.esq-rd-gira,.esq-rd-flujo{animation:none!important}}
  </style>
  <text class="esq-fn-et esq-claro" x="14" y="28">Corte por el eje</text>
  <!-- caja de la transmisión (contexto, izquierda) -->
  <rect id="rd-caja" class="esq-rd-gc" x="20" y="120" width="64" height="200" rx="8" fill="#2a3135" stroke="#4b555a"/>
  <text class="esq-fn-et" x="14" y="346">Caja</text>
  <!-- rueda: brazos, rin y llanta en corte -->
  <g id="rd-gira-rueda" class="esq-rd-gc" opacity=".85">
    <rect x="228" y="70" width="34" height="84" fill="#7d868b"/><rect x="228" y="286" width="34" height="84" fill="#7d868b"/>
    <path d="M196 70 L294 70 L302 52 L188 52 Z M196 370 L294 370 L302 388 L188 388 Z" fill="#9aa3a8" stroke="#3a4246"/>
    <path id="rd-llanta" class="esq-rd-gc" d="M188 52 Q245 -2 302 52 Z M188 388 Q245 442 302 388 Z" fill="#1d2123" stroke="#4a4f52"/>
  </g>
  <!-- cubo con estrías (gira con el eje) -->
  <path id="rd-cubo" class="esq-rd-gc" d="M110 152 L370 152 L370 205 L110 205 Z M110 235 L370 235 L370 288 L110 288 Z" fill="#8a9398" stroke="#2e3538" stroke-width="1.5"/>
  <g id="rd-estr">${Array.from({length:16},(_,k)=>`<rect class="esq-rd-gc esq-rd-e" x="${120+k*15}" y="205" width="8" height="5" fill="#5d666b"/><rect class="esq-rd-gc esq-rd-e" x="${120+k*15}" y="230" width="8" height="5" fill="#5d666b"/>`).join("")}</g>
  <path id="rd-flujo" class="esq-rd-flujo" d="M118 160 L362 160 M118 280 L362 280" stroke="${RD}" stroke-width="4" fill="none" opacity="0"/>
  <!-- eje de la transmisión (gira) -->
  <rect id="rd-eje" class="esq-rd-gc" x="60" y="210" width="400" height="20" rx="4" fill="#c9cfd2" stroke="#3a4246"/>
  <rect id="rd-pest" class="esq-rd-gc" x="102" y="150" width="8" height="40" fill="#7d868b"/>
  <!-- tuerca -->
  <path id="rd-tuerca" class="esq-rd-gc" d="M372 198 L392 198 L392 242 L372 242 Z" fill="#b9c0c4" stroke="#3a4246"/>
  <!-- brazo trasero con su rodamiento (quieto) -->
  <rect id="rd-brazo" class="esq-rd-gc" x="404" y="70" width="52" height="200" rx="6" fill="#2a3135" stroke="#4b555a"/>
  <g id="rd-rod"><rect class="esq-rd-gc esq-rd-pext" x="412" y="194" width="36" height="9" fill="#6c7479"/><rect class="esq-rd-gc esq-rd-pext" x="412" y="237" width="36" height="9" fill="#6c7479"/>
    <circle cx="430" cy="206" r="4" fill="#e3e7e9"/><circle cx="430" cy="234" r="4" fill="#e3e7e9"/></g>
  <text class="esq-fn-et" x="404" y="300">Brazo</text>
  <text class="esq-fn-et" x="300" y="350">Eje</text>
  <text class="esq-fn-et" x="150" y="140">Estrías</text>
  <text id="rd-psi" class="esq-fn-et esq-claro" x="320" y="34" opacity="0">36 psi</text>
  <text class="esq-fn-et" x="94" y="410">Gira</text><rect x="64" y="396" width="22" height="16" fill="${RD}"/>
  <text class="esq-fn-et" x="190" y="410">Quieto</text><rect x="160" y="396" width="22" height="16" fill="${QU}"/>
  <g id="rd-der">
    <rect x="490" y="12" width="400" height="420" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="40">Sensor del ABS</text>
    <g class="esq-rd-gira" id="rd-anillo"><circle cx="590" cy="150" r="58" fill="none" stroke="#7d868b" stroke-width="14"/>
      ${Array.from({length:24},(_,k)=>{const t=rad(k*15);return `<rect x="${f(590+58*Math.cos(t)-3)}" y="${f(150+58*Math.sin(t)-5)}" width="6" height="10" fill="#1b2023" transform="rotate(${k*15+90} ${f(590+58*Math.cos(t))} ${f(150+58*Math.sin(t))})"/>`}).join("")}</g>
    <g id="rd-pinon"><rect x="652" y="128" width="40" height="44" rx="6" fill="#2c3236" stroke="#9aa3a8"/><circle cx="660" cy="150" r="5" fill="#f08a24"/></g>
    <path id="rd-cable" class="esq-rd-flujo" d="M672 172 C672 260 720 300 760 318" stroke="#c9cfd2" stroke-width="5" fill="none"/>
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
  const pinta=(e,c,on)=>{if(!e)return;if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",on?c:e.dataset.f)};
  pinta($("rd-eje"),RD,s.eje); pinta($("rd-cubo"),"#c98a4a",s.cubo); pinta($("rd-pest"),RD,s.cubo); pinta($("rd-tuerca"),RD,s.cubo);
  svg.querySelectorAll(".esq-rd-e").forEach(e=>pinta(e,"#f3d27a",s.estr));
  pinta($("rd-brazo"),QU,s.brazo); svg.querySelectorAll(".esq-rd-pext").forEach(e=>pinta(e,QU,s.brazo));
  pinta($("rd-llanta"),RD,s.llanta); $("rd-psi").style.opacity=s.llanta?1:0;
  $("rd-flujo").style.opacity=s.cubo?1:0;
  const v=s.vel||0; $("rd-aguja").setAttribute("transform",`rotate(${f(-120+v*2)} 800 330)`); $("rd-kmh").textContent=v+" km/h";
}
return {defs:DEFS,arteHorquilla,arteEje,arteRotor,arteValvula,arteLlanta,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
