/* Arte de la figura 28 de la TVS Sport 100 (rueda delantera con freno de tambor SBT): dibujos propios de TallerYa, adaptados de la rueda trasera de la Crypton del piloto.
   Vista desde el lado derecho, en «caballera»: las caras redondas se ven de frente y la profundidad del eje va hacia arriba
   a la derecha (vector B): el plato del freno (lado izquierdo de la moto) queda detrás de la rueda.
   Cada función recibe (x,y) = centro de su cara de adelante; las posiciones salen de datos/sport100-freno.json. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["sport100-freno"]=(function(){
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

/* ---------- eje de la rueda (21): se ve la punta; el resto atraviesa la rueda hacia atrás ---------- */
function arteEje(x,y){
  const [bx,by]=atras(x,y,150);
  return `<g filter="url(#ntSombra)"><line x1="${x}" y1="${y}" x2="${f(bx)}" y2="${f(by)}" stroke="url(#ntCromo)" stroke-width="14" stroke-linecap="round"/>
    <line x1="${f(x+N[0]*4)}" y1="${f(y+N[1]*4)}" x2="${f(bx+N[0]*4)}" y2="${f(by+N[1]*4)}" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>
    <line x1="${x}" y1="${y}" x2="${f(x+B[0]*24)}" y2="${f(y+B[1]*24)}" stroke="url(#ntRosca)" stroke-width="14"/>
    <circle cx="${x}" cy="${y}" r="7" fill="#c9cfd2" stroke="#3a4246"/></g>`;
}
/* ---------- llanta (6): la de afuera, con el labrado ---------- */
function arteLlanta(x,y){
  let s=`<g filter="url(#ntSombra)">${extruir(aro(x,y,106,128),14,"#151819")}<path d="${aro(x,y,106,128)}" fill-rule="evenodd" fill="url(#ntCaucho)" stroke="#5a6064" stroke-width="1.2"/>`;
  for(let k=0;k<40;k++){const a=rad(k*9);s+=`<line x1="${f(x+120*Math.cos(a))}" y1="${f(y+120*Math.sin(a))}" x2="${f(x+128*Math.cos(a+.05))}" y2="${f(y+128*Math.sin(a+.05))}" stroke="#0a0b0c" stroke-width="3"/>`}
  return s+`</g>`;
}
/* ---------- portabandas (15A): el plato del freno, del lado izquierdo, con el tope que encaja en la barra ---------- */
function artePortaBandas(x,y){
  return `<g filter="url(#ntSombra)">${cil(x,y,48,10,"url(#ntAlumP)","url(#ntLado)")}
    <circle cx="${x}" cy="${y}" r="48" fill="url(#ntAcero)" opacity=".55"/>
    <circle cx="${x}" cy="${y}" r="12" fill="#14181a"/><circle cx="${x}" cy="${y-30}" r="6" fill="#262c30"/>
    <rect x="${x+30}" y="${y+16}" width="34" height="12" rx="5" fill="#59646a" stroke="#2b3135"/></g>`;
}
/* ---------- leva (25): brazo que gira la leva interna cuando el cable del freno (o el del SBT) tira de su punta ---------- */
function arteLeva(x,y){
  return `<g filter="url(#ntSombra)"><path d="M${x-8} ${y-6} L${x+52} ${y+30} L${x+46} ${y+40} L${x-10} ${y+8} Z" fill="url(#ntAcero)" stroke="#2b3135"/>
    <circle cx="${x}" cy="${y}" r="10" fill="url(#ntAcero)" stroke="#2b3135"/><circle cx="${x}" cy="${y}" r="5" fill="url(#ntEstrias)"/>
    <circle cx="${x+48}" cy="${y+34}" r="3" fill="#14181a"/></g>`;
}
/* ---------- bandas (11): el juego de dos bandas con forro y sus dos resortes ---------- */
function arteBandas(x,y){
  const z=(s)=>`<path d="M${x-36} ${y+s*4} A36 36 0 0 ${s>0?0:1} ${x+36} ${y+s*4} L${x+28} ${y+s*4} A28 28 0 0 ${s>0?1:0} ${x-28} ${y+s*4} Z" fill="url(#ntAcero)" stroke="#2b3135"/>
    <path d="M${x-36} ${y+s*4} A36 36 0 0 ${s>0?0:1} ${x+36} ${y+s*4} L${x+32} ${y+s*4} A32 32 0 0 ${s>0?1:0} ${x-32} ${y+s*4} Z" fill="url(#ntFric)"/>`;
  const res=(cx)=>`<path d="M${cx} ${y-7} l4 2 l-8 2 l8 2 l-8 2 l8 2 l-4 2" fill="none" stroke="#c9a33a" stroke-width="1.6"/>`;
  return `<g filter="url(#ntSombra)">${z(-1)}${z(1)}${res(x-31)}${res(x+31)}</g>`;
}

/* ---------- «Cómo funciona»: tambor en corte, bandas, leva interna y resortes; a la derecha, manigueta, leva y cable del SBT ---------- */
const CX=210, CY=165;
const FN_SVG=`<svg id="fn" viewBox="0 0 900 320" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Freno delantero de tambor de la TVS Sport 100 en corte: al apretar la manigueta, el cable gira la leva y la leva interna abre las dos bandas contra el tambor del rin; los resortes las cierran al soltar. A la derecha, cuánto aprietas, cuánto gira la leva y si el pedal también tira por el cable del SBT</title>
  <circle cx="${CX}" cy="${CY}" r="132" fill="#1b2124" stroke="#59646a" stroke-width="2"/>
  <circle id="sbf-tambor" cx="${CX}" cy="${CY}" r="112" fill="#232a2e" stroke="#9aa3a8" stroke-width="8"/>
  <g id="sbf-bi"><path d="M${CX-8} ${CY-96} A96 96 0 0 0 ${CX-8} ${CY+96} L${CX-8} ${CY+80} A80 80 0 0 1 ${CX-8} ${CY-80} Z" fill="#a7aeb2" stroke="#2b3135"/>
    <path d="M${CX-8} ${CY-102} A102 102 0 0 0 ${CX-8} ${CY+102} L${CX-8} ${CY+96} A96 96 0 0 1 ${CX-8} ${CY-96} Z" fill="url(#ntFric)"/></g>
  <g id="sbf-bd"><path d="M${CX+8} ${CY-96} A96 96 0 0 1 ${CX+8} ${CY+96} L${CX+8} ${CY+80} A80 80 0 0 0 ${CX+8} ${CY-80} Z" fill="#a7aeb2" stroke="#2b3135"/>
    <path d="M${CX+8} ${CY-102} A102 102 0 0 1 ${CX+8} ${CY+102} L${CX+8} ${CY+96} A96 96 0 0 0 ${CX+8} ${CY-96} Z" fill="url(#ntFric)"/></g>
  <path d="M${CX-14} ${CY-66} l6 4 l-12 4 l12 4 l-12 4 l12 4 l-6 4" transform="rotate(90 ${CX} ${CY-56})" fill="none" stroke="#c9a33a" stroke-width="2.4"/>
  <path d="M${CX-14} ${CY+48} l6 4 l-12 4 l12 4 l-12 4 l12 4 l-6 4" transform="rotate(90 ${CX} ${CY+58})" fill="none" stroke="#c9a33a" stroke-width="2.4"/>
  <circle cx="${CX}" cy="${CY+90}" r="9" fill="#59646a" stroke="#14181a"/>
  <g id="sbf-leva"><rect x="${CX-7}" y="${CY-104}" width="14" height="26" rx="3" fill="#eef0f1" stroke="#2b3135"/></g>
  <circle cx="${CX}" cy="${CY}" r="18" fill="#0d1012" stroke="#59646a"/>
  <g id="sbf-calor" opacity="0"><circle cx="${CX}" cy="${CY}" r="112" fill="none" stroke="#f2611d" stroke-width="5" stroke-dasharray="10 8"/></g>
  <text class="esq-fn-et esq-claro" x="${CX}" y="${CY-118}" text-anchor="middle">Leva interna</text>
  <text class="esq-fn-et" x="${CX-58}" y="${CY+8}" text-anchor="middle">Banda</text>
  <text class="esq-fn-et" x="${CX+58}" y="${CY+8}" text-anchor="middle">Banda</text>
  <text class="esq-fn-et esq-claro" x="8" y="24">Tambor del rin</text>
  <path d="M60 30 L118 82" stroke="#9aa3a8" stroke-width="1.5"/>
  <g id="fnCorte">
    <rect x="440" y="24" width="450" height="286" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="458" y="56">Manigueta</text>
    <rect x="458" y="70" width="200" height="16" rx="8" fill="#2b3135"/><rect id="sbf-man" x="458" y="70" width="0" height="16" rx="8" fill="#f3d27a"/>
    <rect x="458" y="70" width="34" height="16" rx="8" fill="none" stroke="#9aa3a8" stroke-dasharray="3 3"/>
    <text class="esq-fn-et" id="sbf-mant" x="672" y="84">0 %</text>
    <text class="esq-fn-et esq-claro" x="458" y="130">Leva</text>
    <path d="M520 214 A62 62 0 0 1 644 214" fill="none" stroke="#2b3135" stroke-width="10"/>
    <g id="sbf-aguja"><path d="M582 214 L582 160" stroke="#f2611d" stroke-width="5" stroke-linecap="round"/></g>
    <circle cx="582" cy="214" r="8" fill="#9aa3a8"/>
    <text class="esq-fn-et" id="sbf-angt" x="582" y="246" text-anchor="middle">0°</text>
    <text class="esq-fn-et esq-claro" x="700" y="130">Cable del SBT</text>
    <text class="esq-fn-et" id="sbf-sbt" x="700" y="160">suelto</text>
    <text class="esq-fn-et esq-claro" x="700" y="204">Bandas</text>
    <text class="esq-fn-et" id="sbf-band" x="700" y="234">cerradas</text>
    <text class="esq-fn-et esq-claro" id="sbf-estado" x="458" y="290">Rueda libre</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const ab=s.ab||0;
  $("sbf-bi").setAttribute("transform",`rotate(${f(ab*3)} ${CX} ${CY+90})`);
  $("sbf-bd").setAttribute("transform",`rotate(${f(-ab*3)} ${CX} ${CY+90})`);
  $("sbf-leva").setAttribute("transform",`rotate(${s.ang} ${CX} ${CY-91})`);
  $("sbf-calor").setAttribute("opacity",s.calor?1:0);
  $("sbf-man").setAttribute("width",f(2*s.man));
  $("sbf-mant").textContent=s.man+" %";
  $("sbf-aguja").setAttribute("transform",`rotate(${f(s.ang*2-60)} 582 214)`);
  $("sbf-angt").textContent=s.ang+"°";
  $("sbf-sbt").textContent=s.sbt?"tira (pedal)":"suelto";
  $("sbf-sbt").setAttribute("fill",s.sbt?"#f2611d":"#e8eef0");
  $("sbf-band").textContent=s.band;
  $("sbf-band").setAttribute("fill",s.gast?"#f2611d":"#e8eef0");
  $("sbf-estado").textContent=s.estado;
}
return {defs:DEFS,arteEje,arteLlanta,artePortaBandas,arteBandas,arteLeva,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
