/* Arte de la lámina 14 del Crypton FI 115 (leva de cambio y horquillas): dibujos propios de TallerYa.
   Vista de lado con el cárter abierto, como la fig. 13: a la izquierda el lado del embrague y a la derecha el de la cadena.
   Abajo el tambor (leva del cambio) con sus dos ranuras; encima la barra guía con las dos horquillas, que suben hasta
   los engranajes que se deslizan (contexto, fig. 13). A la izquierda del tambor, el segmento con la palanca de tope;
   a la derecha, el contacto de neutro. Tornillo, pasadores y resortes salen de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["crypton-cambio"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const YT=450, RT=46, YB=330;   // tambor y barra guía
const DEFS=`
<linearGradient id="t14Tam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f585d"/><stop offset=".38" stop-color="#d5dadd"/><stop offset=".62" stop-color="#9aa3a8"/><stop offset="1" stop-color="#363d41"/></linearGradient>
<linearGradient id="t14Eje" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d656a"/><stop offset=".4" stop-color="#e6eaec"/><stop offset="1" stop-color="#4b5357"/></linearGradient>
<linearGradient id="t14Hor" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a7a58"/><stop offset=".5" stop-color="#d8c79e"/><stop offset="1" stop-color="#76684a"/></linearGradient>
<linearGradient id="t14Seg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6b7479"/><stop offset=".5" stop-color="#c9cfd2"/><stop offset="1" stop-color="#505a5f"/></linearGradient>
<linearGradient id="t14Bron" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a6a4c"/><stop offset=".5" stop-color="#e2cf9f"/><stop offset="1" stop-color="#6a5b40"/></linearGradient>
<filter id="t14Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="3" dy="5" stdDeviation="3.5" flood-color="#000" flood-opacity=".55"/></filter>
`;
const S=s=>`<g filter="url(#t14Sombra)">${s}</g>`;
/* contexto: los dos ejes de la caja (fig. 13) con los engranajes que mueven las horquillas */
function arteCtx(){
  const gear=(x,y,r,w)=>`<rect x="${x-w/2}" y="${y-r}" width="${w}" height="${2*r}" rx="2" fill="#262d31" stroke="#5a656b" stroke-dasharray="5 4"/>`;
  return `<g opacity=".55" pointer-events="none">
    <path d="M60 100 L720 100 L760 170 L760 600 L60 600 Z" fill="#1b2124" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>
    <rect x="90" y="132" width="620" height="16" rx="3" fill="#2b3236" stroke="#5a656b"/>
    <rect x="90" y="232" width="560" height="14" rx="3" fill="#2b3236" stroke="#5a656b"/>
    ${gear(220,140,62,22)}${gear(300,140,46,26)}${gear(380,140,52,22)}
    ${gear(340,239,26,22)}${gear(420,239,36,26)}${gear(500,239,30,22)}
  </g>
  <text class="esq-ctx-et" x="560" y="128" fill="#8d979d" font-size="15">Eje secundario (fig. 13)</text>
  <text class="esq-ctx-et" x="560" y="278" fill="#8d979d" font-size="15">Eje primario (fig. 13)</text>
  <text class="esq-ctx-et" x="40" y="630" fill="#8d979d" font-size="16">Lado del embrague</text>
  <text class="esq-ctx-et" x="590" y="630" fill="#8d979d" font-size="16">Lado de la cadena</text>`;
}
/* tambor: cilindro de lado con dos ranuras que serpentean */
const RAN1="M170 418 C215 418 230 470 262 470 C292 470 300 430 330 430 C360 430 372 476 400 476",
      RAN2="M330 482 C352 482 362 424 395 424 C420 424 432 470 455 470 C470 470 476 452 488 452";
const arteTambor=()=>S(`<rect x="128" y="${YT-12}" width="390" height="24" rx="4" fill="url(#t14Eje)" stroke="#23282b"/>
  <rect x="150" y="${YT-RT}" width="350" height="${2*RT}" rx="8" fill="url(#t14Tam)" stroke="#23282b"/>
  <path d="${RAN1}" fill="none" stroke="#1e2427" stroke-width="13" stroke-linecap="round"/><path d="${RAN1}" fill="none" stroke="#545e63" stroke-width="5" stroke-linecap="round"/>
  <path d="${RAN2}" fill="none" stroke="#1e2427" stroke-width="13" stroke-linecap="round"/><path d="${RAN2}" fill="none" stroke="#545e63" stroke-width="5" stroke-linecap="round"/>
  <rect x="150" y="${YT-RT}" width="350" height="12" rx="6" fill="#000" fill-opacity=".15"/>`);
/* segmento: estrella del extremo, vista en tres cuartos (achatada), con un hueco por posición (N y 4 marchas) */
function arteSegmento(){
  const cx=110,cy=YT,R=58,r=38,k=.42,n=5;let d="";
  for(let i=0;i<n*2;i++){const a=-Math.PI/2+i*Math.PI/n,rr=i%2?r:R;d+=`${i?"L":"M"}${f(cx+k*rr*Math.cos(a))} ${f(cy+rr*Math.sin(a))} `;}
  return S(`<path d="M${cx} ${cy-R} h12 v${2*R} h-12 Z" fill="#4b5459" stroke="#23282b"/>
    <path d="${d}Z" fill="url(#t14Seg)" stroke="#23282b" stroke-width="1.3" stroke-linejoin="round"/>
    <circle cx="${cx}" cy="${cy}" r="7" fill="#2a3034" stroke="#23282b"/>
    <circle cx="${cx+6}" cy="${cy-22}" r="3" fill="#3a4246"/><circle cx="${cx+6}" cy="${cy+22}" r="3" fill="#3a4246"/>`);
}
/* palanca de tope: brazo que gira en su perno, con el rodillo apoyado en los lóbulos del segmento */
const arteTope=()=>S(`<path d="M60 584 L74 574 L104 520 L114 524 L86 586 Q78 598 64 596 Z" fill="url(#t14Seg)" stroke="#23282b" stroke-width="1.2"/>
  <circle cx="70" cy="586" r="10" fill="#3a4246" stroke="#23282b"/><circle cx="70" cy="586" r="4" fill="#1e2427"/>
  <circle cx="106" cy="514" r="10" fill="url(#t14Bron)" stroke="#23282b"/><circle cx="106" cy="514" r="3" fill="#3a3020"/>`);
/* contacto de neutro: pasador con punta redonda en el extremo del tambor, lado de la cadena */
const arteNeutro=()=>S(`<rect x="518" y="${YT-7}" width="26" height="14" rx="3" fill="url(#t14Bron)" stroke="#23282b"/><path d="M544 ${YT-7} q10 7 0 14" fill="url(#t14Bron)" stroke="#23282b"/>`);
/* barra guía */
const arteBarra=()=>S(`<rect x="120" y="${YB-7}" width="460" height="14" rx="5" fill="url(#t14Eje)" stroke="#23282b"/>`);
/* horquilla: buje en la barra, brazo que sube hasta el engranaje (dedos en U) y seguidor que baja a la ranura */
function horq(x,yTip,yFol){
  const w=34;
  return S(`<path d="M${x-6} ${YB-14} L${x-9} ${yTip+18} L${x-26} ${yTip+18} L${x-26} ${yTip} L${x-16} ${yTip} L${x-16} ${yTip+9} L${x+16} ${yTip+9} L${x+16} ${yTip} L${x+26} ${yTip} L${x+26} ${yTip+18} L${x+9} ${yTip+18} L${x+6} ${YB-14} Z" fill="url(#t14Hor)" stroke="#23282b" stroke-width="1.2"/>
    <rect x="${x-w/2}" y="${YB-16}" width="${w}" height="32" rx="5" fill="url(#t14Hor)" stroke="#23282b" stroke-width="1.2"/>
    <rect x="${x-5}" y="${YB+16}" width="10" height="${yFol-YB-16}" fill="url(#t14Hor)" stroke="#23282b"/><circle cx="${x}" cy="${yFol}" r="6" fill="#d8c79e" stroke="#23282b"/>`);
}
const arteHorq11=()=>horq(300,190,430);
const arteHorq12=()=>horq(420,268,470);

/* ================= «Cómo funciona»: el tambor desenrollado ================= */
// posición de cada horquilla en N, 1.ª, 2.ª, 3.ª, 4.ª (−1 izquierda, 0 centro, +1 derecha)
const PS=[0,-1,0,1,0], PP=[0,0,1,0,-1], PASO=48, DX=30, X1=150, X2=330, YV=205;
const ran=(x0,pos)=>pos.map((p,k)=>`${k?"L":"M"}${x0+DX*p} ${YV+PASO*k}`).join(" ");
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Cómo el tambor mueve las horquillas: al pisar el pedal el tambor gira un paso; sus dos ranuras corren una horquilla a un lado o al otro y esa horquilla desliza el engranaje que traba la marcha. La palanca de tope sostiene cada paso y en neutro el contacto enciende la luz N</title>
  <defs><clipPath id="fn14clip"><rect x="60" y="178" width="400" height="108" rx="10"/></clipPath></defs>
  <text class="esq-fn-et esq-claro" x="14" y="28">Las horquillas y el tambor, desenrollado</text>
  <rect x="80" y="52" width="140" height="18" rx="3" fill="#3a4246"/><rect x="260" y="131" width="140" height="18" rx="3" fill="#3a4246"/>
  <rect x="${X1-50}" y="37" width="20" height="48" rx="2" fill="#4b5459"/><rect x="${X1+30}" y="37" width="20" height="48" rx="2" fill="#4b5459"/>
  <rect x="${X2-50}" y="116" width="20" height="48" rx="2" fill="#4b5459"/><rect x="${X2+30}" y="116" width="20" height="48" rx="2" fill="#4b5459"/>
  <g id="fn14-hS" style="transition:transform .6s"><rect x="${X1-12}" y="34" width="24" height="54" rx="2" fill="#e0a53a" stroke="#23282b"/><path d="M${X1} 88 V${YV}" stroke="#d8c79e" stroke-width="8"/><circle cx="${X1}" cy="${YV}" r="9" fill="#d8c79e" stroke="#23282b" stroke-width="2"/></g>
  <g id="fn14-hP" style="transition:transform .6s"><rect x="${X2-12}" y="113" width="24" height="54" rx="2" fill="#e0a53a" stroke="#23282b"/><path d="M${X2} 167 V${YV}" stroke="#d8c79e" stroke-width="8"/><circle cx="${X2}" cy="${YV}" r="9" fill="#d8c79e" stroke="#23282b" stroke-width="2"/></g>
  <g clip-path="url(#fn14clip)"><rect x="60" y="178" width="400" height="108" fill="#8f989d"/>
    <g id="fn14-tam" style="transition:transform .6s">
      <path d="${ran(X1,PS)}" fill="none" stroke="#2a3034" stroke-width="16" stroke-linejoin="round"/>
      <path d="${ran(X2,PP)}" fill="none" stroke="#2a3034" stroke-width="16" stroke-linejoin="round"/>
      ${["N","1ª","2ª","3ª","4ª"].map((m,k)=>`<text class="esq-fn-et" id="fn14-e${k}" x="420" y="${YV+PASO*k+7}" fill="#1e2427">${m}</text>`).join("")}
    </g></g>
  <rect x="60" y="178" width="400" height="108" rx="10" fill="none" stroke="#23282b" stroke-width="2"/>
  <path d="M60 ${YV} H460" stroke="#e0703a" stroke-width="2" stroke-dasharray="6 5"/>
  <text class="esq-fn-et" x="232" y="68" data-xm="232" data-ym="68">Secundario</text>
  <text class="esq-fn-et" x="372" y="110" data-xm="360" data-ym="108">Primario</text>
  <text class="esq-fn-et" x="374" y="170" data-xm="374" data-ym="170">Tambor</text>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="80">Marcha</text><text class="esq-fn-et esq-claro" id="fn14-m" x="700" y="80">neutro</text>
    <text class="esq-fn-et esq-claro" x="504" y="124">Luz N</text><circle id="fn14-luz" cx="712" cy="117" r="12" fill="#3fbf6a" stroke="#23282b" stroke-width="2"/>
    <text class="esq-fn-et esq-claro" x="504" y="168">Tope</text><text class="esq-fn-et esq-claro" id="fn14-tope" x="700" y="168">firme</text>
    <text class="esq-fn-et" x="504" y="230" id="fn14-n1">El tambor está en neutro:</text><text class="esq-fn-et" x="504" y="262" id="fn14-n2">ningún engranaje trabado.</text>
    <text class="esq-fn-et" x="504" y="320" id="fn14-n3">Cada pisada del pedal: un paso.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const k=s.k||0, fs=s.fs!=null?s.fs:PS[k], fp=PP[k];
  $("fn14-tam").setAttribute("transform",`translate(0 ${-PASO*k})`);
  $("fn14-hS").setAttribute("transform",`translate(${DX*fs} 0)`);
  $("fn14-hP").setAttribute("transform",`translate(${DX*fp} 0)`);
  for(let j=0;j<5;j++){const t=$("fn14-e"+j);if(t)t.style.display=(j===k||j===k+1)?"":"none";}
  $("fn14-m").textContent=s.m||"neutro";
  $("fn14-luz").setAttribute("fill",k===0?"#3fbf6a":"#2b3135");
  $("fn14-tope").textContent=s.tope||"firme";
  $("fn14-n1").textContent=s.n1||""; $("fn14-n2").textContent=s.n2||"";
}
return {defs:DEFS,arteCtx,arteTambor,arteSegmento,arteTope,arteNeutro,arteBarra,arteHorq11,arteHorq12,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
