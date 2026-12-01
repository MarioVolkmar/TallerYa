/* Arte de la lámina 25 de la NMAX 155 (manubrio y cable del acelerador): dibujos propios de TallerYa.
   Vista desde el asiento, como lo ves al manejar (tu derecha a la derecha): el manubrio con su poste sobre la columna,
   el puño del acelerador a la derecha y el fijo a la izquierda, los espejos en las bases de las manetas, la cubierta
   de arriba con su emblema central y la de abajo, y el cable doble del acelerador que baja hasta el cuerpo de
   aceleración. Bombas, manetas, interruptores, columna y cuerpo de aceleración son contexto (figs. 8, 18, 26 y 35).
   Tornillos, tuercas, abrazaderas, gomas y remaches salen de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig25"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const AT=[0.4,-0.3];
function extruir(d,t,pasos,fill){pasos=Math.max(pasos,Math.round(t/4));let r=`<path d="${d}" transform="translate(${f(AT[0]*t)} ${f(AT[1]*t)})" fill="${fill}" stroke="#23282b" stroke-width="1.2"/>`;for(let i=pasos-1;i>=1;i--)r+=`<path d="${d}" transform="translate(${f(AT[0]*t*i/pasos)} ${f(AT[1]*t*i/pasos)})" fill="${fill}"/>`;return r}
const rr=(x0,y0,x1,y1,r)=>`M${x0+r} ${y0} L${x1-r} ${y0} Q${x1} ${y0} ${x1} ${y0+r} L${x1} ${y1-r} Q${x1} ${y1} ${x1-r} ${y1} L${x0+r} ${y1} Q${x0} ${y1} ${x0} ${y1-r} L${x0} ${y0+r} Q${x0} ${y0} ${x0+r} ${y0} Z`;
const toque=(x,y,w,h)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#000" fill-opacity="0" pointer-events="all"/>`;

const DEFS=`
<linearGradient id="m25Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1f2"/><stop offset=".45" stop-color="#a3abb0"/><stop offset="1" stop-color="#555c61"/></linearGradient>
<linearGradient id="m25AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#3a4145"/></linearGradient>
<linearGradient id="m25Tubo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d6dadd"/><stop offset=".5" stop-color="#8a9297"/><stop offset="1" stop-color="#3f464a"/></linearGradient>
<linearGradient id="m25Caucho" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4f52"/><stop offset=".5" stop-color="#26292b"/><stop offset="1" stop-color="#131516"/></linearGradient>
<linearGradient id="m25Cub" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#58626a"/><stop offset=".55" stop-color="#2f363b"/><stop offset="1" stop-color="#1c2124"/></linearGradient>
<linearGradient id="m25CubInf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3c4449"/><stop offset="1" stop-color="#161a1c"/></linearGradient>
<linearGradient id="m25Emb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7d93a8"/><stop offset=".5" stop-color="#3f5468"/><stop offset="1" stop-color="#22303c"/></linearGradient>
<linearGradient id="m25Vidrio" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b9cfdc"/><stop offset=".5" stop-color="#6c8696"/><stop offset="1" stop-color="#2f3f49"/></linearGradient>
<filter id="m25Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

/* ---------- contexto: columna (fig. 18), bombas y manetas (fig. 26), interruptores (fig. 35), cuerpo de aceleración (fig. 8) ---------- */
function arteCtx(){
  const g=(d)=>`<path d="${d}" fill="#1d2326" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>`;
  return `<g opacity=".5" pointer-events="none">
    ${g("M432 400 L468 400 L468 520 L432 520 Z")}
    ${g("M590 304 L650 304 L650 346 L590 346 Z")}${g("M640 340 Q700 360 790 392 L786 404 Q700 378 632 352 Z")}
    ${g("M250 304 L310 304 L310 346 L250 346 Z")}${g("M260 340 Q200 360 110 392 L114 404 Q200 378 268 352 Z")}
    ${g("M656 300 L704 300 L704 362 L656 362 Z")}${g("M196 300 L244 300 L244 362 L196 362 Z")}
    ${g("M150 574 L232 574 L232 640 L150 640 Z")}
  </g>
  <text class="esq-ctx-et" x="476" y="512" fill="#8d979d" font-size="17">Columna (fig. 18)</text>
  <text class="esq-ctx-et" x="120" y="664" fill="#8d979d" font-size="17">Cuerpo de aceleración (fig. 8)</text>`;
}

/* ---------- manubrio (1): tubo con el poste central que abraza la columna ---------- */
const P_BAR="M88 330 L290 322 Q372 316 402 300 L498 300 Q528 316 610 322 L812 330";
function arteManubrio(){
  return `<g filter="url(#m25Sombra)">
    <path d="${P_BAR}" fill="none" stroke="#23282b" stroke-width="24" stroke-linecap="round"/>
    <path d="${P_BAR}" fill="none" stroke="url(#m25Tubo)" stroke-width="19" stroke-linecap="round"/>
    <path d="M100 324 L290 317" stroke="#fff" stroke-opacity=".45" stroke-width="2.5"/><path d="M610 317 L800 324" stroke="#fff" stroke-opacity=".45" stroke-width="2.5"/>
    <path d="${rr(424,296,476,408,8)}" fill="url(#m25AceroOsc)" stroke="#23282b" stroke-width="1.4"/>
    <path d="M430 304 L430 400" stroke="#fff" stroke-opacity=".3" stroke-width="2"/>
    <circle cx="450" cy="372" r="9" fill="#15191b" stroke="#6f787d" stroke-width="1.5"/>
    ${toque(88,316,724,28)}
  </g>`;
}

/* ---------- puños (4 acelerador, derecha; 5 fijo, izquierda) y tapas de los extremos (6) ---------- */
function puno(x0,x1,tubo){
  let r=`<path d="${rr(x0,314,x1,346,10)}" fill="url(#m25Caucho)" stroke="#0e1011" stroke-width="1.4"/>`;
  for(let x=x0+14;x<x1-8;x+=9)r+=`<path d="M${x} 318 L${x} 342" stroke="#3a3f42" stroke-width="2"/>`;
  if(tubo)r+=`<path d="${rr(tubo,310,tubo+16,350,4)}" fill="#2a2f32" stroke="#0e1011" stroke-width="1.2"/>`;
  return `<g filter="url(#m25Sombra)">${r}<path d="M${x0+8} 318 L${x1-8} 318" stroke="#fff" stroke-opacity=".18" stroke-width="2"/></g>`;
}
function artePunoAcel(){return puno(704,812,704)}
function artePuno(){return puno(88,196,0)}
function tapa(cx){return `<g filter="url(#m25Sombra)"><path d="${rr(cx-9,316,cx+9,344,6)}" fill="url(#m25AceroOsc)" stroke="#23282b" stroke-width="1.3"/><circle cx="${cx}" cy="330" r="4" fill="#15191b"/></g>`}
function arteTapaIzq(){return tapa(80)}
function arteTapaDer(){return tapa(820)}

/* ---------- espejos (7 izquierdo, 8 derecho): cabeza con vidrio, brazo y espiga roscada ---------- */
function espejo(s){
  const X=x=>450+s*(x-450);
  const cab=`M${X(110)} 116 Q${X(118)} 86 ${X(170)} 84 L${X(240)} 92 Q${X(262)} 98 ${X(256)} 126 Q${X(248)} 156 ${X(200)} 156 L${X(140)} 150 Q${X(106)} 146 ${X(110)} 116 Z`;
  const vid=`M${X(124)} 116 Q${X(130)} 96 ${X(170)} 95 L${X(236)} 102 Q${X(248)} 106 ${X(244)} 124 Q${X(238)} 144 ${X(202)} 144 L${X(144)} 140 Q${X(120)} 136 ${X(124)} 116 Z`;
  return `<g filter="url(#m25Sombra)">
    <path d="M${X(236)} 140 L${X(272)} 250 L${X(278)} 300" fill="none" stroke="#23282b" stroke-width="10" stroke-linecap="round"/>
    <path d="M${X(236)} 140 L${X(272)} 250 L${X(278)} 300" fill="none" stroke="url(#m25AceroOsc)" stroke-width="6" stroke-linecap="round"/>
    <path d="${rr(Math.min(X(270),X(286)),282,Math.max(X(270),X(286)),300,3)}" fill="url(#m25Acero)" stroke="#23282b"/>
    ${extruir(cab,10,3,"#1a1e20")}
    <path d="${cab}" fill="#24292c" stroke="#6f787d" stroke-width="1.5"/>
    <path d="${vid}" fill="url(#m25Vidrio)" stroke="#1a1e20"/>
    <path d="M${X(140)} 108 L${X(200)} 104" stroke="#fff" stroke-opacity=".55" stroke-width="2.5"/>
    ${toque(Math.min(X(236),X(280)),140,40,160)}
  </g>`;
}
function arteEspejoIzq(){return espejo(1)}
function arteEspejoDer(){return espejo(-1)}

/* ---------- cable del acelerador (9): dos cables (halar y retorno) del puño al cuerpo de aceleración ---------- */
const P_C1="M676 362 Q690 430 642 474 Q566 548 470 584 Q340 626 232 596";
const P_C2="M688 362 Q704 436 652 484 Q576 560 474 596 Q342 640 232 612";
function arteCable(){
  const c=d=>`<path d="${d}" fill="none" stroke="#0e1011" stroke-width="9" stroke-linecap="round"/><path d="${d}" fill="none" stroke="#3a4044" stroke-width="5.5" stroke-linecap="round"/>`;
  return `<g>${c(P_C1)}${c(P_C2)}
    <path d="M660 354 L702 354 L700 372 L664 372 Z" fill="url(#m25AceroOsc)" stroke="#23282b"/>
    <path d="M216 582 L246 582 L246 624 L216 624 Z" fill="url(#m25AceroOsc)" stroke="#23282b"/>
    <path d="M560 548 Q600 520 640 478" stroke="#fff" stroke-opacity=".2" stroke-width="1.5" fill="none"/>
    <path d="${P_C1}" fill="none" stroke="#000" stroke-opacity="0" stroke-width="26" pointer-events="stroke"/>
  </g>`;
}

/* ---------- cubierta de abajo (22): bandeja oscura bajo el poste ---------- */
function arteCubInf(){
  const P="M318 372 L582 372 Q590 374 586 384 L562 446 Q450 474 338 446 L314 384 Q310 374 318 372 Z";
  return `<g filter="url(#m25Sombra)">${extruir(P,8,2,"#121517")}
    <path d="${P}" fill="url(#m25CubInf)" stroke="#78838a" stroke-width="1.6"/>
    <path d="M340 386 L560 386" stroke="#fff" stroke-opacity=".22" stroke-width="2"/>
    <path d="M360 430 Q450 452 540 430" fill="none" stroke="#4b555b" stroke-width="2"/>
  </g>`;
}

/* ---------- cubierta de arriba (16): tapa ancha del centro del manubrio, con huecos de los espejos ---------- */
function arteCubSup(){
  const P="M288 302 Q296 238 362 230 L538 230 Q604 238 612 302 L602 360 Q560 386 450 388 Q340 386 298 360 Z";
  return `<g filter="url(#m25Sombra)">${extruir(P,10,3,"#15191c")}
    <path d="${P}" fill="url(#m25Cub)" stroke="#8a959c" stroke-width="1.7"/>
    <path d="M318 262 Q330 244 368 240 L532 240 Q570 244 582 262" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2.5"/>
    <path d="M320 330 Q450 352 580 330" fill="none" stroke="#4b555b" stroke-width="2"/>
    <path d="M300 300 L330 300 M570 300 L600 300" stroke="#141819" stroke-width="5" stroke-linecap="round"/>
  </g>`;
}

/* ---------- emblema central (19): tapa de color con su tornillo al centro ---------- */
function arteEmblema(){
  const P="M392 240 Q450 204 508 240 L500 268 Q450 254 400 268 Z";
  return `<g filter="url(#m25Sombra)">${extruir(P,6,2,"#1c2730")}
    <path d="${P}" fill="url(#m25Emb)" stroke="#a9bccc" stroke-width="1.5"/>
    <path d="M404 238 Q450 214 496 238" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2"/>
  </g>`;
}

/* ---------- emblemas adhesivos (26 en la tapa central, 27 en la cubierta) ---------- */
function arteEmb26(){return `<g><path d="${rr(466,226,486,236,3)}" fill="#d9dee2" stroke="#2a3034"/>${toque(462,222,28,18)}</g>`}
function arteEmb27(){return `<g><path d="${rr(520,340,566,352,3)}" fill="#c7cdd1" stroke="#2a3034"/><path d="M526 346 L560 346" stroke="#5d656a" stroke-width="1.5"/>${toque(516,336,54,20)}</g>`}

/* ================= «Cómo funciona»: el puño, los dos cables y la mariposa ================= */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">El acelerador: al girar el puño, el tambor tira del cable de halar y abre la mariposa del cuerpo de aceleración; al soltarlo, el resorte la cierra y el cable de retorno la asegura. A la derecha, cuánto giras el puño, cuánto abre la mariposa y qué hace el motor</title>
  <style>@keyframes esq25fl{to{stroke-dashoffset:-28}} .esq-fn25-fl{stroke-dasharray:8 6;animation:esq25fl 1s linear infinite} @media(prefers-reduced-motion:reduce){.esq-fn25-fl{animation:none!important}}</style>
  <text class="esq-fn-et esq-claro" x="14" y="30">El acelerador por dentro</text>
  <rect x="20" y="70" width="120" height="40" rx="12" fill="#26292b" stroke="#6f787d" stroke-width="2"/>
  ${Array.from({length:9},(_,i)=>`<line x1="${34+i*12}" y1="74" x2="${34+i*12}" y2="106" stroke="#3a3f42" stroke-width="2"/>`).join("")}
  <text class="esq-fn-et" x="24" y="140">Puño</text>
  <circle cx="180" cy="90" r="30" fill="#3a4145" stroke="#9ba3a8" stroke-width="2"/>
  <g id="fn25-tambor" style="transform-origin:180px 90px;transition:transform .7s"><line x1="180" y1="90" x2="180" y2="62" stroke="#f0b04a" stroke-width="4"/></g>
  <text class="esq-fn-et" x="150" y="150">Tambor</text>
  <path id="fn25-hale" d="M196 64 Q290 60 330 150 L362 176" fill="none" stroke="#8d979d" stroke-width="5" style="transition:stroke .4s"/>
  <path id="fn25-ret" d="M196 116 Q260 170 300 240 L350 250" fill="none" stroke="#8d979d" stroke-width="5" style="transition:stroke .4s"/>
  <text class="esq-fn-et" x="236" y="104" data-xm="236" data-ym="134">Cable de halar</text>
  <text class="esq-fn-et" x="150" y="226" data-xm="150" data-ym="230">Cable de retorno</text>
  <circle cx="390" cy="210" r="52" fill="#1b2023" stroke="#9ba3a8" stroke-width="3"/>
  <circle cx="390" cy="210" r="40" fill="#0f1214" stroke="#4b555b" stroke-width="2"/>
  <path id="fn25-aire" class="esq-fn25-fl" d="M390 120 L390 300" stroke="#7fc3e8" stroke-width="5" opacity="0" style="transition:opacity .5s"/>
  <g id="fn25-mar" style="transform-origin:390px 210px;transition:transform .7s"><rect x="352" y="206" width="76" height="8" rx="3" fill="#c9ced1" stroke="#23282b"/></g>
  <circle cx="390" cy="210" r="5" fill="#23282b"/>
  <text class="esq-fn-et" x="330" y="292">Mariposa</text>
  <text id="fn25-giro" class="esq-fn-et" x="40" y="290" opacity="0" style="transition:opacity .4s">Manubrio girado</text>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="76">Puño</text><text class="esq-fn-et esq-claro" id="fn25-p" x="760" y="76">0 %</text>
    <rect x="504" y="92" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn25-bp" x="504" y="92" width="0" height="12" rx="6" fill="#f0b04a" style="transition:width .6s"/>
    <text class="esq-fn-et esq-claro" x="504" y="146">Mariposa</text><text class="esq-fn-et esq-claro" id="fn25-m" x="760" y="146">cerrada</text>
    <rect x="504" y="162" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn25-bm" x="504" y="162" width="0" height="12" rx="6" fill="#4aa3d8" style="transition:width .6s"/>
    <text class="esq-fn-et esq-claro" x="504" y="216">Cable</text><text class="esq-fn-et esq-claro" id="fn25-c" x="640" y="216">—</text>
    <text class="esq-fn-et esq-claro" x="504" y="262">Motor</text><text class="esq-fn-et esq-claro" id="fn25-mo" x="640" y="262">ralentí</text>
    <text class="esq-fn-et" x="504" y="330">Juego libre del puño:</text><text class="esq-fn-et" x="504" y="362">3,0–5,0 mm (manual).</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const p=s.p||0, m=s.m||0;
  $("fn25-tambor").style.transform=`rotate(${Math.round(p*0.9)}deg)`;
  $("fn25-mar").style.transform=`rotate(${Math.round(-m*0.85)}deg)`;
  $("fn25-p").textContent=`${p} %`; $("fn25-bp").setAttribute("width",Math.round(3.72*p));
  $("fn25-m").textContent=m?`${m} % aprox.`:"cerrada"; $("fn25-bm").setAttribute("width",Math.round(3.72*m));
  $("fn25-hale").setAttribute("stroke",s.c==="hale"?"#f0b04a":s.c==="mal"?"#e0473a":"#8d979d");
  $("fn25-ret").setAttribute("stroke",s.c==="ret"?"#4aa3d8":"#8d979d");
  $("fn25-c").textContent=s.ct||"—"; $("fn25-mo").textContent=s.mo||"ralentí";
  $("fn25-aire").style.opacity=m?1:0; $("fn25-giro").style.opacity=s.gir?1:0;
}
return {defs:DEFS,arteCtx,arteManubrio,artePunoAcel,artePuno,arteTapaIzq,arteTapaDer,arteEspejoIzq,arteEspejoDer,arteCable,arteCubInf,arteCubSup,arteEmblema,arteEmb26,arteEmb27,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
