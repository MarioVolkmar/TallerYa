/* Arte de la lámina 15 de la NMAX 155 (guardabarros y cerradura de emergencia del asiento): dibujos propios de TallerYa.
   Vista de lado izquierdo, con el frente de la moto a la izquierda (como el plano): adelante, el guardabarros delantero
   sobre la rueda, con sus calcomanías y su sello, y el guardabarros interior detrás de la rueda, con rejilla y remaches;
   atrás, la bandeja del guardabarros trasero bajo el asiento, con su cola sobre la rueda, la plancha de abajo y, arriba
   adelante, la cerradura de emergencia del asiento con su soporte y su tapa abajo. Ruedas y carrocería de contexto en
   línea punteada. Tornillos y la tuerca de resorte salen de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig15"]=(function(){
"use strict";
const toque=(x,y,w,h)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#000" fill-opacity="0" pointer-events="all"/>`;
const brillo=(d,o)=>`<path d="${d}" fill="none" stroke="#fff" stroke-opacity="${o||.25}" stroke-width="2" stroke-linecap="round"/>`;
const borde="#0f1214";

const DEFS=`
<linearGradient id="m15Pint" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fa3b4"/><stop offset=".45" stop-color="#5b6f80"/><stop offset="1" stop-color="#2c3946"/></linearGradient>
<linearGradient id="m15Negro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a5257"/><stop offset=".55" stop-color="#2b3135"/><stop offset="1" stop-color="#171b1d"/></linearGradient>
<linearGradient id="m15NegroLejos" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#30373b"/><stop offset="1" stop-color="#14181a"/></linearGradient>
<linearGradient id="m15Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1f2"/><stop offset=".45" stop-color="#a3abb0"/><stop offset="1" stop-color="#555c61"/></linearGradient>
<linearGradient id="m15AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#3a4145"/></linearGradient>
<linearGradient id="m15Caucho" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3e4346"/><stop offset="1" stop-color="#17191a"/></linearGradient>
<filter id="m15Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

/* ---------- contexto: ruedas, horquilla, carrocería y motor ---------- */
function rueda(cx,cy,r){
  return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#4b555b" stroke-width="16" stroke-dasharray="9 6"/>
    <circle cx="${cx}" cy="${cy}" r="${r-30}" fill="none" stroke="#3a4247" stroke-width="3" stroke-dasharray="6 5"/>
    <circle cx="${cx}" cy="${cy}" r="9" fill="#3a4247"/>`;
}
function arteCtx(){
  const g=(d)=>`<path d="${d}" fill="none" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>`;
  return `<g opacity=".55" pointer-events="none">
    ${rueda(190,540,104)}${rueda(740,556,96)}
    <path d="M232 262 L196 540" stroke="#4b555b" stroke-width="14" stroke-dasharray="9 6" stroke-linecap="round"/>
    ${g("M150 250 Q230 150 300 170 L330 300 Q330 420 360 470 L560 476")}
    ${g("M420 286 Q520 240 640 238 L830 250 Q870 270 860 300")}
    ${g("M560 476 L600 470 L700 452 L800 470 L812 540 L640 560 Z")}
    <text x="440" y="226" fill="#7d878d" font-size="18">Asiento y baúl (fig. 20)</text>
    <text x="60" y="226" fill="#7d878d" font-size="18">Escudo (fig. 28)</text>
    <text x="604" y="640" fill="#7d878d" font-size="18">Motor y brazo</text>
    <path d="M100 670 l-40 0 m10 -8 l-10 8 l10 8" stroke="#7d878d" stroke-width="2" fill="none"/><text x="108" y="676" fill="#7d878d" font-size="16" transform="translate(0 0)">Adelante ←</text>
  </g>`;
}

/* ---------- guardabarros delantero (1), sello (2) y calcomanías (16) ---------- */
const P_DEL="M92 452 Q110 404 168 398 Q230 394 288 430 L300 452 L282 456 Q232 424 172 426 Q124 430 106 462 Z";
function arteDelantero(){
  return `<g filter="url(#m15Sombra)">
    <path d="M100 446 Q120 410 170 406 Q228 404 280 434" fill="none" stroke="#1f272e" stroke-width="14" transform="translate(6 -5)"/>
    <path d="${P_DEL}" fill="url(#m15Pint)" stroke="${borde}" stroke-width="2.5"/>
    ${brillo("M110 440 Q130 412 172 408 Q220 406 268 428",.35)}
    <path d="M86 452 L108 446 L104 462 Z" fill="#45576a" stroke="${borde}" stroke-width="2"/>
    <circle cx="196" cy="414" r="5" fill="#1d2326"/><circle cx="214" cy="418" r="5" fill="#1d2326"/>
  </g>`;
}
function arteSello2(){return `<g><path d="M244 416 L268 426 L264 434 L240 424 Z" fill="url(#m15Caucho)" stroke="${borde}" stroke-width="1.5"/>${toque(236,410,36,28)}</g>`}
function arteGraficas(){
  return `<g><path d="M128 432 Q150 414 182 412 L178 420 Q150 422 134 438 Z" fill="#d8e4ec" opacity=".9" stroke="${borde}" stroke-width="1"/>
    <path d="M142 438 Q160 426 184 424" fill="none" stroke="#3a8fd8" stroke-width="3"/>${toque(124,406,64,36)}</g>`;
}

/* ---------- guardabarros interior delantero (4) y remaches (5) ---------- */
const P_INT="M318 300 Q348 300 352 330 L350 470 Q348 520 312 560 L296 552 Q320 512 322 468 L322 336 Q318 316 304 312 Z";
function arteInterior(){
  let rej="";
  for(let i=0;i<7;i++){const y=346+i*18; rej+=`<path d="M326 ${y} L344 ${y+6}" stroke="#0e1113" stroke-width="5" stroke-linecap="round"/>`;}
  return `<g filter="url(#m15Sombra)">
    <path d="${P_INT}" fill="url(#m15NegroLejos)" stroke="${borde}" stroke-width="2" transform="translate(8 -6)"/>
    <path d="${P_INT}" fill="url(#m15Negro)" stroke="${borde}" stroke-width="2.5"/>
    ${rej}${brillo("M322 318 Q342 320 344 340 L344 466",.2)}
  </g>`;
}
function remache(x,y){return `<circle cx="${x}" cy="${y}" r="6" fill="url(#m15Caucho)" stroke="#6b7479" stroke-width="1.5"/><circle cx="${x}" cy="${y}" r="2" fill="#7d878d"/>`}
function arteRemaches(){
  const pts=[[312,318],[340,322],[336,484],[316,532]];
  return `<g>${pts.map(p=>remache(p[0],p[1])).join("")}${pts.map(p=>toque(p[0]-11,p[1]-11,22,22)).join("")}</g>`;
}

/* ---------- guardabarros trasero (6) ---------- */
const P_TRAS="M440 300 L470 286 L640 290 L700 280 L760 300 L780 340 Q850 380 880 440 L866 448 Q830 410 772 388 L700 410 L640 446 L580 440 L560 400 L470 384 L448 360 Z";
function arteTrasero(){
  return `<g filter="url(#m15Sombra)">
    <path d="${P_TRAS}" fill="url(#m15NegroLejos)" stroke="${borde}" stroke-width="2" transform="translate(10 -8)"/>
    <path d="${P_TRAS}" fill="url(#m15Negro)" stroke="${borde}" stroke-width="2.5"/>
    <path d="M472 300 L630 304 L640 372 L478 368 Z" fill="#1b2023" stroke="#3a4247" stroke-width="2"/>
    <path d="M660 304 L748 314 L760 362 L680 392 Z" fill="#1b2023" stroke="#3a4247" stroke-width="2"/>
    ${brillo("M450 302 L470 290 L640 294 L700 284 L758 304",.28)}${brillo("M782 344 Q846 382 874 436",.2)}
  </g>`;
}

/* ---------- plancha de abajo, «guardabarros 2» (9) ---------- */
const P_9="M560 448 L640 452 L700 420 L716 430 L650 470 L600 472 L572 500 L556 492 L566 470 Z";
function artePlancha(){
  return `<g filter="url(#m15Sombra)"><path d="${P_9}" fill="url(#m15Negro)" stroke="${borde}" stroke-width="2.5"/>
    ${brillo("M566 452 L640 456 L700 426",.22)}</g>`;
}

/* ---------- cerradura de emergencia (12), soporte (13) y tapa (11) ---------- */
function arteCerradura(){
  return `<g filter="url(#m15Sombra)">
    <path d="M520 248 L520 300" stroke="#1a1f22" stroke-width="10"/><path d="M520 248 L520 300" stroke="url(#m15AceroOsc)" stroke-width="6"/>
    <rect x="506" y="232" width="28" height="30" rx="6" fill="url(#m15Acero)" stroke="${borde}" stroke-width="2"/>
    <circle cx="520" cy="247" r="7" fill="#2b3135"/><rect x="518" y="241" width="4" height="12" fill="#9ba3a8"/>
    <path d="M534 252 Q560 262 566 300" fill="none" stroke="#1a1f22" stroke-width="5"/><path d="M534 252 Q560 262 566 300" fill="none" stroke="#9ba3a8" stroke-width="2.5"/>
    ${toque(500,226,40,80)}
  </g>`;
}
function arteSoporte13(){
  return `<g><path d="M492 222 L548 222 L548 230 L528 230 L528 238 L512 238 L512 230 L492 230 Z" fill="url(#m15AceroOsc)" stroke="${borde}" stroke-width="2"/>${toque(488,214,64,28)}</g>`;
}
function arteTapa11(){
  return `<g><ellipse cx="520" cy="392" rx="16" ry="7" fill="url(#m15Caucho)" stroke="#6b7479" stroke-width="1.5"/>
    <rect x="512" y="384" width="16" height="6" rx="2" fill="#3a4145"/>${toque(500,378,40,26)}</g>`;
}

/* ================= «Cómo funciona»: qué ataja cada guardabarros y la llave de emergencia ================= */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">La rueda lanza el agua por la tangente; los guardabarros la atajan y la devuelven al piso. A la derecha, la velocidad, el agua que te llega, si queda seco bajo el asiento y la cerradura de emergencia</title>
  <text class="esq-fn-et esq-claro" x="14" y="30">Lo que atajan los guardabarros</text>
  <line x1="10" y1="380" x2="470" y2="380" stroke="#4b555b" stroke-width="3"/>
  <path d="M60 170 Q120 120 170 140 L190 250 L330 252 L360 200 L450 196" fill="none" stroke="#4b555b" stroke-width="3" stroke-dasharray="7 5"/>
  <text class="esq-fn-et" x="210" y="200" data-xm="200" data-ym="200">Asiento</text>
  <g id="fn15-rd" style="transform-origin:110px 316px;transition:transform 1s linear"><circle cx="110" cy="316" r="62" fill="none" stroke="#6f787d" stroke-width="14"/><path d="M110 260 L110 372 M54 316 L166 316" stroke="#4b555b" stroke-width="3"/></g>
  <g id="fn15-rt" style="transform-origin:380px 318px;transition:transform 1s linear"><circle cx="380" cy="318" r="60" fill="none" stroke="#6f787d" stroke-width="14"/><path d="M380 264 L380 372 M326 318 L434 318" stroke="#4b555b" stroke-width="3"/></g>
  <path id="fn15-gd" d="M48 290 Q60 236 112 232 Q160 232 184 270" fill="none" stroke="#5b6f80" stroke-width="10" stroke-linecap="round" style="transition:opacity .4s"/>
  <text class="esq-fn-et" x="40" y="214" data-xm="30" data-ym="214">Delantero</text>
  <path id="fn15-gt" d="M300 250 L440 248 Q470 270 474 320" fill="none" stroke="#3a4247" stroke-width="10" stroke-linecap="round" style="transition:opacity .4s"/>
  <path id="fn15-g9" d="M318 272 L376 272" stroke="#2b3135" stroke-width="8" stroke-linecap="round" style="transition:opacity .4s"/>
  <text class="esq-fn-et" x="300" y="240" data-xm="290" data-ym="236">Trasero</text>
  <rect x="250" y="210" width="44" height="30" rx="4" fill="#2a3034" stroke="#9ba3a8" stroke-width="2"/>
  <circle id="fn15-lk" cx="330" cy="262" r="9" fill="#9ba3a8" stroke="#c9ced1" stroke-width="2" style="transition:fill .4s"/>
  <g id="fn15-ad" opacity="0" style="transition:opacity .4s"><path d="M150 262 Q130 236 104 236 M164 276 Q150 250 120 244" fill="none" stroke="#4aa3e0" stroke-width="4" stroke-dasharray="3 6"/></g>
  <g id="fn15-ad2" opacity="0" style="transition:opacity .4s"><path d="M168 280 Q200 210 240 150 M176 290 Q230 240 280 200" fill="none" stroke="#4aa3e0" stroke-width="4" stroke-dasharray="3 6"/></g>
  <g id="fn15-at" opacity="0" style="transition:opacity .4s"><path d="M336 270 Q330 280 322 296 M350 266 Q344 280 336 300" fill="none" stroke="#4aa3e0" stroke-width="4" stroke-dasharray="3 6"/></g>
  <g id="fn15-at2" opacity="0" style="transition:opacity .4s"><path d="M336 268 Q310 230 280 214 M352 262 Q330 220 300 206" fill="none" stroke="#4aa3e0" stroke-width="4" stroke-dasharray="3 6"/></g>
  <g id="fn15-key" opacity="0" style="transition:opacity .4s"><path d="M330 300 L330 340" stroke="#f0b04a" stroke-width="5"/><circle cx="330" cy="350" r="9" fill="none" stroke="#f0b04a" stroke-width="4"/><path d="M330 262 Q300 230 270 200" fill="none" stroke="#f0b04a" stroke-width="3" stroke-dasharray="6 4"/></g>
  <text class="esq-fn-et" x="186" y="300" data-xm="180" data-ym="300">Cerradura</text><path d="M286 294 L320 266" stroke="#9ba3a8" stroke-width="2"/>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="80">Velocidad</text><text class="esq-fn-et esq-claro" id="fn15-v" x="700" y="80">0 km/h</text>
    <rect x="504" y="94" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn15-vb" x="504" y="94" width="0" height="12" rx="6" fill="#f0b04a" style="transition:width .6s"/>
    <text class="esq-fn-et esq-claro" x="504" y="150">Agua que te llega</text><text class="esq-fn-et esq-claro" id="fn15-a" x="740" y="150">nada</text>
    <text class="esq-fn-et esq-claro" x="504" y="200">Bajo el asiento</text><text class="esq-fn-et esq-claro" id="fn15-b" x="700" y="200">seco</text>
    <text class="esq-fn-et esq-claro" x="504" y="250">Asiento</text><text class="esq-fn-et esq-claro" id="fn15-s" x="640" y="250">cerrado</text>
    <text class="esq-fn-et esq-claro" x="504" y="300">Lo que pasa</text><text class="esq-fn-et esq-claro" id="fn15-t" x="504" y="336">moto quieta</text>
    <text class="esq-fn-et" x="504" y="400">Cifras: aprox., para ver la idea.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const v=s.v||0;
  $("fn15-rd").style.transform=`rotate(${-v*9}deg)`; $("fn15-rt").style.transform=`rotate(${-v*9}deg)`;
  $("fn15-v").textContent=`${v} km/h`; $("fn15-vb").setAttribute("width",Math.round(372*Math.min(v,80)/80));
  const sinD=!!s.sinD, sinT=!!s.sinT, agua=!!s.agua;
  $("fn15-gd").setAttribute("opacity",sinD?".15":"1"); $("fn15-gt").setAttribute("opacity",sinT?".15":"1"); $("fn15-g9").setAttribute("opacity",sinT?".15":"1");
  $("fn15-ad").setAttribute("opacity",agua&&!sinD?"1":"0"); $("fn15-ad2").setAttribute("opacity",agua&&sinD?"1":"0");
  $("fn15-at").setAttribute("opacity",agua&&!sinT?"1":"0"); $("fn15-at2").setAttribute("opacity",agua&&sinT?"1":"0");
  $("fn15-a").textContent=s.llega||"nada";
  $("fn15-b").textContent=sinT&&agua?"mojado":"seco";
  $("fn15-lk").setAttribute("fill",s.oxido?"#e0473a":(s.llave?"#f0b04a":"#9ba3a8"));
  $("fn15-key").setAttribute("opacity",s.llave?"1":"0");
  $("fn15-s").textContent=s.llave?"abierto con la llave":"cerrado";
  $("fn15-t").textContent=s.t||"moto quieta";
}
return {defs:DEFS,arteCtx,arteDelantero,arteSello2,arteGraficas,arteInterior,arteRemaches,arteTrasero,artePlancha,arteCerradura,arteSoporte13,arteTapa11,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
