
/* ---------- contexto: barra derecha de la horquilla (fig. 21), detrás de la rueda ---------- */
function arteHorquilla(){
  return `<g opacity=".8"><path d="M527 52 L561 56 L556 262 Q545 276 532 262 Z" fill="#20272b" stroke="#4b555a" stroke-width="1.5"/>
    <path d="M533 60 L545 61 L541 250" stroke="#4b555a" stroke-width="2" fill="none"/>
    <text x="568" y="112" fill="#7c878c" font-size="15" font-family="Barlow, sans-serif">Horquilla (fig. 21)</text></g>`;
}
/* ---------- eje de la rueda (8): la cabeza adelante (lado derecho); la rosca sale atrás, del lado de la caja del velocímetro ---------- */
function arteEje(x,y){
  const [bx,by]=atras(x,y,140), [rx,ry]=atras(x,y,112);
  return `<g filter="url(#ntSombra)"><line x1="${x}" y1="${y}" x2="${f(bx)}" y2="${f(by)}" stroke="url(#ntCromo)" stroke-width="12" stroke-linecap="round"/>
    <line x1="${f(x+N[0]*3)}" y1="${f(y+N[1]*3)}" x2="${f(bx+N[0]*3)}" y2="${f(by+N[1]*3)}" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>
    <line x1="${f(rx)}" y1="${f(ry)}" x2="${f(bx)}" y2="${f(by)}" stroke="url(#ntRosca)" stroke-width="12"/>
    ${cil(x,y,11,6,"url(#ntAcero)","url(#ntLado)",'stroke="#2b3135"')}
    <path d="M${x-6} ${y-3.5} L${x} ${y-7} L${x+6} ${y-3.5} L${x+6} ${y+3.5} L${x} ${y+7} L${x-6} ${y+3.5} Z" fill="#9aa3a8" stroke="#2b3135" stroke-width=".8"/></g>`;
}
/* ---------- caja del velocímetro (11): tambor con la salida del cable hacia abajo y el tope que va contra la barra ---------- */
function arteVelocimetro(x,y){
  return `<g class="esq-oculto-arm" filter="url(#ntSombra)">${cil(x,y,19,14,"url(#ntNegro)","url(#ntLado)",'stroke="#5a6266"')}
    <circle cx="${x}" cy="${y}" r="7" fill="#0d1012" stroke="#5a6266"/>
    <path d="M${x+8} ${y+14} L${x+22} ${y+34} L${x+30} ${y+30} L${x+17} ${y+10} Z" fill="url(#ntNegro)" stroke="#5a6266"/>
    <rect x="${x+21}" y="${y+30}" width="10" height="7" rx="1.5" fill="#9aa3a8" transform="rotate(-35 ${x+26} ${y+33})"/>
    <path d="M${x-6} ${y-19} L${x-3} ${y-27} L${x+5} ${y-27} L${x+6} ${y-19} Z" fill="#3a4246" stroke="#5a6266"/></g>`;
}
const RD="#f08a24", QU="#4aa3d8";
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Corte de la rueda delantera por el eje: el eje, el collar, las pistas de adentro de los rodamientos, el separador y la caja del velocímetro quedan quietos y apretados entre las barras de la horquilla; el cubo, las pistas de afuera, la rueda y el retén giran. A la derecha, la caja del velocímetro mueve el cable y la aguja marca los km/h.</title>
  <style>
    @keyframes esqrdgira{to{transform:rotate(360deg)}}
    @keyframes esqrdflujo{to{stroke-dashoffset:-24}}
    .esq-rd-gira{transform-box:fill-box;transform-origin:center;animation:esqrdgira 2.4s linear infinite}
    .esq-rd-gira2{transform-box:fill-box;transform-origin:center;animation:esqrdgira .8s linear infinite reverse}
    .esq-rd-flujo{stroke-dasharray:10 14;animation:esqrdflujo .7s linear infinite}
    .esq-rd-quieto .esq-rd-gira,.esq-rd-quieto .esq-rd-gira2,.esq-rd-quieto .esq-rd-flujo{animation-play-state:paused}
    #fn .esq-rd-gc{transition:fill .4s,opacity .4s}
    @media(max-width:700px){#rd-der{transform:translate(-470px,440px)}}
    @media(prefers-reduced-motion:reduce){.esq-rd-gira,.esq-rd-gira2,.esq-rd-flujo{animation:none!important}}
  </style>
  <text class="esq-fn-et esq-claro" x="14" y="28">Corte por el eje</text>
  <!-- barras de la horquilla (contexto) -->
  <rect x="40" y="60" width="40" height="190" rx="6" fill="#2a3135" stroke="#4b555a"/>
  <rect x="410" y="60" width="40" height="190" rx="6" fill="#2a3135" stroke="#4b555a"/>
  <!-- rueda: brazos, rin y llanta en corte (giran) -->
  <g id="rd-gira-rueda" class="esq-rd-gc" opacity=".85">
    <rect x="228" y="70" width="34" height="84" fill="#7d868b"/><rect x="228" y="286" width="34" height="84" fill="#7d868b"/>
    <path d="M200 70 L290 70 L298 52 L192 52 Z M200 370 L290 370 L298 388 L192 388 Z" fill="#9aa3a8" stroke="#3a4246"/>
    <path d="M192 52 Q245 2 298 52 Z M192 388 Q245 438 298 388 Z" fill="#1d2123" stroke="#4a4f52"/>
  </g>
  <!-- cubo (gira) -->
  <path id="rd-cubo" class="esq-rd-gc" d="M110 152 L370 152 L370 192 L330 192 L330 248 L370 248 L370 288 L110 288 L110 248 L150 248 L150 192 L110 192 Z" fill="#8a9398" stroke="#2e3538" stroke-width="1.5"/>
  <path id="rd-flujo" class="esq-rd-flujo" d="M118 160 L362 160 M118 280 L362 280" stroke="${RD}" stroke-width="4" fill="none" opacity="0"/>
  <!-- eje y lo que aprieta (quieto) -->
  <rect id="rd-eje" class="esq-rd-gc" x="34" y="213" width="446" height="14" rx="4" fill="#c9cfd2" stroke="#3a4246"/>
  <rect id="rd-collar" class="esq-rd-gc" x="80" y="204" width="30" height="32" fill="#a7aeb2" stroke="#3a4246"/>
  <g id="rd-reten"><path class="esq-rd-gc" id="rd-retenC" d="M110 190 L124 190 L124 204 L116 210 L110 204 Z M110 250 L124 250 L124 236 L116 230 L110 236 Z" fill="#2c3236" stroke="#5a6266"/></g>
  <g id="rd-rodI"><rect class="esq-rd-gc esq-rd-pext" x="124" y="192" width="26" height="8" fill="#6c7479"/><rect class="esq-rd-gc esq-rd-pext" x="124" y="240" width="26" height="8" fill="#6c7479"/>
    <rect class="esq-rd-gc esq-rd-pint" x="124" y="205" width="26" height="8" fill="#b9c0c4"/><rect class="esq-rd-gc esq-rd-pint" x="124" y="227" width="26" height="8" fill="#b9c0c4"/>
    <circle cx="137" cy="202.5" r="4.5" fill="#e3e7e9"/><circle cx="137" cy="237.5" r="4.5" fill="#e3e7e9"/></g>
  <rect id="rd-sep" class="esq-rd-gc" x="150" y="205" width="180" height="8" fill="#9aa3a8" stroke="#3a4246" stroke-width=".8"/>
  <rect class="esq-rd-gc esq-rd-sep2" x="150" y="227" width="180" height="8" fill="#9aa3a8" stroke="#3a4246" stroke-width=".8"/>
  <g id="rd-rodD"><rect class="esq-rd-gc esq-rd-pext" x="330" y="192" width="26" height="8" fill="#6c7479"/><rect class="esq-rd-gc esq-rd-pext" x="330" y="240" width="26" height="8" fill="#6c7479"/>
    <rect class="esq-rd-gc esq-rd-pint" x="330" y="205" width="26" height="8" fill="#b9c0c4"/><rect class="esq-rd-gc esq-rd-pint" x="330" y="227" width="26" height="8" fill="#b9c0c4"/>
    <circle cx="343" cy="202.5" r="4.5" fill="#e3e7e9"/><circle cx="343" cy="237.5" r="4.5" fill="#e3e7e9"/></g>
  <rect id="rd-caja" class="esq-rd-gc" x="370" y="186" width="40" height="68" rx="4" fill="#3a4246" stroke="#7d868b"/>
  <rect id="rd-pest" class="esq-rd-gc" x="356" y="196" width="14" height="10" fill="#7d868b"/>
  <rect x="450" y="206" width="6" height="28" fill="#b9c0c4" stroke="#3a4246"/>
  <path d="M456 204 L476 204 L476 236 L456 236 Z" fill="#9aa3a8" stroke="#3a4246"/>
  <!-- apriete: flechas que empujan hacia el centro -->
  <g id="rd-apriete" opacity="0"><path d="M486 220 L500 220 M486 220 L494 213 M486 220 L494 227" stroke="${QU}" stroke-width="4" fill="none"/>
    <path d="M28 220 L14 220 M28 220 L20 213 M28 220 L20 227" stroke="${QU}" stroke-width="4" fill="none"/></g>
  <!-- agua que el retén ataja -->
  <g id="rd-agua" opacity="0">${[0,1,2].map(i=>`<path d="M${88+i*8} ${168+i*9} q4 7 0 10 q-4 -3 0 -10 Z" fill="#4aa3d8"/>`).join("")}
    <path d="M104 196 L104 244" stroke="${RD}" stroke-width="3" stroke-dasharray="4 4"/></g>
  <text class="esq-fn-et" x="94" y="318">Gira</text><rect x="64" y="304" width="22" height="16" fill="${RD}"/>
  <text class="esq-fn-et" x="94" y="350">Quieto</text><rect x="64" y="336" width="22" height="16" fill="${QU}"/>
  <text class="esq-fn-et" x="300" y="318">Eje</text>
  <text class="esq-fn-et" x="300" y="350">Separador</text>
  <g id="rd-der">
    <rect x="490" y="12" width="400" height="420" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="40">Caja del velocímetro</text>
    <!-- anillo con dos pestañas que gira con el cubo -->
    <g class="esq-rd-gira" id="rd-anillo"><circle cx="590" cy="150" r="58" fill="none" stroke="#7d868b" stroke-width="14"/>
      <rect x="583" y="80" width="14" height="18" fill="${RD}"/><rect x="583" y="202" width="14" height="18" fill="${RD}"/>
      <path d="${dentado(590,150,24,40,47)}" fill="#9aa3a8" stroke="#3a4246" stroke-width=".8"/></g>
    <!-- piñón que mueve el cable -->
    <g class="esq-rd-gira2" id="rd-pinon"><path d="${dentado(668,150,10,15,21)}" fill="#c9cfd2" stroke="#3a4246" stroke-width=".8"/><circle cx="668" cy="150" r="5" fill="#2a3034"/></g>
    <path id="rd-cable" class="esq-rd-flujo" d="M668 172 C668 260 720 300 760 318" stroke="#c9cfd2" stroke-width="5" fill="none"/>
    <circle cx="800" cy="330" r="72" fill="#0f1315" stroke="#5a6266" stroke-width="3"/>
    ${[0,1,2,3,4,5,6].map(i=>{const a=(210-i*40)*Math.PI/180;return `<line x1="${f(800+58*Math.cos(a))}" y1="${f(330-58*Math.sin(a))}" x2="${f(800+66*Math.cos(a))}" y2="${f(330-66*Math.sin(a))}" stroke="#c9cfd2" stroke-width="2"/>`}).join("")}
    <line id="rd-aguja" x1="800" y1="330" x2="800" y2="272" stroke="${RD}" stroke-width="4" stroke-linecap="round" transform="rotate(-120 800 330)"/>
    <circle cx="800" cy="330" r="6" fill="#c9cfd2"/>
    <text class="esq-fn-et esq-claro" id="rd-kmh" x="504" y="300">0 km/h</text>
    <text class="esq-fn-et" x="504" y="338">Cable</text>
    <text class="esq-fn-et" x="504" y="410">Las pestañas giran con el cubo</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const svg=$("rd-aguja")&&$("rd-aguja").ownerSVGElement; if(!svg)return;
  svg.classList.toggle("esq-rd-quieto",!s.vel);
  const on=(id,c,v)=>{const e=$(id);if(e)e.setAttribute("fill",v?c:e.dataset.f||(e.dataset.f=e.getAttribute("fill"),e.getAttribute("fill")))};
  ["rd-eje","rd-collar","rd-caja"].forEach(id=>{const e=$(id);if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",s.quieto?QU:e.dataset.f)});
  svg.querySelectorAll(".esq-rd-pint").forEach(e=>{if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",s.quieto?QU:e.dataset.f)});
  svg.querySelectorAll(".esq-rd-pext").forEach(e=>{if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",s.gira?RD:e.dataset.f)});
  ["rd-sep"].forEach(id=>{const e=$(id);if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",s.sep?QU:e.dataset.f)});
  svg.querySelectorAll(".esq-rd-sep2").forEach(e=>{if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",s.sep?QU:e.dataset.f)});
  ["rd-cubo","rd-pest"].forEach(id=>{const e=$(id);if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",s.gira?"#c98a4a":e.dataset.f)});
  const rc=$("rd-retenC");if(!rc.dataset.f)rc.dataset.f=rc.getAttribute("fill");rc.setAttribute("fill",s.reten?RD:rc.dataset.f);
  $("rd-flujo").style.opacity=s.gira?1:0; $("rd-apriete").style.opacity=s.quieto?1:0; $("rd-agua").style.opacity=s.reten?1:0;
  const v=s.vel||0; $("rd-aguja").setAttribute("transform",`rotate(${f(-120+v*2)} 800 330)`); $("rd-kmh").textContent=v+" km/h";
}
