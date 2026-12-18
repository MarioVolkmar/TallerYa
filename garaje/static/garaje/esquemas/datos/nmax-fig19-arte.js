/* Arte de la lámina 19 de la NMAX 155 (tanque de gasolina y bomba): dibujos propios de TallerYa.
   Vista de lado izquierdo, con el frente de la moto a la izquierda: el tanque bajo el piso, entre tus pies, con su
   pestaña atornillada; arriba, el cuello de llenado con la bandeja, su tapa, el tapón y la manguera de rebose que baja;
   abajo, la bomba metida desde debajo con su soporte y sus tornillos; la bomba, su filtro y el flotador del medidor van
   por dentro (se ven en el despiece); a la derecha, la manguera de gasolina que sube hacia el inyector, con su soporte.
   Contexto en línea punteada. Tornillería de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig19"]=(function(){
"use strict";
const toque=(x,y,w,h)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#000" fill-opacity="0" pointer-events="all"/>`;
const brillo=(d,o)=>`<path d="${d}" fill="none" stroke="#fff" stroke-opacity="${o||.25}" stroke-width="2" stroke-linecap="round"/>`;
const borde="#0f1214";

const DEFS=`
<linearGradient id="m19Tanque" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8d969b"/><stop offset=".5" stop-color="#5d666b"/><stop offset="1" stop-color="#30363a"/></linearGradient>
<linearGradient id="m19Negro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a5257"/><stop offset=".55" stop-color="#2b3135"/><stop offset="1" stop-color="#171b1d"/></linearGradient>
<linearGradient id="m19Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1f2"/><stop offset=".45" stop-color="#a3abb0"/><stop offset="1" stop-color="#555c61"/></linearGradient>
<linearGradient id="m19AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#3a4145"/></linearGradient>
<linearGradient id="m19Caucho" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3e4346"/><stop offset="1" stop-color="#17191a"/></linearGradient>
<linearGradient id="m19Bomba" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a3034"/><stop offset=".5" stop-color="#5d666b"/><stop offset="1" stop-color="#2a3034"/></linearGradient>
<filter id="m19Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

function arteCtx(){
  const g=(d)=>`<path d="${d}" fill="none" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>`;
  return `<g opacity=".55" pointer-events="none">
    ${g("M120 260 L260 250 L640 250 L780 240")}
    ${g("M110 560 L700 560")}
    ${g("M700 250 Q760 200 820 200 L860 230")}
    <text x="430" y="238" fill="#7d878d" font-size="18">Piso y pisaderas (fig. 27)</text>
    <text x="700" y="186" fill="#7d878d" font-size="18">Al inyector (fig. 8)</text>
    <text x="120" y="596" fill="#7d878d" font-size="18">Tapas bajas y cubierta baja (figs. 16 y 27)</text>
    <path d="M100 670 l-40 0 m10 -8 l-10 8 l10 8" stroke="#7d878d" stroke-width="2" fill="none"/><text x="108" y="676" fill="#7d878d" font-size="16">Adelante ←</text>
  </g>`;
}

/* ---------- tanque (1) con su pestaña y cuello ---------- */
const P_TANQUE="M262 334 L640 334 Q664 336 662 360 L650 450 Q646 470 624 472 L290 472 Q268 470 264 450 L252 360 Q250 336 262 334 Z";
function arteTanque(){
  return `<g filter="url(#m19Sombra)">
    <path d="M300 334 L300 252 Q300 238 314 238 L346 238 Q360 238 360 252 L360 334 Z" fill="url(#m19Tanque)" stroke="${borde}" stroke-width="2.5"/>
    <path d="${P_TANQUE}" fill="url(#m19Tanque)" stroke="${borde}" stroke-width="2.5"/>
    <path d="M236 330 L680 330 L680 342 L236 342 Z" fill="url(#m19AceroOsc)" stroke="${borde}" stroke-width="2"/>
    ${brillo("M270 350 L640 350",.35)}
    <path d="M380 380 L460 380 L456 440 L384 440 Z M500 380 L600 380 L596 440 L504 440 Z" fill="#000" fill-opacity=".14"/>
  </g>`;
}
/* caucho de arriba (3) y amortiguador de lado (20) */
function arteCaucho3(){return `<g><rect x="580" y="472" width="44" height="12" rx="3" fill="url(#m19Caucho)" stroke="#6b7479" stroke-width="1.5"/>${toque(572,466,60,26)}</g>`}
function arteAmort20(){return `<g><path d="M612 372 L652 368 L646 436 L608 438 Z" fill="url(#m19Caucho)" stroke="#6b7479" stroke-width="1.5"/>${toque(604,362,52,80)}</g>`}

/* ---------- bandeja de llenado (12), tapa (13), tapón (11) y sello (19) ---------- */
function arteBandeja(){
  return `<g filter="url(#m19Sombra)">
    <path d="M232 214 L420 206 Q436 206 434 222 L426 246 L242 252 Q226 250 228 236 Z" fill="url(#m19Negro)" stroke="${borde}" stroke-width="2.5"/>
    <ellipse cx="330" cy="222" rx="40" ry="10" fill="#14181a" stroke="#3a4247" stroke-width="2"/>
    ${brillo("M246 220 L414 212",.25)}
  </g>`;
}
function arteTapa13(){
  return `<g filter="url(#m19Sombra)"><path d="M380 200 L432 196 L436 210 L384 214 Z" fill="url(#m19Negro)" stroke="${borde}" stroke-width="2"/>
    ${toque(376,190,64,30)}</g>`;
}
function arteTapon(){
  return `<g><path d="M304 206 Q330 192 356 206 L354 218 L306 218 Z" fill="url(#m19AceroOsc)" stroke="${borde}" stroke-width="2"/>
    <path d="M318 204 L342 204" stroke="#2a3034" stroke-width="3"/>${toque(298,186,64,36)}</g>`;
}
function arteSello19(){return `<g class="esq-oculto-arm"><ellipse cx="330" cy="246" rx="34" ry="7" fill="none" stroke="url(#m19Caucho)" stroke-width="5"/>${toque(292,236,76,20)}</g>`}

/* ---------- bomba (5): brida visible abajo; cuerpo, filtro (6), flotador (7) y sello (8) por dentro ---------- */
function arteBomba(){
  return `<g><g class="esq-oculto-arm">
      <rect x="478" y="372" width="44" height="96" rx="8" fill="url(#m19Bomba)" stroke="${borde}" stroke-width="2"/>
      <rect x="486" y="384" width="28" height="18" rx="3" fill="#1b2023"/>
    </g>
    <rect x="452" y="468" width="96" height="10" rx="3" fill="url(#m19AceroOsc)" stroke="${borde}" stroke-width="2"/>
    <rect x="490" y="478" width="20" height="12" rx="2" fill="url(#m19Negro)" stroke="${borde}" stroke-width="1.5"/>
    ${toque(446,368,108,126)}</g>`;
}
function arteFiltro(){return `<g class="esq-oculto-arm"><path d="M470 440 Q500 452 530 440 L534 462 Q500 470 466 462 Z" fill="#8d7a52" fill-opacity=".85" stroke="#4b555b" stroke-width="1.5"/>${toque(462,434,76,34)}</g>`}
function arteFlotador(){
  return `<g class="esq-oculto-arm"><path d="M522 420 L596 392" stroke="#9ba3a8" stroke-width="3"/>
    <rect x="590" y="380" width="30" height="18" rx="8" fill="#d9c27a" stroke="#4b555b" stroke-width="1.5"/>${toque(516,374,110,52)}</g>`;
}
function arteSello8(){return `<g class="esq-oculto-arm"><rect x="456" y="462" width="88" height="6" rx="3" fill="url(#m19Caucho)" stroke="#6b7479" stroke-width="1"/>${toque(452,456,96,16)}</g>`}
function arteSoporte9(){
  return `<g filter="url(#m19Sombra)"><path d="M440 480 L560 480 L556 494 L444 494 Z" fill="url(#m19Acero)" stroke="${borde}" stroke-width="2"/>
    <rect x="486" y="482" width="28" height="10" fill="#1b2023"/></g>`;
}

/* ---------- soporte de la manguera (16) ---------- */
function arteSoporte16(){
  return `<g filter="url(#m19Sombra)"><path d="M690 300 L726 296 L728 312 L708 316 L706 346 L692 346 Z" fill="url(#m19AceroOsc)" stroke="${borde}" stroke-width="2"/>
    ${toque(684,290,50,62)}</g>`;
}

/* ================= «Cómo funciona»: la bomba, el filtro y el flotador por dentro ================= */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Corte del tanque: la bomba chupa por el filtro y empuja la gasolina al inyector; el flotador mide cuánta queda. A la derecha, la presión, los litros y lo que pasa</title>
  <text class="esq-fn-et esq-claro" x="14" y="30">El tanque por dentro</text>
  <path d="M40 120 L420 120 Q440 120 440 140 L430 330 Q428 350 408 350 L60 350 Q42 350 40 330 Z" fill="#2a3034" fill-opacity=".5" stroke="#8d969b" stroke-width="3"/>
  <path d="M90 120 L90 70 L150 70 L150 120" fill="none" stroke="#8d969b" stroke-width="3"/>
  <rect id="fn19-g" x="44" y="200" width="392" height="146" fill="#d9a441" fill-opacity=".45" style="transition:all .8s"/>
  <rect x="210" y="190" width="50" height="150" rx="8" fill="#5d666b" stroke="#c9ced1" stroke-width="2"/>
  <path id="fn19-f" d="M196 330 Q235 344 274 330 L276 346 Q235 356 194 346 Z" fill="#8d7a52" stroke="#c9ced1" stroke-width="1.5" style="transition:fill .4s"/>
  <g id="fn19-fl" style="transform-origin:260px 280px;transition:transform .8s"><path d="M260 280 L360 250" stroke="#c9ced1" stroke-width="4"/><rect x="350" y="236" width="40" height="24" rx="10" fill="#d9c27a"/></g>
  <path d="M235 190 L235 100 L470 100" fill="none" stroke="#6f787d" stroke-width="8"/>
  <path id="fn19-fj" d="M235 184 L235 104 L464 104" fill="none" stroke="#f0b04a" stroke-width="4" stroke-dasharray="6 8" opacity="0" style="transition:opacity .4s"/>
  <text class="esq-fn-et" x="250" y="88" data-xm="250" data-ym="88">Al inyector</text>
  <text class="esq-fn-et" x="120" y="180" data-xm="60" data-ym="180">Bomba</text>
  <text class="esq-fn-et" x="60" y="290" data-xm="60" data-ym="290">Filtro</text><path d="M122 294 L196 334" stroke="#9ba3a8" stroke-width="2"/>
  <text class="esq-fn-et" x="330" y="220" data-xm="330" data-ym="220">Flotador</text>
  <g id="fn19-rb" opacity="0" style="transition:opacity .4s"><path d="M150 76 Q190 60 200 40" fill="none" stroke="#d9a441" stroke-width="4" stroke-dasharray="4 6"/></g>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="80">Presión</text><text class="esq-fn-et esq-claro" id="fn19-p" x="720" y="80">0 bar</text>
    <rect x="504" y="94" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn19-pb" x="504" y="94" width="0" height="12" rx="6" fill="#f0b04a" style="transition:width .6s"/>
    <text class="esq-fn-et esq-claro" x="504" y="150">Gasolina</text><text class="esq-fn-et esq-claro" id="fn19-l" x="700" y="150">4 L</text>
    <text class="esq-fn-et esq-claro" x="504" y="200">Indicador</text><text class="esq-fn-et esq-claro" id="fn19-i" x="660" y="200">medio</text>
    <text class="esq-fn-et esq-claro" x="504" y="250">Lo que pasa</text><text class="esq-fn-et esq-claro" id="fn19-t" x="504" y="290">contacto apagado</text>
    <text class="esq-fn-et" x="504" y="400">Cifras: aprox., para ver la idea.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const p=s.p||0, l=s.l==null?4:s.l;
  $("fn19-p").textContent=`${p.toString().replace(".",",")} bar`; $("fn19-pb").setAttribute("width",Math.round(372*Math.min(p,4)/4));
  const h=Math.round(146*Math.min(l,7.1)/7.1); $("fn19-g").setAttribute("y",346-h); $("fn19-g").setAttribute("height",h);
  $("fn19-fl").style.transform=`rotate(${Math.round(30-60*Math.min(l,7.1)/7.1)}deg)`;
  $("fn19-l").textContent=`${l.toString().replace(".",",")} L`;
  $("fn19-i").textContent=l>=7?"lleno":(l<=1.7?"reserva":"medio");
  $("fn19-fj").setAttribute("opacity",s.flujo?"1":"0");
  $("fn19-f").setAttribute("fill",s.tapado?"#3a2f1d":"#8d7a52");
  $("fn19-rb").setAttribute("opacity",s.rebose?"1":"0");
  $("fn19-t").textContent=s.t||"contacto apagado";
}
return {defs:DEFS,arteCtx,arteTanque,arteCaucho3,arteAmort20,arteBandeja,arteTapa13,arteTapon,arteSello19,arteBomba,arteFiltro,arteFlotador,arteSello8,arteSoporte9,arteSoporte16,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
