/* Arte de la lámina 20 de la NMAX 155 (asiento y baúl): dibujos propios de TallerYa.
   Vista de lado izquierdo, un poco desde arriba, con el frente de la moto a la izquierda y el asiento ABIERTO (girado
   sobre la bisagra de adelante), como lo ve el dueño: adentro del baúl, la tapa de la batería, la bandeja de las
   herramientas y la calcomanía de las llantas; atrás, el asidero y la cerradura del asiento con su tapa; abajo, las
   mangueras de drenaje, el faldón y los dos cables del seguro. Contexto en línea punteada. Tornillería de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig20"]=(function(){
"use strict";
const toque=(x,y,w,h)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#000" fill-opacity="0" pointer-events="all"/>`;
const brillo=(d,o)=>`<path d="${d}" fill="none" stroke="#fff" stroke-opacity="${o||.25}" stroke-width="2" stroke-linecap="round"/>`;
const borde="#0f1214";
const GIRO=`rotate(-38 190 410) translate(190 410)`;   /* asiento abierto: coordenadas locales desde la bisagra */

const DEFS=`
<linearGradient id="m20Asiento" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4b5256"/><stop offset=".5" stop-color="#2d3337"/><stop offset="1" stop-color="#171b1d"/></linearGradient>
<linearGradient id="m20Base" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4145"/><stop offset="1" stop-color="#22282b"/></linearGradient>
<linearGradient id="m20Baul" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d666b"/><stop offset=".6" stop-color="#3a4247"/><stop offset="1" stop-color="#252b2e"/></linearGradient>
<linearGradient id="m20Plast" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7d878d"/><stop offset="1" stop-color="#454d52"/></linearGradient>
<linearGradient id="m20Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1f2"/><stop offset=".45" stop-color="#a3abb0"/><stop offset="1" stop-color="#555c61"/></linearGradient>
<linearGradient id="m20AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#3a4145"/></linearGradient>
<linearGradient id="m20Caucho" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3e4346"/><stop offset="1" stop-color="#17191a"/></linearGradient>
<linearGradient id="m20Asidero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9ced1"/><stop offset=".5" stop-color="#8d969b"/><stop offset="1" stop-color="#4b555b"/></linearGradient>
<filter id="m20Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

function arteCtx(){
  const g=(d)=>`<path d="${d}" fill="none" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>`;
  return `<g opacity=".55" pointer-events="none">
    ${g("M640 420 L760 420 Q820 424 850 470 L860 520")}
    ${g("M140 470 L110 560 L90 640")}
    <text x="726" y="520" fill="#7d878d" font-size="18">Cola (fig. 16)</text>
    <path d="M100 676 l-40 0 m10 -8 l-10 8 l10 8" stroke="#7d878d" stroke-width="2" fill="none"/><text x="108" y="682" fill="#7d878d" font-size="16">Adelante ←</text>
  </g>`;
}

/* ---------- asiento (1) abierto, con su forro (2), tacos (3, 4) y empaque (5) ---------- */
const P_ASIENTO="M-6 -4 Q-12 -40 30 -50 L200 -62 Q250 -64 270 -80 L300 -96 L420 -92 Q450 -90 448 -60 L440 -6 Z";
function arteAsiento(){
  return `<g filter="url(#m20Sombra)" transform="${GIRO}">
    <path d="${P_ASIENTO}" fill="url(#m20Asiento)" stroke="${borde}" stroke-width="2.5"/>
    <path d="M-4 -2 L440 -8 L440 4 L0 10 Z" fill="url(#m20Base)" stroke="${borde}" stroke-width="2"/>
    ${toque(-10,-100,462,112)}</g>`;
}
function arteForro(){
  return `<g transform="${GIRO}">
    <path d="M-2 -30 Q-4 -44 30 -48 L200 -60 Q250 -62 270 -78 L300 -94 L420 -90 Q446 -88 446 -60" fill="none" stroke="#6b7479" stroke-width="5" stroke-linecap="round"/>
    <path d="M40 -38 L200 -50 Q246 -52 266 -66 L296 -82 L410 -80" fill="none" stroke="#8d969b" stroke-width="1.5" stroke-dasharray="5 4"/>
    ${brillo("M50 -44 L190 -55",.2)}
    ${toque(-6,-100,456,64)}</g>`;
}
function arteTacos3(){
  const t=(x)=>`<rect x="${x-9}" y="8" width="18" height="10" rx="4" fill="url(#m20Caucho)" stroke="#6b7479" stroke-width="1.5"/>`;
  return `<g transform="${GIRO}">${t(90)}${t(380)}${toque(78,4,24,18)}${toque(368,4,24,18)}</g>`;
}
function arteTaco4(){
  return `<g transform="${GIRO}"><rect x="208" y="8" width="24" height="12" rx="5" fill="url(#m20Caucho)" stroke="#6b7479" stroke-width="1.5"/>${toque(204,4,32,20)}</g>`;
}
function arteEmpaque5(){
  return `<g transform="${GIRO}"><path d="M8 12 L432 6" stroke="url(#m20Caucho)" stroke-width="6" stroke-linecap="round"/><path d="M8 12 L432 6" stroke="#6b7479" stroke-width="1" stroke-dasharray="3 5"/>${toque(4,2,432,16)}</g>`;
}

/* ---------- baúl (7) visto un poco desde arriba ---------- */
function arteBaul(){
  return `<g filter="url(#m20Sombra)">
    <path d="M200 420 L645 398 L628 532 Q622 552 600 554 L252 572 Q226 574 222 550 Z" fill="url(#m20Baul)" stroke="${borde}" stroke-width="2.5"/>
    <path d="M200 420 L236 374 L640 352 L645 398 Z" fill="#14181a" stroke="#3a4247" stroke-width="2"/>
    <path d="M236 374 L640 352" stroke="#5d666b" stroke-width="3"/>
    ${brillo("M214 432 L630 412",.3)}
    <path d="M300 470 L560 458" stroke="#000" stroke-opacity=".18" stroke-width="10"/>
  </g>`;
}
function arteTapon11(){return `<g><circle cx="430" cy="506" r="9" fill="url(#m20Caucho)" stroke="#6b7479" stroke-width="1.5"/>${toque(418,494,24,24)}</g>`}
function arteEtiqueta42(){
  return `<g><path d="M520 366 L580 363 L580 377 L520 380 Z" fill="#d9dde0" stroke="#4b555b" stroke-width="1"/><path d="M526 371 L560 369" stroke="#4b555b" stroke-width="2"/>${toque(514,358,72,26)}</g>`;
}
/* tapa de la batería (33) y soporte de la batería (18, por dentro) */
function arteTapaBat(){
  return `<g filter="url(#m20Sombra)"><path d="M240 412 L262 382 L340 378 L322 409 Z" fill="url(#m20Plast)" stroke="${borde}" stroke-width="2"/>
    ${brillo("M266 386 L334 382",.3)}${toque(236,374,108,42)}</g>`;
}
function arteSoporteBat(){
  return `<g class="esq-oculto-arm"><path d="M256 404 L276 386 L324 384 L310 404 Z" fill="none" stroke="url(#m20AceroOsc)" stroke-width="5"/>${toque(250,380,80,28)}</g>`;
}
/* bandeja de las herramientas (37), llave de bujía (40) y mango (41) */
function arteHerr(){
  return `<g filter="url(#m20Sombra)"><path d="M352 406 L372 378 L448 374 L432 402 Z" fill="url(#m20Plast)" stroke="${borde}" stroke-width="2"/>${toque(348,370,104,40)}</g>`;
}
function arteLlave40(){
  return `<g><rect x="372" y="381" width="38" height="10" rx="2" fill="url(#m20Acero)" stroke="${borde}" stroke-width="1.5"/><path d="M372 381 l-5 5 l5 5 M410 381 l5 5 l-5 5" fill="none" stroke="#8d969b" stroke-width="2"/>${toque(364,376,56,20)}</g>`;
}
function arteMango41(){
  return `<g><path d="M372 398 L428 395" stroke="url(#m20AceroOsc)" stroke-width="4" stroke-linecap="round"/><rect x="410" y="391" width="22" height="9" rx="3" fill="#a3322a" stroke="${borde}" stroke-width="1.2"/>${toque(366,388,72,16)}</g>`;
}

/* ---------- bisagra (12), gancho de los resortes (14) ---------- */
function arteBisagra(){
  return `<g filter="url(#m20Sombra)"><path d="M160 398 L232 396 L222 452 L172 454 Z" fill="url(#m20AceroOsc)" stroke="${borde}" stroke-width="2"/>
    <circle cx="190" cy="410" r="12" fill="#2b3135" stroke="${borde}" stroke-width="2"/>${toque(156,392,80,66)}</g>`;
}
function arteGancho14(){
  return `<g filter="url(#m20Sombra)"><path d="M140 520 L190 520 L190 506 M140 520 Q128 520 130 508 L132 500" fill="none" stroke="url(#m20Acero)" stroke-width="6" stroke-linecap="round"/>${toque(122,494,76,34)}</g>`;
}

/* ---------- asidero (27) ---------- */
function arteAsidero(){
  return `<g filter="url(#m20Sombra)">
    <path d="M590 388 Q640 360 720 352 Q792 346 806 372 L796 394 Q764 384 722 386 Q664 390 610 406 Z" fill="url(#m20Asidero)" stroke="${borde}" stroke-width="2.5"/>
    <path d="M690 368 Q740 362 780 368" fill="none" stroke="#2b3135" stroke-width="6" stroke-linecap="round"/>
    ${brillo("M604 386 Q660 364 730 358",.4)}${toque(586,340,226,70)}</g>`;
}
/* ---------- cerradura (22), tope (24), tapa de la cerradura (25) ---------- */
function arteCerradura(){
  return `<g filter="url(#m20Sombra)"><rect x="652" y="414" width="46" height="40" rx="4" fill="url(#m20AceroOsc)" stroke="${borde}" stroke-width="2"/>
    <path d="M664 454 L664 468 Q672 474 680 468 L680 460" fill="none" stroke="url(#m20Acero)" stroke-width="5" stroke-linecap="round"/>${toque(648,410,54,66)}</g>`;
}
function arteTope24(){return `<g><rect x="608" y="388" width="20" height="11" rx="3" fill="url(#m20Caucho)" stroke="#6b7479" stroke-width="1.5"/>${toque(602,382,32,22)}</g>`}
function arteTapaCerr(){
  return `<g filter="url(#m20Sombra)"><path d="M644 406 L712 402 L708 440 L648 444 Z" fill="url(#m20Plast)" stroke="${borde}" stroke-width="2"/>${brillo("M650 412 L704 408",.3)}${toque(640,398,76,48)}</g>`;
}
/* ---------- faldón (35) ---------- */
function arteFaldon(){
  return `<g filter="url(#m20Sombra)"><path d="M560 556 L700 532 L712 612 Q704 624 684 622 L580 630 Z" fill="url(#m20Caucho)" stroke="${borde}" stroke-width="2"/>
    ${brillo("M572 566 L694 546",.18)}${toque(556,528,160,104)}</g>`;
}

/* ================= «Cómo funciona»: abrir y cerrar el asiento ================= */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Corte del asiento y el baúl: el botón SEAT tira del cable, la cerradura suelta el asiento y los resortes de la bisagra lo levantan; con la batería descargada, la guaya de la llave mecánica hace lo mismo. A la derecha, el seguro, el asiento, la carga del baúl y lo que pasa</title>
  <text class="esq-fn-et esq-claro" x="14" y="30">El asiento y el baúl</text>
  <path d="M60 240 L400 240 L384 360 Q380 372 366 372 L84 372 Q68 372 66 358 Z" fill="#2a3034" fill-opacity=".6" stroke="#8d969b" stroke-width="3"/>
  <rect id="fn20-k" x="120" y="372" width="0" height="0" fill="#d9a441" fill-opacity=".6" style="transition:all .6s"/>
  <g id="fn20-as" style="transform-origin:70px 236px;transition:transform .9s">
    <path d="M70 236 Q60 200 100 196 L250 186 Q290 180 310 166 L392 162 Q412 162 410 190 L404 236 Z" fill="#3a4145" stroke="#c9ced1" stroke-width="2"/>
    <path d="M396 236 L396 252" stroke="#c9ced1" stroke-width="5" stroke-linecap="round"/>
  </g>
  <path id="fn20-rs" d="M78 250 l8 6 l-8 6 l8 6 l-8 6 l8 6 l-8 6" fill="none" stroke="#d9c27a" stroke-width="3" style="transition:stroke .4s"/>
  <circle cx="70" cy="236" r="7" fill="#9ba3a8"/>
  <rect x="380" y="246" width="34" height="30" rx="4" fill="#5d666b" stroke="#c9ced1" stroke-width="2"/>
  <path id="fn20-ga" d="M392 256 q10 -2 10 10" fill="none" stroke="#f0b04a" stroke-width="4" style="transform-origin:392px 262px;transition:transform .5s"/>
  <path d="M396 276 L396 400 L40 400 L40 300" fill="none" stroke="#6f787d" stroke-width="4"/>
  <path id="fn20-c1" d="M396 276 L396 400 L40 400 L40 300" fill="none" stroke="#f0b04a" stroke-width="4" stroke-dasharray="6 8" opacity="0" style="transition:opacity .4s"/>
  <path d="M414 262 L460 262 L460 420" fill="none" stroke="#6f787d" stroke-width="4"/>
  <path id="fn20-c2" d="M414 262 L460 262 L460 420" fill="none" stroke="#f0b04a" stroke-width="4" stroke-dasharray="6 8" opacity="0" style="transition:opacity .4s"/>
  <text class="esq-fn-et" x="160" y="150" data-xm="160" data-ym="150">Asiento</text>
  <text class="esq-fn-et" x="180" y="290" data-xm="180" data-ym="290">Baúl</text>
  <text class="esq-fn-et" x="300" y="120" data-xm="300" data-ym="120">Cerradura</text><path d="M360 126 L392 244" stroke="#9ba3a8" stroke-width="2"/>
  <text class="esq-fn-et" x="14" y="80" data-xm="14" data-ym="80">Resortes</text><path d="M50 86 L80 248" stroke="#9ba3a8" stroke-width="2"/>
  <text class="esq-fn-et" x="14" y="430" data-xm="14" data-ym="226">Cable del botón</text>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="80">Seguro</text><text class="esq-fn-et esq-claro" id="fn20-s" x="700" y="80">trabado</text>
    <text class="esq-fn-et esq-claro" x="504" y="130">Asiento</text><text class="esq-fn-et esq-claro" id="fn20-a" x="700" y="130">cerrado</text>
    <text class="esq-fn-et esq-claro" x="504" y="180">Carga</text><text class="esq-fn-et esq-claro" id="fn20-kg" x="700" y="180">0 kg</text>
    <rect x="504" y="194" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn20-kb" x="504" y="194" width="0" height="12" rx="6" fill="#d9a441" style="transition:width .6s"/>
    <text class="esq-fn-et" x="790" y="230">máx. 5</text>
    <text class="esq-fn-et esq-claro" x="504" y="270">Lo que pasa</text><text class="esq-fn-et esq-claro" id="fn20-t" x="504" y="310">cerrado y trabado</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const ab=!!s.abierto, kg=s.kg||0;
  $("fn20-as").style.transform=`rotate(${ab?-38:0}deg)`;
  $("fn20-ga").style.transform=`rotate(${s.suelto?40:0}deg)`;
  $("fn20-c1").setAttribute("opacity",s.cable?"1":"0");
  $("fn20-c2").setAttribute("opacity",s.guaya?"1":"0");
  $("fn20-rs").setAttribute("stroke",ab?"#f0b04a":"#d9c27a");
  $("fn20-s").textContent=s.suelto?"suelto":"trabado";
  $("fn20-a").textContent=ab?"abierto":"cerrado";
  $("fn20-kg").textContent=`${kg.toString().replace(".",",")} kg`;
  $("fn20-kb").setAttribute("width",Math.round(372*Math.min(kg,5)/5));
  $("fn20-kb").setAttribute("fill",kg>5?"#c0392b":"#d9a441");
  const h=Math.round(90*Math.min(kg,5)/5); $("fn20-k").setAttribute("y",368-h); $("fn20-k").setAttribute("height",h); $("fn20-k").setAttribute("width",h?220:0);
  $("fn20-t").textContent=s.t||"cerrado y trabado";
}
return {defs:DEFS,arteCtx,arteAsiento,arteForro,arteTacos3,arteTaco4,arteEmpaque5,arteBaul,arteTapon11,arteEtiqueta42,arteTapaBat,arteSoporteBat,
  arteHerr,arteLlave40,arteMango41,arteBisagra,arteGancho14,arteAsidero,arteCerradura,arteTope24,arteTapaCerr,arteFaldon,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
