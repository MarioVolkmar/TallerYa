/* Arte de la lámina 13 de la NMAX 155 (transmisión final): dibujos propios de TallerYa.
   Vista desde el lado izquierdo con la tapa de la caja quitada: los ejes miran al lector y los engranajes se ven de
   frente. Adelante (izquierda) el eje de entrada con su piñón de 16 dientes, que recibe el giro del embrague (fig. 12);
   en el medio el eje intermedio de 56 y 12 dientes; atrás (derecha) el engranaje de 35 dientes en el eje de la rueda
   (fig. 23). Rodamientos, retenes y seguro salen de piezas-comunes.js. Dientes a escala (1,9 unidades por diente). */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig13"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const AT=[0.5,-0.32];
function extruir(d,t,pasos,fill){pasos=Math.max(pasos,Math.round(t/4));let r=`<path d="${d}" transform="translate(${f(AT[0]*t)} ${f(AT[1]*t)})" fill="${fill}" stroke="#23282b" stroke-width="1.2"/>`;for(let i=pasos-1;i>=1;i--)r+=`<path d="${d}" transform="translate(${f(AT[0]*t*i/pasos)} ${f(AT[1]*t*i/pasos)})" fill="${fill}"/>`;return r}
const circ=(x,y,r)=>`M${f(x+r)} ${f(y)} A${r} ${r} 0 1 0 ${f(x-r)} ${f(y)} A${r} ${r} 0 1 0 ${f(x+r)} ${f(y)} Z`;
/* engranaje recto: z dientes, radio primitivo r, altura del diente h */
function dientes(cx,cy,z,r,h){h=h||Math.max(3,r*0.12);let d="";const ro=r+h/2,ri=r-h/2;
  for(let i=0;i<z;i++){const a=i/z*2*Math.PI,s=Math.PI/z;
    const p=[[ri,a-s*0.95],[ro,a-s*0.45],[ro,a+s*0.45],[ri,a+s*0.95]].map(([rr,t])=>`${f(cx+rr*Math.cos(t))} ${f(cy+rr*Math.sin(t))}`);
    d+=(i?"L":"M")+p.join(" L");}
  return d+" Z";}
const C9=[260,420], C1=[370,340], C3=[450,300];

const DEFS=`
<linearGradient id="r13Acero" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef1f2"/><stop offset=".45" stop-color="#a3abb0"/><stop offset=".75" stop-color="#c9cfd2"/><stop offset="1" stop-color="#5d656a"/></linearGradient>
<linearGradient id="r13AceroOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9aa2a7"/><stop offset="1" stop-color="#3d4448"/></linearGradient>
<linearGradient id="r13Plast" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5b6268"/><stop offset=".5" stop-color="#33383d"/><stop offset="1" stop-color="#191c1f"/></linearGradient>
<filter id="r13Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;
function rueda(c,z,r,t,extra){
  const D=dientes(c[0],c[1],z,r);
  return `${extruir(D,t,4,"#4d555a")}<path d="${D}" fill="url(#r13Acero)" stroke="#23282b" stroke-width="1.1"/>
    <circle cx="${c[0]}" cy="${c[1]}" r="${f(r*0.78)}" fill="none" stroke="#6f787d" stroke-width="1.4"/>${extra||""}`;
}
/* ---------- contexto: caja de la transmisión (mitad del cárter) con la tapa quitada ---------- */
function arteCtx(){
  return `<g opacity=".5" pointer-events="none">
    <path d="M170 470 Q140 440 150 380 L210 250 Q240 200 300 200 L520 210 Q560 214 566 260 L560 360 Q550 420 480 460 L320 500 Q220 510 170 470 Z" fill="#1d2326" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>
  </g>
  <text class="esq-ctx-et" x="430" y="512" fill="#8d979d" font-size="17">Caja (tapa quitada)</text>`;
}
/* ---------- eje intermedio (1): engranaje de 56 dientes con el piñón de 12 adelante ---------- */
function arteIntermedio(){
  return `<g filter="url(#r13Sombra)">${rueda(C1,56,106,14,
    `${[0,1,2,3,4,5].map(i=>{const a=i/6*2*Math.PI;return `<circle cx="${f(C1[0]+62*Math.cos(a))}" cy="${f(C1[1]+62*Math.sin(a))}" r="9" fill="#3d4448" stroke="#23282b"/>`}).join("")}`)}
    ${rueda(C1,12,23,10,`<circle cx="${C1[0]}" cy="${C1[1]}" r="8" fill="url(#r13AceroOsc)" stroke="#23282b"/>`)}</g>`;
}
/* ---------- engranaje de la rueda (4): 35 dientes con estrías al centro ---------- */
function arteEngranaje(){
  return `<g filter="url(#r13Sombra)">${rueda(C3,35,66,12,
    `<circle cx="${C3[0]}" cy="${C3[1]}" r="20" fill="#2a3034" stroke="#9aa2a7"/>${[0,1,2,3,4,5,6,7].map(i=>`<line x1="${C3[0]}" y1="${C3[1]-20}" x2="${C3[0]}" y2="${C3[1]-15}" transform="rotate(${i*45} ${C3[0]} ${C3[1]})" stroke="#9aa2a7" stroke-width="2"/>`).join("")}`)}</g>`;
}
/* ---------- eje de entrada con piñón (9): piñón de 16 dientes tallado en el eje ---------- */
function arteEntrada(){
  return `<g filter="url(#r13Sombra)">${rueda(C9,16,30,22,`<circle cx="${C9[0]}" cy="${C9[1]}" r="11" fill="url(#r13AceroOsc)" stroke="#23282b"/><circle cx="${C9[0]}" cy="${C9[1]}" r="4" fill="#23282b"/>`)}</g>`;
}
/* ---------- eje de la rueda (3): punta con estrías hacia el lector; el eje largo se va hacia la rueda ---------- */
function arteEjeRueda(){
  const [x,y]=C3, E=`M${x-12} ${y} L${x+98} ${y-70} L${x+110} ${y-52} L${x} ${y+18} Z`;
  return `<g filter="url(#r13Sombra)"><path d="${E}" fill="url(#r13AceroOsc)" stroke="#23282b"/>
    ${[0,1,2,3,4].map(i=>`<line x1="${f(x+70+i*6)}" y1="${f(y-50-i*3.8)}" x2="${f(x+78+i*6)}" y2="${f(y-38-i*3.8)}" stroke="#23282b" stroke-width="1.2"/>`).join("")}
    <circle cx="${x}" cy="${y}" r="14" fill="url(#r13Acero)" stroke="#23282b"/>
    ${[0,1,2,3,4,5,6,7].map(i=>`<line x1="${x}" y1="${y-14}" x2="${x}" y2="${y-9}" transform="rotate(${i*45} ${x} ${y})" stroke="#4d555a" stroke-width="1.6"/>`).join("")}</g>`;
}

/* ================= «Cómo funciona»: dos reducciones ================= */
const G9=[110,196], G1=[210,138], G3=[278,170];
function fnRueda(id,c,z,r,col){return `<g id="${id}" style="transform-origin:${c[0]}px ${c[1]}px"><path d="${dientes(c[0],c[1],z,r)}" fill="${col}" stroke="#23282b" stroke-width="1"/><circle cx="${c[0]}" cy="${c[1]}" r="${f(r*0.3)}" fill="#2a3034"/><line x1="${c[0]}" y1="${c[1]}" x2="${c[0]}" y2="${f(c[1]-r*0.75)}" stroke="#e0703a" stroke-width="3"/></g>`;}
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Las dos reducciones de la transmisión final: el piñón de 16 dientes del eje de entrada mueve el engranaje de 56 del eje intermedio, y su piñón de 12 mueve el engranaje de 35 del eje de la rueda; a la derecha, las rpm de cada eje, la relación y la velocidad aproximada</title>
  <style>@keyframes esq13g{to{transform:rotate(360deg)}} @keyframes esq13gi{to{transform:rotate(-360deg)}} @media(prefers-reduced-motion:reduce){#fn13-e,#fn13-i,#fn13-ip,#fn13-r{animation:none!important}}</style>
  <text class="esq-fn-et esq-claro" x="14" y="30">Los engranajes, de frente</text>
  ${fnRueda("fn13-i",G1,56,86,"#7d878c")}
  ${fnRueda("fn13-r",G3,35,54,"#a7afb4")}
  ${fnRueda("fn13-ip",G1,12,18,"#c6ccd0")}
  ${fnRueda("fn13-e",G9,16,24,"#c6ccd0")}
  <circle id="fn13-m1" cx="${G9[0]+24}" cy="${G9[1]-14}" r="12" fill="none" stroke="#e0a03a" stroke-width="3" opacity="0" style="transition:opacity .4s"/>
  <circle id="fn13-m2" cx="${G1[0]+18}" cy="${G1[1]+6}" r="12" fill="none" stroke="#e0a03a" stroke-width="3" opacity="0" style="transition:opacity .4s"/>
  <text class="esq-fn-et" x="20" y="262" data-xm="10" data-ym="282">Entrada</text>
  <text class="esq-fn-et" x="150" y="262" data-xm="140" data-ym="282">Intermedio</text>
  <text class="esq-fn-et" x="330" y="250" data-xm="320" data-ym="282">Rueda</text>
  <text class="esq-fn-et" x="20" y="296" data-xm="10" data-ym="236">16</text><text class="esq-fn-et" x="196" y="296" data-xm="160" data-ym="236">56 · 12</text><text class="esq-fn-et" x="340" y="284" data-xm="350" data-ym="236">35</text>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="72">Embrague</text><text class="esq-fn-et esq-claro" id="fn13-te" x="680" y="72">suelto</text>
    <text class="esq-fn-et esq-claro" x="504" y="112">Entrada</text><text class="esq-fn-et esq-claro" id="fn13-re" x="680" y="112">0 rpm</text>
    <text class="esq-fn-et esq-claro" x="504" y="152">Intermedio</text><text class="esq-fn-et esq-claro" id="fn13-ri" x="680" y="152">0 rpm</text>
    <text class="esq-fn-et esq-claro" x="504" y="192">Rueda</text><text class="esq-fn-et esq-claro" id="fn13-rr" x="680" y="192">0 rpm</text>
    <text class="esq-fn-et esq-claro" x="504" y="232">Velocidad</text><text class="esq-fn-et esq-claro" id="fn13-v" x="680" y="232">0 km/h</text>
    <text class="esq-fn-et esq-claro" x="504" y="282">Relación</text><text class="esq-fn-et esq-claro" id="fn13-rel" x="680" y="282">—</text>
    <rect x="504" y="300" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn13-bv" x="504" y="300" width="0" height="12" rx="6" fill="#e0703a" style="transition:width .6s"/>
    <text class="esq-fn-et" x="504" y="356">Aceite de la caja: 0,10 L.</text><text class="esq-fn-et" id="fn13-ta" x="504" y="388">Baña los engranajes.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const e=s.rpm||0, i=e*16/56, r=i*12/35, v=r*1.61*60/1000, red=matchMedia("(prefers-reduced-motion:reduce)").matches;
  const fm=n=>Math.round(n).toLocaleString("es-CO");
  $("fn13-te").textContent=e?"pegado":"suelto";
  $("fn13-re").textContent=e?`${fm(e)} rpm aprox.`:"0 rpm";
  $("fn13-ri").textContent=e?`${fm(i)} rpm`:"0 rpm";
  $("fn13-rr").textContent=e?`${fm(r)} rpm`:"0 rpm";
  $("fn13-v").textContent=e?`${fm(v)} km/h aprox.`:"0 km/h";
  $("fn13-rel").textContent=s.rel||"—";
  $("fn13-bv").setAttribute("width",Math.round(372*Math.min(1,v/110)));
  $("fn13-m1").style.opacity=s.par===1||s.par===3?1:0;$("fn13-m2").style.opacity=s.par===2||s.par===3?1:0;
  const giro=(id,rpm,inv)=>{$(id).style.animation=rpm&&!red?`${inv?"esq13gi":"esq13g"} ${Math.max(.15,60/rpm*8).toFixed(2)}s linear infinite`:"none"};
  giro("fn13-e",e,0);giro("fn13-i",i,1);giro("fn13-ip",i,1);giro("fn13-r",r,0);
  $("fn13-ta").textContent=s.aceite?"Cámbialo cada 12.000 km o 1 año.":"Baña los engranajes.";
}
return {defs:DEFS,arteCtx,arteIntermedio,arteEngranaje,arteEntrada,arteEjeRueda,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
