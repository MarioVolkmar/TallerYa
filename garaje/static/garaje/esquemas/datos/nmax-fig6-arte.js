/* Arte de la lámina 6 de la NMAX 155 (radiador, ventilador, termostato y mangueras): dibujos propios de TallerYa.
   Vista desde el lado derecho de la moto: adelante la tapa del radiador con rejilla, detrás el radiador de frente,
   detrás la carcasa del ventilador y, adentro, el ventilador. Abajo a la izquierda el termostato en la salida de la
   culata y las mangueras que van al radiador y a la bomba de agua. Tornillería, cauchos, collares, o-rings,
   abrazaderas, amortiguadores y mangueras salen de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig6"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const AT=[0.5,-0.32];
function extruir(d,t,pasos,fill){pasos=Math.max(pasos,Math.round(t/4));let r=`<path d="${d}" transform="translate(${f(AT[0]*t)} ${f(AT[1]*t)})" fill="${fill}" stroke="#23282b" stroke-width="1.2"/>`;for(let i=pasos-1;i>=1;i--)r+=`<path d="${d}" transform="translate(${f(AT[0]*t*i/pasos)} ${f(AT[1]*t*i/pasos)})" fill="${fill}"/>`;return r}
const circ=(x,y,r)=>`M${f(x+r)} ${f(y)} A${r} ${r} 0 1 0 ${f(x-r)} ${f(y)} A${r} ${r} 0 1 0 ${f(x+r)} ${f(y)} Z`;
const rr=(x0,y0,x1,y1,r)=>`M${x0+r} ${y0} L${x1-r} ${y0} Q${x1} ${y0} ${x1} ${y0+r} L${x1} ${y1-r} Q${x1} ${y1} ${x1-r} ${y1} L${x0+r} ${y1} Q${x0} ${y1} ${x0} ${y1-r} L${x0} ${y0+r} Q${x0} ${y0} ${x0+r} ${y0} Z`;

const DEFS=`
<linearGradient id="r6Alum" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e6e8"/><stop offset=".45" stop-color="#a7afb4"/><stop offset=".75" stop-color="#c6ccd0"/><stop offset="1" stop-color="#626a6f"/></linearGradient>
<linearGradient id="r6AlumOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#40474b"/></linearGradient>
<linearGradient id="r6Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9ecee"/><stop offset=".5" stop-color="#9aa2a7"/><stop offset="1" stop-color="#5a6166"/></linearGradient>
<linearGradient id="r6Plast" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5b6268"/><stop offset=".5" stop-color="#33383d"/><stop offset="1" stop-color="#191c1f"/></linearGradient>
<linearGradient id="r6Panal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3d4549"/><stop offset=".5" stop-color="#6f787d"/><stop offset="1" stop-color="#3d4549"/></linearGradient>
<pattern id="r6Aletas" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#4a5358"/><path d="M0 3 L6 3" stroke="#7d878c" stroke-width="1.4"/><path d="M3 0 L3 6" stroke="#2c3236" stroke-width=".8"/></pattern>
<filter id="r6Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

/* ---------- contexto: culata con la salida de agua (fig. 1) y bomba de agua (fig. 5) ---------- */
function arteCtx(){
  return `<g opacity=".5" pointer-events="none">
    <path d="M90 470 L250 470 L250 640 L90 640 Z" fill="#1d2326" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>
    <circle cx="590" cy="618" r="40" fill="#1d2326" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>
  </g>
  <text class="esq-ctx-et" x="96" y="662" fill="#8d979d" font-size="17">Culata (fig. 1)</text>
  <text class="esq-ctx-et" x="548" y="680" fill="#8d979d" font-size="17">Bomba de agua (fig. 5)</text>`;
}
/* ---------- carcasa del ventilador (21): plástico negro con la boca redonda y las orejas de sus tornillos ---------- */
function arteCarcasa(){
  const P=rr(360,150,670,470,26)+circ(530,318,112);
  return `<g filter="url(#r6Sombra)">${extruir(P,30,6,"#202528")}
    <path d="${P}" fill="url(#r6Plast)" fill-rule="evenodd" stroke="#8d979d" stroke-width="1.4"/>
    <circle cx="530" cy="318" r="118" fill="none" stroke="#6f787d" stroke-width="2"/>
    ${[[650,176],[650,444],[380,170],[380,450],[668,310]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="10" fill="#2a3034" stroke="#8d979d"/>`).join("")}
    <path d="M372 160 L660 160" stroke="#fff" stroke-opacity=".25" stroke-width="2"/></g>`;
}
/* ---------- ventilador (27): aspas de plástico alrededor del cubo con tres tornillos (va dentro de la carcasa) ---------- */
function arteVentilador(){
  const c=[530,318];let as="";for(let i=0;i<9;i++){const a=i/9*360;as+=`<path d="M0 -26 Q30 -60 18 -98 L-6 -98 Q4 -62 -14 -26 Z" transform="translate(${c[0]} ${c[1]}) rotate(${a})" fill="url(#r6Plast)" stroke="#8d979d" stroke-width="1"/>`}
  return `<g class="esq-oculto-arm" filter="url(#r6Sombra)"><circle cx="${c[0]}" cy="${c[1]}" r="100" fill="none" stroke="#3a4247" stroke-width="5"/>${as}
    <circle cx="${c[0]}" cy="${c[1]}" r="30" fill="url(#r6Plast)" stroke="#8d979d"/></g>`;
}
/* ---------- radiador (4): panal de aletas entre dos tanques, cuello de llenado arriba, entrada arriba y salida abajo ---------- */
function arteRadiador(){
  const P=rr(318,170,610,470,10);
  return `<g filter="url(#r6Sombra)">${extruir(P,24,6,"#3a4247")}
    <path d="${P}" fill="url(#r6AlumOsc)" stroke="#23282b" stroke-width="1.4"/>
    <rect x="348" y="182" width="232" height="276" fill="url(#r6Aletas)" stroke="#2c3236"/>
    <rect x="318" y="170" width="30" height="300" rx="8" fill="url(#r6Alum)" stroke="#23282b"/>
    <rect x="580" y="170" width="30" height="300" rx="8" fill="url(#r6Alum)" stroke="#23282b"/>
    <rect x="300" y="196" width="22" height="16" rx="4" fill="url(#r6Alum)" stroke="#23282b"/>
    <rect x="300" y="440" width="22" height="16" rx="4" fill="url(#r6Alum)" stroke="#23282b"/>
    <rect x="582" y="140" width="26" height="34" rx="4" fill="url(#r6Alum)" stroke="#23282b"/>
    ${[[312,178],[616,178],[312,462],[616,462]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="11" fill="url(#r6Alum)" stroke="#23282b"/>`).join("")}
    <path d="M352 186 L576 186" stroke="#fff" stroke-opacity=".35" stroke-width="2"/></g>`;
}
/* ---------- tapa del radiador (5): tapón de presión con su resorte, en el cuello de llenado ---------- */
function arteTapon(){
  const [x,y]=[595,132];
  return `<g filter="url(#r6Sombra)"><path d="M${x-22} ${y} L${x+22} ${y} L${x+18} ${y+12} L${x-18} ${y+12} Z" fill="url(#r6Acero)" stroke="#23282b"/>
    <rect x="${x-24}" y="${y-12}" width="48" height="12" rx="4" fill="url(#r6Acero)" stroke="#23282b"/>
    ${[-16,-8,0,8,16].map(d=>`<line x1="${x+d}" y1="${y-11}" x2="${x+d}" y2="${y-1}" stroke="#5a6166" stroke-width="1.4"/>`).join("")}</g>`;
}
/* ---------- tapa de rejilla (25): plástico con persianas que tapa el radiador por fuera ---------- */
function arteRejilla(){
  const P="M290 160 Q300 140 330 142 L470 150 Q492 152 494 176 L500 430 Q500 456 476 458 L330 462 Q296 462 292 436 Z";
  let lam="";for(let y=180;y<=430;y+=26)lam+=`<path d="M318 ${y} L474 ${y+4}" stroke="#14181a" stroke-width="9" stroke-linecap="round"/><path d="M318 ${y-4} L474 ${y}" stroke="#7d868b" stroke-width="2" stroke-linecap="round"/>`;
  return `<g filter="url(#r6Sombra)">${extruir(P,16,4,"#1f2427")}
    <path d="${P}" fill="url(#r6Plast)" stroke="#a7afb4" stroke-width="1.6"/>${lam}
    <path d="M300 168 Q306 152 330 152 L466 158" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2"/></g>`;
}
/* ---------- termostato (1): carcasa con la entrada de la culata, boca de arriba (al radiador), de lado (retorno) y de abajo (a la bomba); la vuelta corta va por dentro ---------- */
function arteTermostato(){
  const [x,y]=[210,556];
  return `<g filter="url(#r6Sombra)">
    <path d="M${x-40} ${y-22} L${x+30} ${y-22} Q${x+44} ${y-22} ${x+44} ${y-8} L${x+44} ${y+22} L${x-40} ${y+22} Z" fill="url(#r6Alum)" stroke="#23282b" stroke-width="1.3"/>
    <rect x="${x+8}" y="${y-48}" width="22" height="28" rx="5" fill="url(#r6Alum)" stroke="#23282b"/>
    <rect x="${x-34}" y="${y+20}" width="20" height="24" rx="5" fill="url(#r6Alum)" stroke="#23282b"/>
    <rect x="${x+42}" y="${y-10}" width="20" height="20" rx="5" fill="url(#r6Alum)" stroke="#23282b"/>
    <path d="M${x-52} ${y-28} L${x-40} ${y-28} L${x-40} ${y+28} L${x-52} ${y+28} Z" fill="url(#r6AlumOsc)" stroke="#23282b"/>
    <circle cx="${x}" cy="${y}" r="12" fill="#2a3034" stroke="#9aa2a7"/>
    <path d="M${x-34} ${y-18} L${x+28} ${y-18}" stroke="#fff" stroke-opacity=".5" stroke-width="2"/></g>`;
}

/* ================= «Cómo funciona»: el circuito del refrigerante ================= */
const C_MOTOR="M60 120 L200 120 L200 280 L60 280 Z";
const R_IDA="M200 150 L250 150 L250 90 L330 90";      // termostato → radiador (manguera 2)
const R_VUELTA="M330 262 L240 262 L240 172 L214 172"; // radiador abajo → termostato (manguera de retorno)
const R_BOMBA="M202 180 L202 300 L130 300 L130 302";  // termostato abajo → bomba (manguera de la bomba)
const R_PASO="M196 140 Q186 158 198 176";              // vuelta corta por dentro de la carcasa (termostato cerrado)
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">El circuito del refrigerante: la bomba lo mueve por el motor; con el motor frío el termostato lo deja dar la vuelta corta por dentro de su carcasa hacia la bomba y, caliente, lo manda al radiador, donde el aire y el ventilador lo enfrían, y vuelve por el termostato a la bomba; a la derecha, la temperatura, el termostato, el ventilador y la presión de la tapa</title>
  <style>@keyframes esq6fl{to{stroke-dashoffset:-28}} .esq-fn6-fl{stroke-dasharray:8 6;animation:esq6fl 1s linear infinite} @keyframes esq6gi{to{transform:rotate(360deg)}} @media(prefers-reduced-motion:reduce){.esq-fn6-fl,#fn6-fan{animation:none!important}}</style>
  <text class="esq-fn-et esq-claro" x="14" y="30">El circuito, de lado</text>
  <path d="${C_MOTOR}" fill="#2a3135" stroke="#6f787d" stroke-width="2"/>
  <text class="esq-fn-et" x="80" y="200">Motor</text>
  <rect x="330" y="70" width="110" height="210" rx="8" fill="url(#fn6Al)" stroke="#6f787d" stroke-width="2"/>
  <rect x="344" y="84" width="82" height="182" fill="#4a5358"/>
  ${Array.from({length:15},(_,i)=>`<line x1="344" y1="${90+i*12}" x2="426" y2="${90+i*12}" stroke="#7d878c" stroke-width="1.4"/>`).join("")}
  <text class="esq-fn-et" x="340" y="306" data-xm="330" data-ym="298">Radiador</text>
  <rect x="404" y="50" width="30" height="20" rx="4" fill="#c9ced1" stroke="#40474c"/>
  <text class="esq-fn-et" x="300" y="44" data-xm="280">Tapa</text>
  <path d="${R_IDA}" fill="none" stroke="#2b3135" stroke-width="12"/><path d="${R_VUELTA}" fill="none" stroke="#2b3135" stroke-width="12"/><path d="${R_BOMBA}" fill="none" stroke="#2b3135" stroke-width="12"/>
  <path id="fn6-ida" class="esq-fn6-fl" d="${R_IDA}" fill="none" stroke="#e0703a" stroke-width="6" style="transition:opacity .5s" opacity="0"/>
  <path id="fn6-vuelta" class="esq-fn6-fl" d="${R_VUELTA}" fill="none" stroke="#4aa3d8" stroke-width="6" style="transition:opacity .5s" opacity="0"/>
  <path id="fn6-bomba" class="esq-fn6-fl" d="${R_BOMBA}" fill="none" stroke="#e0a03a" stroke-width="6" style="transition:stroke .5s"/>
  <g id="fn6-termo"><rect x="190" y="136" width="24" height="44" rx="5" fill="#a7afb4" stroke="#2a3034"/><rect id="fn6-valv" x="196" y="146" width="12" height="8" fill="#e0703a" style="transition:transform .6s"/><path id="fn6-paso" class="esq-fn6-fl" d="${R_PASO}" fill="none" stroke="#e0a03a" stroke-width="4" style="transition:opacity .5s" opacity="1"/></g>
  <text class="esq-fn-et" x="214" y="118" data-xm="150" data-ym="112">Termostato</text>
  <circle cx="130" cy="288" r="14" fill="#7d868b" stroke="#2a3034"/><text class="esq-fn-et" x="70" y="268" data-xm="66" data-ym="270">Bomba</text>
  <g id="fn6-fan" style="transform-origin:290px 215px"><circle cx="290" cy="215" r="7" fill="#6f787d"/>${[0,90,180,270].map(a=>`<path d="M290 215 Q300 197 290 182 L285 183 Q291 199 290 215 Z" transform="rotate(${a} 290 215)" fill="#8d979d"/>`).join("")}</g>
  <text class="esq-fn-et" x="222" y="170" data-xm="220" data-ym="166">Ventilador</text>
  <path id="fn6-aire" class="esq-fn6-fl" d="M484 140 L444 140 M484 200 L444 200 M484 260 L444 260" stroke="#cdeeff" stroke-width="3" opacity="0" style="transition:opacity .5s"/>
  <defs><linearGradient id="fn6Al" x1="0" x2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#5a6166"/></linearGradient></defs>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="70">Temperatura</text>
    <g>${Array.from({length:8},(_,i)=>`<rect class="esq-fn6-seg" x="${504+i*44}" y="84" width="38" height="22" rx="3" fill="#2b3135"/>`).join("")}</g>
    <text class="esq-fn-et esq-claro" id="fn6-tt" x="504" y="136">Frío</text>
    <text class="esq-fn-et esq-claro" x="504" y="186">Termostato</text><text class="esq-fn-et esq-claro" id="fn6-tv" x="700" y="186">cerrado</text>
    <text class="esq-fn-et esq-claro" x="504" y="230">Ventilador</text><text class="esq-fn-et esq-claro" id="fn6-tf" x="700" y="230">quieto</text>
    <text class="esq-fn-et esq-claro" x="504" y="274">Presión en la tapa</text><text class="esq-fn-et esq-claro" id="fn6-tp" x="760" y="274">baja</text>
    <rect x="504" y="290" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn6-bp" x="504" y="290" width="40" height="12" rx="6" fill="#e0703a" style="transition:width .6s"/>
    <text class="esq-fn-et" x="504" y="350">Nunca abras la tapa</text><text class="esq-fn-et" x="504" y="380">con el motor caliente.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const t=s.temp||0, n=Math.round(t*8);
  document.querySelectorAll("#fn .esq-fn6-seg").forEach((r,i)=>r.setAttribute("fill",i<n?(i>5?"#e0473a":i>2?"#e0a03a":"#4aa3d8"):"#2b3135"));
  $("fn6-tt").textContent=t<.35?"Frío":t<.8?"Caliente, normal":"Muy caliente";
  $("fn6-ida").style.opacity=s.termo?1:0;$("fn6-vuelta").style.opacity=s.termo?1:0;$("fn6-paso").style.opacity=s.termo?0:1;$("fn6-bomba").setAttribute("stroke",s.termo?"#4aa3d8":"#e0a03a");
  $("fn6-valv").style.transform=s.termo?"translateY(22px)":"none";$("fn6-tv").textContent=s.termo?"abierto":"cerrado";
  $("fn6-fan").style.animation=s.fan&&!matchMedia("(prefers-reduced-motion:reduce)").matches?"esq6gi .5s linear infinite":"none";$("fn6-tf").textContent=s.fan?"gira con el motor":"quieto";
  $("fn6-aire").style.opacity=s.fan?1:0;
  $("fn6-bp").setAttribute("width",s.presion?300:40);$("fn6-tp").textContent=s.presion?"alta":"baja";
}
return {defs:DEFS,arteCtx,arteCarcasa,arteVentilador,arteRadiador,arteTapon,arteRejilla,arteTermostato,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
