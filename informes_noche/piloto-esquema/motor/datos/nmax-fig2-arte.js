/* Arte de la fig. 2 de la NMAX 155 (cigüeñal y pistón): dibujos propios de TallerYa, a partir del de la Crypton (hermana).
   Vista con el eje del cigüeñal hacia el lector (como el motor visto de lado): el cigüeñal armado (1) con sus dos
   contrapesas, la biela que sube del muñón al pistón, con el pasador también de frente. Muñón, rodamiento de la biela,
   pasador del pistón y seguros salen de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig2"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const ATRAS=[8,-6];
function extruir(d,pasos,fill,k){let r="";for(let i=pasos;i>=1;i--)r+=`<path d="${d}" transform="translate(${f(ATRAS[0]*i*k/pasos)} ${f(ATRAS[1]*i*k/pasos)})" fill="${fill}"/>`;return r}

const DEFS=`
<linearGradient id="c2Acero" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6eaec"/><stop offset=".45" stop-color="#9aa3a8"/><stop offset=".75" stop-color="#bfc6ca"/><stop offset="1" stop-color="#4d555a"/></linearGradient>
<linearGradient id="c2AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8b9499"/><stop offset="1" stop-color="#2f3539"/></linearGradient>
<linearGradient id="c2Alum" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef0f1"/><stop offset=".5" stop-color="#b3babe"/><stop offset="1" stop-color="#6a7277"/></linearGradient>
<linearGradient id="c2Anillo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d6469"/><stop offset="1" stop-color="#23282b"/></linearGradient>
<filter id="c2Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;
const CX=450, CY=480;
/* contrapesa: media luna pesada abajo y el brazo del muñón arriba */
const P_CONTRA=`M${CX-118} ${CY+20} A120 120 0 0 0 ${CX+118} ${CY+20} L${CX+46} ${CY-30} Q${CX+40} ${CY-92} ${CX} ${CY-96} Q${CX-40} ${CY-92} ${CX-46} ${CY-30} Z`;

/* ---------- mitad de atrás del cigüeñal (1), con el eje cónico del alternador ---------- */
const arteCig1=()=>`<g filter="url(#c2Sombra)" transform="translate(${ATRAS[0]*2.5} ${ATRAS[1]*2.5})">
  ${extruir(P_CONTRA,4,"#2a3034",2)}
  <path d="${P_CONTRA}" fill="url(#c2AceroOsc)" stroke="#1d2124" stroke-width="1.4"/>
  <path d="M${CX-100} ${CY+40} A104 104 0 0 0 ${CX+100} ${CY+40}" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="3"/>
</g>`;
/* ---------- mitad de adelante del cigüeñal (1), con el eje estriado (lado de la CVT) ---------- */
const arteCig2=()=>`<g filter="url(#c2Sombra)">
  ${extruir(P_CONTRA,4,"#353c40",1.6)}
  <path d="${P_CONTRA}" fill="url(#c2Acero)" stroke="#1d2124" stroke-width="1.6"/>
  <path d="M${CX-108} ${CY+30} A112 112 0 0 0 ${CX+108} ${CY+30}" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2.5"/>
  <circle cx="${CX-62}" cy="${CY+52}" r="12" fill="#2a3034"/><circle cx="${CX+62}" cy="${CY+52}" r="12" fill="#2a3034"/>
  <circle cx="${CX}" cy="${CY}" r="26" fill="url(#c2AceroOsc)" stroke="#1d2124"/>
  ${Array.from({length:12},(_,i)=>{const a=i*Math.PI/6;return `<path d="M${f(CX+Math.cos(a)*14)} ${f(CY+Math.sin(a)*14)} L${f(CX+Math.cos(a)*24)} ${f(CY+Math.sin(a)*24)}" stroke="#1d2124" stroke-width="2"/>`}).join("")}
</g>`;
/* ---------- biela (4): ojo grande abajo, caña en I y ojo chico arriba ---------- */
const arteBiela=()=>`<g filter="url(#c2Sombra)">
  <path d="M${CX-40} ${CY-120} Q${CX-44} ${CY-170} ${CX-14} ${CY-200} L${CX-12} ${CY-262} Q${CX-26} ${CY-276} ${CX-24} ${CY-292} A26 26 0 0 1 ${CX+24} ${CY-292} Q${CX+26} ${CY-276} ${CX+12} ${CY-262} L${CX+14} ${CY-200} Q${CX+44} ${CY-170} ${CX+40} ${CY-120} A42 42 0 0 1 ${CX-40} ${CY-120} Z" fill="url(#c2Acero)" stroke="#1d2124" stroke-width="1.4"/>
  <path d="M${CX-5} ${CY-196} L${CX-4} ${CY-258} M${CX+5} ${CY-196} L${CX+4} ${CY-258}" stroke="#4d555a" stroke-width="3"/>
  <circle cx="${CX}" cy="${CY-120}" r="28" fill="#15181a"/><circle cx="${CX}" cy="${CY-292}" r="15" fill="#15181a"/>
</g>`;
/* ---------- pistón (6): de lado, con la cabeza plana, las ranuras y el resalte del pasador ---------- */
const P_PIST=`M${CX-76} ${CY-370} Q${CX-76} ${CY-382} ${CX-64} ${CY-382} H${CX+64} Q${CX+76} ${CY-382} ${CX+76} ${CY-370} V${CY-268} Q${CX+70} ${CY-250} ${CX+56} ${CY-250} H${CX-56} Q${CX-70} ${CY-250} ${CX-76} ${CY-268} Z`;
const artePiston=()=>`<g filter="url(#c2Sombra)">
  ${extruir(P_PIST,3,"#5c6368",1.2)}
  <path d="${P_PIST}" fill="url(#c2Alum)" stroke="#2b3135" stroke-width="1.6"/>
  <path d="M${CX-70} ${CY-376} H${CX+70}" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>
  <path d="M${CX-76} ${CY-362} H${CX+76} M${CX-76} ${CY-350} H${CX+76} M${CX-76} ${CY-336} H${CX+76}" stroke="#4b5257" stroke-width="2.5"/>
  <circle cx="${CX}" cy="${CY-292}" r="26" fill="#9aa2a7" stroke="#2b3135"/>
  <path d="M${CX+20} ${CY-378} l10 -6 l-2 10" fill="none" stroke="#2b3135" stroke-width="2"/>
</g>`;
/* ---------- juego de anillos (9): tres aros finos en las ranuras (desarmados, se ven como tres aros planos de canto) ---------- */
const arteAnillos=()=>`<g filter="url(#c2Sombra)">
  <rect x="${CX-79}" y="${CY-364}" width="158" height="5" rx="2" fill="url(#c2Anillo)" stroke="#111"/>
  <rect x="${CX-79}" y="${CY-352}" width="158" height="5" rx="2" fill="url(#c2Anillo)" stroke="#111"/>
  <rect x="${CX-79}" y="${CY-339}" width="158" height="7" rx="2" fill="url(#c2Anillo)" stroke="#111"/>
</g>`;
/* ---------- chaveta (5): media luna chica del eje del alternador (detrás) ---------- */
const arteChaveta=()=>`<g filter="url(#c2Sombra)" class="esq-oculto-arm">
  <path d="M${CX+20} ${CY-10} A14 14 0 0 1 ${CX+48} ${CY-10} Z" fill="url(#c2Acero)" stroke="#1d2124"/>
</g>`;

/* ---------- «Cómo funciona»: el pistón, la biela y el cigüeñal en los cuatro tiempos ---------- */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Esquema del motor en corte: el pistón con sus anillos en el cilindro, la biela y el cigüeñal; a la derecha, el ángulo del cigüeñal, el tiempo del motor y lo que pasa por los anillos</title>
  <style>
    @keyframes esq2fuga{to{stroke-dashoffset:-28}}
    .esq-fn2-fl{stroke-dasharray:10 18;animation:esq2fuga .8s linear infinite}
    #fn2-chispa,#fn2-llama,#fn2-mezcla,#fn2-humo,#fn2-sopla,#fn2-adm,#fn2-esc{transition:opacity .5s}
    @media(max-width:700px){#fn2-der{transform:translate(-470px,440px)}}
    @media(prefers-reduced-motion:reduce){.esq-fn2-fl{animation:none!important}}
  </style>
  <defs>
    <linearGradient id="fn2Alum" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dfe3e5"/><stop offset=".5" stop-color="#a3abb0"/><stop offset="1" stop-color="#5f676c"/></linearGradient>
  </defs>
  <rect x="0" y="0" width="900" height="440" fill="#14181b"/>
  <g id="fn2-izq">
    <!-- culata y cilindro (corte) -->
    <path d="M120 20 H360 V60 H300 V300 H282 V60 H198 V300 H180 V60 H120 Z" fill="url(#fn2Alum)" stroke="#2b3135"/>
    <rect x="198" y="60" width="84" height="240" fill="#1e2327"/>
    <rect id="fn2-adm" x="120" y="34" width="60" height="16" fill="#4f7fa8" opacity="0"/>
    <rect id="fn2-esc" x="300" y="34" width="60" height="16" fill="#9a6a3a" opacity="0"/>
    <text class="esq-fn-et" x="40" y="46">Admisión</text><text class="esq-fn-et" x="368" y="46">Escape</text>
    <rect id="fn2-mezcla" x="198" y="60" width="84" height="60" fill="#4f7fa8" opacity="0"/>
    <rect id="fn2-llama" x="198" y="60" width="84" height="60" fill="#e67e22" opacity="0"/>
    <rect id="fn2-humo" x="198" y="60" width="84" height="60" fill="#6b6f72" opacity="0"/>
    <path id="fn2-chispa" d="M240 60 l-8 14 h10 l-8 16" stroke="#fff27a" stroke-width="3" fill="none" opacity="0"/>
    <!-- cárter -->
    <path d="M100 300 H380 V420 H100 Z" fill="#1e2327" stroke="#3a4247"/>
    <!-- cigüeñal, biela y pistón -->
    <circle cx="240" cy="350" r="56" fill="#4b5357" stroke="#2b3135"/>
    <line id="fn2-biela" x1="240" y1="320" x2="240" y2="200" stroke="#9ba3a8" stroke-width="14" stroke-linecap="round"/>
    <circle id="fn2-muneq" cx="240" cy="320" r="10" fill="#d0d5d8" stroke="#2b3135"/>
    <g id="fn2-piston"><rect x="200" y="160" width="80" height="60" rx="4" fill="url(#fn2Alum)" stroke="#2b3135"/>
      <path d="M200 172 h80 M200 182 h80 M200 194 h80" stroke="#23282b" stroke-width="3"/>
      <circle cx="240" cy="200" r="8" fill="#6d757a"/></g>
    <g id="fn2-sopla" opacity="0"><path class="esq-fn2-fl" d="M204 150 V320" stroke="#c9ced1" stroke-width="5" fill="none"/><path class="esq-fn2-fl" d="M276 150 V320" stroke="#c9ced1" stroke-width="5" fill="none"/></g>
    <text class="esq-fn-et" x="40" y="356">Cigüeñal</text><text class="esq-fn-et" x="300" y="250">Biela</text>
  </g>
  <g id="fn2-der">
    <circle cx="660" cy="150" r="92" fill="none" stroke="#3a4247" stroke-width="16"/>
    <path id="fn2-arco" d="" fill="none" stroke="#e8c34a" stroke-width="16"/>
    <text class="esq-fn-et" x="560" y="30">Ángulo del cigüeñal</text>
    <text class="esq-fn-et esq-claro" id="fn2-ang" x="626" y="158">0°</text>
    <text class="esq-fn-et esq-claro" id="fn2-tiempo" x="560" y="290">Admisión</text>
    <text class="esq-fn-et" x="560" y="330">Anillos:</text><text class="esq-fn-et esq-claro" id="fn2-anillos" x="660" y="330">Sellan</text>
    <text class="esq-fn-et" x="560" y="370">Fuerza:</text><text class="esq-fn-et esq-claro" id="fn2-fuerza" x="660" y="370">Ninguna</text>
  </g>
</svg>`;
let ANG=0, RAF=0;
function dibujar(a,$){
  const r=a*Math.PI/180, mx=240+Math.sin(r)*30, my=350-Math.cos(r)*30;
  const py=my-Math.sqrt(Math.max(0,120*120-(mx-240)*(mx-240))); // centro del pasador del pistón
  $("fn2-muneq").setAttribute("cx",f(mx));$("fn2-muneq").setAttribute("cy",f(my));
  $("fn2-biela").setAttribute("x1",f(mx));$("fn2-biela").setAttribute("y1",f(my));$("fn2-biela").setAttribute("x2",240);$("fn2-biela").setAttribute("y2",f(py));
  $("fn2-piston").setAttribute("transform",`translate(0 ${f(py-200)})`);
  const g=a%720, fr=g/720, ar=fr*2*Math.PI, x=660+Math.sin(ar)*92, y=150-Math.cos(ar)*92;
  $("fn2-arco").setAttribute("d",g<1?"":`M660 58 A92 92 0 ${fr>.5?1:0} 1 ${f(x)} ${f(y)}`);
  $("fn2-ang").textContent=Math.round(g)+"°";
}
function fnAplicar(s,$){
  const a0=ANG, a1=s.ang, t0=performance.now();cancelAnimationFrame(RAF);
  const paso=t=>{const k=Math.min(1,(t-t0)/800), e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;dibujar(a0+(a1-a0)*e,$);if(k<1)RAF=requestAnimationFrame(paso);else ANG=a1};
  if(matchMedia("(prefers-reduced-motion: reduce)").matches){dibujar(a1,$);ANG=a1}else RAF=requestAnimationFrame(paso);
  ["mezcla","llama","humo","chispa","adm","esc","sopla"].forEach(k=>$("fn2-"+k).style.opacity=s[k]?(k==="sopla"?1:.75):0);
  $("fn2-tiempo").textContent=s.tiempo;$("fn2-anillos").textContent=s.anillos||"Sellan";$("fn2-fuerza").textContent=s.fuerza||"Ninguna";
}
const arteCig=()=>arteCig1()+arteCig2();
return {defs:DEFS,arteCig,arteCig1,arteCig2,arteBiela,artePiston,arteAnillos,arteChaveta,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
