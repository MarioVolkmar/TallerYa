/* Arte de la lámina 14 de la NMAX 155 (chasis, soporte del motor y tirantes del frente): dibujos propios de TallerYa.
   Vista de lado izquierdo, con el frente de la moto a la izquierda (como el plano): el chasis con su tubo de dirección,
   el tubo que baja, los largueros del piso, la subida y los largueros del asiento (el larguero derecho asoma detrás);
   adelante, los tirantes y el soporte del interruptor principal; abajo y atrás, el soporte del motor con sus cauchos y
   topes, y el motor de contexto en línea punteada. Tornillos, tuercas, bujes y cauchos salen de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig14"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const AT=[0.4,-0.3];
const toque=(x,y,w,h)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#000" fill-opacity="0" pointer-events="all"/>`;
const tubo=(d,g,fill)=>`<path d="${d}" fill="none" stroke="#1a1f22" stroke-width="${g+4}" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${fill}" stroke-width="${g}" stroke-linecap="round" stroke-linejoin="round"/>`;
const brillo=(d)=>`<path d="${d}" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="2" stroke-linecap="round"/>`;

const DEFS=`
<linearGradient id="m14Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1f2"/><stop offset=".45" stop-color="#a3abb0"/><stop offset="1" stop-color="#555c61"/></linearGradient>
<linearGradient id="m14AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#3a4145"/></linearGradient>
<linearGradient id="m14Chasis" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6c7780"/><stop offset=".5" stop-color="#3c454c"/><stop offset="1" stop-color="#222a2f"/></linearGradient>
<linearGradient id="m14Lejos" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a4349"/><stop offset="1" stop-color="#1c2226"/></linearGradient>
<linearGradient id="m14Soporte" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7d8890"/><stop offset=".5" stop-color="#4a555c"/><stop offset="1" stop-color="#262e33"/></linearGradient>
<linearGradient id="m14Caucho" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3e4346"/><stop offset="1" stop-color="#17191a"/></linearGradient>
<filter id="m14Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

/* ---------- contexto: motor, amortiguador, horquilla y sentido de marcha ---------- */
function arteCtx(){
  const g=(d)=>`<path d="${d}" fill="#1d2326" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>`;
  return `<g opacity=".5" pointer-events="none">
    ${g("M600 470 L700 440 L840 470 L860 560 L800 610 L640 600 L590 540 Z")}
    ${g("M806 470 L790 250 L804 248 L822 468 Z")}
    ${g("M176 176 L150 330 L164 334 L192 180 Z")}
  </g>
  <path d="M120 600 L52 600 M52 600 L68 590 M52 600 L68 610" stroke="#8d979d" stroke-width="3" fill="none" pointer-events="none"/>
  <text class="esq-ctx-et" x="130" y="606" fill="#8d979d" font-size="17">Adelante</text>
  <text class="esq-ctx-et" x="680" y="640" fill="#8d979d" font-size="17">Motor (fig. 10)</text>
  <text class="esq-ctx-et" x="700" y="236" fill="#8d979d" font-size="17">Amortiguador</text>
  <text class="esq-ctx-et" x="40" y="360" fill="#8d979d" font-size="17">Horquilla</text>`;
}

/* ---------- chasis (1): tubo de dirección, tubo que baja, largueros del piso, subida y largueros del asiento ---------- */
const C_BAJA="M206 172 Q226 300 270 372";
const C_PISO="M270 372 L520 386";
const C_SUBE="M520 386 Q574 340 600 262";
const C_ASIENTO="M600 262 L852 168";
const C_REFUERZO="M228 268 Q420 250 600 262";
function arteChasis(){
  const dx=f(AT[0]*34), dy=f(AT[1]*34);
  const lejos=[C_PISO,C_SUBE,C_ASIENTO].map(d=>tubo(d,16,"url(#m14Lejos)")).join("");
  const cruce=(x,y)=>`<path d="M${x} ${y} l${dx} ${dy}" stroke="#1a1f22" stroke-width="14" stroke-linecap="round"/><path d="M${x} ${y} l${dx} ${dy}" stroke="url(#m14AceroOsc)" stroke-width="10" stroke-linecap="round"/>`;
  return `<g filter="url(#m14Sombra)">
    <g transform="translate(${dx} ${dy})">${lejos}</g>
    ${cruce(520,386)}${cruce(600,262)}${cruce(846,170)}${cruce(400,380)}
    ${tubo(C_REFUERZO,12,"url(#m14Chasis)")}
    ${tubo(C_BAJA,22,"url(#m14Chasis)")}
    ${tubo(C_PISO,18,"url(#m14Chasis)")}
    ${tubo(C_SUBE,18,"url(#m14Chasis)")}
    ${tubo(C_ASIENTO,16,"url(#m14Chasis)")}
    <path d="M190 92 L218 86 L234 172 L206 178 Z" fill="url(#m14Chasis)" stroke="#9aa5ab" stroke-width="1.6"/>
    <ellipse cx="204" cy="89" rx="14" ry="5" fill="#2a3034" stroke="#9aa5ab" stroke-width="1.4"/>
    <path d="M500 388 L548 390 L546 414 L506 412 Z" fill="url(#m14Chasis)" stroke="#9aa5ab" stroke-width="1.4"/>
    <circle cx="526" cy="402" r="5" fill="#15191b"/>
    <path d="M760 200 L790 190 L792 214 L764 222 Z" fill="url(#m14Chasis)" stroke="#9aa5ab" stroke-width="1.4"/>
    <text x="300" y="398" fill="#9aa5ab" font-size="11" font-family="monospace" opacity=".8">VIN</text>
    ${brillo("M212 186 Q230 296 270 364")}${brillo("M280 366 L516 379")}${brillo("M606 256 L846 162")}
  </g>`;
}

/* ---------- sellos del chasis (4, tres) y del tirante (20): almohadillas sobre el tubo ---------- */
const pad=(x,y,a)=>`<g transform="rotate(${a} ${x} ${y})"><rect x="${x-13}" y="${y-7}" width="26" height="14" rx="4" fill="url(#m14Caucho)" stroke="#8a959c" stroke-width="1.3"/><path d="M${x-9} ${y-3} L${x+9} ${y-3}" stroke="#fff" stroke-opacity=".2" stroke-width="1.5"/></g>`;
function arteSellos(){return `<g>${pad(236,300,-70)}${pad(400,379,3)}${pad(700,224,-20)}${toque(222,284,30,32)}${toque(386,370,30,20)}${toque(686,212,30,24)}</g>`}
function arteSello20(){return `<g>${pad(132,206,-10)}${toque(118,196,30,22)}</g>`}

/* ---------- soporte del interruptor principal (2): platina delante del tubo de dirección ---------- */
function arteSopInt(){
  return `<g filter="url(#m14Sombra)"><path d="M236 186 L284 180 L290 228 L262 236 L240 226 Z" fill="url(#m14Soporte)" stroke="#a3adb3" stroke-width="1.5"/>
    <circle cx="266" cy="206" r="9" fill="#15191b" stroke="#6b757b"/><path d="M240 190 L282 184" stroke="#fff" stroke-opacity=".25" stroke-width="2"/>${toque(234,178,58,60)}</g>`;
}

/* ---------- tirantes del frente (18 arriba, 19 abajo) ---------- */
function arteTirante18(){
  return `<g filter="url(#m14Sombra)">${tubo("M214 112 L150 84 L104 96",8,"url(#m14AceroOsc)")}
    <path d="M96 88 L120 84 L122 108 L98 112 Z" fill="url(#m14Soporte)" stroke="#a3adb3" stroke-width="1.3"/>
    <path d="M140 66 L162 62 L164 84 L142 88 Z" fill="url(#m14Soporte)" stroke="#a3adb3" stroke-width="1.3"/>${toque(92,58,128,58)}</g>`;
}
function arteTirante19(){
  return `<g filter="url(#m14Sombra)"><path d="M218 150 L150 160 L112 196 L126 240 L144 236 L134 202 L160 178 L222 170 Z" fill="url(#m14Soporte)" stroke="#a3adb3" stroke-width="1.5"/>
    <path d="M216 156 L154 166 L122 196" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="2"/>${toque(108,146,118,98)}</g>`;
}

/* ---------- soporte del motor (5): platina en ángulo con dos ojos, bajo la subida del chasis ---------- */
const S_SOP="M500 394 L552 394 L650 444 L650 478 L600 486 L578 470 L498 424 Z";
function arteSopMotor(){
  return `<g filter="url(#m14Sombra)">
    <path d="${S_SOP}" transform="translate(${f(AT[0]*14)} ${f(AT[1]*14)})" fill="#1f262a" stroke="#23282b" stroke-width="1.2"/>
    <path d="${S_SOP}" fill="url(#m14Soporte)" stroke="#a7b1b7" stroke-width="1.7"/>
    <path d="M506 400 L550 400 L640 446" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="2"/>
    <path d="M540 430 L600 456" stroke="#2a3237" stroke-width="5" stroke-linecap="round"/>
    ${toque(494,390,160,100)}
  </g>`;
}
/* cauchos del soporte (7, dos: uno en cada punta del tubo de abajo) y caucho 9 (junto al 7 de una punta), según el plano */
const anillo=(x,y,r)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="url(#m14Caucho)" stroke="#8a959c" stroke-width="1.4"/><circle cx="${x}" cy="${y}" r="${r*0.45}" fill="#0f1214" stroke="#555c61"/>`;
function arteCaucho7(){return `<g>${anillo(616,462,15)}${toque(600,446,32,32)}</g>`}
function arteCaucho9(){return `<g>${anillo(636,450,12)}${toque(624,438,26,26)}</g>`}
/* protector (6): funda de caucho sobre el borde de arriba del soporte */
function arteProtector(){
  return `<g filter="url(#m14Sombra)"><path d="M560 398 L604 420 L598 432 L554 410 Z" fill="url(#m14Caucho)" stroke="#8a959c" stroke-width="1.4"/>
    <path d="M562 402 L600 421" stroke="#fff" stroke-opacity=".18" stroke-width="1.5"/>${toque(550,394,58,42)}</g>`;
}
/* topes del caballete central (14, dos) en el borde de abajo del soporte */
function arteTope(x,y){
  return `<g filter="url(#m14Sombra)"><path d="M${x-10} ${y-6} L${x+10} ${y-6} L${x+12} ${y+10} Q${x} ${y+18} ${x-12} ${y+10} Z" fill="url(#m14Caucho)" stroke="#8a959c" stroke-width="1.4"/>
    <path d="M${x-12} ${y-6} L${x+12} ${y-6}" stroke="#a3abb0" stroke-width="3"/>${toque(x-14,y-10,28,30)}</g>`;
}
function arteTopes(){return arteTope(544,446)+arteTope(586,484)}

/* ================= «Cómo funciona»: el soporte que cuelga el motor del chasis ================= */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">El chasis carga la moto; el motor y el brazo trasero cuelgan de él por el soporte del motor, con cauchos que dejan girar el motor y no pasan su vibración. A la derecha, la carga, el giro del motor, la vibración que llega al chasis y el estado de los cauchos</title>
  <text class="esq-fn-et esq-claro" x="14" y="30">El soporte del motor por dentro</text>
  <g transform="translate(0 -70)">
  <line x1="10" y1="384" x2="470" y2="384" stroke="#4b555b" stroke-width="3"/>
  <path id="fn14-bache" d="M370 384 Q410 350 450 384 Z" fill="#4b555b" opacity="0" style="transition:opacity .4s"/>
  <g id="fn14-tm" opacity="0" style="transition:opacity .4s"><path d="M300 360 q8 -10 16 0 t16 0 t16 0 M330 254 q8 -10 16 0 t16 0" fill="none" stroke="#f0b04a" stroke-width="3"/></g>
  <path d="M40 90 L70 250 L250 262 L300 190 L460 120" fill="none" stroke="#6c7780" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
  <text class="esq-fn-et" x="84" y="126" data-xm="70" data-ym="126">Chasis</text>
  <g id="fn14-vib" opacity="0" style="transition:opacity .4s"><path d="M90 236 q10 -14 20 0 t20 0 t20 0 t20 0 M300 150 q10 -14 20 0 t20 0 t20 0" fill="none" stroke="#e0473a" stroke-width="3"/></g>
  <rect id="fn14-carga" x="150" y="190" width="70" height="40" rx="6" fill="#3a4145" stroke="#9ba3a8" stroke-width="2" style="transition:transform .6s"/>
  <text class="esq-fn-et" x="146" y="180" data-xm="140" data-ym="176">Piloto</text>
  <line x1="420" y1="140" x2="410" y2="270" stroke="#9ba3a8" stroke-width="7" stroke-dasharray="6 3" id="fn14-amo" style="transition:all .6s"/>
  <text class="esq-fn-et" x="330" y="128" data-xm="300" data-ym="128">Amortiguador</text>
  <path d="M252 262 L282 300" stroke="#c9ced1" stroke-width="14" stroke-linecap="round"/>
  <circle id="fn14-c7" cx="252" cy="262" r="11" fill="#3fb37f" stroke="#c9ced1" stroke-width="3" style="transition:fill .4s"/>
  <text class="esq-fn-et" x="160" y="290" data-xm="150" data-ym="290">Soporte</text>
  <g id="fn14-mot" style="transform-origin:282px 300px;transition:transform .7s">
    <path d="M282 300 L420 270 L440 330 L300 340 Z" fill="#2a3034" stroke="#9ba3a8" stroke-width="2"/>
    <circle cx="410" cy="322" r="56" fill="none" stroke="#6f787d" stroke-width="10"/><circle cx="410" cy="322" r="9" fill="#6f787d"/>
    <text class="esq-fn-et" x="288" y="364" data-xm="288" data-ym="364">Motor</text>
  </g>
  <circle id="fn14-c9" cx="282" cy="300" r="10" fill="#3fb37f" stroke="#c9ced1" stroke-width="3" style="transition:fill .4s"/>
  <text class="esq-fn-et" x="180" y="330" data-xm="150" data-ym="330">Cauchos</text>
  </g>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="80">Carga</text><text class="esq-fn-et esq-claro" id="fn14-k" x="640" y="80">131 kg</text>
    <rect x="504" y="94" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn14-kb" x="504" y="94" width="0" height="12" rx="6" fill="#f0b04a" style="transition:width .6s"/>
    <text class="esq-fn-et esq-claro" x="504" y="150">Giro del motor</text><text class="esq-fn-et esq-claro" id="fn14-a" x="720" y="150">0°</text>
    <text class="esq-fn-et esq-claro" x="504" y="200">Vibración al chasis</text><text class="esq-fn-et esq-claro" id="fn14-v" x="740" y="200">baja</text>
    <text class="esq-fn-et esq-claro" x="504" y="250">Cauchos</text><text class="esq-fn-et esq-claro" id="fn14-c" x="640" y="250">sanos</text>
    <text class="esq-fn-et esq-claro" x="504" y="300">Lo que sientes</text><text class="esq-fn-et esq-claro" id="fn14-s" x="504" y="336">nada raro</text>
    <text class="esq-fn-et" x="504" y="400">Cifras: aprox., para ver la idea.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const a=s.a||0, k=s.k||131;
  $("fn14-mot").style.transform=`rotate(${-a}deg)`;
  $("fn14-carga").style.transform=`translateY(${k>131?8:0}px)`;
  $("fn14-k").textContent=`${k} kg`; $("fn14-kb").setAttribute("width",Math.round(372*Math.min(k,166)/166));
  $("fn14-a").textContent=`${a}° aprox.`;
  $("fn14-vib").setAttribute("opacity",s.vib?"1":"0");
  $("fn14-v").textContent=s.vib?"alta":"baja";
  const col=s.gas?"#e0473a":"#3fb37f";
  $("fn14-c7").setAttribute("fill",col); $("fn14-c9").setAttribute("fill",col);
  $("fn14-c").textContent=s.gas?"gastados":"sanos";
  $("fn14-s").textContent=s.sent||"nada raro";
  $("fn14-amo").setAttribute("y2",String(270-a*2));
  $("fn14-bache").setAttribute("opacity",s.bache?"1":"0");
  $("fn14-tm").setAttribute("opacity",(s.tiembla||s.vib)?"1":"0");
}
return {defs:DEFS,arteCtx,arteChasis,arteSellos,arteSello20,arteSopInt,arteTirante18,arteTirante19,arteSopMotor,arteCaucho7,arteCaucho9,arteProtector,arteTopes,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
