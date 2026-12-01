/* Arte de la lámina 13 del Crypton FI 115 (transmisión de 4 marchas): dibujos propios de TallerYa.
   Vista de lado con la caja abierta: los dos ejes en horizontal (secundario arriba, primario abajo), cada piñón del
   primario frente a su rueda del secundario. A la izquierda queda el lado del embrague y a la derecha el de la cadena.
   Arandelas, seguros, retén y tornillos salen de piezas-comunes.js con el eje en horizontal. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["crypton-transmision"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const YD=250, YM=390;
const DEFS=`
<linearGradient id="t13Eje" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d656a"/><stop offset=".4" stop-color="#e6eaec"/><stop offset="1" stop-color="#4b5357"/></linearGradient>
<linearGradient id="t13Pin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f787d"/><stop offset=".35" stop-color="#d7dcdf"/><stop offset=".65" stop-color="#aab2b6"/><stop offset="1" stop-color="#4d5559"/></linearGradient>
<linearGradient id="t13Rue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b6468"/><stop offset=".35" stop-color="#b9c0c4"/><stop offset=".65" stop-color="#8e979b"/><stop offset="1" stop-color="#3c4346"/></linearGradient>
<linearGradient id="t13Rod" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7b8489"/><stop offset=".5" stop-color="#c6ccd0"/><stop offset="1" stop-color="#596165"/></linearGradient>
<linearGradient id="t13Bron" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a6a4c"/><stop offset=".5" stop-color="#cdb98f"/><stop offset="1" stop-color="#6a5b40"/></linearGradient>
<filter id="t13Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="3" dy="5" stdDeviation="3.5" flood-color="#000" flood-opacity=".55"/></filter>
`;
/* eje de lado: barra con estrías en los tramos dados */
function eje(x0,x1,y,rs,estrias){
  let e="";estrias.forEach(([a,b])=>{for(let x=a+2;x<b;x+=4)e+=`M${x} ${y-rs+1} v${2*rs-2} `;});
  return `<rect x="${x0}" y="${y-rs}" width="${x1-x0}" height="${2*rs}" rx="3" fill="url(#t13Eje)" stroke="#23282b"/><path d="${e}" stroke="#4b5357" stroke-width="1.1"/>`;
}
/* engranaje de lado: cuerpo con bandas de dientes arriba y abajo; perros = dientes laterales del que se desliza */
function eng(x,y,r,w,fill,perros,cara){
  const h=Math.max(5,r*.1),x0=x-w/2;let d="";
  for(let i=x0+2;i<x0+w;i+=3.4)d+=`M${f(i)} ${f(y-r)} v${f(h)} M${f(i)} ${f(y+r-h)} v${f(h)} `;
  const p=perros?[-1,1].map(s=>[-.6,.22].map(k=>`<rect x="${f(s<0?x0-8:x0+w)}" y="${f(y+k*r)}" width="8" height="${f(r*.38)}" rx="1.5" fill="#e0a53a" stroke="#3a2a0c" stroke-width="1"/>`).join("")).join("")+`<path d="M${f(x-w/2-6)} ${f(y-r-12)} h${w+12} M${f(x-w/2-2)} ${f(y-r-16)} l-6 4 6 4 M${f(x+w/2+2)} ${f(y-r-16)} l6 4 -6 4" stroke="#e0a53a" stroke-width="2.2" fill="none" stroke-linecap="round"/>`:"";
  const hc=cara?[-.6,.22].map(k=>`<rect x="${f(cara<0?x0:x0+w-4)}" y="${f(y+k*r)}" width="4" height="${f(r*.38)}" fill="#1e2427" stroke="#e0a53a" stroke-width="1.4"/>`).join(""):"";
  return `<g filter="url(#t13Sombra)">${p}<rect x="${f(x0)}" y="${f(y-r)}" width="${w}" height="${2*r}" rx="2" fill="${fill}" stroke="#23282b"/>
    <path d="${d}" stroke="#2c3236" stroke-width="1"/><rect x="${f(x0)}" y="${f(y-r)}" width="${w}" height="${f(h)}" fill="#000" fill-opacity=".18"/><rect x="${f(x0)}" y="${f(y+r-h)}" width="${w}" height="${f(h)}" fill="#000" fill-opacity=".18"/>${hc}</g>`;
}
/* rodamiento de bolas de lado: pista exterior, bolas y pista interior */
function rodam(x,y,r,ri,w){
  const rb=(r-ri)*.33,ym=(r+ri)/2;
  return `<g filter="url(#t13Sombra)"><rect x="${x-w/2}" y="${y-r}" width="${w}" height="${2*r}" rx="3" fill="url(#t13Rod)" stroke="#23282b"/>
    <rect x="${x-w/2+2}" y="${f(y-ym-rb-1)}" width="${w-4}" height="${f(2*rb+2)}" fill="#2a3034"/><rect x="${x-w/2+2}" y="${f(y+ym-rb-1)}" width="${w-4}" height="${f(2*rb+2)}" fill="#2a3034"/>
    <circle cx="${x}" cy="${f(y-ym)}" r="${f(rb)}" fill="#d9dee0" stroke="#23282b" stroke-width=".7"/><circle cx="${x}" cy="${f(y+ym)}" r="${f(rb)}" fill="#d9dee0" stroke="#23282b" stroke-width=".7"/></g>`;
}
function arteCtx(){
  return `<g opacity=".5" pointer-events="none">
    <path d="M60 130 L700 130 L740 200 L740 470 L60 470 Z" fill="#1b2124" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>
  </g>
  <text class="esq-ctx-et" x="40" y="500" fill="#8d979d" font-size="16">Lado del embrague</text>
  <text class="esq-ctx-et" x="590" y="500" fill="#8d979d" font-size="16">Lado de la cadena</text>`;
}
const arteEjePrim=()=>`<g filter="url(#t13Sombra)">${eje(30,545,YM,10,[[30,96],[240,520]])}</g>`+eng(200,YM,34,26,"url(#t13Pin)");
const arteEjeTrac=()=>`<g filter="url(#t13Sombra)">${eje(120,690,YD,11,[[126,420],[602,686]])}</g>`+eng(450,YD,85,20,"url(#t13Rue)");
const arteEng3=()=>eng(280,YM,62,22,"url(#t13Pin)",false,1);
const arteEng2=()=>eng(370,YM,55,26,"url(#t13Pin)",true);
const arteEng6=()=>eng(450,YM,45,22,"url(#t13Pin)",false,-1);
const arteEng18=()=>eng(200,YD,96,22,"url(#t13Rue)",false,1);
const arteEng16=()=>eng(280,YD,68,24,"url(#t13Rue)",true);
const arteEng17=()=>eng(370,YD,75,22,"url(#t13Rue)",false,-1);
const arteCoj9=()=>rodam(108,YM,27,10,18);
const arteCoj10=()=>rodam(524,YM,24,10,16);
const arteCoj22=()=>rodam(140,YD,24,11,16);
const arteCoj23=()=>rodam(562,YD,32,11,22);
const artePlaca11=()=>`<g filter="url(#t13Sombra)"><path d="M88 ${YM-44} h7 v88 h-7 Z" fill="#7d868b" stroke="#23282b"/><circle cx="91.5" cy="${YM-30}" r="3" fill="#23282b"/><circle cx="91.5" cy="${YM+30}" r="3" fill="#23282b"/></g>`;
const arteCollar19=()=>`<g filter="url(#t13Sombra)"><rect x="171" y="${YD-17}" width="11" height="34" rx="2" fill="url(#t13Bron)" stroke="#23282b"/></g>`;
const arteCorona25=()=>eng(626,YD,44,9,"url(#t13Pin)");
const arteSoporte26=()=>`<g filter="url(#t13Sombra)"><path d="M638 ${YD-30} h6 v60 h-6 Z" fill="#9aa2a7" stroke="#23282b"/><path d="M638 ${YD-30} l-3 8 v44 l3 8" fill="none" stroke="#23282b"/></g>`;

/* ================= «Cómo funciona»: qué pareja trabaja en cada marcha ================= */
const FY=[130,210], PAR=[{x:70,rp:19,rr:61},{x:170,rp:38,rr:42},{x:262,rp:34,rr:46},{x:352,rp:31,rr:49}];  // 1ª, 4ª, 3ª, 2ª
function fnEng(x,y,r,w,id){return `<g id="${id}">${eng(x,y,r,w,"#59636a").replace('filter="url(#t13Sombra)"','')}</g>`;}
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Cómo trabaja la caja de 4 marchas: los piñones del eje primario están siempre engranados con las ruedas del secundario; en cada marcha una sola pareja queda trabada a su eje y lleva el giro hasta el piñón de la cadena. A la derecha, la marcha, la relación y cuánto gira el secundario</title>
  <text class="esq-fn-et esq-claro" x="14" y="28">Los dos ejes, de lado</text>
  <g transform="translate(20 0)">
    <rect x="0" y="${FY[0]-9}" width="440" height="18" rx="3" fill="#aeb5b9" stroke="#23282b"/>
    <rect x="-10" y="${FY[1]-8}" width="400" height="16" rx="3" fill="#aeb5b9" stroke="#23282b"/>
    <rect x="420" y="${FY[0]-34}" width="10" height="68" fill="#6d767b" stroke="#23282b"/>
    ${PAR.map((p,i)=>fnEng(p.x,FY[1],p.rp,26,"fnP"+i)+fnEng(p.x,FY[0],p.rr,26,"fnR"+i)).join("")}
    <path id="fn13-flujo" d="" fill="none" stroke="#e0703a" stroke-width="6" stroke-linejoin="round" stroke-dasharray="10 6" opacity="0" style="transition:opacity .4s"/>
    <g id="fn13-perro" opacity="0" style="transition:opacity .4s"><circle id="fn13-perroC" cx="0" cy="0" r="12" fill="none" stroke="#d9534f" stroke-width="4"/></g>
  </g>
  <text class="esq-fn-et" x="24" y="50" data-xm="20" data-ym="50">Secundario</text>
  <text class="esq-fn-et" x="24" y="262" data-xm="20" data-ym="262">Primario</text>
  <text class="esq-fn-et" x="380" y="80" data-xm="330" data-ym="50">Cadena</text>
  <text class="esq-fn-et" x="70" y="290" data-xm="70" data-ym="290">1ª</text><text class="esq-fn-et" x="172" y="290" data-xm="172" data-ym="290">4ª</text>
  <text class="esq-fn-et" x="262" y="290" data-xm="262" data-ym="290">3ª</text><text class="esq-fn-et" x="352" y="290" data-xm="352" data-ym="290">2ª</text>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="80">Marcha</text><text class="esq-fn-et esq-claro" id="fn13-m" x="700" y="80">neutro</text>
    <text class="esq-fn-et esq-claro" x="504" y="124">Relación</text><text class="esq-fn-et esq-claro" id="fn13-rel" x="700" y="124">—</text>
    <text class="esq-fn-et esq-claro" x="504" y="168">Secundario</text><text class="esq-fn-et esq-claro" id="fn13-sal" x="700" y="168">quieto</text>
    <rect x="504" y="190" width="372" height="12" rx="6" fill="#2b3135"/><rect id="fn13-bar" x="504" y="190" width="0" height="12" rx="6" fill="#e0703a" style="transition:width .6s"/>
    <text class="esq-fn-et" x="504" y="250">Fuerza en la rueda:</text><text class="esq-fn-et" id="fn13-fza" x="504" y="282">ninguna.</text>
    <text class="esq-fn-et" x="504" y="340" id="fn13-nota">Los piñones giran, pero ninguna rueda</text><text class="esq-fn-et" x="504" y="372" id="fn13-nota2">está trabada a su eje.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const i=s.par, on=i!=null&&i>=0;
  for(let k=0;k<4;k++){["fnP","fnR"].forEach(n=>{const g=$(n+k);if(g)g.style.opacity=on&&k!==i?.35:1;});}
  const fl=$("fn13-flujo");
  if(on){const p=PAR[i];fl.setAttribute("d",`M-10 ${FY[1]} H${p.x} V${FY[0]} H425`);fl.style.opacity=1;}else fl.style.opacity=0;
  const pe=$("fn13-perro");if(s.perro!=null){const p=PAR[s.perro];$("fn13-perroC").setAttribute("cx",p.x+16);$("fn13-perroC").setAttribute("cy",FY[0]);pe.style.opacity=1;}else pe.style.opacity=0;
  $("fn13-m").textContent=s.m||"neutro";
  $("fn13-rel").textContent=s.rel||"—";
  $("fn13-sal").textContent=s.sal||"quieto";
  $("fn13-bar").setAttribute("width",Math.round(372*(s.vel||0)));
  $("fn13-fza").textContent=s.fza||"ninguna.";
  $("fn13-nota").textContent=s.n1||""; $("fn13-nota2").textContent=s.n2||"";
}
return {defs:DEFS,arteCtx,arteEjePrim,arteEjeTrac,arteEng3,arteEng2,arteEng6,arteEng18,arteEng16,arteEng17,arteCoj9,arteCoj10,arteCoj22,arteCoj23,
  artePlaca11,arteCollar19,arteCorona25,arteSoporte26,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
