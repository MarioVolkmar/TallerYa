/* Arte de la lámina 5 de la NMAX 155 (bomba de agua): dibujos propios de TallerYa.
   Vista desde el lado izquierdo, con el eje de la bomba hacia el lector: atrás (arriba a la derecha) la culata y el
   árbol de levas (fig. 4) que la mueve; la caja de la bomba pegada a la culata; adelante la tapa con la boca que viene
   del radiador. El eje con su rotor, el sello, los rodamientos y el seguro van adentro y solo se ven desarmados.
   Tornillería, o-rings, pasadores, rodamientos, sello y seguro salen de piezas-comunes.js. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["nmax-fig5"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const AT=[0.5,-0.32];
function extruir(d,t,pasos,fill){pasos=Math.max(pasos,Math.round(t/4));let r=`<path d="${d}" transform="translate(${f(AT[0]*t)} ${f(AT[1]*t)})" fill="${fill}" stroke="#23282b" stroke-width="1.2"/>`;for(let i=pasos-1;i>=1;i--)r+=`<path d="${d}" transform="translate(${f(AT[0]*t*i/pasos)} ${f(AT[1]*t*i/pasos)})" fill="${fill}"/>`;return r}
const circ=(x,y,r)=>`M${f(x+r)} ${f(y)} A${r} ${r} 0 1 0 ${f(x-r)} ${f(y)} A${r} ${r} 0 1 0 ${f(x+r)} ${f(y)} Z`;
const C=[470,360];

const DEFS=`
<linearGradient id="r5Alum" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e6e8"/><stop offset=".45" stop-color="#a7afb4"/><stop offset=".75" stop-color="#c6ccd0"/><stop offset="1" stop-color="#626a6f"/></linearGradient>
<linearGradient id="r5AlumOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8d969b"/><stop offset="1" stop-color="#3a4145"/></linearGradient>
<linearGradient id="r5Acero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9ecee"/><stop offset=".5" stop-color="#9aa2a7"/><stop offset="1" stop-color="#5a6166"/></linearGradient>
<linearGradient id="r5Plast" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5b6268"/><stop offset=".5" stop-color="#33383d"/><stop offset="1" stop-color="#191c1f"/></linearGradient>
<filter id="r5Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
`;

/* ---------- contexto: culata (fig. 1) detrás de la bomba ---------- */
function arteCtx(){
  return `<g opacity=".5" pointer-events="none">
    <path d="M300 120 L760 120 L760 520 L300 520 Z" transform="translate(40 -26)" fill="#1d2326" stroke="#4b555b" stroke-width="2" stroke-dasharray="7 5"/>
  </g>
  <text class="esq-ctx-et" x="640" y="122" fill="#8d979d" font-size="17">Culata (fig. 1)</text>`;
}
/* ---------- caja de la bomba (4): aluminio fundido pegado a la culata, con orejas para sus tornillos y la salida al cilindro ---------- */
function arteCaja(){
  const P=`M330 260 Q330 228 362 228 L540 228 L560 196 Q572 184 586 196 L604 222 Q624 232 624 262 L624 470 Q624 500 600 506 Q580 512 566 498 L376 498 Q358 512 340 506 Q316 500 316 470 Z`;
  const S=`M352 236 L352 196 Q352 182 366 182 L398 182 Q412 182 412 196 L412 236 Z`;
  return `<g filter="url(#r5Sombra)">${extruir(P,40,8,"#3a4145")}
    <path d="${P}" fill="url(#r5AlumOsc)" stroke="#23282b" stroke-width="1.4"/>
    ${extruir(S,30,6,"#3a4145")}<path d="${S}" fill="url(#r5Alum)" stroke="#23282b"/>
    <ellipse cx="382" cy="190" rx="16" ry="6" fill="#1b2023" stroke="#5a6166"/>
    <circle cx="${C[0]}" cy="${C[1]}" r="118" fill="none" stroke="#5a6166" stroke-width="2"/>
    ${[[574,206],[340,492],[600,492]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="12" fill="url(#r5Alum)" stroke="#23282b"/>`).join("")}
    <path d="M340 240 L540 240" stroke="#fff" stroke-opacity=".3" stroke-width="2"/></g>`;
}
/* ---------- tapa de la bomba (1): plato con tres orejas (una con el tornillo de drenaje) y la boca que viene del radiador ---------- */
function arteTapa(){
  const ear=(x,y)=>circ(x,y,16);
  const P=circ(C[0],C[1],104)+ear(C[0]-98,C[1]-66)+ear(C[0]+98,C[1]-66)+ear(C[0],C[1]-118);
  const A=[[340,492],[600,492]].map(([x,y])=>{const dx=x-C[0],dy=y-C[1],l=Math.hypot(dx,dy),nx=-dy/l*15,ny=dx/l*15;return `M${f(C[0]+nx)} ${f(C[1]+ny)} L${f(x+nx)} ${f(y+ny)} L${f(x-nx)} ${f(y-ny)} L${f(C[0]-nx)} ${f(C[1]-ny)} Z`+circ(x,y,17)}).join("");
  const B=`M${C[0]-20} ${C[1]-14} L${C[0]-128} ${C[1]-66} Q${C[0]-142} ${C[1]-72} ${C[0]-148} ${C[1]-58} L${C[0]-152} ${C[1]-46} Q${C[0]-154} ${C[1]-32} ${C[0]-140} ${C[1]-26} L${C[0]-20} ${C[1]+18} Z`;
  return `<g filter="url(#r5Sombra)">${extruir(A,16,4,"#4a5257")}<path d="${A}" fill="url(#r5Alum)" stroke="#23282b" stroke-width="1.2"/>${extruir(P,16,4,"#4a5257")}
    <path d="${P}" fill="url(#r5Alum)" stroke="#23282b" stroke-width="1.4"/>
    <circle cx="${C[0]}" cy="${C[1]}" r="70" fill="none" stroke="#6f787d" stroke-width="2"/>
    ${extruir(B,12,3,"#5a6166")}<path d="${B}" fill="url(#r5Alum)" stroke="#23282b" stroke-width="1.3"/>
    <ellipse cx="${C[0]-146}" cy="${C[1]-42}" rx="8" ry="16" transform="rotate(25 ${C[0]-146} ${C[1]-42})" fill="#1b2023" stroke="#5a6166"/>
    <circle cx="${C[0]}" cy="${C[1]}" r="26" fill="url(#r5AlumOsc)" stroke="#23282b"/>
    <path d="M${C[0]-80} ${C[1]-62} Q${C[0]} ${C[1]-104} ${C[0]+80} ${C[1]-62}" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2"/></g>`;
}
/* ---------- eje con rotor (5): rotor de aspas curvas de frente y el eje que se mete hacia la culata ---------- */
function arteRotor(){
  const [x,y]=C;let as="";
  for(let i=0;i<6;i++)as+=`<path d="M0 -12 Q14 -26 10 -46 L4 -46 Q6 -28 -6 -12 Z" transform="translate(${x} ${y}) rotate(${i*60})" fill="url(#r5Acero)" stroke="#23282b" stroke-width=".8"/>`;
  const E=`M${x-6} ${y-4} L${x+70} ${y-52} L${x+78} ${y-40} L${x+2} ${y+8} Z`;
  return `<g class="esq-oculto-arm" filter="url(#r5Sombra)">
    <path d="${E}" fill="url(#r5Acero)" stroke="#23282b"/>
    <rect x="${x+66}" y="${y-56}" width="16" height="8" transform="rotate(-32 ${x+74} ${y-52})" fill="#5a6166"/>
    <circle cx="${x}" cy="${y}" r="50" fill="url(#r5Plast)" stroke="#8d979d" stroke-width="1.2"/>${as}
    <circle cx="${x}" cy="${y}" r="11" fill="url(#r5Acero)" stroke="#23282b"/></g>`;
}

/* ================= «Cómo funciona»: corte de la bomba ================= */
const R_IN="M462 160 L370 160";            // del radiador al centro del rotor
const R_OUT="M318 96 L318 40";             // del borde del rotor al cilindro
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Corte de la bomba de agua: la punta del árbol de levas mueve el eje, que gira sobre dos rodamientos; el sello separa el aceite del refrigerante y el rotor lo tira del centro al borde; a la derecha, las rpm del motor y de la bomba, el caudal y el estado del sello</title>
  <style>@keyframes esq5fl{to{stroke-dashoffset:-28}} .esq-fn5-fl{stroke-dasharray:8 6;animation:esq5fl 1s linear infinite} @keyframes esq5gi{to{transform:rotate(360deg)}} @media(prefers-reduced-motion:reduce){.esq-fn5-fl,#fn5-rot{animation:none!important}}</style>
  <text class="esq-fn-et esq-claro" x="14" y="30">La bomba, en corte</text>
  <rect x="20" y="140" width="150" height="40" rx="6" fill="url(#fn5Ac)" stroke="#2a3034"/>
  <rect x="40" y="134" width="20" height="52" rx="3" fill="#6f787d" stroke="#2a3034"/>
  <text class="esq-fn-et" x="20" y="126" data-xm="10" data-ym="120">Árbol de levas</text>
  <path d="M170 60 L290 60 L290 96 L360 96 L360 224 L290 224 L290 260 L170 260 Z" fill="#2a3135" stroke="#6f787d" stroke-width="2"/>
  <rect x="170" y="148" width="190" height="24" fill="url(#fn5Ac)" stroke="#2a3034"/>
  ${[186,226].map(x=>`<g><rect x="${x}" y="116" width="26" height="30" rx="3" fill="#9aa2a7" stroke="#2a3034"/><rect x="${x}" y="174" width="26" height="30" rx="3" fill="#9aa2a7" stroke="#2a3034"/><circle cx="${x+13}" cy="131" r="7" fill="#d5dadd"/><circle cx="${x+13}" cy="189" r="7" fill="#d5dadd"/></g>`).join("")}
  <g id="fn5-sello"><rect x="268" y="124" width="16" height="22" rx="3" fill="#3f8f5a" stroke="#1d3a27"/><rect x="268" y="174" width="16" height="22" rx="3" fill="#3f8f5a" stroke="#1d3a27"/></g>
  <text class="esq-fn-et" x="150" y="290" data-xm="120" data-ym="262">Rodamientos</text>
  <text class="esq-fn-et" x="244" y="110" data-xm="250" data-ym="126">Sello</text>
  <path d="M360 96 L420 96 Q440 96 440 116 L440 144 L462 144 L462 176 L440 176 L440 204 Q440 224 420 224 L360 224 Z" fill="url(#fn5Al)" stroke="#6f787d" stroke-width="2"/>
  ${[0,1,2,3].map(i=>`<rect x="${300+i*14}" y="104" width="8" height="112" rx="2" fill="#c6ccd0" stroke="#2a3034"/>`).join("")}
  <path d="M306 96 L306 40 L330 40 L330 96 Z" fill="#2a3135" stroke="#6f787d" stroke-width="2"/>
  <path d="${R_IN}" fill="none" stroke="#2b3135" stroke-width="12"/><path d="${R_OUT}" fill="none" stroke="#2b3135" stroke-width="12"/>
  <path id="fn5-in" class="esq-fn5-fl" d="${R_IN}" fill="none" stroke="#4aa3d8" stroke-width="6" opacity="0" style="transition:opacity .5s"/>
  <path id="fn5-out" class="esq-fn5-fl" d="${R_OUT}" fill="none" stroke="#e0a03a" stroke-width="6" opacity="0" style="transition:opacity .5s"/>
  <text class="esq-fn-et" x="300" y="290" data-xm="330" data-ym="262">Rotor</text>
  <text class="esq-fn-et" x="340" y="34" data-xm="300" data-ym="40">Al cilindro</text>
  <text class="esq-fn-et" x="380" y="206" data-xm="290" data-ym="214">Del radiador</text>
  <g id="fn5-gota" opacity="0" style="transition:opacity .5s"><path d="M276 262 Q270 276 276 282 Q282 276 276 262 Z" fill="#4aa3d8"/><path d="M276 236 L276 258" stroke="#4aa3d8" stroke-width="3" stroke-dasharray="4 3"/></g>
  <defs><linearGradient id="fn5Al" x1="0" x2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#5a6166"/></linearGradient>
  <linearGradient id="fn5Ac" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9ecee"/><stop offset=".5" stop-color="#9aa2a7"/><stop offset="1" stop-color="#5a6166"/></linearGradient></defs>
  <g id="fnCorte">
    <rect x="490" y="40" width="400" height="390" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="72">Motor</text><text class="esq-fn-et esq-claro" id="fn5-rm" x="640" y="72">0 rpm</text>
    <text class="esq-fn-et esq-claro" x="504" y="110">Bomba</text><text class="esq-fn-et esq-claro" id="fn5-rb" x="640" y="110">0 rpm</text>
    <text class="esq-fn-et esq-claro" x="504" y="152">Caudal</text>
    <rect x="504" y="164" width="230" height="12" rx="6" fill="#2b3135"/><rect id="fn5-bc" x="504" y="164" width="0" height="12" rx="6" fill="#4aa3d8" style="transition:width .6s"/>
    <text class="esq-fn-et esq-claro" x="504" y="214">Sello</text><text class="esq-fn-et esq-claro" id="fn5-ts" x="600" y="214">seco</text>
    <text class="esq-fn-et esq-claro" x="504" y="262">Rotor de frente</text>
    <g id="fn5-rot" style="transform-origin:810px 330px"><circle cx="810" cy="330" r="62" fill="#33383d" stroke="#8d979d"/>${[0,1,2,3,4,5].map(i=>`<path d="M0 -12 Q16 -30 12 -54 L5 -54 Q8 -32 -6 -12 Z" transform="translate(810 330) rotate(${i*60})" fill="#c6ccd0" stroke="#2a3034" stroke-width=".8"/>`).join("")}<circle cx="810" cy="330" r="10" fill="#9aa2a7"/></g>
    <text class="esq-fn-et" x="504" y="320">Gira a la mitad</text><text class="esq-fn-et" x="504" y="350">de las rpm del motor.</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const rpm=s.rpm||0, red=!matchMedia("(prefers-reduced-motion:reduce)").matches;
  $("fn5-rm").textContent=rpm?`${rpm.toLocaleString("es-CO")} rpm aprox.`:"0 rpm";
  $("fn5-rb").textContent=rpm?`${Math.round(rpm/2).toLocaleString("es-CO")} rpm aprox.`:"0 rpm";
  const c=Math.min(1,rpm/7000);
  $("fn5-bc").setAttribute("width",Math.round(230*c));
  $("fn5-in").style.opacity=rpm?1:0;$("fn5-out").style.opacity=rpm?1:0;
  $("fn5-in").style.animationDuration=$("fn5-out").style.animationDuration=rpm>3000?".4s":"1.2s";
  $("fn5-rot").style.animation=rpm&&red?`esq5gi ${rpm>3000?".25s":"1s"} linear infinite`:"none";
  $("fn5-sello").querySelectorAll("rect").forEach(r=>r.setAttribute("fill",s.fuga?"#c0453a":"#3f8f5a"));
  $("fn5-ts").textContent=s.fuga?"pasa: gotea refrigerante":"seco";
  $("fn5-gota").style.opacity=s.fuga?1:0;
}
return {defs:DEFS,arteCtx,arteCaja,arteTapa,arteRotor,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
