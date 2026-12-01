/* Arte de la fig. 4 de la Crypton FI 115 (árbol de levas y cadena de distribución): dibujos propios de TallerYa.
   Vista desde el lado izquierdo del motor, con el cilindro casi acostado como en la moto: adelante (izquierda) la culata con
   el árbol de levas, que se va hacia atrás del piñón; atrás (derecha) el piñón del cigüeñal. Arriba, lado de admisión, el
   tensor empuja la guía 9 contra el tramo flojo; abajo, lado del escape, la guía 8 fija.
   Piñón, cadena, tornillos, cojinete, anillo O y placa salen de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["crypton-levas"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const DEFS=`
<linearGradient id="c4Acero" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6eaec"/><stop offset=".45" stop-color="#9aa3a8"/><stop offset=".75" stop-color="#bfc6ca"/><stop offset="1" stop-color="#4d555a"/></linearGradient>
<linearGradient id="c4AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8b9499"/><stop offset="1" stop-color="#2f3539"/></linearGradient>
<linearGradient id="c4Alum" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef0f1"/><stop offset=".5" stop-color="#b3babe"/><stop offset="1" stop-color="#6a7277"/></linearGradient>
<linearGradient id="c4Guia" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4f53"/><stop offset=".5" stop-color="#2b2f32"/><stop offset="1" stop-color="#191c1e"/></linearGradient>
<linearGradient id="c4Lobulo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f6f7"/><stop offset=".5" stop-color="#aeb6bb"/><stop offset="1" stop-color="#555d62"/></linearGradient>
<filter id="c4Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;
const CX=270, CY=330;               // centro del piñón del árbol (adelante)
const KX=700, KY=360;               // centro del piñón del cigüeñal (atrás, fig. 2)
const D=[-0.84,-0.54], N=[0.54,-0.84], K=0.5;   // eje del árbol hacia atrás (arriba a la izquierda), normal y achatado
/* un tramo del árbol: cilindro oblicuo de t0 a t1 con radio r */
function tramo(t0,t1,r,fill,borde){
  const a=[CX+D[0]*t0,CY+D[1]*t0], b=[CX+D[0]*t1,CY+D[1]*t1], n=[N[0]*r,N[1]*r];
  const cuerpo=`M${f(b[0]+n[0])} ${f(b[1]+n[1])} L${f(a[0]+n[0])} ${f(a[1]+n[1])} L${f(a[0]-n[0])} ${f(a[1]-n[1])} L${f(b[0]-n[0])} ${f(b[1]-n[1])} Z`;
  const rot=f(Math.atan2(N[1],N[0])*180/Math.PI);
  return `<ellipse cx="${f(b[0])}" cy="${f(b[1])}" rx="${r}" ry="${f(r*K)}" transform="rotate(${rot} ${f(b[0])} ${f(b[1])})" fill="#2a3034"/>`+
    `<path d="${cuerpo}" fill="${fill}" stroke="${borde||"#1d2124"}" stroke-width="1.2"/>`+
    `<ellipse cx="${f(a[0])}" cy="${f(a[1])}" rx="${r}" ry="${f(r*K)}" transform="rotate(${rot} ${f(a[0])} ${f(a[1])})" fill="url(#c4AceroOsc)" stroke="${borde||"#1d2124"}" stroke-width="1.2"/>`;
}
/* lóbulo: disco oblicuo con la punta (nariz) hacia un lado */
function lobulo(t,r,ang){
  const c=[CX+D[0]*t,CY+D[1]*t], a=ang*Math.PI/180, nx=c[0]+N[0]*Math.cos(a)*r*0.55, ny=c[1]+N[1]*Math.cos(a)*r*0.55-Math.sin(a)*8;
  return tramo(t-7,t+7,r,"url(#c4Lobulo)")+`<circle cx="${f(nx)}" cy="${f(ny)}" r="${f(r*0.55)}" fill="url(#c4Lobulo)" stroke="#1d2124" stroke-width="1.1"/>`;
}
/* ---------- contexto: silueta de la culata, el cilindro y el cárter ---------- */
const arteContexto=()=>`<g opacity=".55">
  <path d="M60 170 Q60 140 90 140 H360 Q380 140 384 160 L396 250 H760 Q830 250 840 320 V470 Q830 520 770 520 H396 L384 520 Q380 540 360 540 H90 Q60 540 60 510 Z" fill="#1b2023" stroke="#3a4247" stroke-width="2" stroke-dasharray="8 6"/>
  <path d="M396 250 V520" stroke="#3a4247" stroke-width="2" stroke-dasharray="8 6"/>
  <text x="80" y="566" font-size="17" fill="#8d979c">Culata (fig. 1)</text>
  <text x="560" y="548" font-size="17" fill="#8d979c">Cilindro y cárter</text>
  <circle cx="${KX}" cy="${KY}" r="34" fill="#2c3236" stroke="#59636a" stroke-width="2"/>
  ${Array.from({length:14},(_,i)=>{const a=i*Math.PI/7;return `<circle cx="${f(KX+Math.cos(a)*30)}" cy="${f(KY+Math.sin(a)*30)}" r="3.2" fill="#59636a"/>`}).join("")}
  <circle cx="${KX}" cy="${KY}" r="12" fill="#14181b" stroke="#59636a"/>
  <text x="${KX-60}" y="${KY+112}" font-size="15" fill="#8d979c">Piñón del cigüeñal (fig. 2)</text>
</g>`;
/* ---------- árbol de levas (1): sale hacia atrás del piñón, con dos levas ---------- */
const arteArbol=()=>`<g filter="url(#c4Sombra)">
  ${tramo(150,206,15,"url(#c4Acero)")}
  ${lobulo(150,30,200)}
  ${tramo(102,142,16,"url(#c4Acero)")}
  ${lobulo(100,30,-20)}
  ${tramo(40,92,24,"url(#c4Acero)")}
</g>`;
/* ---------- guía 8 (lado del escape): fija, debajo del tramo tenso ---------- */
const P_G8=`M336 410 Q490 420 640 404 L644 420 Q490 440 334 428 Z`;
const arteGuia8=()=>`<g filter="url(#c4Sombra)">
  <path d="${P_G8}" fill="url(#c4Guia)" stroke="#111" stroke-width="1.2"/>
  <path d="M340 412 Q490 422 638 406" fill="none" stroke="#6b7378" stroke-width="2"/>
  <rect x="326" y="404" width="16" height="30" rx="4" fill="#2b2f32" stroke="#111"/>
</g>`;
/* ---------- guía 9 (lado de admisión): curva, gira en el perno 14 junto al cigüeñal ---------- */
const P_G9=`M330 250 Q480 290 668 310 A12 12 0 0 1 664 334 Q478 312 324 266 Z`;
const arteGuia9=()=>`<g filter="url(#c4Sombra)">
  <path d="${P_G9}" fill="url(#c4Guia)" stroke="#111" stroke-width="1.2"/>
  <path d="M332 263 Q480 304 664 326" fill="none" stroke="#6b7378" stroke-width="2"/>
  <path d="M440 276 l12 4 M520 293 l12 3" stroke="#5a6267" stroke-width="3"/>
</g>`;
/* ---------- tensor (10): cuerpo vertical con brida; el émbolo baja y empuja la guía 9 ---------- */
const arteTensor=()=>`<g filter="url(#c4Sombra)">
  <rect x="463" y="232" width="18" height="50" rx="3" fill="url(#c4AceroOsc)" stroke="#1d2124"/>
  <path d="M424 214 H520 Q528 214 528 222 V232 H416 V222 Q416 214 424 214 Z" fill="url(#c4Alum)" stroke="#2b3135" stroke-width="1.3"/>
  <rect x="448" y="150" width="48" height="66" rx="6" fill="url(#c4Alum)" stroke="#2b3135" stroke-width="1.3"/>
  <path d="M454 166 H490 M454 182 H490 M454 198 H490" stroke="#7d868b" stroke-width="2"/>
</g>`;
/* ---------- tapón (11): tapa roscada arriba del tensor ---------- */
const arteTapon=()=>`<g filter="url(#c4Sombra)">
  <path d="M458 132 H486 L492 142 V152 H452 V142 Z" fill="url(#c4Acero)" stroke="#1d2124" stroke-width="1.2"/>
  <path d="M466 132 V152 M478 132 V152" stroke="#59636a" stroke-width="1.5"/>
</g>`;
/* ---------- empaque (12): la junta plana bajo la brida, vista de canto ---------- */
const arteEmpaque=()=>`<g>
  <rect x="414" y="232" width="116" height="7" rx="2" fill="#b98a4e" stroke="#5a3f1d"/>
</g>`;

/* ---------- «Cómo funciona»: la cadena lleva el giro del cigüeñal al árbol, a la mitad ---------- */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Esquema de la distribución: el piñón del cigüeñal, la cadena, el piñón del árbol de levas con su leva, las dos guías y el tensor; a la derecha, los ángulos del cigüeñal y del árbol, cuánto ha salido el tensor y el estado de la cadena</title>
  <style>
    #fn4-marcaC,#fn4-marcaA,#fn4-ruido,#fn4-salto,#fn4-gast{transition:opacity .5s}#fn4-cadA,#fn4-cadB,#fn4-guia{transition:stroke .5s}
    #fn4-emb{transition:transform .7s}
    @media(max-width:700px){#fn4-der{transform:translate(-470px,440px)}}
  </style>
  <rect x="0" y="0" width="900" height="440" fill="#14181b"/>
  <g id="fn4-izq">
    <text class="esq-fn-et" x="40" y="40">Árbol de levas</text><text class="esq-fn-et" x="300" y="420">Cigüeñal</text>
    <!-- piñón del árbol (doble de dientes) -->
    <g id="fn4-arbol" style="transform-origin:120px 200px">
      <circle cx="120" cy="200" r="66" fill="#3d4549" stroke="#8d979c" stroke-width="3" stroke-dasharray="6 5"/>
      <circle cx="120" cy="200" r="22" fill="#23282b" stroke="#8d979c"/>
      <path d="M120 178 Q150 160 120 140 Q100 160 120 178 Z" fill="#c9ced1"/>
      <circle id="fn4-marcaA" cx="120" cy="146" r="7" fill="#e8c34a"/>
    </g>
    <line x1="40" y1="200" x2="56" y2="200" stroke="#e8c34a" stroke-width="3"/>
    <!-- piñón del cigüeñal -->
    <g id="fn4-cig" style="transform-origin:360px 330px">
      <circle cx="360" cy="330" r="33" fill="#3d4549" stroke="#8d979c" stroke-width="3" stroke-dasharray="6 5"/>
      <circle id="fn4-marcaC" cx="360" cy="304" r="6" fill="#e8c34a"/>
    </g>
    <!-- cadena: tramo de arriba (flojo, lo empuja el tensor) y de abajo (tenso) -->
    <path id="fn4-cadA" d="" fill="none" stroke="#c9ced1" stroke-width="6" stroke-dasharray="9 5"/>
    <path id="fn4-cadB" d="M120 266 L360 363" fill="none" stroke="#c9ced1" stroke-width="6" stroke-dasharray="9 5"/>
    <path d="M150 292 L330 366" stroke="#5a6267" stroke-width="9" stroke-linecap="round"/>
    <text class="esq-fn-et" x="100" y="350">Guía fija</text>
    <path id="fn4-guia" d="" stroke="#5a6267" stroke-width="9" stroke-linecap="round" fill="none"/>
    <!-- tensor -->
    <rect x="240" y="88" width="30" height="46" rx="4" fill="#a3abb0" stroke="#2b3135"/>
    <g id="fn4-emb"><rect x="249" y="134" width="12" height="28" fill="#d0d5d8" stroke="#2b3135"/></g>
    <text class="esq-fn-et" x="282" y="112">Tensor</text>
    <text id="fn4-ruido" class="esq-fn-et esq-claro" x="170" y="246" opacity="0">¡Tac tac!</text>
    <text id="fn4-gast" class="esq-fn-et" x="300" y="200" opacity="0">Guía comida</text>
    <text id="fn4-salto" class="esq-fn-et esq-claro" x="20" y="300" opacity="0">Saltó un diente</text>
  </g>
  <g id="fn4-der">
    <text class="esq-fn-et" x="520" y="50">Cigüeñal:</text><text class="esq-fn-et esq-claro" id="fn4-angC" x="700" y="50">0°</text>
    <text class="esq-fn-et" x="520" y="90">Árbol de levas:</text><text class="esq-fn-et esq-claro" id="fn4-angA" x="700" y="90">0°</text>
    <text class="esq-fn-et" x="520" y="150">Tensor afuera:</text><text class="esq-fn-et esq-claro" id="fn4-mm" x="700" y="150">3 mm</text>
    <rect x="520" y="166" width="300" height="18" rx="9" fill="#2b3135"/>
    <rect id="fn4-barra" x="520" y="166" width="60" height="18" rx="9" fill="#e8c34a"/>
    <text class="esq-fn-et" x="520" y="222">Cadena:</text><text class="esq-fn-et esq-claro" id="fn4-estado" x="640" y="222">Tensa</text>
    <text class="esq-fn-et" x="520" y="262">Marcas:</text><text class="esq-fn-et esq-claro" id="fn4-marcas" x="640" y="262">—</text>
  </g>
</svg>`;
let ANG=0, RAF=0, EMB=3;
function dibujar(a,e,$){
  $("fn4-cig").style.transform=`rotate(${f(-a)}deg)`;
  $("fn4-arbol").style.transform=`rotate(${f(-a/2)}deg)`;
  $("fn4-cadA").style.strokeDashoffset=f(a/6);$("fn4-cadB").style.strokeDashoffset=f(-a/6);
  const baja=(e-3)*2.2, cy=f(142+baja);                // cuanto más sale el tensor, más baja la guía
  $("fn4-cadA").setAttribute("d",`M120 134 Q255 ${cy} 360 297`);
  $("fn4-guia").setAttribute("d",`M150 ${f(126+baja/3)} Q255 ${f(132+baja)} 340 ${f(272+baja/4)}`);
  $("fn4-emb").style.transform=`translateY(${f(baja)}px)`;
  $("fn4-angC").textContent=Math.round(a%720)+"°";$("fn4-angA").textContent=Math.round((a/2)%360)+"°";
  $("fn4-mm").textContent=Math.round(e)+" mm";$("fn4-barra").setAttribute("width",f(Math.max(20,e*25)));
}
function fnAplicar(s,$){
  const a0=ANG, a1=s.ang, e0=EMB, e1=s.emb, t0=performance.now();cancelAnimationFrame(RAF);
  const paso=t=>{const k=Math.min(1,(t-t0)/900), q=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;dibujar(a0+(a1-a0)*q,e0+(e1-e0)*q,$);if(k<1)RAF=requestAnimationFrame(paso);else{ANG=a1;EMB=e1}};
  if(matchMedia("(prefers-reduced-motion: reduce)").matches){dibujar(a1,e1,$);ANG=a1;EMB=e1}else RAF=requestAnimationFrame(paso);
  $("fn4-marcaC").style.opacity=$("fn4-marcaA").style.opacity=s.marcas?1:.35;
  $("fn4-ruido").style.opacity=s.ruido?1:0;$("fn4-salto").style.opacity=s.salto?1:0;
  $("fn4-estado").textContent=s.estado;const COL={Tensa:"#c9ced1",Estirada:"#d9b36a",Golpea:"#e67e22","Saltó":"#e74c3c"}[s.estado]||"#c9ced1";$("fn4-cadA").style.stroke=COL;$("fn4-cadB").style.stroke=COL;$("fn4-guia").style.stroke=s.gastada?"#8a5a2e":"#5a6267";$("fn4-gast").style.opacity=s.gastada?1:0;$("fn4-marcas").textContent=s.marcasTxt||"—";
}
return {defs:DEFS,arteContexto,arteArbol,arteGuia8,arteGuia9,arteTensor,arteTapon,arteEmpaque,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
