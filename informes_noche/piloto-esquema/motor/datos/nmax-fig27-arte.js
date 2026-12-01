/* Arte de la lámina 27 de la NMAX 155 (caballetes, pisaderas, tapetes, tapas y apoyapiés del pasajero): dibujos propios de TallerYa.
   Vista de tres cuartos desde adelante y a la izquierda, con el frente de la moto a la izquierda: la pisadera izquierda
   al frente y la derecha detrás (corrida con "tr"), el túnel central entre las dos como contexto, las molduras en el
   borde de afuera de cada pisadera, la cubierta baja debajo del piso, los dos caballetes abajo (dibujados bajados para
   que se vean) y los apoyapiés del pasajero atrás. Tornillos, tuercas, cauchos, resortes, pasadores y remaches salen
   de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig27"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const AT=[0.4,-0.3];
function extruir(d,t,pasos,fill){pasos=Math.max(pasos,Math.round(t/4));let r=`<path d="${d}" transform="translate(${f(AT[0]*t)} ${f(AT[1]*t)})" fill="${fill}" stroke="#23282b" stroke-width="1.2"/>`;for(let i=pasos-1;i>=1;i--)r+=`<path d="${d}" transform="translate(${f(AT[0]*t*i/pasos)} ${f(AT[1]*t*i/pasos)})" fill="${fill}"/>`;return r}
const toque=(x,y,w,h)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#000" fill-opacity="0" pointer-events="all"/>`;
const ranuras=(x0,y0,x1,y1,dx,dy,n)=>Array.from({length:n},(_,i)=>{const t=(i+1)/(n+1);return `<path d="M${f(x0+(x1-x0)*t)} ${f(y0+(y1-y0)*t)} l${dx} ${dy}" stroke="#4a5155" stroke-width="2.2" stroke-linecap="round"/>`}).join("");

const DEFS=`
<linearGradient id="m27Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1f2"/><stop offset=".45" stop-color="#a3abb0"/><stop offset="1" stop-color="#555c61"/></linearGradient>
<linearGradient id="m27AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#3a4145"/></linearGradient>
<linearGradient id="m27Negro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d666c"/><stop offset=".5" stop-color="#30373b"/><stop offset="1" stop-color="#1a1f22"/></linearGradient>
<linearGradient id="m27Piso" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a646b"/><stop offset="1" stop-color="#2c3338"/></linearGradient>
<linearGradient id="m27Falda" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4247"/><stop offset="1" stop-color="#1b2023"/></linearGradient>
<linearGradient id="m27Caucho" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3e4346"/><stop offset="1" stop-color="#17191a"/></linearGradient>
<linearGradient id="m27Moldura" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7f8c96"/><stop offset=".5" stop-color="#4a565f"/><stop offset="1" stop-color="#2a3238"/></linearGradient>
<linearGradient id="m27Baja" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#454e54"/><stop offset="1" stop-color="#191d20"/></linearGradient>
<filter id="m27Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

/* ---------- contexto: túnel central, soportes del chasis y sentido de marcha ---------- */
function arteCtx(){
  const g=(d)=>`<path d="${d}" fill="#1d2326" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>`;
  return `<g opacity=".5" pointer-events="none">
    ${g("M210 394 L600 394 L690 280 L300 280 Z")}
    ${g("M276 520 L356 520 L356 560 L276 560 Z")}
    ${g("M582 512 L680 470 L690 520 L594 562 Z")}
    ${g("M640 360 L860 220 L860 250 L650 390 Z")}
  </g>
  <path d="M120 96 L52 96 M52 96 L68 86 M52 96 L68 106" stroke="#8d979d" stroke-width="3" fill="none" pointer-events="none"/>
  <text class="esq-ctx-et" x="130" y="102" fill="#8d979d" font-size="17">Adelante</text>
  <text class="esq-ctx-et" x="388" y="344" fill="#8d979d" font-size="17">Túnel central</text>`;
}

/* ---------- pisadera (14 izquierda; 21 derecha, la misma corrida con "tr"): piso, subida delantera y falda ---------- */
const S_PISO="M170 430 L560 430 L600 394 L210 394 Z";
const S_SUBE="M170 430 L210 394 L170 318 L130 352 Z";
const S_FALDA="M130 352 L170 430 L560 430 L556 448 L168 448 L128 370 Z";
function artePisadera(falda){
  return `<g filter="url(#m27Sombra)">
    ${falda?`<path d="${S_FALDA}" fill="url(#m27Falda)" stroke="#78838a" stroke-width="1.5"/>`:""}
    <path d="${S_PISO}" fill="url(#m27Piso)" stroke="#9aa5ab" stroke-width="1.7"/>
    <path d="${S_SUBE}" fill="url(#m27Piso)" stroke="#9aa5ab" stroke-width="1.7"/>
    <path d="M214 400 L592 400" stroke="#fff" stroke-opacity=".25" stroke-width="2"/>
    <path d="M176 424 L556 424" stroke="#1b2023" stroke-width="2"/>
  </g>`;
}

/* ---------- tapetes (35 y 37 en la izquierda; 38 y 36 en la derecha): caucho con estrías ---------- */
const T_PISO="M226 424 L540 424 L572 398 L258 398 Z";
const T_SUBE="M174 414 L200 392 L170 334 L144 356 Z";
function arteTapetePiso(){
  return `<g><path d="${T_PISO}" fill="url(#m27Caucho)" stroke="#6f787d" stroke-width="1.4"/>
    ${ranuras(232,424,536,424,30,-24,9)}${toque(226,398,346,26)}</g>`;
}
function arteTapeteSube(){
  return `<g><path d="${T_SUBE}" fill="url(#m27Caucho)" stroke="#6f787d" stroke-width="1.4"/>
    <path d="M172 404 L192 386 M164 388 L184 370 M156 372 L176 354" stroke="#4a5155" stroke-width="2.2" stroke-linecap="round"/></g>`;
}

/* ---------- tapa del depósito del refrigerante (28): bajo el tapete derecho ---------- */
function arteTapaDep(){
  return `<g filter="url(#m27Sombra)"><ellipse cx="510" cy="262" rx="40" ry="13" fill="url(#m27Negro)" stroke="#9aa5ab" stroke-width="1.6"/>
    <ellipse cx="510" cy="260" rx="26" ry="7" fill="none" stroke="#5d666c" stroke-width="1.5"/></g>`;
}

/* ---------- molduras laterales (29 izquierda, 31 derecha): tira de color en el borde de afuera ---------- */
function arteMoldura29(){
  const P="M176 452 L556 452 L548 470 L186 470 Z";
  return `<g filter="url(#m27Sombra)"><path d="${P}" fill="url(#m27Moldura)" stroke="#a9b4ba" stroke-width="1.5"/>
    <path d="M190 456 L548 456" stroke="#fff" stroke-opacity=".35" stroke-width="1.5"/></g>`;
}
function arteMoldura31(){
  const P="M344 240 L734 240 L744 224 L354 224 Z";
  return `<g filter="url(#m27Sombra)"><path d="${P}" fill="url(#m27Moldura)" stroke="#a9b4ba" stroke-width="1.5"/>
    <path d="M358 228 L736 228" stroke="#fff" stroke-opacity=".35" stroke-width="1.5"/></g>`;
}

/* ---------- cubierta baja (33): bandeja bajo el piso ---------- */
function arteCubBaja(){
  const P="M196 476 L548 476 L528 514 L226 514 Z";
  return `<g filter="url(#m27Sombra)">${extruir(P,8,2,"#121517")}
    <path d="${P}" fill="url(#m27Baja)" stroke="#7d888f" stroke-width="1.6"/>
    <path d="M214 482 L534 482" stroke="#fff" stroke-opacity=".22" stroke-width="2"/>
    <path d="M250 500 L506 500" stroke="#4b555b" stroke-width="2"/></g>`;
}

/* ---------- caballete lateral (8): pata con base, oreja del resorte y apoyo del pie ---------- */
function arteCabLat(){
  const P="M290 536 L314 536 L318 556 L246 648 L224 664 L206 656 L214 640 L282 556 Z";
  return `<g filter="url(#m27Sombra)"><path d="${P}" fill="url(#m27Negro)" stroke="#8a959c" stroke-width="1.7"/>
    <path d="M296 546 L232 640" stroke="#fff" stroke-opacity=".25" stroke-width="2"/>
    <path d="M316 560 L340 568 L336 578 L312 572 Z" fill="url(#m27Negro)" stroke="#8a959c" stroke-width="1.4"/>
    <path d="M262 600 L240 594 L236 604 L256 612 Z" fill="url(#m27Negro)" stroke="#8a959c" stroke-width="1.4"/>
    <circle cx="302" cy="546" r="11" fill="none" stroke="#8a959c" stroke-width="1.5"/></g>`;
}

/* ---------- tope de caucho en el soporte del chasis (13) y en el caballete central (4) ---------- */
function arteTope(x,y){
  return `<g filter="url(#m27Sombra)"><path d="M${x-9} ${y+8} L${x-9} ${y-4} Q${x} ${y-14} ${x+9} ${y-4} L${x+9} ${y+8} Z" fill="url(#m27Caucho)" stroke="#8a959c" stroke-width="1.4"/>
    <path d="M${x-12} ${y+8} L${x+12} ${y+8}" stroke="#a3abb0" stroke-width="3"/></g>`;
}
function arteTope13(){return arteTope(384,524)}
function arteTope4(){return arteTope(662,520)}

/* ---------- caballete central (1): dos patas en U, barra de las bases y pedal a la izquierda ---------- */
function arteCabCen(){
  const pata=(x0,y0,x1,y1)=>`<path d="M${x0} ${y0} L${x1} ${y1}" stroke="#23282b" stroke-width="17" stroke-linecap="round"/><path d="M${x0} ${y0} L${x1} ${y1}" stroke="url(#m27Negro)" stroke-width="13" stroke-linecap="round"/>`;
  return `<g filter="url(#m27Sombra)">
    ${pata(658,474,630,594)}
    <path d="M574 658 L632 594" stroke="#23282b" stroke-width="15" stroke-linecap="round"/><path d="M574 658 L632 594" stroke="url(#m27Negro)" stroke-width="11" stroke-linecap="round"/>
    ${pata(602,540,574,658)}
    <path d="M590 600 L548 616" stroke="#23282b" stroke-width="12" stroke-linecap="round"/><path d="M590 600 L548 616" stroke="url(#m27Negro)" stroke-width="8" stroke-linecap="round"/>
    <path d="M532 608 L556 600 L560 624 L536 632 Z" fill="url(#m27Caucho)" stroke="#8a959c" stroke-width="1.3"/>
    <path d="M648 506 L676 494 L678 512 L652 524 Z" fill="url(#m27Negro)" stroke="#8a959c" stroke-width="1.3"/>
    <path d="M604 548 L588 646" stroke="#fff" stroke-opacity=".22" stroke-width="2"/>
    ${toque(560,470,110,200)}
  </g>`;
}

/* ---------- eje del caballete central (2): barra que cruza el soporte ---------- */
function arteEjeCab(){
  return `<g filter="url(#m27Sombra)"><path d="M598 544 L662 470" stroke="#23282b" stroke-width="11" stroke-linecap="round"/>
    <path d="M598 544 L662 470" stroke="url(#m27Acero)" stroke-width="7" stroke-linecap="round"/>
    <ellipse cx="598" cy="544" rx="5" ry="4" fill="#cfd5d8" stroke="#23282b"/>${toque(592,466,76,82)}</g>`;
}

/* ---------- soporte del apoyapiés del pasajero (40; 50 = el mismo corrido con "tr") ---------- */
function arteSoporteAp(){
  const P="M646 378 L716 372 L726 438 L700 446 L662 446 Z";
  return `<g filter="url(#m27Sombra)">${extruir(P,6,2,"#15191c")}
    <path d="${P}" fill="url(#m27AceroOsc)" stroke="#b5bec3" stroke-width="1.6"/>
    <path d="M652 384 L712 380" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>
    <path d="M688 446 L688 432 Q696 424 704 432 L704 446" fill="#2a3034" stroke="#b5bec3" stroke-width="1.3"/></g>`;
}

/* ---------- apoyapiés del pasajero (41; 51 = el mismo corrido): estribo desplegado con su caucho ---------- */
function arteApoyapies(){
  return `<g filter="url(#m27Sombra)">
    <path d="M688 436 L704 436 L712 470 L692 472 Z" fill="url(#m27AceroOsc)" stroke="#b5bec3" stroke-width="1.4"/>
    <path d="M684 468 L716 466 L722 520 L690 524 Z" fill="url(#m27Caucho)" stroke="#8a959c" stroke-width="1.5"/>
    <path d="M690 480 L716 478 M691 492 L718 490 M692 504 L719 502" stroke="#4a5155" stroke-width="2"/></g>`;
}

/* ---------- bola del retén de posición (45; 55 = la misma corrida) ---------- */
function arteBola(){
  return `<g class="esq-oculto-arm"><circle cx="672" cy="424" r="6" fill="url(#m27Acero)" stroke="#23282b" stroke-width="1.2"/>
    <circle cx="670" cy="422" r="2" fill="#fff" fill-opacity=".7"/></g>`;
}

/* ================= «Cómo funciona»: los resortes que sostienen los caballetes y el retén del apoyapiés ================= */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Los caballetes por dentro: el caballete central gira sobre su eje; su resorte lo sostiene arriba o abajo según de qué lado del eje quede la línea del resorte. El caballete lateral apaga el motor cuando está abajo. El apoyapiés del pasajero se queda abierto o cerrado por una bola con resorte. A la derecha, el ángulo del caballete, la rueda trasera y el motor</title>
  <text class="esq-fn-et esq-claro" x="14" y="30">Los caballetes por dentro</text>
  <line x1="10" y1="276" x2="470" y2="276" stroke="#4b555b" stroke-width="3"/>
  <g id="fn27-moto" style="transition:transform .7s">
    <path d="M150 110 L420 110 L440 150 L170 150 Z" fill="#2a3034" stroke="#6f787d" stroke-width="2"/>
    <text class="esq-fn-et" x="230" y="100" data-xm="230" data-ym="100">Moto (chasis)</text>
    <circle cx="404" cy="216" r="58" fill="none" stroke="#6f787d" stroke-width="10"/>
    <circle cx="404" cy="216" r="10" fill="#6f787d"/>
    <text class="esq-fn-et" x="340" y="300" data-xm="330" data-ym="306">Rueda trasera</text>
    <circle cx="300" cy="216" r="5" fill="#f0b04a"/>
    <line id="fn27-res" x1="300" y1="216" x2="200" y2="190" stroke="#f0b04a" stroke-width="5" stroke-dasharray="5 3" style="transition:all .7s"/>
    <g id="fn27-cab" style="transform-origin:200px 160px;transition:transform .7s">
      <line x1="200" y1="160" x2="334" y2="160" stroke="#c9ced1" stroke-width="12" stroke-linecap="round"/>
      <rect x="330" y="148" width="12" height="24" rx="4" fill="#c9ced1"/>
      <circle cx="236" cy="160" r="4" fill="#23282b"/>
    </g>
    <circle cx="200" cy="160" r="9" fill="#3a4145" stroke="#c9ced1" stroke-width="3"/>
    <text class="esq-fn-et" x="110" y="186" data-xm="96" data-ym="186">Eje</text>
    <text class="esq-fn-et" x="210" y="246" data-xm="200" data-ym="246">Resorte</text>
  </g>
  <g id="fn27-lat" style="transform-origin:70px 200px;transition:transform .7s">
    <line x1="70" y1="200" x2="70" y2="272" stroke="#9ba3a8" stroke-width="9" stroke-linecap="round"/>
  </g>
  <circle id="fn27-sw" cx="70" cy="200" r="9" fill="#3fb37f" stroke="#c9ced1" stroke-width="2" style="transition:fill .4s"/>
  <text class="esq-fn-et" x="20" y="166" data-xm="16" data-ym="166">Lateral</text>
  <g transform="translate(400 30)">
    <rect x="0" y="0" width="34" height="40" rx="4" fill="#3a4145" stroke="#9ba3a8" stroke-width="2"/>
    <g id="fn27-ap" style="transform-origin:17px 34px;transition:transform .7s"><rect x="10" y="30" width="14" height="44" rx="5" fill="#26292b" stroke="#9ba3a8" stroke-width="2"/></g>
    <circle id="fn27-bola" cx="17" cy="14" r="6" fill="#d9dee2" style="transition:transform .5s"/>
  </g>
  <text class="esq-fn-et" x="312" y="52" data-xm="300" data-ym="52">Apoyapiés</text>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="76">Caballete central</text><text class="esq-fn-et esq-claro" id="fn27-a" x="770" y="76">0°</text>
    <rect x="504" y="92" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn27-ba" x="504" y="92" width="0" height="12" rx="6" fill="#f0b04a" style="transition:width .6s"/>
    <text class="esq-fn-et esq-claro" x="504" y="146">Resorte</text><text class="esq-fn-et esq-claro" id="fn27-r" x="640" y="146">lo tiene arriba</text>
    <text class="esq-fn-et esq-claro" x="504" y="196">Rueda trasera</text><text class="esq-fn-et esq-claro" id="fn27-w" x="680" y="196">en el piso</text>
    <text class="esq-fn-et esq-claro" x="504" y="246">Lateral</text><text class="esq-fn-et esq-claro" id="fn27-l" x="640" y="246">arriba</text>
    <text class="esq-fn-et esq-claro" x="504" y="296">Motor</text><text class="esq-fn-et esq-claro" id="fn27-m" x="640" y="296">arranca</text>
    <text class="esq-fn-et esq-claro" x="504" y="346">Apoyapiés</text><text class="esq-fn-et esq-claro" id="fn27-p" x="680" y="346">cerrado</text>
    <text class="esq-fn-et" x="504" y="400">Ejes: grasa de jabón de litio.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const a=s.a||0, rad=a*Math.PI/180;
  $("fn27-cab").style.transform=`rotate(${a}deg)`;
  $("fn27-moto").style.transform=`translateY(${s.sube?-16:0}px)`;
  const hx=200+36*Math.cos(rad), hy=160+36*Math.sin(rad);
  $("fn27-res").setAttribute("x2",f(hx)); $("fn27-res").setAttribute("y2",f(hy));
  $("fn27-res").setAttribute("stroke",s.pm?"#e0473a":"#f0b04a");
  $("fn27-a").textContent=`${a}° aprox.`; $("fn27-ba").setAttribute("width",Math.round(3.72*Math.min(a,100)));
  $("fn27-r").textContent=s.r||"lo tiene arriba"; $("fn27-w").textContent=s.sube?"en el aire":"en el piso";
  $("fn27-lat").style.transform=`rotate(${s.lat?0:-80}deg)`;
  $("fn27-sw").setAttribute("fill",s.lat?"#e0473a":"#3fb37f");
  $("fn27-l").textContent=s.lat?"abajo":"arriba"; $("fn27-m").textContent=s.lat?"se apaga":"arranca";
  $("fn27-ap").style.transform=`rotate(${s.ap?-90:0}deg)`;
  $("fn27-bola").style.transform=`translateY(${s.ap?-4:0}px)`;
  $("fn27-p").textContent=s.ap?"abierto":"cerrado";
}
return {defs:DEFS,arteCtx,artePisadera,arteTapetePiso,arteTapeteSube,arteTapaDep,arteMoldura29,arteMoldura31,arteCubBaja,arteCabLat,arteTope13,arteTope4,arteCabCen,arteEjeCab,arteSoporteAp,arteApoyapies,arteBola,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
