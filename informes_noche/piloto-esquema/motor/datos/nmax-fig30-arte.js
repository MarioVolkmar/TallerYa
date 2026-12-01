/* Arte de la lámina 30 de la NMAX 155 (generador de arranque): dibujos propios de TallerYa.
   Vista desde la derecha, como el plano, con la punta del cigüeñal hacia ti: el estator (estrella de bobinas) va
   atornillado al cárter y el rotor (campana con imanes por dentro) lo cubre, sujeto con su tuerca y arandela.
   El cable del estator sale hacia arriba hasta su conector. El ventilador y el radiador (fig. 6) van encima del
   rotor y aquí no se dibujan. Tornillos, arandela y tuerca salen de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig30"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const AT=[0.4,-0.3];
const C=[420,370];
function extruirC(cx,cy,r,t,fill){let s="";const n=Math.max(2,Math.round(t/4));for(let i=n;i>=1;i--)s+=`<circle cx="${f(cx+AT[0]*t*i/n)}" cy="${f(cy+AT[1]*t*i/n)}" r="${r}" fill="${fill}"${i===n?' stroke="#23282b" stroke-width="1.2"':""}/>`;return s}

const DEFS=`
<radialGradient id="g30Rotor" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#c4cacd"/><stop offset=".6" stop-color="#7b8388"/><stop offset="1" stop-color="#3c4246"/></radialGradient>
<radialGradient id="g30Hub" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#e6eaec"/><stop offset="1" stop-color="#6d757a"/></radialGradient>
<linearGradient id="g30Cobre" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e3a26a"/><stop offset=".5" stop-color="#b8692f"/><stop offset="1" stop-color="#7a4018"/></linearGradient>
<linearGradient id="g30Nucleo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b9398"/><stop offset="1" stop-color="#3d4448"/></linearGradient>
<linearGradient id="g30Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1f2"/><stop offset=".45" stop-color="#a3abb0"/><stop offset="1" stop-color="#555c61"/></linearGradient>
<linearGradient id="g30AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#3a4145"/></linearGradient>
<filter id="g30Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

/* ---------- contexto: lado derecho del cárter (fig. 10) con la punta del cigüeñal ---------- */
function arteCtx(){
  return `<g opacity=".5" pointer-events="none">
    <path d="M220 170 L640 150 Q700 150 712 210 L730 520 Q732 590 660 600 L250 620 Q190 620 186 560 L176 230 Q176 172 220 170 Z" fill="#1d2326" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>
    <circle cx="${C[0]}" cy="${C[1]}" r="14" fill="#2a3135" stroke="#4b555b" stroke-width="2"/>
  </g>
  <text class="esq-ctx-et" x="196" y="648" fill="#8d979d" font-size="17">Cárter, lado derecho (fig. 10)</text>`;
}

/* ---------- estator (2): estrella de bobinas de cobre sobre un núcleo, con su cable y conector ---------- */
const N_POLOS=12, R_EXT=104, R_NUC=52;
const HUECOS=[[-90],[30],[150]].map(([a])=>[f(C[0]+36*Math.cos(a*Math.PI/180)),f(C[1]+36*Math.sin(a*Math.PI/180))]);
function arteEstator(){
  let polos="";
  for(let i=0;i<N_POLOS;i++){
    const a=i*360/N_POLOS;
    polos+=`<g transform="rotate(${a} ${C[0]} ${C[1]})">
      <path d="M${C[0]-9} ${C[1]-R_NUC+4} L${C[0]+9} ${C[1]-R_NUC+4} L${C[0]+9} ${C[1]-R_EXT+16} L${C[0]+15} ${C[1]-R_EXT+8} L${C[0]+15} ${C[1]-R_EXT} L${C[0]-15} ${C[1]-R_EXT} L${C[0]-15} ${C[1]-R_EXT+8} L${C[0]-9} ${C[1]-R_EXT+16} Z" fill="url(#g30Nucleo)" stroke="#23282b" stroke-width="1"/>
      <rect x="${C[0]-13}" y="${C[1]-R_EXT+20}" width="26" height="${R_EXT-R_NUC-26}" rx="5" fill="url(#g30Cobre)" stroke="#5a2e10" stroke-width="1"/>
      <path d="M${C[0]-9} ${C[1]-R_EXT+26} L${C[0]+9} ${C[1]-R_EXT+26} M${C[0]-9} ${C[1]-R_EXT+34} L${C[0]+9} ${C[1]-R_EXT+34} M${C[0]-9} ${C[1]-R_EXT+42} L${C[0]+9} ${C[1]-R_EXT+42}" stroke="#7a4018" stroke-width="1.2"/>
    </g>`;
  }
  const cable=`M${C[0]+70} ${C[1]-70} Q${C[0]+150} ${C[1]-150} ${C[0]+260} ${C[1]-200} L${C[0]+300} ${C[1]-214}`;
  return `<g filter="url(#g30Sombra)">
    <g class="esq-oculto-arm">
      ${extruirC(C[0],C[1],R_NUC+2,10,"#2b3135")}
      ${polos}
      <circle cx="${C[0]}" cy="${C[1]}" r="${R_NUC}" fill="url(#g30Nucleo)" stroke="#23282b" stroke-width="1.4"/>
      <circle cx="${C[0]}" cy="${C[1]}" r="22" fill="#15191b" stroke="#6f787d" stroke-width="1.5"/>
      ${HUECOS.map(([x,y])=>`<circle cx="${x}" cy="${y}" r="6" fill="#15191b"/>`).join("")}
    </g>
    <path d="${cable}" fill="none" stroke="#0e1011" stroke-width="11" stroke-linecap="round"/>
    <path d="${cable}" fill="none" stroke="#2f3538" stroke-width="7" stroke-linecap="round"/>
    <path d="M${C[0]+296} ${C[1]-232} L${C[0]+340} ${C[1]-232} L${C[0]+340} ${C[1]-196} L${C[0]+296} ${C[1]-196} Z" fill="#20252a" stroke="#8a959c" stroke-width="1.5"/>
    <path d="M${C[0]+304} ${C[1]-224} L${C[0]+332} ${C[1]-224} M${C[0]+304} ${C[1]-214} L${C[0]+332} ${C[1]-214} M${C[0]+304} ${C[1]-204} L${C[0]+332} ${C[1]-204}" stroke="#d9c26a" stroke-width="2"/>
    <path d="${cable}" fill="none" stroke="#000" stroke-opacity="0" stroke-width="26" pointer-events="stroke"/>
  </g>`;
}

/* ---------- rotor (1): campana de acero con los imanes por dentro, cubo al centro y roscas del ventilador ---------- */
function arteRotor(){
  const R=150;
  const roscas=[0,120,240].map(a=>{const x=f(C[0]+92*Math.cos((a-90)*Math.PI/180)),y=f(C[1]+92*Math.sin((a-90)*Math.PI/180));return `<circle cx="${x}" cy="${y}" r="7" fill="#15191b" stroke="#9ba3a8" stroke-width="1.2"/>`}).join("");
  return `<g filter="url(#g30Sombra)">
    ${extruirC(C[0],C[1],R,26,"#33393d")}
    <circle cx="${C[0]}" cy="${C[1]}" r="${R}" fill="url(#g30Rotor)" stroke="#23282b" stroke-width="1.6"/>
    <circle cx="${C[0]}" cy="${C[1]}" r="${R-12}" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="2"/>
    <circle cx="${C[0]}" cy="${C[1]}" r="118" fill="none" stroke="#4b555b" stroke-width="2"/>
    ${roscas}
    <circle cx="${C[0]}" cy="${C[1]}" r="46" fill="url(#g30Hub)" stroke="#23282b" stroke-width="1.4"/>
    <circle cx="${C[0]}" cy="${C[1]}" r="30" fill="#4b5459" stroke="#23282b"/>
    <path d="M${C[0]-104} ${C[1]-96} Q${C[0]-40} ${C[1]-146} ${C[0]+40} ${C[1]-138}" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="3"/>
  </g>`;
}

/* ================= «Cómo funciona»: imanes que giran, bobinas, batería y arranque ================= */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">El generador de arranque en corte: la campana del rotor, con sus imanes, gira con el cigüeñal alrededor de las bobinas fijas del estator. Girando genera corriente que la unidad de control convierte para cargar la batería; al arrancar, la unidad manda corriente de la batería a las bobinas y el mismo generador mueve el cigüeñal. A la derecha, las rpm, el modo, el voltaje y el sentido de la corriente</title>
  <style>@keyframes esq30gi{to{transform:rotate(360deg)}} @keyframes esq30fl{to{stroke-dashoffset:-28}} .esq-fn30-fl{stroke-dasharray:8 6;animation:esq30fl 1s linear infinite} @media(prefers-reduced-motion:reduce){#fn30-rot,.esq-fn30-fl{animation:none!important}}</style>
  <text class="esq-fn-et esq-claro" x="14" y="30">El generador en corte</text>
  <g id="fn30-rot" style="transform-origin:150px 170px">
    <circle cx="150" cy="170" r="112" fill="#3c4246" stroke="#9ba3a8" stroke-width="3"/>
    <circle cx="150" cy="170" r="96" fill="#161b1e"/>
    ${Array.from({length:8},(_,i)=>{const a=i*45;return `<path transform="rotate(${a} 150 170)" d="M136 62 L164 62 L162 78 L138 78 Z" fill="${i%2?"#c0453a":"#3a6fc0"}"/>`}).join("")}
  </g>
  ${Array.from({length:12},(_,i)=>`<rect id="fn30-b${i}" transform="rotate(${i*30} 150 170)" x="141" y="98" width="18" height="40" rx="4" fill="#9a5a2a" stroke="#5a2e10" style="transition:fill .4s"/>`).join("")}
  <circle cx="150" cy="170" r="34" fill="#4b5459" stroke="#23282b" stroke-width="2"/>
  <circle cx="150" cy="170" r="10" fill="#c9ced1"/>
  <text class="esq-fn-et" x="80" y="300" data-xm="80" data-ym="300">Rotor e imanes</text>
  <text class="esq-fn-et" x="300" y="94" data-xm="290" data-ym="70">Bobinas</text>
  <path d="M272 100 L206 128" stroke="#8d979d" stroke-width="2"/>
  <rect x="300" y="150" width="96" height="56" rx="8" fill="#20252a" stroke="#8a959c" stroke-width="2"/>
  <text class="esq-fn-et" x="306" y="186">Unidad</text>
  <rect x="320" y="236" width="80" height="50" rx="6" fill="#2a3135" stroke="#8a959c" stroke-width="2"/>
  <rect id="fn30-carga" x="326" y="270" width="0" height="10" fill="#4caf6a" style="transition:width .6s"/>
  <text class="esq-fn-et" x="314" y="226" data-xm="410" data-ym="226">Batería</text>
  <path id="fn30-c1" class="esq-fn30-fl" d="M262 170 L300 176" stroke="#f0b04a" stroke-width="5" opacity="0" style="transition:opacity .4s"/>
  <path id="fn30-c2" class="esq-fn30-fl" d="M360 206 L360 236" stroke="#f0b04a" stroke-width="5" opacity="0" style="transition:opacity .4s"/>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="76">Motor</text><text class="esq-fn-et esq-claro" id="fn30-rpm" x="700" y="76">apagado</text>
    <rect x="504" y="92" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn30-br" x="504" y="92" width="0" height="12" rx="6" fill="#4aa3d8" style="transition:width .6s"/>
    <text class="esq-fn-et esq-claro" x="504" y="146">Modo</text><text class="esq-fn-et esq-claro" id="fn30-modo" x="620" y="146">quieto</text>
    <text class="esq-fn-et esq-claro" x="504" y="192">Voltaje</text><text class="esq-fn-et esq-claro" id="fn30-v" x="620" y="192">—</text>
    <text class="esq-fn-et esq-claro" x="504" y="238">Corriente</text><text class="esq-fn-et esq-claro" id="fn30-cor" x="620" y="238">—</text>
    <text class="esq-fn-et" x="504" y="320">No hay motor de arranque:</text><text class="esq-fn-et" x="504" y="352">este mismo generador arranca.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const r=$("fn30-rot"); r.style.animation=s.gira?`esq30gi ${s.gira}s linear infinite`:"none";
  for(let i=0;i<12;i++)$("fn30-b"+i).setAttribute("fill",s.bob==="arr"?"#e0703a":s.bob?"#f0b04a":"#9a5a2a");
  $("fn30-rpm").textContent=s.rpm||"apagado"; $("fn30-br").setAttribute("width",Math.round(372*(s.rp||0)));
  $("fn30-modo").textContent=s.modo||"quieto"; $("fn30-v").textContent=s.v||"—"; $("fn30-cor").textContent=s.cor||"—";
  const c1=$("fn30-c1"),c2=$("fn30-c2"); c1.style.opacity=c2.style.opacity=s.cor?1:0;
  const inv=s.bob==="arr"; c1.setAttribute("d",inv?"M300 176 L262 170":"M262 170 L300 176"); c2.setAttribute("d",inv?"M360 236 L360 206":"M360 206 L360 236");
  $("fn30-carga").setAttribute("width",Math.round(68*(s.bat||.6)));
}
return {defs:DEFS,arteCtx,arteEstator,arteRotor,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
