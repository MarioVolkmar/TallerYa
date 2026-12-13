/* Arte de la lámina 16 de la NMAX 155 (tapas laterales y depósito del refrigerante): dibujos propios de TallerYa.
   Vista de lado izquierdo, con el frente de la moto a la izquierda (como el plano): bajo el asiento, la tapa lateral
   izquierda con su punta, su emblema y su calcomanía; detrás y más arriba (lado derecho), la tapa derecha; en la cola,
   la tapa del stop por arriba y la tapa del guardabarros por debajo; abajo, las tapas bajas de cada lado; y adelante,
   bajo la pisadera derecha, el depósito del refrigerante con su tapón y sus mangueras. Lo del lado derecho va más
   oscuro y corrido hacia atrás. Ruedas y carrocería de contexto en línea punteada. Tornillería de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig16"]=(function(){
"use strict";
const toque=(x,y,w,h)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#000" fill-opacity="0" pointer-events="all"/>`;
const brillo=(d,o)=>`<path d="${d}" fill="none" stroke="#fff" stroke-opacity="${o||.25}" stroke-width="2" stroke-linecap="round"/>`;
const borde="#0f1214";
const LEJOS="translate(28 -24)";

const DEFS=`
<linearGradient id="m16Pint" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fa3b4"/><stop offset=".45" stop-color="#5b6f80"/><stop offset="1" stop-color="#2c3946"/></linearGradient>
<linearGradient id="m16PintLejos" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a6977"/><stop offset="1" stop-color="#25303a"/></linearGradient>
<linearGradient id="m16Mate" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b747a"/><stop offset=".5" stop-color="#4a5258"/><stop offset="1" stop-color="#2a3034"/></linearGradient>
<linearGradient id="m16MateLejos" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#454d52"/><stop offset="1" stop-color="#1f2427"/></linearGradient>
<linearGradient id="m16Negro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a5257"/><stop offset=".55" stop-color="#2b3135"/><stop offset="1" stop-color="#171b1d"/></linearGradient>
<linearGradient id="m16NegroLejos" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#30373b"/><stop offset="1" stop-color="#14181a"/></linearGradient>
<linearGradient id="m16Tanque" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d9dcdc" stop-opacity=".55"/><stop offset=".5" stop-color="#f4f5f5" stop-opacity=".75"/><stop offset="1" stop-color="#b9bebf" stop-opacity=".55"/></linearGradient>
<linearGradient id="m16Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1f2"/><stop offset=".45" stop-color="#a3abb0"/><stop offset="1" stop-color="#555c61"/></linearGradient>
<linearGradient id="m16AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#3a4145"/></linearGradient>
<linearGradient id="m16Caucho" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3e4346"/><stop offset="1" stop-color="#17191a"/></linearGradient>
<filter id="m16Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

/* ---------- contexto ---------- */
function rueda(cx,cy,r){
  return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#4b555b" stroke-width="16" stroke-dasharray="9 6"/>
    <circle cx="${cx}" cy="${cy}" r="${r-30}" fill="none" stroke="#3a4247" stroke-width="3" stroke-dasharray="6 5"/>`;
}
function arteCtx(){
  const g=(d)=>`<path d="${d}" fill="none" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>`;
  return `<g opacity=".55" pointer-events="none">
    ${rueda(740,590,86)}
    ${g("M90 300 Q110 200 170 190 L230 330 L250 440")}
    ${g("M250 440 L470 430 L520 372")}
    ${g("M430 232 Q560 200 700 204 L850 218 Q880 226 874 246")}
    ${g("M560 520 L700 500 L800 520 L806 590")}
    <text x="470" y="190" fill="#7d878d" font-size="18">Asiento y baúl (fig. 20)</text>
    <text x="40" y="180" fill="#7d878d" font-size="18">Escudo (fig. 28)</text>
    <text x="300" y="566" fill="#7d878d" font-size="18">Pisaderas encima (fig. 27)</text>
    <text x="580" y="660" fill="#7d878d" font-size="18">Motor y radiador</text>
    <path d="M100 670 l-40 0 m10 -8 l-10 8 l10 8" stroke="#7d878d" stroke-width="2" fill="none"/><text x="108" y="676" fill="#7d878d" font-size="16">Adelante ←</text>
  </g>`;
}

/* ---------- tapas laterales (1 izquierda, 5 derecha) ---------- */
const P_LAT="M470 300 L700 268 Q770 258 806 266 L808 300 Q760 312 704 344 L590 400 L488 408 Q462 360 470 300 Z";
function arteLat5(){
  return `<g transform="${LEJOS}"><path d="${P_LAT}" fill="url(#m16PintLejos)" stroke="${borde}" stroke-width="2.5"/>
    ${brillo("M486 300 L700 272 Q760 264 800 270",.15)}${toque(470,258,340,60)}</g>`;
}
function arteLat1(){
  return `<g filter="url(#m16Sombra)">
    <path d="${P_LAT}" fill="url(#m16Pint)" stroke="${borde}" stroke-width="2.5"/>
    ${brillo("M486 302 L700 274 Q760 266 800 272",.35)}
    <path d="M500 330 L690 300 L700 318 L600 372 L512 380 Z" fill="#000" fill-opacity=".12"/>
  </g>`;
}
/* puntas de la cola (9 izquierda, 11 derecha) */
const P_PUNTA="M808 266 L856 270 Q868 284 862 300 L808 300 Z";
function artePunta11(){return `<g transform="${LEJOS}"><path d="${P_PUNTA}" fill="url(#m16NegroLejos)" stroke="${borde}" stroke-width="2"/>${toque(808,262,60,42)}</g>`}
function artePunta9(){return `<g filter="url(#m16Sombra)"><path d="${P_PUNTA}" fill="url(#m16Negro)" stroke="${borde}" stroke-width="2"/>${brillo("M812 272 L852 274",.3)}</g>`}
/* remaches de pasador (3 izquierda, 7 derecha) */
function remache(x,y){return `<circle cx="${x}" cy="${y}" r="7" fill="url(#m16Caucho)" stroke="#6b7479" stroke-width="1.5"/><circle cx="${x}" cy="${y}" r="2.2" fill="#7d878d"/>`}
function arteRemaches3(){const pts=[[520,316],[600,384]];return `<g>${pts.map(p=>remache(p[0],p[1])).join("")}${pts.map(p=>toque(p[0]-11,p[1]-11,22,22)).join("")}</g>`}
function arteRemaches7(){const pts=[[520,316],[600,384]];return `<g transform="${LEJOS}" class="esq-oculto-arm">${pts.map(p=>remache(p[0],p[1])).join("")}${pts.map(p=>toque(p[0]-11,p[1]-11,22,22)).join("")}</g>`}
/* emblema 3D (34) y calcomanía (35), del lado izquierdo; las del derecho, iguales */
function arteEmblema(){
  return `<g><path d="M640 296 L690 288 L694 302 L644 310 Z" fill="url(#m16Acero)" stroke="${borde}" stroke-width="1.5"/>
    <path d="M650 299 L684 294" stroke="#3a4145" stroke-width="2"/>${toque(634,282,66,34)}</g>`;
}
function arteCalca(){
  return `<g><path d="M530 350 L640 326 L652 336 L540 362 Z" fill="#c9ced1" fill-opacity=".8" stroke="#3a4247" stroke-width="1"/>
    <path d="M548 352 L630 334" stroke="#5b6f80" stroke-width="3"/>${toque(526,320,130,46)}</g>`;
}

/* ---------- tapa del stop (13) y tapa del guardabarros (15) ---------- */
function arteTapaStop(){
  return `<g filter="url(#m16Sombra)"><path d="M748 236 Q810 222 870 234 L872 258 L806 262 L750 256 Z" fill="url(#m16Negro)" stroke="${borde}" stroke-width="2.5"/>
    ${brillo("M758 240 Q812 230 862 238",.3)}</g>`;
}
function arteTapaGuard(){
  return `<g filter="url(#m16Sombra)"><path d="M812 304 L862 304 L856 364 L826 380 L810 350 Z" fill="url(#m16Negro)" stroke="${borde}" stroke-width="2.5"/>
    <rect x="822" y="336" width="26" height="14" rx="3" fill="#1b2023" stroke="#3a4247" stroke-width="1.5"/></g>`;
}

/* ---------- tapas bajas (18 izquierda, 21 derecha) ---------- */
const P_BAJA="M262 470 L640 452 L672 466 L640 498 L280 508 Z";
function arteBaja21(){return `<g transform="${LEJOS}"><path d="${P_BAJA}" fill="url(#m16MateLejos)" stroke="${borde}" stroke-width="2.5"/>${toque(262,446,410,30)}</g>`}
function arteBaja18(){
  return `<g filter="url(#m16Sombra)"><path d="${P_BAJA}" fill="url(#m16Mate)" stroke="${borde}" stroke-width="2.5"/>
    ${brillo("M276 474 L636 458",.3)}<path d="M300 492 L620 482" stroke="#2a3034" stroke-width="2"/></g>`;
}

/* ---------- depósito del refrigerante (24), base (25), tapón (28) ---------- */
function arteDeposito(){
  return `<g filter="url(#m16Sombra)">
    <path d="M176 378 L246 374 Q256 376 256 388 L254 446 Q252 456 240 456 L186 458 Q174 458 174 446 Z" fill="url(#m16Tanque)" stroke="#6f787d" stroke-width="2.5"/>
    <path d="M178 420 L252 416 L252 446 Q250 454 240 454 L186 456 Q176 456 176 446 Z" fill="#6fc7a0" fill-opacity=".55"/>
    <path d="M250 398 l10 0 M250 434 l10 0" stroke="#2a3034" stroke-width="2"/>
    <text x="264" y="403" fill="#c9ced1" font-size="13">MAX</text><text x="264" y="439" fill="#c9ced1" font-size="13">MIN</text>
    <path d="M246 384 L268 380 L270 396 L252 398" fill="url(#m16Negro)" stroke="${borde}" stroke-width="1.5"/>
  </g>`;
}
function arteBase25(){return `<g class="esq-oculto-arm"><path d="M182 458 L248 456 L246 472 L184 474 Z" fill="url(#m16Caucho)" stroke="#6b7479" stroke-width="1.5"/>${toque(178,452,74,26)}</g>`}
function arteTapon(){
  return `<g><rect x="198" y="362" width="28" height="18" rx="4" fill="url(#m16Negro)" stroke="${borde}" stroke-width="2"/>
    <path d="M202 366 L222 366 M202 371 L222 371" stroke="#5a6266" stroke-width="1.5"/>${toque(192,354,40,30)}</g>`;
}

/* ================= «Cómo funciona»: el refrigerante va y vuelve entre el radiador y el depósito ================= */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Al calentarse, el refrigerante crece y el sobrante pasa del radiador al depósito; al enfriarse, vuelve. A la derecha, la temperatura, el nivel del depósito y lo que pasa</title>
  <text class="esq-fn-et esq-claro" x="14" y="30">Radiador y depósito</text>
  <rect x="40" y="90" width="150" height="230" rx="10" fill="#2a3034" stroke="#6f787d" stroke-width="3"/>
  <path d="M56 110 L174 110 M56 140 L174 140 M56 170 L174 170 M56 200 L174 200 M56 230 L174 230 M56 260 L174 260 M56 290 L174 290" stroke="#4b555b" stroke-width="3"/>
  <rect id="fn16-rl" x="44" y="94" width="142" height="222" rx="8" fill="#6fc7a0" fill-opacity=".35"/>
  <text class="esq-fn-et" x="198" y="124" data-xm="198" data-ym="124">Radiador</text>
  <rect x="96" y="56" width="38" height="20" rx="4" fill="#9ba3a8"/>
  <g id="fn16-vt" style="transition:opacity .4s"><path d="M134 66 L300 66 L300 168" fill="none" stroke="#6f787d" stroke-width="8"/></g>
  <path id="fn16-fl" d="M140 66 L294 66 L294 160" fill="none" stroke="#4aa3e0" stroke-width="4" stroke-dasharray="4 8" opacity="0" style="transition:opacity .4s"/>
  <text class="esq-fn-et" x="160" y="56" data-xm="150" data-ym="56">Manguera</text>
  <path d="M260 170 L360 166 L358 330 Q358 344 344 344 L274 346 Q260 346 260 332 Z" fill="#d9dcdc" fill-opacity=".25" stroke="#9ba3a8" stroke-width="3"/>
  <rect id="fn16-nv" x="263" y="280" width="92" height="63" fill="#6fc7a0" fill-opacity=".7" style="transition:all .8s"/>
  <path d="M360 214 l18 0 M360 300 l18 0" stroke="#c9ced1" stroke-width="2"/>
  <text class="esq-fn-et" x="382" y="220">MAX</text><text class="esq-fn-et" x="382" y="306">MIN</text>
  <rect x="290" y="152" width="34" height="16" rx="3" fill="#3a4247" stroke="#9ba3a8" stroke-width="2"/>
  <text class="esq-fn-et" x="372" y="184" data-xm="372" data-ym="184">Depósito</text>
  <g id="fn16-ai" opacity="0" style="transition:opacity .4s"><circle cx="80" cy="130" r="9" fill="none" stroke="#e0473a" stroke-width="3"/><circle cx="130" cy="120" r="7" fill="none" stroke="#e0473a" stroke-width="3"/><circle cx="160" cy="150" r="6" fill="none" stroke="#e0473a" stroke-width="3"/></g>
  <g id="fn16-mano" opacity="0" style="transition:opacity .4s"><path d="M304 110 L304 146" stroke="#f0b04a" stroke-width="5"/><path d="M294 136 L304 148 L314 136" fill="none" stroke="#f0b04a" stroke-width="4"/><text class="esq-fn-et" x="324" y="120" data-xm="300" data-ym="100">Rellena aquí</text></g>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="80">Temperatura</text><text class="esq-fn-et esq-claro" id="fn16-c" x="720" y="80">25 °C</text>
    <rect x="504" y="94" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn16-cb" x="504" y="94" width="0" height="12" rx="6" fill="#f0b04a" style="transition:width .6s"/>
    <text class="esq-fn-et esq-claro" x="504" y="150">Nivel del depósito</text><text class="esq-fn-et esq-claro" id="fn16-n" x="740" y="150">MIN</text>
    <text class="esq-fn-et esq-claro" x="504" y="200">Radiador</text><text class="esq-fn-et esq-claro" id="fn16-r" x="640" y="200">lleno</text>
    <text class="esq-fn-et esq-claro" x="504" y="250">Lo que pasa</text><text class="esq-fn-et esq-claro" id="fn16-t" x="504" y="290">motor frío</text>
    <text class="esq-fn-et" x="504" y="400">Cifras: aprox., para ver la idea.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const c=s.c||25, n=s.n==null?.4:s.n;
  $("fn16-c").textContent=`${c} °C`; $("fn16-cb").setAttribute("width",Math.round(372*Math.min(c,120)/120));
  $("fn16-cb").setAttribute("fill",c>=110?"#e0473a":"#f0b04a");
  const h=Math.round(150*n); $("fn16-nv").setAttribute("y",343-h); $("fn16-nv").setAttribute("height",h);
  $("fn16-n").textContent=n>=.85?"MAX":(n>=.4?"entre MIN y MAX":(n>.05?"bajo MIN":"vacío"));
  $("fn16-fl").setAttribute("opacity",s.flujo?"1":"0");
  $("fn16-ai").setAttribute("opacity",s.aire?"1":"0");
  $("fn16-rl").setAttribute("fill-opacity",s.aire?".12":".35");
  $("fn16-r").textContent=s.aire?"con aire":"lleno";
  $("fn16-mano").setAttribute("opacity",s.mano?"1":"0");
  $("fn16-t").textContent=s.t||"motor frío";
}
return {defs:DEFS,arteCtx,arteLat5,arteLat1,artePunta11,artePunta9,arteRemaches3,arteRemaches7,arteEmblema,arteCalca,arteTapaStop,arteTapaGuard,arteBaja21,arteBaja18,arteDeposito,arteBase25,arteTapon,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
