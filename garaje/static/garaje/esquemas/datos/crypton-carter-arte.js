/* Arte de la fig. 8 de la Crypton FI 115 (cárter): dibujos propios de TallerYa.
   Vista desde el lado derecho (adelante = a la derecha): el cárter derecho al frente y el izquierdo asomando detrás, la boca
   del cilindro adelante con sus cuatro espárragos horizontales y los pasadores guía, el respiradero arriba con su tubo y la
   boquilla abajo. Pernos, presilla, tubo y pasadores de las mitades salen de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["crypton-carter"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const ATRAS=[8,-6];
function extruir(d,pasos,fill,k){let r="";for(let i=pasos;i>=1;i--)r+=`<path d="${d}" transform="translate(${f(ATRAS[0]*i*k/pasos)} ${f(ATRAS[1]*i*k/pasos)})" fill="${fill}"/>`;return r}

const DEFS=`
<linearGradient id="c8Alum" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e6e8"/><stop offset=".45" stop-color="#a7afb4"/><stop offset=".7" stop-color="#c6ccce"/><stop offset="1" stop-color="#5f676c"/></linearGradient>
<linearGradient id="c8AlumOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9aa2a7"/><stop offset="1" stop-color="#3c4347"/></linearGradient>
<linearGradient id="c8Izq" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8d969b"/><stop offset="1" stop-color="#454c50"/></linearGradient>
<linearGradient id="c8Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9ecee"/><stop offset=".5" stop-color="#9ba3a8"/><stop offset="1" stop-color="#4c5458"/></linearGradient>
<linearGradient id="c8Laton" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0d38a"/><stop offset="1" stop-color="#a07a2a"/></linearGradient>
<filter id="c8Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

/* ---------- cárter (1): mitad derecha al frente; la izquierda asoma detrás (gris más oscuro) ---------- */
const P_CARTER="M172 330 Q172 252 252 242 L420 234 Q470 230 520 250 L604 264 Q642 270 650 304 L652 432 Q650 470 612 480 L542 500 Q502 540 432 540 L300 536 Q212 530 184 470 Z";
function arteCarter(){
  let cost="";for(let k=0;k<5;k++)cost+=`<path d="M${236+k*44} 300 Q${246+k*44} 400 ${232+k*44} 500" fill="none" stroke="#5f676c" stroke-opacity=".35" stroke-width="4"/>`;
  return `<g filter="url(#c8Sombra)">
    <path d="${P_CARTER}" transform="translate(${ATRAS[0]*2.6} ${ATRAS[1]*2.6})" fill="url(#c8Izq)" stroke="#2b3135" stroke-width="1.4"/>
    ${extruir(P_CARTER,5,"#3b4246",2.2)}
    <path d="${P_CARTER}" fill="url(#c8Alum)" stroke="#2b3135" stroke-width="1.6"/>
    <path d="M180 330 Q182 260 252 250 L420 242 Q466 238 512 256" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2.5"/>
    ${cost}
    <rect x="640" y="290" width="18" height="160" rx="4" fill="url(#c8AlumOsc)" stroke="#2b3135"/>
    <rect x="652" y="330" width="8" height="80" rx="2" fill="#15181a"/>
    <circle cx="540" cy="392" r="58" fill="url(#c8AlumOsc)" stroke="#2b3135"/><circle cx="540" cy="392" r="36" fill="#15181a"/><circle cx="540" cy="392" r="20" fill="#3a4044"/>
    <circle cx="318" cy="372" r="36" fill="url(#c8AlumOsc)" stroke="#2b3135"/><circle cx="318" cy="372" r="18" fill="#15181a"/>
    <circle cx="250" cy="300" r="24" fill="url(#c8AlumOsc)" stroke="#2b3135"/><circle cx="250" cy="300" r="11" fill="#15181a"/>
    <circle cx="300" cy="478" r="16" fill="url(#c8AlumOsc)" stroke="#2b3135"/><circle cx="300" cy="478" r="7" fill="#15181a"/>
    <path d="M300 536 Q420 548 500 520" fill="none" stroke="#2b3135" stroke-opacity=".6" stroke-width="2"/>
  </g>`;
}
/* ---------- respiradero (2): codo con base hexagonal, arriba del cárter izquierdo ---------- */
const arteRespiradero=()=>`<g filter="url(#c8Sombra)">
  <path d="M480 244 l12 -7 h14 l12 7 v10 h-38 Z" fill="url(#c8AlumOsc)" stroke="#23282b"/>
  <path d="M492 238 V214 Q492 196 510 196 H526 V208 H512 Q504 208 504 216 V238 Z" fill="url(#c8Acero)" stroke="#23282b"/>
  <path d="M526 194 l6 2 v14 l-6 2 Z" fill="#7d868b" stroke="#23282b"/>
</g>`;
/* ---------- boquilla (5): pieza chica de bronce que asoma abajo del cárter izquierdo ---------- */
const arteBoquilla=()=>`<g filter="url(#c8Sombra)">
  <path d="M414 536 h22 v8 l-4 6 h-14 l-4 -6 Z" fill="url(#c8Laton)" stroke="#5a4313"/>
  <rect x="420" y="550" width="10" height="14" rx="2" fill="url(#c8Laton)" stroke="#5a4313"/>
  <circle cx="425" cy="566" r="2.4" fill="#2a1f08"/>
</g>`;
/* ---------- espárragos del cilindro (10): cuatro varillas roscadas horizontales en la boca ---------- */
function rosca(x0,x1,y,osc){let r=`<rect x="${x0}" y="${y-4}" width="${x1-x0}" height="8" rx="3" fill="${osc?"#6f777c":"url(#c8Acero)"}" stroke="#23282b" stroke-width=".8"/>`;
  for(let x=x0+4;x<x1-2;x+=5)r+=`<path d="M${x} ${y-4} l2 8" stroke="#3a4044" stroke-width=".8" opacity=".7"/>`;return r}
const arteEsparragos=()=>`<g filter="url(#c8Sombra)">
  ${rosca(666,786,312,true)}${rosca(666,786,424,true)}
  ${rosca(658,778,320,false)}${rosca(658,778,432,false)}
</g>`;
/* ---------- pasadores guía del cilindro (9): dos casquillos cortos en la base de los espárragos de abajo y de arriba ---------- */
const arteGuiasCil=()=>`<g filter="url(#c8Sombra)">
  <rect x="656" y="310" width="22" height="20" rx="3" fill="url(#c8AlumOsc)" stroke="#23282b"/><path d="M660 312 h14" stroke="#fff" stroke-opacity=".5"/>
  <rect x="656" y="422" width="22" height="20" rx="3" fill="url(#c8AlumOsc)" stroke="#23282b"/><path d="M660 424 h14" stroke="#fff" stroke-opacity=".5"/>
</g>`;

/* ---------- «Cómo funciona»: el respiradero del cárter ---------- */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Esquema del motor en corte: el pistón en el cilindro, el cigüeñal en el cárter con el aceite abajo y, arriba, el respiradero con su tubo hasta la caja del filtro; a la derecha, el indicador de presión del cárter y la unión de las mitades con el retén</title>
  <style>
    @keyframes esq8flujo{to{stroke-dashoffset:-28}}
    @keyframes esq8gotea{0%{transform:translateY(0);opacity:0}20%{opacity:1}100%{transform:translateY(40px);opacity:0}}
    .esq-fn8-flujo{stroke-dasharray:10 18;animation:esq8flujo .8s linear infinite}
    .esq-fn8-flujo.esq-fn8-entra{animation-direction:reverse}
    .esq-fn8-gota{animation:esq8gotea 1.1s linear infinite}
    #fn8-gas,#fn8-sopla,#fn8-fuga,#fn8-fugaU,#fn8-tapon,#fn8-charco{transition:opacity .5s}
    #fn8-piston{transition:transform .8s cubic-bezier(.5,0,.3,1)}
    #fn8-aguja{transition:transform .8s cubic-bezier(.5,0,.3,1);transform-origin:690px 170px}
    @media(max-width:700px){#fn8-der{transform:translate(-470px,440px)}}
    @media(prefers-reduced-motion:reduce){.esq-fn8-flujo,.esq-fn8-gota{animation:none!important}}
  </style>
  <defs>
    <linearGradient id="fn8Alum" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dfe3e5"/><stop offset=".5" stop-color="#a3abb0"/><stop offset="1" stop-color="#5f676c"/></linearGradient>
    <linearGradient id="fn8Aceite" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9a53a"/><stop offset="1" stop-color="#8a5e12"/></linearGradient>
  </defs>
  <rect x="0" y="0" width="900" height="440" fill="#14181b"/>
  <g id="fn8-izq">
    <!-- caja del filtro de aire -->
    <rect x="300" y="26" width="150" height="74" rx="10" fill="#2a3035" stroke="#5f676c" stroke-width="2"/>
    <text class="esq-fn-et" x="312" y="58">Caja del</text><text class="esq-fn-et" x="312" y="84">filtro</text>
    <path id="fn8-charco" d="M318 96 Q350 86 384 96 Z" fill="#b8862a" opacity="0"/>
    <!-- cilindro y culata (corte) -->
    <path d="M150 40 h140 v250 h-18 V58 h-104 v232 h-18 Z" fill="url(#fn8Alum)" stroke="#2b3135"/>
    <rect x="168" y="58" width="104" height="232" fill="#1e2327"/>
    <!-- cárter (corte) -->
    <path d="M60 290 H150 V280 H290 V290 H420 Q440 290 440 310 V400 Q440 424 416 424 H84 Q60 424 60 400 Z" fill="url(#fn8Alum)" stroke="#2b3135"/>
    <path d="M78 300 H412 Q422 300 422 312 V398 Q422 408 412 408 H88 Q78 408 78 398 Z" fill="#1e2327"/>
    <path d="M78 380 H422 V398 Q422 408 412 408 H88 Q78 408 78 398 Z" fill="url(#fn8Aceite)"/>
    <text class="esq-fn-et esq-claro" x="300" y="372">Aceite</text>
    <!-- cigüeñal, biela y pistón -->
    <circle cx="220" cy="340" r="44" fill="#4b5357" stroke="#2b3135"/>
    <line id="fn8-biela" x1="220" y1="310" x2="220" y2="190" stroke="#9ba3a8" stroke-width="14" stroke-linecap="round"/>
    <circle id="fn8-muneq" cx="220" cy="310" r="9" fill="#d0d5d8" stroke="#2b3135"/>
    <g id="fn8-piston"><rect x="170" y="160" width="100" height="56" rx="4" fill="url(#fn8Alum)" stroke="#2b3135"/>
      <path d="M170 172 h100 M170 182 h100" stroke="#2b3135" stroke-width="2"/></g>
    <text class="esq-fn-et" x="42" y="150">Pistón</text>
    <!-- gases de soplado que pasan por los anillos -->
    <g id="fn8-sopla" opacity="0"><path class="esq-fn8-flujo" d="M176 150 V300" stroke="#c9ced1" stroke-width="5" fill="none"/><path class="esq-fn8-flujo" d="M264 150 V300" stroke="#c9ced1" stroke-width="5" fill="none"/></g>
    <!-- respiradero y tubo hasta la caja del filtro -->
    <rect x="372" y="276" width="26" height="16" fill="#7d868b" stroke="#2b3135"/>
    <path d="M385 276 V200 Q385 150 420 130 V100" stroke="#2a2f33" stroke-width="16" fill="none" stroke-linecap="round"/>
    <path id="fn8-gas" class="esq-fn8-flujo" d="M385 300 V200 Q385 150 420 130 V100" stroke="#8fc7e8" stroke-width="5" fill="none"/>
    <rect id="fn8-tapon" x="370" y="196" width="30" height="20" rx="4" fill="#c0392b" opacity="0"/>
    <text class="esq-fn-et" x="300" y="250">Respiradero</text>
  </g>
  <g id="fn8-der">
    <!-- indicador de presión del cárter -->
    <path d="M590 170 A100 100 0 0 1 790 170" fill="none" stroke="#3a4247" stroke-width="22"/>
    <path d="M590 170 A100 100 0 0 1 640 83" fill="none" stroke="#4f7fa8" stroke-width="22"/>
    <path d="M740 83 A100 100 0 0 1 790 170" fill="none" stroke="#c0392b" stroke-width="22"/>
    <line id="fn8-aguja" x1="690" y1="170" x2="690" y2="86" stroke="#f2f2f2" stroke-width="5" stroke-linecap="round"/>
    <circle cx="690" cy="170" r="9" fill="#f2f2f2"/>
    <text class="esq-fn-et" x="560" y="30">Presión en el cárter</text>
    <text class="esq-fn-et esq-claro" id="fn8-lect" x="636" y="212">Igual a afuera</text>
    <!-- unión de las mitades y retén -->
    <rect x="560" y="260" width="300" height="120" rx="10" fill="#22282c" stroke="#3a4247"/>
    <rect x="600" y="276" width="70" height="88" fill="url(#fn8Alum)" stroke="#2b3135"/>
    <rect x="674" y="276" width="70" height="88" fill="url(#fn8Alum)" stroke="#2b3135"/>
    <rect x="670" y="276" width="4" height="88" fill="#6b5b3a"/>
    <circle cx="800" cy="320" r="30" fill="#2a2f33" stroke="#5f676c" stroke-width="3"/><circle cx="800" cy="320" r="14" fill="#9ba3a8"/>
    <g id="fn8-fugaU" opacity="0"><circle class="esq-fn8-gota" cx="672" cy="368" r="5" fill="#b8862a"/></g>
    <g id="fn8-fuga" opacity="0"><circle class="esq-fn8-gota" cx="800" cy="354" r="5" fill="#b8862a"/><circle class="esq-fn8-gota" cx="790" cy="354" r="4" fill="#b8862a" style="animation-delay:.5s"/></g>
    <text class="esq-fn-et" x="604" y="412">Unión</text><text class="esq-fn-et" x="768" y="412">Retén</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  // pistón: 0 = arriba (PMS), 1 = abajo (PMI); el muñón del cigüeñal y la biela lo siguen
  const p=s.pist||0, py=p*56, my=310+p*60;
  $("fn8-piston").style.transform=`translateY(${py}px)`;
  $("fn8-muneq").setAttribute("cy",my);$("fn8-biela").setAttribute("y1",my);$("fn8-biela").setAttribute("y2",190+py);
  // gases por el respiradero: salen (1), entran (-1) o nada (0); tapado, no pasa nada
  const g=$("fn8-gas");g.style.opacity=s.gas&&!s.tapado?1:0;g.classList.toggle("esq-fn8-entra",s.gas<0);
  $("fn8-tapon").style.opacity=s.tapado?1:0;
  $("fn8-sopla").style.opacity=s.sopla?1:0;
  $("fn8-charco").style.opacity=s.charco?1:0;
  // indicador: −1 (chupa) … 0 (igual a afuera) … 1 (alta)
  $("fn8-aguja").style.transform=`rotate(${Math.max(-1,Math.min(1,s.pres||0))*80}deg)`;
  $("fn8-lect").textContent=s.lect||"Igual a afuera";
  $("fn8-fuga").style.opacity=s.fuga?1:0;$("fn8-fugaU").style.opacity=s.fugaU?1:0;
}
return {defs:DEFS,arteCarter,arteRespiradero,arteBoquilla,arteEsparragos,arteGuiasCil,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
