/* Arte de la lámina 9 de la NMAX 155 (escape): dibujos propios de TallerYa.
   Vista de lado, como el plano: arriba a la izquierda la culata (contexto, fig. 1) con la boca del escape hacia abajo;
   de ahí baja el codo con su brida, pasa por el catalizador (el abultamiento del tubo) y sube al silenciador, que va
   atornillado por su soporte. Delante del silenciador, el protector de calor. Empaque, tuercas y tornillos salen de
   piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig9"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const AT=[0.5,-0.32];
function extruir(d,t,pasos,fill){pasos=Math.max(pasos,Math.round(t/4));let r=`<path d="${d}" transform="translate(${f(AT[0]*t)} ${f(AT[1]*t)})" fill="${fill}" stroke="#23282b" stroke-width="1.2"/>`;for(let i=pasos-1;i>=1;i--)r+=`<path d="${d}" transform="translate(${f(AT[0]*t*i/pasos)} ${f(AT[1]*t*i/pasos)})" fill="${fill}"/>`;return r}
const rr=(x0,y0,x1,y1,r)=>`M${x0+r} ${y0} L${x1-r} ${y0} Q${x1} ${y0} ${x1} ${y0+r} L${x1} ${y1-r} Q${x1} ${y1} ${x1-r} ${y1} L${x0+r} ${y1} Q${x0} ${y1} ${x0} ${y1-r} L${x0} ${y0+r} Q${x0} ${y0} ${x0+r} ${y0} Z`;

const DEFS=`
<linearGradient id="e9Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1f2"/><stop offset=".45" stop-color="#a3abb0"/><stop offset="1" stop-color="#555c61"/></linearGradient>
<linearGradient id="e9Tubo" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6b5a4c"/><stop offset=".5" stop-color="#b59a7e"/><stop offset="1" stop-color="#5a4a3e"/></linearGradient>
<linearGradient id="e9Cuerpo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5e666b"/><stop offset=".35" stop-color="#363c40"/><stop offset="1" stop-color="#1c2023"/></linearGradient>
<linearGradient id="e9Prot" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9ced1"/><stop offset=".5" stop-color="#8d959a"/><stop offset="1" stop-color="#5d656a"/></linearGradient>
<linearGradient id="e9AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#3a4145"/></linearGradient>
<filter id="e9Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

/* ---------- contexto: culata con la boca del escape (fig. 1) ---------- */
function arteCtx(){
  return `<g opacity=".5" pointer-events="none">
    <path d="M110 330 L300 330 L300 440 L110 440 Z" fill="#1d2326" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>
    <path d="M182 440 L218 440 L218 452 L182 452 Z" fill="#2a3135" stroke="#4b555b" stroke-width="2"/>
  </g>
  <text class="esq-ctx-et" x="116" y="318" fill="#8d979d" font-size="17">Culata (fig. 1)</text>`;
}

/* ---------- silenciador (1): codo con brida, catalizador, cuerpo con soporte y salida ---------- */
const P_TUBO="M200 474 L202 540 Q206 604 268 606 L320 604";
const P_TUBO2="M434 600 Q474 598 488 556 L508 384";
function arteMuffler(){
  const cuerpo=rr(460,240,830,390,62);
  return `<g filter="url(#e9Sombra)">
    <path d="${P_TUBO}" fill="none" stroke="#23282b" stroke-width="26" stroke-linecap="round"/>
    <path d="${P_TUBO}" fill="none" stroke="url(#e9Tubo)" stroke-width="21" stroke-linecap="round"/>
    <path d="${P_TUBO2}" fill="none" stroke="#23282b" stroke-width="26" stroke-linecap="round"/>
    <path d="${P_TUBO2}" fill="none" stroke="url(#e9Tubo)" stroke-width="21" stroke-linecap="round"/>
    <path d="M316 588 Q330 572 360 572 L400 572 Q428 572 436 590 L436 614 Q428 632 400 632 L360 632 Q330 632 316 616 Z" fill="url(#e9Tubo)" stroke="#23282b" stroke-width="1.4"/>
    <path d="M330 584 L424 584" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>
    <path d="M160 462 L240 462 Q248 462 248 470 L248 476 Q248 484 240 484 L160 484 Q152 484 152 476 L152 470 Q152 462 160 462 Z" fill="url(#e9Acero)" stroke="#23282b" stroke-width="1.3"/>
    <circle cx="176" cy="473" r="5" fill="#1d2124"/><circle cx="224" cy="473" r="5" fill="#1d2124"/>
    ${extruir(cuerpo,18,5,"#262b2e")}
    <path d="${cuerpo}" fill="url(#e9Cuerpo)" stroke="#1d2124" stroke-width="1.5"/>
    <path d="M500 254 L790 254" stroke="#fff" stroke-opacity=".28" stroke-width="3"/>
    <ellipse cx="826" cy="315" rx="16" ry="62" fill="#2c3236" stroke="#1d2124"/>
    <circle cx="832" cy="330" r="13" fill="#0f1214" stroke="#6f787d" stroke-width="2"/>
    <path d="M432 170 L478 170 Q490 170 490 182 L490 268 L470 268 Q432 268 432 228 Z" fill="url(#e9AceroOsc)" stroke="#23282b" stroke-width="1.3"/>
    <path d="M490 182 L506 196 L506 262 L490 268 Z" fill="#262b2e" stroke="#23282b" stroke-width="1"/>
  </g>`;
}

/* ---------- protector del silenciador (2): chapa curva con ranuras, delante del cuerpo ---------- */
function arteProtector(){
  const P="M470 300 Q470 270 500 268 L740 262 Q770 262 770 292 L770 336 Q770 362 740 364 L500 370 Q470 370 470 342 Z";
  return `<g filter="url(#e9Sombra)">
    ${extruir(P,8,3,"#4a5156")}
    <path d="${P}" fill="url(#e9Prot)" stroke="#23282b" stroke-width="1.4"/>
    ${[0,1,2,3,4].map(i=>`<rect x="${540+i*36}" y="292" width="22" height="50" rx="7" fill="#2d3337" stroke="#5d656a"/>`).join("")}
    <path d="M490 280 L750 274" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>
  </g>`;
}

/* ================= «Cómo funciona»: los gases de la culata a la salida ================= */
const R_GAS="M60 120 L60 210 Q60 260 120 260 L190 260 L250 260 Q300 260 300 210 L300 170 L330 170";
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">El camino de los gases: salen calientes de la culata por el codo, el empaque sella la unión, el catalizador los limpia ya caliente y el silenciador, en corte, les baja el ruido en sus cámaras antes de la salida; el protector tapa el calor. A la derecha, la temperatura de los gases y el ruido</title>
  <style>@keyframes esq9fl{to{stroke-dashoffset:-28}} .esq-fn9-fl{stroke-dasharray:8 6;animation:esq9fl 1s linear infinite} @media(prefers-reduced-motion:reduce){.esq-fn9-fl{animation:none!important}}</style>
  <text class="esq-fn-et esq-claro" x="14" y="30">El escape en corte</text>
  <rect x="20" y="60" width="80" height="60" rx="6" fill="#2a3135" stroke="#6f787d" stroke-width="2"/>
  <text class="esq-fn-et" x="26" y="96">Culata</text>
  <rect id="fn9-emp" x="44" y="120" width="32" height="8" fill="#8d979d" stroke="#2a3034" style="transition:fill .4s"/>
  <path d="${R_GAS}" fill="none" stroke="#23282b" stroke-width="22" stroke-linecap="round"/>
  <path d="${R_GAS}" fill="none" stroke="#7b6a5a" stroke-width="17" stroke-linecap="round"/>
  <rect id="fn9-cat" x="140" y="240" width="90" height="40" rx="12" fill="#6b5a4c" stroke="#2a3034" stroke-width="2" style="transition:fill .5s"/>
  ${Array.from({length:7},(_,i)=>`<line x1="${150+i*12}" y1="246" x2="${150+i*12}" y2="274" stroke="#3a3029" stroke-width="2"/>`).join("")}
  <text class="esq-fn-et" x="126" y="306" data-xm="120" data-ym="300">Catalizador</text>
  <rect x="330" y="110" width="140" height="120" rx="34" fill="#2b3135" stroke="#6f787d" stroke-width="2"/>
  <line x1="380" y1="118" x2="380" y2="222" stroke="#6f787d" stroke-width="3"/><line x1="426" y1="118" x2="426" y2="222" stroke="#6f787d" stroke-width="3"/>
  ${[0,1,2,3].map(i=>`<circle cx="380" cy="${136+i*24}" r="3" fill="#161b1e"/><circle cx="426" cy="${148+i*24}" r="3" fill="#161b1e"/>`).join("")}
  <text class="esq-fn-et" x="336" y="100" data-xm="330" data-ym="104">Silenciador</text>
  <path id="fn9-gas" class="esq-fn9-fl" d="${R_GAS} L360 170 L360 140 L404 140 L404 200 L450 200 L450 170 L500 170" fill="none" stroke="#e0703a" stroke-width="6" opacity="0" style="transition:opacity .5s,stroke .5s"/>
  <path id="fn9-fuga" d="M80 124 L104 112 M80 128 L106 132" stroke="#f0b04a" stroke-width="3" opacity="0" style="transition:opacity .4s"/>
  <path id="fn9-prot" d="M326 104 Q400 84 474 104" fill="none" stroke="#c9ced1" stroke-width="6" opacity=".3" style="transition:opacity .4s"/>
  <text class="esq-fn-et" x="200" y="74" data-xm="190" data-ym="58">Protector</text>
  <path id="fn9-salida" d="M474 170 L500 170" stroke="#cdeeff" stroke-width="4" opacity="0"/>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="76">Gases en el codo</text><text class="esq-fn-et esq-claro" id="fn9-t" x="760" y="76">—</text>
    <rect x="504" y="92" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn9-bt" x="504" y="92" width="0" height="12" rx="6" fill="#e0703a" style="transition:width .6s"/>
    <text class="esq-fn-et esq-claro" x="504" y="146">Catalizador</text><text class="esq-fn-et esq-claro" id="fn9-c" x="720" y="146">frío</text>
    <text class="esq-fn-et esq-claro" x="504" y="190">Ruido</text><text class="esq-fn-et esq-claro" id="fn9-r" x="720" y="190">—</text>
    <rect x="504" y="206" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn9-br" x="504" y="206" width="0" height="12" rx="6" fill="#4aa3d8" style="transition:width .6s"/>
    <text class="esq-fn-et esq-claro" x="504" y="262">Empaque</text><text class="esq-fn-et esq-claro" id="fn9-e" x="720" y="262">sella</text>
    <text class="esq-fn-et" x="504" y="330">Ojo: el escape quema.</text><text class="esq-fn-et" x="504" y="362">Tócalo solo con el motor frío.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  $("fn9-gas").style.opacity=s.gas?1:0; $("fn9-gas").setAttribute("stroke",s.cat?"#e0a03a":"#e0703a");
  $("fn9-t").textContent=s.t||"—"; $("fn9-bt").setAttribute("width",Math.round(372*(s.tp||0)));
  $("fn9-cat").setAttribute("fill",s.cat?"#b0623a":"#6b5a4c"); $("fn9-c").textContent=s.cat?"caliente, limpia":"frío";
  $("fn9-r").textContent=s.r||"—"; $("fn9-br").setAttribute("width",Math.round(372*(s.rp||0)));
  $("fn9-fuga").style.opacity=s.fuga?1:0; $("fn9-emp").setAttribute("fill",s.fuga?"#e0473a":"#8d979d"); $("fn9-e").textContent=s.fuga?"roto: fuga":"sella";
  $("fn9-prot").style.opacity=s.prot?1:.3; $("fn9-salida").style.opacity=s.gas?1:0;
}
return {defs:DEFS,arteCtx,arteMuffler,arteProtector,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
