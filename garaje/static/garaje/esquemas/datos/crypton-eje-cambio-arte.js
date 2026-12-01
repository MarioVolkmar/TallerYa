/* Arte de la lámina 15 del Crypton FI 115 (eje de cambio y pedal): dibujos propios de TallerYa.
   Vista de arriba con el cárter abierto y el eje de cambio atravesado: a la izquierda el lado derecho de la moto
   (embrague), con la punta del tambor (fig. 14), la guía de cambio, el soporte del trinquete y el brazo de desembrague;
   a la derecha el lado izquierdo, con el sello y el pedal. La palanca de tope gira en su soporte junto al segmento.
   Arandelas, cojinete, resortes, pasadores, anillo O, tuerca, seguro y pernos salen de piezas-comunes.js. Sin escala. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["crypton-eje-cambio"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const YA=230, YE=420;   // eje del tambor (grupo de la guía) y eje de cambio
const DEFS=`
<linearGradient id="t15Eje" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d656a"/><stop offset=".4" stop-color="#e6eaec"/><stop offset="1" stop-color="#4b5357"/></linearGradient>
<linearGradient id="t15Pla" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6b7479"/><stop offset=".5" stop-color="#c9cfd2"/><stop offset="1" stop-color="#505a5f"/></linearGradient>
<linearGradient id="t15Neg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a5257"/><stop offset=".5" stop-color="#7d878c"/><stop offset="1" stop-color="#2c3236"/></linearGradient>
<linearGradient id="t15Bron" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a6a4c"/><stop offset=".5" stop-color="#e2cf9f"/><stop offset="1" stop-color="#6a5b40"/></linearGradient>
<linearGradient id="t15Gom" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b3f42"/><stop offset=".5" stop-color="#6a7074"/><stop offset="1" stop-color="#202325"/></linearGradient>
<filter id="t15Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="3" dy="5" stdDeviation="3.5" flood-color="#000" flood-opacity=".55"/></filter>
`;
const S=s=>`<g filter="url(#t15Sombra)">${s}</g>`;
/* contexto: paredes del cárter, la punta del tambor (fig. 14) y la tapa derecha (fig. 12) */
function arteCtx(){
  return `<g opacity=".55" pointer-events="none">
    <rect x="360" y="150" width="18" height="420" fill="#262d31" stroke="#5a656b" stroke-dasharray="6 4"/>
    <rect x="590" y="300" width="18" height="270" fill="#262d31" stroke="#5a656b" stroke-dasharray="6 4"/>
    <rect x="378" y="${YA-26}" width="200" height="52" rx="6" fill="#1f2629" stroke="#5a656b" stroke-dasharray="6 4"/>
    <path d="M24 108 V560" stroke="#5a656b" stroke-width="3" stroke-dasharray="8 6"/>
  </g>
  <text class="esq-ctx-et" x="420" y="190" fill="#8d979d" font-size="15">Tambor (fig. 14)</text>
  <text class="esq-ctx-et" x="30" y="104" fill="#8d979d" font-size="15">Tapa derecha (fig. 12)</text>
  <text class="esq-ctx-et" x="40" y="566" fill="#8d979d" font-size="16">Lado derecho (embrague)</text>
  <text class="esq-ctx-et" x="520" y="566" fill="#8d979d" font-size="16">Lado izquierdo (pedal)</text>`;
}
/* eje de cambio: barra con estriado en la punta del pedal, brazo con horquilla del lado del embrague y su resorte */
function arteEje(){
  let estr="";for(let x=648;x<=684;x+=6)estr+=`<path d="M${x} ${YE-8} V${YE+8}" stroke="#4b5357" stroke-width="1.6"/>`;
  let coil="";for(let i=0;i<6;i++)coil+=`<ellipse cx="${236+i*7}" cy="${YE}" rx="4" ry="15" fill="none" stroke="#b9c1c5" stroke-width="2.4"/>`;
  return S(`<rect x="150" y="${YE-8}" width="540" height="16" rx="5" fill="url(#t15Eje)" stroke="#23282b"/>${estr}
    <path d="M160 ${YE} L176 300 L204 292 L210 ${YE-4} Z" fill="url(#t15Pla)" stroke="#23282b" stroke-width="1.3" stroke-linejoin="round"/>
    <path d="M172 302 L170 276 L182 276 L186 296 M196 294 L196 270 L208 272 L206 292" fill="url(#t15Pla)" stroke="#23282b" stroke-width="1.3"/>
    ${coil}<path d="M236 ${YE+14} L242 452 M271 ${YE+14} L250 452" stroke="#b9c1c5" stroke-width="2.4" fill="none"/>`);
}
/* guía de cambio: placa con la ventana de los trinquetes */
const arteGuiaCambio=()=>S(`<path d="M200 178 h14 l8 10 v86 l-8 12 h-14 Z" fill="url(#t15Pla)" stroke="#23282b" stroke-width="1.3"/>
  <rect x="203" y="206" width="8" height="44" rx="3" fill="#1e2427"/><circle cx="207" cy="190" r="3" fill="#2a3034"/>`);
/* soporte del trinquete: disco con los dos trinquetes */
const arteTrinquete=()=>S(`<rect x="236" y="${YA-42}" width="20" height="84" rx="6" fill="url(#t15Neg)" stroke="#23282b" stroke-width="1.3"/>
  <path d="M232 ${YA-36} l-8 -6 l4 -6 l10 6 Z M232 ${YA+36} l-8 6 l4 6 l10 -6 Z" fill="url(#t15Bron)" stroke="#23282b"/>
  <circle cx="246" cy="${YA}" r="6" fill="#1e2427"/>`);
/* guía: placa curva que encierra el trinquete contra la punta del tambor */
const arteGuia=()=>S(`<path d="M278 186 q12 44 0 88 h10 q12 -44 0 -88 Z" fill="url(#t15Pla)" stroke="#23282b" stroke-width="1.3"/>`);
/* brazo de desembrague: palanca con su oreja, del lado de la tapa */
const arteBrazo=()=>S(`<path d="M126 112 L144 112 L150 196 L132 204 Z" fill="url(#t15Pla)" stroke="#23282b" stroke-width="1.3" stroke-linejoin="round"/>
  <circle cx="138" cy="130" r="7" fill="#1e2427"/><path d="M150 186 L178 192 L176 204 L148 202 Z" fill="url(#t15Neg)" stroke="#23282b"/>`);
/* palanca de tope: brazo con rodillo apoyado en el segmento del tambor; gira en su soporte */
const arteTope=()=>S(`<path d="M432 326 L444 318 L404 262 L392 268 Z" fill="url(#t15Pla)" stroke="#23282b" stroke-width="1.2"/>
  <circle cx="398" cy="262" r="10" fill="url(#t15Bron)" stroke="#23282b"/><circle cx="398" cy="262" r="3" fill="#3a3020"/>
  <circle cx="440" cy="324" r="11" fill="#3a4246" stroke="#23282b"/><circle cx="440" cy="324" r="4" fill="#1e2427"/>`);
/* soporte de la palanca de tope (copa): buje corto con pestaña */
const arteSoporte=()=>S(`<rect x="452" y="312" width="26" height="24" rx="3" fill="url(#t15Eje)" stroke="#23282b"/><rect x="452" y="306" width="6" height="36" rx="2" fill="#5d656a" stroke="#23282b"/>`);
/* pedal de cambio: punta y talón, con el cubo estriado y su perno de apriete */
const artePedal=()=>S(`<path d="M672 404 L740 330 L752 340 L690 418 Z" fill="url(#t15Neg)" stroke="#23282b" stroke-width="1.3"/>
  <rect x="728" y="314" width="36" height="22" rx="6" fill="url(#t15Gom)" stroke="#23282b" transform="rotate(-40 746 325)"/>
  <path d="M688 426 L728 528 L714 534 L672 434 Z" fill="url(#t15Neg)" stroke="#23282b" stroke-width="1.3"/>
  <circle cx="682" cy="${YE}" r="22" fill="url(#t15Neg)" stroke="#23282b" stroke-width="1.5"/><circle cx="682" cy="${YE}" r="9" fill="#1e2427"/>
  <path d="M712 532 L742 532" stroke="#4b5357" stroke-width="6" stroke-linecap="round"/>`);
/* funda del pedal: cilindro de caucho estriado en la punta */
function arteFunda(){
  let r="";for(let x=724;x<=752;x+=7)r+=`<path d="M${x} 522 V546" stroke="#202325" stroke-width="1.6"/>`;
  return S(`<rect x="718" y="520" width="42" height="28" rx="9" fill="url(#t15Gom)" stroke="#202325"/>${r}`);
}

/* ================= «Cómo funciona»: pedal, eje y segmento ================= */
const SX=300, SY=150, SR=56, Sr=36, PASO=72;
let st="";for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?Sr:SR;st+=`${i?"L":"M"}${f(SX+rr*Math.cos(a))} ${f(SY+rr*Math.sin(a))} `;}
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Cómo el pedal cambia la marcha: al pisar, el eje de cambio gira, el trinquete empuja el segmento del tambor un paso y la palanca de tope cae en el hueco siguiente. Al pisar también se suelta el embrague; al soltar el pedal, el resorte del eje lo devuelve</title>
  <text class="esq-fn-et esq-claro" x="14" y="28">El pedal, el eje y el segmento</text>
  <path d="M90 150 H${SX}" stroke="#9aa3a8" stroke-width="10"/>
  <text class="esq-fn-et" x="132" y="138" data-xm="120" data-ym="138">Eje de cambio</text>
  <g id="fn15-ped" style="transition:transform .6s">
    <path d="M90 150 L192 196" stroke="#5d656a" stroke-width="14" stroke-linecap="round"/>
    <rect x="176" y="186" width="40" height="20" rx="8" fill="#4a4f52" stroke="#23282b" transform="rotate(24 196 196)"/>
    <path d="M90 150 L34 108" stroke="#5d656a" stroke-width="12" stroke-linecap="round"/>
    <circle cx="90" cy="150" r="17" fill="#3a4246" stroke="#23282b" stroke-width="2"/>
  </g>
  <text class="esq-fn-et" x="150" y="248" data-xm="140" data-ym="250">Punta</text>
  <text class="esq-fn-et" x="14" y="86" data-xm="14" data-ym="80">Talón</text>
  <g id="fn15-seg" style="transition:transform .6s"><path d="${st}Z" fill="#c9cfd2" stroke="#23282b" stroke-width="2" stroke-linejoin="round"/>
    <circle cx="${SX}" cy="${SY}" r="10" fill="#2a3034"/></g>
  <path id="fn15-emp" d="M250 98 A62 62 0 0 1 320 86" fill="none" stroke="#e0703a" stroke-width="5" opacity="0" style="transition:opacity .4s"/>
  <g id="fn15-tope" style="transition:transform .5s"><path d="M370 244 L344 164" stroke="#8a9398" stroke-width="10" stroke-linecap="round"/>
    <circle cx="344" cy="164" r="10" fill="#d8c79e" stroke="#23282b" stroke-width="2"/><circle cx="370" cy="244" r="8" fill="#3a4246" stroke="#23282b" stroke-width="2"/></g>
  <text class="esq-fn-et" x="230" y="240" data-xm="236" data-ym="234">Segmento</text>
  <text class="esq-fn-et" x="388" y="276" data-xm="380" data-ym="270">Tope</text>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="80">Pedal</text><text class="esq-fn-et esq-claro" id="fn15-ang" x="690" y="80">0°</text>
    <text class="esq-fn-et esq-claro" x="504" y="124">Marcha</text><text class="esq-fn-et esq-claro" id="fn15-m" x="690" y="124">neutro</text>
    <text class="esq-fn-et esq-claro" x="504" y="168">Embrague</text><text class="esq-fn-et esq-claro" id="fn15-emb" x="690" y="168">pegado</text>
    <text class="esq-fn-et" x="504" y="230" id="fn15-n1"></text><text class="esq-fn-et" x="504" y="262" id="fn15-n2"></text>
    <text class="esq-fn-et" x="504" y="320">Punta: sube · talón: baja.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const a=s.a||0, k=s.k||0;
  $("fn15-ped").setAttribute("transform",`rotate(${a} 90 150)`);
  $("fn15-seg").setAttribute("transform",`rotate(${PASO*k} ${SX} ${SY})`);
  $("fn15-tope").setAttribute("transform",`rotate(${s.alza?18:0} 370 244)`);
  $("fn15-emp").setAttribute("opacity",s.emp?"1":"0");
  $("fn15-ang").textContent=(a?Math.round(a)+"° (pisado)":"0° (suelto)");
  $("fn15-m").textContent=s.m||"neutro";
  $("fn15-emb").textContent=s.emb||"pegado";
  $("fn15-n1").textContent=s.n1||""; $("fn15-n2").textContent=s.n2||"";
}
return {defs:DEFS,arteCtx,arteEje,arteGuiaCambio,arteTrinquete,arteGuia,arteBrazo,arteTope,arteSoporte,artePedal,arteFunda,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
