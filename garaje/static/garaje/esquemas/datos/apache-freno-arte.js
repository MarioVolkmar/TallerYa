/* Freno delantero Apache RTR 160 4V (fig. 39): une el cáliper (arte de hunk-freno, corrido 33,60) y la bomba (arte de crypton-bomba-freno, s=-1). */
window.ESQ_ARTE=window.ESQ_ARTE||{};
function unirApacheFreno(A,B){const SH="translate(33 60)",w=g=>(...a)=>`<g transform="${SH}">${g(...a)}</g>`;const DEFS=A.defs+B.defs,montar=A.montar;
  const arteBarra=w(A.arteBarra);const arteBota6=w(A.arteBota6);const arteBota7=w(A.arteBota7);const arteCaliper=w(A.arteCaliper);const arteDisco=w(A.arteDisco);const arteGrapa3=w(A.arteGrapa3);const arteGrapaB=w(A.arteGrapaB);const arteLamina=w(A.arteLamina);const arteManguera=w(A.arteManguera);const artePastilla=w(A.artePastilla);const artePiston=w(A.artePiston);const artePurgador=w(A.artePurgador);const arteResorte=w(A.arteResorte);const arteSello=w(A.arteSello);const arteTapaPurga=w(A.arteTapaPurga);const arteTapon=w(A.arteTapon);const arteTapon2=w(A.arteTapon2);const arteSoporte=w(A.arteSoporte);const arteTornillosDisco=w(A.arteTornillosDisco);
  const arteAbrazadera=B.arteAbrazadera;const arteCable19=B.arteCable19;const arteBase46=B.arteBase46;const arteBomba=B.arteBomba;const arteDiafragma=B.arteDiafragma;const arteGrapa37=B.arteGrapa37;const arteGrapa41=B.arteGrapa41;const arteGrapa45=B.arteGrapa45;const arteInterruptor=B.arteInterruptor;const arteKit=B.arteKit;const arteManguera1=B.arteManguera1;const arteManguera2=B.arteManguera2;const arteManguera3=B.arteManguera3;const arteManguera4=B.arteManguera4;const arteManigueta=B.arteManigueta;const arteManubrio=B.arteManubrio;const artePlaca=B.artePlaca;const arteSoporte42=B.arteSoporte42;const arteSoporte44=B.arteSoporte44;const arteSoporte48=B.arteSoporte48;const arteTapa=B.arteTapa;const arteTope=B.arteTope;
  return {defs:DEFS,montar,marcos:{LOC:SH+" "+A.marcos.LOC},arteBarra,arteBota6,arteBota7,arteCaliper,arteDisco,arteGrapa3,arteGrapaB,arteLamina,arteManguera,artePastilla,artePiston,artePurgador,arteResorte,arteSello,arteTapaPurga,arteTapon,arteTapon2,arteSoporte,arteTornillosDisco,arteAbrazadera,arteCable19,arteBase46,arteBomba,arteDiafragma,arteGrapa37,arteGrapa41,arteGrapa45,arteInterruptor,arteKit,arteManguera1,arteManguera2,arteManguera3,arteManguera4,arteManigueta,arteManubrio,artePlaca,arteSoporte42,arteSoporte44,arteSoporte48,arteTapa,arteTope,funciona:A.funciona};}

/* Arte del freno delantero de la Honda CB 125F (fig. F-10, cáliper de dos pistones); parte del de la NMAX fig. 22: dibujos propios de TallerYa.
   Exporta las funciones que nombra datos/apache-freno.json (piezas[].arte y contexto[].arte),
   las definiciones del SVG (defs) y el esquema de «Cómo funciona» con su función aplicar(s,$). */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["_apacheCal"]=(function(){
"use strict";
const C=[407,355], D=[540,390], ROT=15, SX=0.86;
const rc=Math.cos(ROT*Math.PI/180), rs=Math.sin(ROT*Math.PI/180);
const R=(x,y)=>{x*=SX;return [C[0]+x*rc-y*rs, C[1]+x*rs+y*rc]};          // local caliper → pantalla
const LOC=`translate(${C[0]} ${C[1]}) rotate(${ROT}) scale(${SX} 1)`;
const PD=(u,v)=>[D[0]+0.78*u, D[1]-0.16*u+v];              // plano del disco → pantalla
const f=n=>Math.round(n*10)/10;

function hexa(cx,cy,r,rot=0){let p=[];for(let i=0;i<6;i++){const a=(i*60+rot)*Math.PI/180;p.push(f(cx+r*Math.cos(a))+","+f(cy+r*Math.sin(a)))}return p.join(" ")}
function extruir(d,dx,dy,pasos,fill){let s="";for(let k=pasos;k>=1;k--){s+=`<path d="${d}" transform="translate(${f(dx*k/pasos)} ${f(dy*k/pasos)})" fill="${fill}"/>`}return s}
// profundidad hacia atrás (opuesta a la normal que mira al lector), en coordenadas locales del caliper
const ATRAS=[-14,-1];

/* ---------- definiciones (gradientes, texturas, filtros) ---------- */
const DEFS=`
<radialGradient id="gFondo" cx="48%" cy="48%" r="70%"><stop offset="0" stop-color="#232c2f"/><stop offset="1" stop-color="#111517"/></radialGradient>
<linearGradient id="gCara" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6e9eb"/><stop offset=".35" stop-color="#b4bbbf"/><stop offset=".55" stop-color="#d9dde0"/><stop offset="1" stop-color="#8a9297"/></linearGradient>
<linearGradient id="gPista" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1f3f4"/><stop offset=".3" stop-color="#a9b0b5"/><stop offset=".5" stop-color="#e3e6e8"/><stop offset=".75" stop-color="#9aa2a7"/><stop offset="1" stop-color="#c9ced1"/></linearGradient>
<linearGradient id="gCanto" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4b5256"/><stop offset="1" stop-color="#7c8489"/></linearGradient>
<linearGradient id="gCal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d646a"/><stop offset=".45" stop-color="#3a4045"/><stop offset="1" stop-color="#202427"/></linearGradient>
<linearGradient id="gCalLado" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#16191b"/><stop offset="1" stop-color="#2a2f33"/></linearGradient>
<radialGradient id="gDomo" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#7b838a"/><stop offset=".5" stop-color="#454c52"/><stop offset="1" stop-color="#23272a"/></radialGradient>
<linearGradient id="gSop" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a8187"/><stop offset=".5" stop-color="#4f565b"/><stop offset="1" stop-color="#33393d"/></linearGradient>
<linearGradient id="gAcero" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef0f1"/><stop offset=".5" stop-color="#a7aeb2"/><stop offset="1" stop-color="#6c7479"/></linearGradient>
<linearGradient id="gCromoV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6f8f9"/><stop offset=".35" stop-color="#a3abb0"/><stop offset=".55" stop-color="#eef1f2"/><stop offset="1" stop-color="#5d656a"/></linearGradient>
<linearGradient id="gCaucho" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a3a"/><stop offset=".5" stop-color="#1c1c1c"/><stop offset="1" stop-color="#0c0c0c"/></linearGradient>
<linearGradient id="gPlaca" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b9bfc3"/><stop offset="1" stop-color="#5f676c"/></linearGradient>
<linearGradient id="gLamina" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6b7177"/><stop offset="1" stop-color="#30353a"/></linearGradient>
<linearGradient id="gManguera" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0d0d0d"/><stop offset=".45" stop-color="#3c3c3c"/><stop offset="1" stop-color="#0d0d0d"/></linearGradient>
<pattern id="pFric" width="7" height="7" patternUnits="userSpaceOnUse"><rect width="7" height="7" fill="#4e4035"/><circle cx="1.6" cy="2" r=".9" fill="#7a6553"/><circle cx="5" cy="5.2" r=".8" fill="#2c231c"/><circle cx="5.4" cy="1.4" r=".5" fill="#9a8570"/></pattern>
<pattern id="pGrano" width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".6" fill="#fff" opacity=".07"/><circle cx="3.5" cy="3" r=".5" fill="#000" opacity=".18"/></pattern>
<pattern id="pRosca" width="4" height="12" patternUnits="userSpaceOnUse"><rect width="4" height="12" fill="#a7aeb2"/><line x1="0" y1="0" x2="0" y2="12" stroke="#5e666b" stroke-width="1.6"/></pattern>
<filter id="fSombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
<filter id="fSel" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="0" stdDeviation="3.5" flood-color="#f2611d" flood-opacity="1"/><feDropShadow dx="0" dy="0" stdDeviation="9" flood-color="#ff9a3c" flood-opacity=".6"/></filter>
<mask id="mDisco" maskUnits="userSpaceOnUse" x="-230" y="-230" width="460" height="460"><g id="mDiscoCont"></g></mask>
`;

/* ---------- disco (1) ---------- */
// Agujeros (dibujo propio): dos filas de 12 en la pista, 6 ranuras en el porta-disco, 3 agujeros de tornillo.
const R_EXT=200, R_INT=100, R_PISTA=148, R_TOR=115;
function agujerosDisco(color){
  let s="";
  for(let k=0;k<12;k++){const a=(k*30)*Math.PI/180;s+=`<circle cx="${f(165*Math.cos(a))}" cy="${f(165*Math.sin(a))}" r="5.5" fill="${color}"/>`}
  for(let k=0;k<12;k++){const a=(k*30+15)*Math.PI/180;s+=`<circle cx="${f(184*Math.cos(a))}" cy="${f(184*Math.sin(a))}" r="4.8" fill="${color}"/>`}
  for(let k=0;k<6;k++){const g=k*60+30;s+=`<rect x="-14" y="-4.5" width="28" height="9" rx="4.5" fill="${color}" transform="rotate(${g}) translate(0 -128) rotate(90) rotate(-90) translate(0 0)"/>`}
  [90,210,330].forEach(g=>{const a=g*Math.PI/180;s+=`<circle cx="${f(R_TOR*Math.cos(a))}" cy="${f(R_TOR*Math.sin(a))}" r="9" fill="${color}"/>`});
  return s;
}
const montar=()=>{document.getElementById("mDiscoCont").innerHTML=`<circle r="${R_EXT}" fill="#fff"/><circle r="${R_INT}" fill="#000"/>${agujerosDisco("#000")}`};
function arteDisco(){
  // canto: la cara de atrás corrida hacia la izquierda-arriba (opuesto a la normal)
  const anillosMaq=[];for(let r=150;r<=198;r+=4)anillosMaq.push(`<circle r="${r}" fill="none" stroke="#fff" stroke-opacity="${r%8?'.05':'.09'}" stroke-width="1"/>`);
  return `<g transform="translate(${D[0]} ${D[1]}) matrix(0.78,-0.16,0,1,0,0)">
    <g mask="url(#mDisco)" transform="translate(-6.4 -2.8)"><circle r="${R_EXT}" fill="url(#gCanto)"/></g>
    <g mask="url(#mDisco)" transform="translate(-3.2 -1.4)"><circle r="${R_EXT}" fill="#5c6468"/></g>
    <g mask="url(#mDisco)">
      <circle r="${R_EXT}" fill="url(#gCara)"/>
      <path d="M${R_EXT} 0 A${R_EXT} ${R_EXT} 0 1 0 -${R_EXT} 0 A${R_EXT} ${R_EXT} 0 1 0 ${R_EXT} 0 Z M${R_PISTA} 0 A${R_PISTA} ${R_PISTA} 0 1 1 -${R_PISTA} 0 A${R_PISTA} ${R_PISTA} 0 1 1 ${R_PISTA} 0 Z" fill="url(#gPista)" fill-rule="evenodd"/>
      ${anillosMaq.join("")}
      <circle r="${R_PISTA}" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="1.5"/>
      <circle r="${R_INT+1}" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="2"/>
      <path d="M-150 -120 A200 200 0 0 1 60 -190" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="10" stroke-linecap="round"/>
      <text x="0" y="-108" font-family="Archivo" font-size="9" font-weight="700" fill="#5a6166" text-anchor="middle" letter-spacing="1">MIN TH</text>
    </g>
    <circle r="${R_EXT}" fill="none" stroke="#2c3336" stroke-width="1.2"/>
  </g>`;
}
function arteTornillosDisco(){
  let s="";
  [90,210,330].forEach(g=>{const a=g*Math.PI/180;const [x,y]=PD(R_TOR*Math.cos(a),R_TOR*Math.sin(a));
    s+=`<ellipse cx="${f(x-2)}" cy="${f(y-1)}" rx="10.5" ry="12" fill="#3d4447"/>
        <ellipse cx="${f(x)}" cy="${f(y)}" rx="10" ry="11.5" fill="url(#gAcero)" stroke="#3a4144" stroke-width="1"/>
        <polygon points="${hexa(x,y,5.2,0)}" fill="#3b4246" transform="translate(${f(x)} ${f(y)}) scale(.8 1) translate(${f(-x)} ${f(-y)})"/>`;});
  return s;
}

/* ---------- caliper (3) ---------- */
const P_CUERPO="M-36,-84 Q-36,-98 -22,-98 L18,-98 Q34,-98 37,-82 L41,-40 Q45,0 41,40 L37,82 Q34,98 18,98 L-22,98 Q-36,98 -36,84 Z";
const P_PUENTE="M-36,-82 L-50,-78 Q-58,0 -50,78 L-36,82 Z";
const P_OREJAS="M26,-84 A13,13 0 1 1 26,-60 Z M26,62 A13,13 0 1 1 26,86 Z";
function arteCaliper(){
  return `<g transform="${LOC}" filter="url(#fSombra)">
    ${extruir(P_PUENTE,ATRAS[0],ATRAS[1],6,"#15181a")}
    ${extruir(P_CUERPO,ATRAS[0],ATRAS[1],7,"url(#gCalLado)")}
    <circle cx="38" cy="-72" r="13" fill="#2c3135"/><circle cx="38" cy="74" r="13" fill="#2c3135"/>
    <circle cx="38" cy="-72" r="7" fill="#15181a"/><circle cx="38" cy="74" r="7" fill="#15181a"/>
    <path d="${P_PUENTE}" fill="#24292c"/>
    <path d="M-36,-82 L-50,-78" stroke="#6b7379" stroke-width="1.2"/>
    <!-- ventana del puente: se ven los cantos de las dos pastillas y el borde del disco -->
    <path d="M-50,-46 Q-53,0 -50,46 L-39,46 L-39,-46 Z" fill="#0b0d0e" stroke="#4b5256" stroke-width=".8"/>
    <rect x="-49" y="-42" width="3" height="84" rx="1" fill="#5a4636"/><rect x="-42.6" y="-42" width="3" height="84" rx="1" fill="#5a4636"/>
    <rect x="-45.6" y="-44" width="2.6" height="88" fill="#b9c0c4"/>
    <rect x="-26" y="-122" width="32" height="28" rx="8" fill="url(#gCal)"/>
    <path d="${P_CUERPO}" fill="url(#gCal)"/>
    <path d="${P_CUERPO}" fill="url(#pGrano)"/>
    <path d="M4,-36 L4,-94 M4,42 L4,94" stroke="#1b1e21" stroke-width="7" stroke-linecap="round"/>
    <path d="M1,-36 L1,-92 M1,42 L1,92" stroke="#6e767c" stroke-width="1.4" stroke-linecap="round"/>
    <circle cx="4" cy="4" r="36" fill="#1d2023"/>
    <circle cx="4" cy="4" r="34" fill="url(#gDomo)"/>
    <circle cx="4" cy="4" r="24" fill="none" stroke="#1a1d20" stroke-opacity=".6" stroke-width="2"/>
    <path d="M-20,-16 A30,30 0 0 1 14,-26" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="3" stroke-linecap="round"/>
    <path d="M-36,84 L-36,-84 Q-36,-98 -22,-98 L18,-98" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="1.8"/>
    <!-- racor de la manguera (banjo) -->
    <ellipse cx="-10" cy="-124" rx="15" ry="6" fill="#8d959a"/>
    <polygon points="${hexa(-10,-128,9,0)}" fill="url(#gAcero)" stroke="#3a4144"/>
    <circle cx="-10" cy="-128" r="3" fill="#3a4144"/>
    <!-- base del purgador -->
    <rect x="12" y="-106" width="16" height="12" rx="4" fill="#2c3135"/>
  </g>`;
}

/* ---------- soporte del caliper (13) y tornillos (15) ---------- */
// Soporte en C: espina con las dos orejas de los tornillos (15) contra la barra y dos brazos que terminan
// en los pasadores deslizantes salientes (donde van los guardapolvos 6 y 7 y por donde flota el caliper).
const P_SOP="M66,-100 Q106,-96 105,-60 L100,-32 Q93,0 100,32 L105,60 Q106,96 66,100 L36,90 Q24,86 24,73 Q24,61 36,59 L60,57 Q72,54 75,42 L79,0 L75,-42 Q72,-54 60,-57 L36,-59 Q24,-61 24,-73 Q24,-86 36,-90 Z";
function pasadorSop(y){
  return `<rect x="-6" y="${y-6}" width="36" height="12" rx="6" fill="url(#gCromoV)" stroke="#5d656a" stroke-width=".8"/>
    <ellipse cx="-6" cy="${y}" rx="3" ry="6" fill="#c9ced1"/>
    <rect x="22" y="${y-9}" width="6" height="18" rx="2" fill="#3b4246"/>`;
}
function arteSoporte(){
  return `<g transform="${LOC}" filter="url(#fSombra)">
    ${pasadorSop(-73)}${pasadorSop(73)}
    ${extruir(P_SOP,-9,-1,5,"#2a2f33")}
    <path d="${P_SOP}" fill="url(#gSop)"/>
    <path d="${P_SOP}" fill="url(#pGrano)"/>
    <path d="M78,-36 Q86,0 78,36" fill="none" stroke="#2a2f33" stroke-width="5" stroke-linecap="round"/>
    <circle cx="86" cy="-54" r="18" fill="#5b6267" stroke="#2a2f33" stroke-width="1.5"/>
    <circle cx="86" cy="56" r="18" fill="#5b6267" stroke="#2a2f33" stroke-width="1.5"/>
    <circle cx="86" cy="-54" r="9" fill="#1b1f22"/><circle cx="86" cy="56" r="9" fill="#1b1f22"/>
    <circle cx="34" cy="-73" r="9" fill="#454c51" stroke="#2a2f33"/><circle cx="34" cy="73" r="9" fill="#454c51" stroke="#2a2f33"/>
    <path d="M36,-90 L66,-100 Q106,-96 105,-60" fill="none" stroke="#fff" stroke-opacity=".32" stroke-width="1.6"/>
  </g>`;
}
/* ---------- guardapolvos (6 y 7) ---------- */
function fuelle(x,y,r,largo){
  let s=`<rect x="${x-2}" y="${y-r}" width="${largo}" height="${2*r}" rx="${r*0.45}" fill="url(#gCaucho)"/>`;
  for(let i=1;i<4;i++){const xx=x-2+i*largo/4;s+=`<line x1="${f(xx)}" y1="${f(y-r+1)}" x2="${f(xx)}" y2="${f(y+r-1)}" stroke="#4a4a4a" stroke-width="1.6"/>`}
  s+=`<ellipse cx="${x+largo-2}" cy="${y}" rx="${r*0.32}" ry="${r}" fill="#262626" stroke="#4a4a4a"/>`;
  return s;
}
const arteBota6=()=>`<g transform="${LOC}">${fuelle(4,73,12,24)}</g>`;
const arteBota7=()=>`<g transform="${LOC}">${fuelle(4,-73,10,22)}</g>`;

/* ---------- pastillas (9), lámina (14), resorte (11) ---------- */
// Pastilla en proporción ~2:1 (alto:ancho en pantalla; la x local va escalada por SX), esquinas redondeadas,
// oreja con el agujero del pasador (12) arriba y la ranura indicadora de desgaste a lo largo del material.
const P_PLACA_PAST="M-26,-38 Q-26,-45 -19,-45 L-9,-45 L-9,-49 A9,9 0 0 1 9,-49 L9,-45 L19,-45 Q26,-45 26,-38 L26,38 Q26,45 19,45 L-19,45 Q-26,45 -26,38 Z";
const P_FRIC="M-21,-33 Q-21,-39 -15,-39 L15,-39 Q21,-39 21,-33 L21,33 Q21,39 15,39 L-15,39 Q-21,39 -21,33 Z";
function artePastilla(dx,dy,giro){
  return `<g transform="${LOC} translate(${dx} ${dy}) rotate(${giro})" filter="url(#fSombra)">
    <path d="${P_PLACA_PAST}" transform="translate(-4 -1.5)" fill="#3e4549"/>
    <path d="${P_PLACA_PAST}" fill="url(#gPlaca)" stroke="#4b5256" stroke-width="1"/>
    <circle cx="0" cy="-50" r="4.2" fill="#1b1f22"/>
    <path d="${P_FRIC}" fill="url(#pFric)" stroke="#2c231c" stroke-width="1"/>
    <path d="M0,-37 L0,37" stroke="#1d1712" stroke-width="3.2"/>
    <path d="M-21,-33 Q-21,-39 -15,-39 L15,-39" fill="none" stroke="#a89380" stroke-opacity=".7" stroke-width="1"/>
    <path d="M-26,-38 Q-26,-45 -19,-45 L-9,-45" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="1"/>
  </g>`;
}
// Lámina antirruido: misma silueta que la placa de la pastilla, con recubrimiento oscuro y una pestaña de agarre
const arteLamina=()=>`<g transform="${LOC} translate(6 6)">
    <path d="${P_PLACA_PAST}" transform="translate(-3 -1)" fill="#1d2023"/>
    <path d="${P_PLACA_PAST}" fill="url(#gLamina)" stroke="#8a9297" stroke-width="1.1"/>
    <circle cx="0" cy="-50" r="4.2" fill="#14171a"/>
    <path d="M-20,-38 L20,-38 M-20,38 L20,38" stroke="#000" stroke-opacity=".3" stroke-width="1"/>
    <path d="M-26,-10 L-33,-8 L-33,8 L-26,10 Z" fill="#4a5055" stroke="#8a9297"/>
    <path d="M-26,-38 Q-26,-45 -19,-45 L-9,-45" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1"/>
  </g>`;
// Resorte de las pastillas: lámina estampada con ventana central, pestañas dobladas en las puntas y una lengüeta que apoya sobre las pastillas
const arteResorte=()=>`<g transform="${LOC} translate(-4 -84)" filter="url(#fSombra)">
    <path d="M-38,10 L-44,26 L-36,29 L-31,12 Z" fill="#7d858a" stroke="#4b5256" stroke-width=".8"/>
    <path d="M34,4 L40,21 L32,24 L28,7 Z" fill="#7d858a" stroke="#4b5256" stroke-width=".8"/>
    <path d="M-36,8 L36,2 L36,6 L-36,13 Z" fill="#5d656a"/>
    <path d="M-38,-6 Q-38,-12 -32,-12 L30,-17 Q37,-17 37,-11 L36,2 L-36,8 Q-39,8 -38,2 Z" fill="url(#gAcero)" stroke="#4b5256" stroke-width="1"/>
    <path d="M-18,-6 L14,-9 Q17,-9 17,-6 L17,-3 L-18,0 Q-21,0 -21,-3 Z" fill="#23282b"/>
    <path d="M-6,6 Q-2,20 10,22 L14,18 Q4,16 2,5 Z" fill="url(#gAcero)" stroke="#4b5256" stroke-width=".8"/>
    <path d="M-38,-6 Q-38,-12 -32,-12 L30,-17" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1"/>
  </g>`;

/* ---------- pistón (4) y empaques (5) ---------- */
// eje del cilindro casi horizontal (hacia el lector), por eso las tapas son elipses angostas
const artePiston=(dy=0)=>`<g transform="${LOC} translate(4 ${4+dy}) scale(1 .7)" filter="url(#fSombra)">
    <rect x="-16" y="-25" width="32" height="50" fill="url(#gCromoV)"/>
    <ellipse cx="-16" cy="0" rx="7" ry="25" fill="#8b9398"/>
    <ellipse cx="16" cy="0" rx="7" ry="25" fill="#dfe3e5" stroke="#7d858a"/>
    <ellipse cx="17" cy="0" rx="4" ry="17" fill="#6c7479"/>
    <ellipse cx="18" cy="0" rx="2.4" ry="12" fill="#3b4246"/>
  </g>`;
const arteSello=(dx,ry,gr,labio,dy=0)=>`<g transform="${LOC} translate(${dx} ${4+dy})">
    <ellipse rx="7" ry="${ry}" fill="none" stroke="#0e0e0e" stroke-width="${gr}"/>
    <ellipse rx="7" ry="${ry}" fill="none" stroke="#fff" stroke-opacity=".14" stroke-width="1" transform="translate(-1.5 -1.5)"/>
    ${labio?`<ellipse cx="3" rx="4.5" ry="${ry-5}" fill="none" stroke="#1d1d1d" stroke-width="2"/>`:""}
  </g>`;

/* ---------- purgador (8), pasador (12), grapas (10) ---------- */
const artePurgador=()=>`<g transform="${LOC} translate(20 -104) rotate(-8)">
    <g class="esq-oculto-arm"><rect x="-4" y="6" width="8" height="14" fill="url(#pRosca)" transform="rotate(90 0 13) rotate(-90 0 13)"/></g>
    <polygon points="${hexa(0,0,8,0)}" fill="url(#gAcero)" stroke="#3a4144"/>
    <rect x="-3.5" y="-17" width="7" height="12" fill="#a7aeb2"/>
  </g>`;
const arteTapaPurga=()=>`<g transform="${LOC} translate(20 -104) rotate(-8)">
    <rect x="-6.5" y="-29" width="13" height="14" rx="5" fill="url(#gCaucho)"/>
    <rect x="-4.5" y="-27" width="9" height="3" rx="1.5" fill="#fff" fill-opacity=".12"/>
  </g>`;
const grapa=()=>`<path d="M-4,-10 C-16,-8 -16,8 -4,10 L12,10" fill="none" stroke="#2a2f33" stroke-width="4" stroke-linecap="round"/>
    <path d="M-4,-10 C-16,-8 -16,8 -4,10 L12,10" fill="none" stroke="url(#gAcero)" stroke-width="2.3" stroke-linecap="round"/>`;
const arteTapon=()=>`<g transform="${LOC} translate(-44 -64)" filter="url(#fSombra)"><polygon points="${hexa(0,0,9,0)}" fill="url(#gAcero)" stroke="#3a4144"/><circle r="5" fill="#9aa1a5"/><rect x="-1.2" y="-5" width="2.4" height="10" fill="#3b4246"/></g>`;
const arteGrapa3=()=>`<g transform="${LOC} translate(-44 -64) rotate(90)" filter="url(#fSombra)">${grapa()}</g>`;
const arteGrapaB=()=>`<g class="esq-oculto-arm" transform="${LOC} translate(-30 -60)">${grapa()}</g>`;

/* ---------- contexto: barra y manguera (otras láminas) ---------- */
function arteBarra(){
  const ax=548, ay=404, ux=-0.44, uy=-0.9, px=0.9, py=-0.44, w=40, L=440;
  const p=[[ax-w*px,ay-w*py],[ax+ux*L-w*px,ay+uy*L-w*py],[ax+ux*L+w*px,ay+uy*L+w*py],[ax+w*px,ay+w*py]];
  const [s1x,s1y]=R(86,-54),[s2x,s2y]=R(86,56);
  return `<g class="esq-ctx esq-ctx-barra" data-ctx="barra" pointer-events="none">
    <path d="M${f(p[0][0])},${f(p[0][1])} L${f(p[1][0])},${f(p[1][1])} L${f(p[2][0])},${f(p[2][1])} L${f(p[3][0])},${f(p[3][1])} A40,40 0 0 1 ${f(p[0][0])},${f(p[0][1])} Z"
      fill="#b9c2c7" fill-opacity=".07" stroke="#c9bfa7" stroke-opacity=".55" stroke-width="1.6" stroke-dasharray="7 5" pointer-events="visibleStroke"/>
    <circle cx="${f(s1x)}" cy="${f(s1y)}" r="24" fill="none" stroke="#c9bfa7" stroke-opacity=".5" stroke-dasharray="5 4"/>
    <circle cx="${f(s2x)}" cy="${f(s2y)}" r="24" fill="none" stroke="#c9bfa7" stroke-opacity=".5" stroke-dasharray="5 4"/>
    <circle cx="${D[0]}" cy="${D[1]}" r="16" fill="#c9bfa7" fill-opacity=".12" stroke="#c9bfa7" stroke-opacity=".55" stroke-dasharray="4 3"/>
    <rect x="${f(ax+ux*300-60)}" y="${f(ay+uy*300-8)}" width="120" height="40" fill="transparent"/>
    <text class="esq-ctx-txt" x="640" y="156">Barra derecha</text>
    <text class="esq-ctx-txt" x="640" y="171"></text>
  </g>`;
}
function arteManguera(){
  const [bx,by]=R(-10,-128);
  return `<g class="esq-ctx esq-ctx-manguera" data-ctx="manguera">
    <path d="M${f(bx)},${f(by-6)} C${f(bx-6)},${f(by-60)} ${f(bx-20)},${f(by-120)} ${f(bx-46)},${f(by-180)} L${f(bx-70)},${f(by-240)}" fill="none" stroke="#0b0b0b" stroke-width="15" stroke-linecap="round"/>
    <path d="M${f(bx)},${f(by-6)} C${f(bx-6)},${f(by-60)} ${f(bx-20)},${f(by-120)} ${f(bx-46)},${f(by-180)} L${f(bx-70)},${f(by-240)}" fill="none" stroke="#3a3a3a" stroke-width="5" stroke-linecap="round" transform="translate(-3 0)"/>
    <text class="esq-ctx-txt" x="490" y="156">Manguera</text>
    <text class="esq-ctx-txt" x="490" y="171"></text>
  </g>`;
}

/* ============================================================
   Piezas: id, número de lámina, arte, ancla de la etiqueta y su corrimiento,
   y si la etiqueta se ve armado ("arm") o solo en el despiece ("exp").
   ============================================================ */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
        <title id="fnTit">Esquema del freno hidráulico: manigueta, bomba, manguera y cáliper cortado con pistón, pastillas y disco</title>
        <defs>
          <linearGradient id="fnCromo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3f5f6"/><stop offset=".45" stop-color="#9aa3a8"/><stop offset=".6" stop-color="#e2e6e8"/><stop offset="1" stop-color="#6c7479"/></linearGradient>
          <linearGradient id="fnCuerpo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#555b61"/><stop offset="1" stop-color="#2a2e32"/></linearGradient>
          <linearGradient id="fnDisco" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d959a"/><stop offset=".5" stop-color="#dfe3e5"/><stop offset="1" stop-color="#8d959a"/></linearGradient>
          <pattern id="fnRayas" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#3a4246"/><line x1="0" y1="0" x2="0" y2="8" stroke="#59646a" stroke-width="3"/></pattern>
          <pattern id="fnFric" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#4d3f33"/><circle cx="1.5" cy="2" r=".8" fill="#6d5a49"/><circle cx="4.5" cy="4.6" r=".7" fill="#2f261f"/></pattern>
          <radialGradient id="fnCalorG"><stop offset="0" stop-color="#ff9a3c" stop-opacity=".95"/><stop offset=".6" stop-color="#f2611d" stop-opacity=".55"/><stop offset="1" stop-color="#f2611d" stop-opacity="0"/></radialGradient>
        </defs>
        <!-- manubrio y bomba -->
        <rect x="10" y="98" width="290" height="24" rx="12" fill="#3b4246"/>
        <rect x="14" y="92" width="110" height="36" rx="16" fill="#1a1a1a"/>
        <g stroke="#2e2e2e" stroke-width="2">
          <line x1="30" y1="94" x2="30" y2="126"/><line x1="46" y1="94" x2="46" y2="126"/><line x1="62" y1="94" x2="62" y2="126"/><line x1="78" y1="94" x2="78" y2="126"/><line x1="94" y1="94" x2="94" y2="126"/>
        </g>
        <text class="esq-fn-et" x="20" y="80">Puño derecho</text>
        <!-- depósito -->
        <rect x="168" y="30" width="78" height="52" rx="8" fill="#2b3135" stroke="#59646a"/>
        <rect x="172" y="48" width="70" height="30" rx="5" fill="#e8a92a" opacity=".85"/>
        <rect x="164" y="24" width="86" height="10" rx="4" fill="#1b1f22"/>
        <text class="esq-fn-et" x="256" y="44">Depósito</text>
        <text class="esq-fn-et" x="256" y="60" data-ym="68">DOT 4</text>
        <!-- cuerpo de la bomba cortado -->
        <rect x="140" y="132" width="132" height="48" rx="10" fill="url(#fnCuerpo)"/>
        <rect id="fn-camara" x="150" y="144" width="112" height="24" rx="3" fill="#e8a92a" opacity=".9"/>
        <rect x="200" y="82" width="10" height="62" fill="#e8a92a" opacity=".9"/>
        <g id="fn-mpiston"><rect x="150" y="142" width="34" height="28" rx="4" fill="url(#fnCromo)"/><rect x="128" y="151" width="24" height="10" fill="#9aa3a8"/></g>
        <text class="esq-fn-et" x="150" y="204" data-ym="226">Bomba (pistón pequeño)</text>
        <!-- manigueta -->
        <g id="fn-lever" style="transform-origin:130px 145px">
          <path d="M138,141 Q139,151 128,153 L34,151 Q19,151 19,144 Q19,136 34,137 L126,137 Q136,135 138,141 Z" fill="#7d868b" stroke="#2b3135" stroke-width="2"/>
          <path d="M34,139 L126,139" stroke="#fff" stroke-opacity=".35" stroke-width="1.2"/>
          <circle cx="130" cy="145" r="6" fill="#2b3135" stroke="#9aa3a8"/>
        </g>
        <text class="esq-fn-et esq-claro" x="24" y="184">Manigueta (delante del puño)</text>
        <!-- manguera -->
        <path id="fn-hose" d="M272 156 C330 156 350 92 400 92" fill="none" stroke="#151515" stroke-width="13" stroke-linecap="round"/>
        <path class="esq-solo-pc" d="M490 92 C560 92 560 150 540 214 L540 222 Q540 248 580 248" fill="none" stroke="#151515" stroke-width="13" stroke-linecap="round"/>
        <path id="fn-fluido1" d="M272 156 C330 156 350 92 400 92" fill="none" stroke="#e8a92a" stroke-width="5" stroke-linecap="round" opacity=".9"/>
        <path class="esq-solo-pc" id="fn-fluido2" d="M490 92 C560 92 560 150 540 214 L540 222 Q540 248 580 248" fill="none" stroke="#e8a92a" stroke-width="5" stroke-linecap="round" opacity=".9"/>
        <path id="fn-pulso1" d="M272 156 C330 156 350 92 400 92" fill="none" stroke="#fff3d6" stroke-width="3" stroke-linecap="round" opacity="0"/>
        <path class="esq-solo-pc" id="fn-pulso2" d="M490 92 C560 92 560 150 540 214 L540 222 Q540 248 580 248" fill="none" stroke="#fff3d6" stroke-width="3" stroke-linecap="round" opacity="0"/>
        <path class="esq-solo-movil" d="M492 92 Q500 92 500 106 L500 330 Q500 345 485 345 L44 345 Q28 345 28 361 L28 498 Q28 510 40 510 L110 510" fill="none" stroke="#151515" stroke-width="13" stroke-linecap="round"/>
        <path class="esq-solo-movil" id="fn-fluido2m" d="M492 92 Q500 92 500 106 L500 330 Q500 345 485 345 L44 345 Q28 345 28 361 L28 498 Q28 510 40 510 L110 510" fill="none" stroke="#e8a92a" stroke-width="5" stroke-linecap="round" opacity=".9"/>
        <path class="esq-solo-movil" id="fn-pulso2m" d="M492 92 Q500 92 500 106 L500 330 Q500 345 485 345 L44 345 Q28 345 28 361 L28 498 Q28 510 40 510 L110 510" fill="none" stroke="#fff3d6" stroke-width="3" stroke-linecap="round" opacity="0"/>
        <text class="esq-fn-et esq-solo-movil" x="330" y="330">Manguera</text>
        <rect x="398" y="78" width="94" height="28" rx="8" fill="#2b3135" stroke="#59646a"/>
        <text class="esq-fn-et esq-claro" x="445" y="88" data-ym="84" text-anchor="middle">Guía en la tija</text>
        <text class="esq-fn-et" x="445" y="106" data-ym="111" text-anchor="middle"></text>
        <text class="esq-fn-et" x="292" y="186" data-ym="164" data-xm="330">Manguera</text>
        <!-- caliper cortado (en el celular se baja debajo de la bomba) -->
        <g id="fnCorte">
        <g>
          <!-- soporte fijo a la barra (rayado) y pasador -->
          <rect x="560" y="132" width="48" height="40" rx="4" fill="url(#fnRayas)" stroke="#59646a"/>
          <text class="esq-fn-et" x="556" y="124">Soporte (fijo)</text>
          <rect x="590" y="147" width="230" height="10" rx="5" fill="url(#fnCromo)"/>
          <text class="esq-fn-et" x="722" y="124">Pasador deslizante</text>
          <!-- disco (corte) -->
          <g id="fn-discoG">
            <rect x="693" y="200" width="16" height="225" fill="url(#fnDisco)"/>
            <line id="fn-mov" x1="701" y1="204" x2="701" y2="425" stroke="#5f686d" stroke-width="3" class="esq-baja"/>
            <rect id="fn-contacto" x="686" y="212" width="9" height="92" rx="3" fill="#ff9a3c" opacity="0"/>
            <ellipse id="fn-calor" cx="701" cy="260" rx="60" ry="70" fill="url(#fnCalorG)" opacity="0"/>
          </g>
          <text class="esq-fn-et" x="540" y="436">Disco (gira con la rueda) →</text>
          <!-- cuerpo flotante con la pastilla de afuera -->
          <g id="fn-cuerpo">
            <path d="M592 168 L800 168 Q812 168 812 180 L812 312 Q812 322 800 322 L760 322 L760 196 L640 196 L640 322 L604 322 Q592 322 592 310 Z" fill="url(#fnCuerpo)" stroke="#6c7479" stroke-width="1.5"/>
            <rect x="782" y="142" width="26" height="20" rx="5" fill="url(#fnCuerpo)" stroke="#6c7479"/>
            <rect x="598" y="142" width="22" height="20" rx="5" fill="url(#fnCuerpo)" stroke="#6c7479"/>
            <!-- cilindro con líquido -->
            <rect x="604" y="214" width="52" height="88" fill="#e8a92a" opacity=".9"/>
            <rect x="604" y="210" width="40" height="4" fill="#3a4246"/><rect x="604" y="302" width="40" height="4" fill="#3a4246"/>
            <rect id="fn-sello1" x="640" y="207" width="9" height="9" fill="#111" rx="1.5"/>
            <rect id="fn-sello2" x="640" y="300" width="9" height="9" fill="#111" rx="1.5"/>
            <!-- pastilla de afuera, sujeta al dedo del cuerpo -->
            <rect x="738" y="210" width="8" height="96" rx="2" fill="#8f979b"/>
            <rect x="715" y="214" width="23" height="88" rx="3" fill="url(#fnFric)"/>
          </g>
          <!-- pistón y pastilla de adentro -->
          <g id="fn-piston">
            <rect x="620" y="216" width="36" height="84" rx="4" fill="url(#fnCromo)"/>
            <rect id="fn-padL" x="656" y="210" width="8" height="96" rx="2" fill="#8f979b"/>
            <rect x="664" y="214" width="23" height="88" rx="3" fill="url(#fnFric)"/>
          </g>
          <text class="esq-fn-et" x="560" y="345" data-ym="368">Pistón</text>
          <text class="esq-fn-et" x="588" y="302" text-anchor="end">Sello →</text>
          <text class="esq-fn-et" x="588" y="321" data-ym="326" text-anchor="end">(lo devuelve)</text>
          <text class="esq-fn-et" x="740" y="345" data-ym="345" data-xm="704">Pastillas</text>
          <text class="esq-fn-et" x="582" y="275" text-anchor="end">Líquido →</text>
        </g>
        <!-- rueda indicadora -->
        <g transform="translate(856 392)">
          <circle r="40" fill="#1a1a1a" stroke="#2c2c2c" stroke-width="8"/>
          <g class="esq-giro" id="fn-rueda">
            <circle r="30" fill="#40484c"/>
            <path d="M0 -28 L0 28 M-28 0 L28 0 M-20 -20 L20 20 M-20 20 L20 -20" stroke="#8d959a" stroke-width="4"/>
            <circle r="7" fill="#9aa3a8"/>
            <circle cx="0" cy="-22" r="4" fill="#f2611d"/>
          </g>
        </g>
        <text class="esq-fn-et" x="856" y="340" text-anchor="middle">Rueda</text>
        </g>
      </svg>`;
function fnAplicar(s,$){
  $("fn-lever").style.transform=`rotate(${s.lever}deg)`;
  $("fn-mpiston").style.transform=`translate(${s.mp}px,0)`;
  $("fn-camara").setAttribute("fill",s.mp?"#ff9a3c":"#e8a92a");
  $("fn-piston").style.transform=`translate(${s.piston}px,0)`;
  $("fn-cuerpo").style.transform=`translate(${s.cuerpo}px,0)`;
  $("fn-calor").style.opacity=s.calor;
  $("fn-contacto").style.opacity=s.piston?(s.cuerpo?.95:.75):0;
  ["fn-sello1","fn-sello2"].forEach(id=>{const e=$(id);e.style.transformBox="fill-box";e.style.transformOrigin="center";e.style.transform=s.piston?"rotate(28deg) scale(1.25)":"";e.setAttribute("fill",s.piston?"#4a3a2a":"#111")});
  ["fn-pulso1","fn-pulso2","fn-pulso2m"].forEach(id=>{$(id).classList.toggle("esq-pulso",s.pulso);$(id).style.opacity=s.pulso?1:0});
  ["fn-fluido1","fn-fluido2","fn-fluido2m"].forEach(id=>$(id).setAttribute("stroke",s.pulso?"#ff9a3c":"#e8a92a"));
  const r=$("fn-rueda"),m=$("fn-mov");
  r.classList.remove("esq-lento","esq-quieto");m.classList.remove("esq-lento","esq-quieto");
  if(s.rueda){r.classList.add("esq-"+s.rueda);m.classList.add("esq-"+s.rueda)}
}
const arteTapon2=()=>arteTapon().replace("translate(-44 -64)","translate(-44 64)");
return {defs:DEFS,montar,marcos:{LOC},arteBarra,arteBota6,arteBota7,arteCaliper,arteDisco,arteGrapa3,arteGrapaB,arteLamina,arteManguera,artePastilla,artePiston,artePurgador,arteResorte,arteSello,arteTapaPurga,arteTapon,arteTapon2,arteSoporte,arteTornillosDisco,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();

/* Arte de la fig. 28 de la Crypton FI 115 (bomba del freno delantero): dibujos propios de TallerYa (parten de la bomba de la NMAX).
   Vista desde el puesto del piloto: la bomba va en el manubrio derecho; la manguera baja al cáliper.
   Exporta las funciones que nombra datos/apache-freno-bomba.json, las defs y el esquema de «Cómo funciona». */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["_apacheBomba"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
// origen de cada bomba (centro de la abrazadera sobre el manubrio); s=1 derecha (delantera), s=-1 izquierda (trasera)
const O={1:[770,175],"-1":[250,160]};
const G=s=>`translate(${O[s][0]} ${O[s][1]}) scale(${s} 1)`;
const ATRAS=[3,-5];
function extruir(d,pasos,fill,k=1){let r="";for(let i=pasos;i>=1;i--)r+=`<path d="${d}" transform="translate(${f(ATRAS[0]*i*k/pasos)} ${f(ATRAS[1]*i*k/pasos)})" fill="${fill}"/>`;return r}
// curva suave por los puntos (Catmull-Rom → Bézier)
function suave(p){let d=`M${p[0][0]},${p[0][1]}`;for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],e=p[i+2]||c;
  d+=` C${f(b[0]+(c[0]-a[0])/6)},${f(b[1]+(c[1]-a[1])/6)} ${f(c[0]-(e[0]-b[0])/6)},${f(c[1]-(e[1]-b[1])/6)} ${c[0]},${c[1]}`}return d}

const DEFS=`
<linearGradient id="b26Cuerpo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5b6268"/><stop offset=".45" stop-color="#33393e"/><stop offset="1" stop-color="#1a1d20"/></linearGradient>
<linearGradient id="b26Lado" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#121416"/><stop offset="1" stop-color="#25292d"/></linearGradient>
<linearGradient id="b26Tapa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a5055"/><stop offset=".5" stop-color="#25292c"/><stop offset="1" stop-color="#141618"/></linearGradient>
<linearGradient id="b26Alum" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef0f1"/><stop offset=".4" stop-color="#a9b0b4"/><stop offset=".6" stop-color="#d7dbde"/><stop offset="1" stop-color="#6e767b"/></linearGradient>
<linearGradient id="b26Acero" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef0f1"/><stop offset=".5" stop-color="#a7aeb2"/><stop offset="1" stop-color="#6c7479"/></linearGradient>
<linearGradient id="b26Cromo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6f8f9"/><stop offset=".35" stop-color="#a3abb0"/><stop offset=".55" stop-color="#eef1f2"/><stop offset="1" stop-color="#5d656a"/></linearGradient>
<linearGradient id="b26Cobre" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0b98a"/><stop offset=".5" stop-color="#c27a45"/><stop offset="1" stop-color="#7d4522"/></linearGradient>
<linearGradient id="b26Caucho" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a3a"/><stop offset=".5" stop-color="#1c1c1c"/><stop offset="1" stop-color="#0c0c0c"/></linearGradient>
<linearGradient id="b26Chapa" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8e969b"/><stop offset=".5" stop-color="#596166"/><stop offset="1" stop-color="#363c40"/></linearGradient>
<linearGradient id="b26Puno" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c2c2c"/><stop offset=".5" stop-color="#151515"/><stop offset="1" stop-color="#070707"/></linearGradient>
<pattern id="b26Rosca" width="4" height="12" patternUnits="userSpaceOnUse"><rect width="4" height="12" fill="#a7aeb2"/><line x1="0" y1="0" x2="0" y2="12" stroke="#5e666b" stroke-width="1.6"/></pattern>
<pattern id="b26Grano" width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".6" fill="#fff" opacity=".07"/><circle cx="3.5" cy="3" r=".5" fill="#000" opacity=".18"/></pattern>
<filter id="b26Sombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
<mask id="b26mBarra" maskUnits="userSpaceOnUse" x="0" y="0" width="1100" height="900"><rect width="1100" height="900" fill="#fff"/><rect x="190" y="160" width="720" height="30" fill="#000"/></mask>
`;

/* ---------- contexto: manubrio con puños y unidad ABS (otras láminas) ---------- */
function arteManubrio(){
  let r="";for(let x=74;x<176;x+=9)r+=`<line x1="${x}" y1="${O[-1][1]-15}" x2="${x}" y2="${O[-1][1]+15}" stroke="#2f2f2f" stroke-width="2"/>`;
  return `<g class="esq-ctx">
    <rect x="60" y="${O[-1][1]-13}" width="560" height="26" rx="13" fill="#3b4246"/>
    <rect x="60" y="${O[-1][1]-11}" width="560" height="6" rx="3" fill="#fff" opacity=".12"/>
    <rect x="64" y="${O[-1][1]-18}" width="118" height="36" rx="16" fill="url(#b26Puno)"/>${r}
    <text class="esq-ctx-txt" x="560" y="${O[-1][1]+36}" text-anchor="middle">Manubrio</text>
  </g>`;
}
function arteABS(){return "";}

/* ---------- bomba (1, 21): cuerpo con depósito, saliente del pivote y salida de la manguera ---------- */
const P_CIL="M-72,-24 L-72,-48 Q-72,-60 -60,-60 L38,-60 Q50,-60 50,-48 L50,-26 Q50,-14 38,-14 L-60,-14 Q-72,-14 -72,-24 Z";
const P_DEP="M-66,-58 L-62,-122 Q-61,-131 -52,-131 L18,-131 Q27,-131 28,-122 L32,-58 Z";
const P_PIV="M44,-62 L58,-64 A18,18 0 0 1 58,-28 L44,-26 Z";
const P_SAL="M-70,-50 L-84,-52 A16,16 0 0 0 -84,-20 L-70,-22 Z";
function arteBomba(s){
  return `<g transform="${G(s)}" filter="url(#b26Sombra)">
    ${extruir(P_CIL,6,"url(#b26Lado)")}${extruir(P_DEP,6,"url(#b26Lado)")}
    <path d="M-34,-16 L-34,-4 L34,-4 L34,-16 Z" fill="#202427"/>
    <path d="${P_SAL}" fill="#2a2f33"/><circle cx="-84" cy="-36" r="12" fill="#3b4247"/>
    <path d="${P_CIL}" fill="url(#b26Cuerpo)"/><path d="${P_CIL}" fill="url(#b26Grano)"/>
    <path d="${P_PIV}" fill="url(#b26Cuerpo)"/><circle cx="60" cy="-46" r="12" fill="#2b3034"/>
    <path d="${P_DEP}" fill="url(#b26Cuerpo)"/><path d="${P_DEP}" fill="url(#b26Grano)"/>
    <ellipse cx="-16" cy="-72" rx="11" ry="7" fill="#1a1d20" stroke="#6b7379" stroke-width="1.2"/>
    <ellipse cx="-16" cy="-72" rx="8" ry="4.5" fill="#c99a3a" opacity=".85"/>
    <line x1="-26" y1="-67" x2="-6" y2="-67" stroke="#f3efe6" stroke-width="1" opacity=".7"/>
    <path d="M-60,-58 L38,-58" stroke="#fff" stroke-opacity=".22" stroke-width="1.6"/>
    <path d="M-62,-122 Q-61,-131 -52,-131 L18,-131" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="1.6"/>
    <ellipse cx="50" cy="-37" rx="4" ry="11" fill="#141618"/>
  </g>`;
}
/* kit (2, 22): pistón, copa primaria y secundaria, resorte, seguro y guardapolvo; sale del cilindro hacia afuera */
function arteKit(s){
  let r="";for(let k=0;k<0;k++)r+=`<ellipse cx="${-46+k*7}" cy="-37" rx="2.4" ry="9" fill="none" stroke="#c9ced1" stroke-width="2"/>`;
  return `<g class="esq-oculto-arm" transform="${G(s)}" filter="url(#b26Sombra)">
    ${r}
    <rect x="-6" y="-46" width="8" height="18" rx="2" fill="#151515"/>
    <rect x="2" y="-44" width="34" height="14" rx="3" fill="url(#b26Cromo)"/>
    <rect x="14" y="-46" width="5" height="18" rx="1.5" fill="#151515"/>
    <rect x="34" y="-46" width="6" height="18" rx="2" fill="#151515"/>
  </g>`;
}
/* tapa (3, 23), placa (4, 24) y diafragma (5, 25) */
const P_TAPA="M-62,-128 Q-62,-136 -54,-136 L20,-136 Q28,-136 28,-128 L28,-100 Q28,-94 22,-94 L-56,-94 Q-62,-94 -62,-100 Z";
const arteTapa=s=>`<g transform="${G(s)}" filter="url(#b26Sombra)">${extruir(P_TAPA,3,"#0f1112",.6)}<path d="${P_TAPA}" fill="url(#b26Tapa)"/>
    <path d="M-54,-133 L20,-133" stroke="#fff" stroke-opacity=".28" stroke-width="1.4"/>
    <rect x="-34" y="-122" width="36" height="14" rx="3" fill="none" stroke="#3d4448" stroke-width="1.2"/>
    <text x="-16" y="-111.5" font-size="8" font-family="Archivo" font-weight="700" fill="#7c858a" text-anchor="middle" transform="scale(${s} 1)" style="transform-box:fill-box;transform-origin:center">DOT 3/4</text></g>`;
const artePlaca=s=>`<g class="esq-oculto-arm" transform="${G(s)}"><path d="M-58,-126 L24,-126 L24,-104 L-58,-104 Z" fill="url(#b26Chapa)" stroke="#2b3034"/>
    <circle cx="-50" cy="-115" r="4" fill="#1b1f22"/><circle cx="16" cy="-115" r="4" fill="#1b1f22"/></g>`;
function arteDiafragma(s){
  let r="";for(let k=0;k<4;k++)r+=`<rect x="${-50+k*4}" y="${-124+k*4}" width="${66-k*8}" height="${26-k*8}" rx="${6-k}" fill="none" stroke="#3c3c3c" stroke-width="1.6"/>`;
  return `<g class="esq-oculto-arm" transform="${G(s)}"><rect x="-54" y="-128" width="74" height="34" rx="7" fill="url(#b26Caucho)"/>${r}</g>`;
}
/* manigueta (7 delantera, 27 trasera): brazo de aluminio delante del puño, con su ojo de pivote y la nariz que empuja el pistón */
const P_MAN="M48,-58 Q60,-66 74,-60 L118,-58 Q160,-58 200,-50 Q214,-47 214,-38 Q213,-30 200,-32 Q156,-38 118,-40 L80,-38 Q70,-32 60,-34 L46,-40 Z";
const arteManigueta=s=>`<g transform="${G(s)}" filter="url(#b26Sombra)">${extruir(P_MAN,3,"#4f575c",.7)}
    <path d="${P_MAN}" fill="url(#b26Alum)" stroke="#40474c" stroke-width="1"/>
    <path d="M80,-56 L118,-55 Q160,-55 200,-47" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1.4"/>
    <circle cx="60" cy="-46" r="10" fill="#9aa2a7" stroke="#40474c"/><circle cx="60" cy="-46" r="5" fill="#2a2f33"/>
    <circle cx="${f(160)}" cy="-46" r="3" fill="#6e767b"/><circle cx="174" cy="-44" r="3" fill="#6e767b"/><circle cx="188" cy="-42" r="3" fill="#6e767b"/></g>`;
/* abrazadera (10, 30): media luna que aprieta la bomba contra el manubrio */
const P_ABR="M-36,4 Q-36,-2 -30,-2 L30,-2 Q36,-2 36,4 L36,26 Q36,34 28,34 L-28,34 Q-36,34 -36,26 Z";
const arteAbrazadera=s=>`<g transform="${G(s)}" filter="url(#b26Sombra)">${extruir(P_ABR,4,"url(#b26Lado)",.8)}
    <path d="${P_ABR}" fill="url(#b26Cuerpo)"/><path d="M-30,2 L30,2" stroke="#fff" stroke-opacity=".2" stroke-width="1.4"/>
    <path d="M-8,30 L8,30 L4,20 L-4,20 Z" fill="#7c858a"/><circle cx="-22" cy="16" r="9" fill="#1b1f22"/><circle cx="22" cy="16" r="9" fill="#1b1f22"/></g>`;
/* interruptor del freno (12, 32): cajita negra con el émbolo que toca la manigueta, y su cable */
const arteInterruptor=s=>`<g transform="${G(s)}" filter="url(#b26Sombra)">
    <path d="M40,-10 C30,6 18,14 2,18" fill="none" stroke="#111" stroke-width="5" stroke-linecap="round"/>
    <path d="M40,-10 C30,6 18,14 2,18" fill="none" stroke="#7a2a20" stroke-width="2" stroke-linecap="round"/>
    <rect x="38" y="-14" width="28" height="22" rx="4" fill="#181a1c" stroke="#3b4246"/>
    <rect x="62" y="-8" width="8" height="8" rx="2" fill="#9aa2a7"/>
    <circle cx="56" cy="-3" r="5" fill="#2b3034"/></g>`;

/* ---------- mangueras (15, 18, 34, 38): caucho negro, casquillos y ojos de unión ---------- */
const H={15:[[334,124],[362,136],[398,170],[428,215],[452,255],[465,289]],
         34:[[414,139],[448,152],[482,205],[498,285],[506,360],[510,428]],
         18:[[600,514],[606,566],[652,622],[760,680],[880,742],[950,800]],
         38:[[500,514],[494,565],[455,615],[395,652],[330,685],[260,718],[195,752],[140,800]]};
function ojo(p,q){const a=Math.atan2(q[1]-p[1],q[0]-p[0])*180/Math.PI;
  return `<g transform="translate(${p[0]} ${p[1]}) rotate(${f(a)})"><rect x="10" y="-6.5" width="22" height="13" rx="3" fill="url(#b26Acero)" stroke="#3a4144" stroke-width=".8"/>
    <line x1="18" y1="-6" x2="18" y2="6" stroke="#5e666b"/><line x1="24" y1="-6" x2="24" y2="6" stroke="#5e666b"/>
    <circle r="13" fill="url(#b26Acero)" stroke="#3a4144"/><circle r="6" fill="#20262a"/></g>`}
function manguera(k,bajoBarra,texto){
  const p=H[k],d=suave(p),n=p.length;
  return `<g filter="url(#b26Sombra)"><g${bajoBarra?' mask="url(#b26mBarra)"':""}>
    <path d="${d}" fill="none" stroke="#050505" stroke-width="14" stroke-linecap="round"/>
    <path d="${d}" fill="none" stroke="#262626" stroke-width="9" stroke-linecap="round"/>
    <path d="${d}" fill="none" stroke="#5a5a5a" stroke-width="1.6" stroke-linecap="round" transform="translate(-2 -2)" opacity=".7"/></g>
    ${ojo(p[0],p[1])}${ojo(p[n-1],p[n-2])}${texto||""}</g>`}
const arteManguera1=()=>manguera(15,true,``);
const arteManguera3=()=>manguera(34,true);
const arteManguera2=()=>manguera(18,false,`<text class="esq-ctx-txt" x="1040" y="838" text-anchor="end">Al cáliper delantero (lám. 22)</text>`);
const arteManguera4=()=>manguera(38,false,`<text class="esq-ctx-txt" x="60" y="838">Al cáliper trasero</text>`);

/* ---------- tope (14), abrazaderas (37, 41, 45) y soportes (42, 44, 46, 48) ---------- */
const arteTope=()=>`<g filter="url(#b26Sombra)">
    <path d="M484,338 L616,338 Q622,338 622,344 L622,350 Q622,356 616,356 L484,356 Q478,356 478,350 L478,344 Q478,338 484,338 Z" fill="url(#b26Chapa)" stroke="#2b3034"/>
    <circle cx="504" cy="347" r="11" fill="none" stroke="#1a1a1a" stroke-width="5"/><circle cx="596" cy="347" r="11" fill="none" stroke="#1a1a1a" stroke-width="5"/>
    <circle cx="550" cy="347" r="5" fill="#1b1f22"/></g>`;
const grapa=(x,y,a)=>`<g transform="translate(${x} ${y}) rotate(${a})" filter="url(#b26Sombra)">
    <rect x="-5" y="-12" width="10" height="24" rx="3" fill="#1d2023" stroke="#5a646a"/><rect x="-2" y="-16" width="4" height="8" rx="1.5" fill="#7c858a"/></g>`;
const arteGrapa37=()=>grapa(482,205,-30);
const arteGrapa41=()=>grapa(455,615,40);
const arteGrapa45=()=>grapa(330,685,62);
function soporte(x,y,bx,by){return `<g filter="url(#b26Sombra)">
    <path d="M${x-9},${y} L${bx-11},${by-2} Q${bx},${by+14} ${bx+11},${by-2} L${x+9},${y} Z" fill="url(#b26Chapa)" stroke="#2b3034"/>
    <circle cx="${x}" cy="${y}" r="13" fill="#26292b" stroke="#55606a"/><circle cx="${x}" cy="${y}" r="8" fill="#0d0d0d"/>
    <circle cx="${bx}" cy="${by}" r="6" fill="#15181a"/></g>`}
const arteSoporte42=()=>soporte(395,652,403,682);
const arteSoporte44=()=>soporte(330,685,322,716);
const arteSoporte48=()=>soporte(195,752,203,782);
const P_BASE="M222,736 L300,742 Q308,743 307,751 L304,764 Q302,771 294,770 L220,762 Q212,761 213,753 L214,744 Q215,736 222,736 Z";
const arteBase46=()=>`<g filter="url(#b26Sombra)">${extruir(P_BASE,3,"#2b3135",.6)}<path d="${P_BASE}" fill="url(#b26Chapa)" stroke="#2b3034"/>
    <path d="M262,738 L270,700 L284,702 L278,742 Z" fill="url(#b26Chapa)" stroke="#2b3034"/>
    <circle cx="232" cy="752" r="6" fill="#15181a"/><circle cx="288" cy="757" r="6" fill="#15181a"/></g>`;

/* ============================================================
   «Cómo funciona»: bomba cortada (depósito, orificios, pistón con sus copas, resorte, manigueta e interruptor)
   y, a la derecha (abajo en el celular), la manguera, la unidad ABS y el cáliper.
   ============================================================ */
let burb="";[[110,196],[132,210],[150,192],[90,206]].forEach(([x,y])=>burb+=`<circle cx="${x}" cy="${y}" r="5" fill="#fff8e6" stroke="#b07a1e"/>`);
let res="";for(let k=0;k<8;k++){const x=66+k*17;res+=`${k?"L":"M"}${x},184 L${x+8.5},216 `}res+="L202,184";
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Esquema de la bomba de freno cortada: depósito con diafragma, orificio de compensación, pistón con copas, resorte, manigueta e interruptor de la luz; a la derecha, la manguera y el cáliper</title>
  <defs><linearGradient id="fn26Cromo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3f5f6"/><stop offset=".45" stop-color="#9aa3a8"/><stop offset=".6" stop-color="#e2e6e8"/><stop offset="1" stop-color="#6c7479"/></linearGradient>
  <linearGradient id="fn26Cuerpo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#555b61"/><stop offset="1" stop-color="#2a2e32"/></linearGradient>
  <pattern id="fn26Fric" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#4d3f33"/><circle cx="1.5" cy="2" r=".8" fill="#6d5a49"/></pattern></defs>
  <!-- cuerpo cortado -->
  <path d="M40,160 L150,160 L150,30 L330,30 L330,160 L420,160 L420,240 L40,240 Z" fill="url(#fn26Cuerpo)" stroke="#6c7479" stroke-width="1.5"/>
  <rect x="160" y="40" width="160" height="112" fill="#191c1f"/>
  <g id="fn26Liq" style="transition:transform .7s"><rect x="160" y="74" width="160" height="80" fill="#e8a92a" opacity=".85"/></g>
  <g id="fn26Diaf" style="transition:transform .7s"><path d="M160,74 Q180,64 200,74 T240,74 T280,74 T320,74 L320,66 Q300,56 280,66 T240,66 T200,66 T160,66 Z" fill="#141414" stroke="#3c3c3c"/></g>
  <rect x="152" y="24" width="176" height="14" rx="4" fill="#111315" stroke="#59646a"/>
  <rect x="194" y="152" width="4" height="30" fill="#e8a92a"/><rect x="258" y="152" width="10" height="30" fill="#e8a92a"/>
  <rect x="60" y="180" width="350" height="40" fill="#121416"/>
  <rect id="fn26Camara" x="60" y="182" width="150" height="36" fill="#e8a92a" opacity=".9" style="transition:fill .4s"/>
  <rect x="210" y="182" width="190" height="36" fill="#e8a92a" opacity=".55"/>
  <path id="fn26Res" d="${res}" fill="none" stroke="#c9ced1" stroke-width="3" style="transition:transform .7s"/>
  <g id="fn26Burb" opacity="0" style="transition:opacity .5s">${burb}</g>
  <g id="fn26Pist" style="transition:transform .7s cubic-bezier(.5,0,.3,1)">
    <rect x="202" y="181" width="10" height="38" rx="2" fill="#0d0d0d"/>
    <rect x="212" y="186" width="88" height="28" rx="3" fill="url(#fn26Cromo)"/>
    <rect x="238" y="192" width="40" height="16" fill="#7d868b"/>
    <rect x="300" y="181" width="12" height="38" rx="2" fill="#0d0d0d"/>
    <rect x="312" y="194" width="44" height="12" rx="3" fill="#9aa3a8"/>
  </g>
  <path d="M404,178 L420,184 L420,216 L404,222 Z" fill="#1c1c1c"/>
  <rect x="40" y="220" width="20" height="12" fill="#e8a92a"/>
  <g id="esq-fn26-flecha" opacity="0" style="transition:opacity .4s"><path id="esq-fn26-flechaP" d="M196,170 L196,120" stroke="#fff3d6" stroke-width="3" marker-end="url(#fn26Punta)"/></g>
  <defs><marker id="fn26Punta" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#fff3d6"/></marker></defs>
  <!-- manigueta e interruptor -->
  <rect x="404" y="252" width="34" height="24" rx="4" fill="#181a1c" stroke="#59646a"/>
  <rect id="fn26Emb" x="416" y="238" width="8" height="16" fill="#9aa2a7" style="transition:transform .5s"/>
  <g id="fn26Lever" style="transform-origin:372px 160px;transition:transform .7s cubic-bezier(.5,0,.3,1)">
    <path d="M356,148 Q372,138 386,150 L460,170 Q472,174 470,184 Q466,192 456,188 L384,172 L358,206 Q352,212 348,204 Z" fill="#a9b0b4" stroke="#2b3135" stroke-width="2"/>
    <circle cx="372" cy="160" r="7" fill="#2b3135" stroke="#9aa3a8"/>
  </g>
  <circle id="fn26Luz" cx="452" cy="300" r="10" fill="#3a1d1a" stroke="#7a2a20" style="transition:fill .3s"/>
  <!-- manguera de salida -->
  <path class="esq-solo-pc" d="M50,232 L50,282 Q50,296 64,296 L480,296" fill="none" stroke="#151515" stroke-width="12" stroke-linecap="round"/>
  <path class="esq-solo-pc esq-fn26-fl" d="M50,232 L50,282 Q50,296 64,296 L480,296" fill="none" stroke="#e8a92a" stroke-width="4" stroke-linecap="round"/>
  <path class="esq-solo-movil" d="M50,232 L50,300" fill="none" stroke="#151515" stroke-width="12" stroke-linecap="round"/>
  <path class="esq-solo-movil esq-fn26-fl" d="M50,232 L50,300" fill="none" stroke="#e8a92a" stroke-width="4" stroke-linecap="round"/>
  <!-- etiquetas de la bomba -->
  <text class="esq-fn-et esq-claro" x="160" y="18" data-ym="16">Depósito y tapa</text>
  <text class="esq-fn-et" x="336" y="64" data-xm="334">Diafragma</text>
  <text class="esq-fn-et" x="336" y="80" data-xm="334" data-ym="86">(sigue el nivel)</text>
  <text class="esq-fn-et" x="64" y="138" data-ym="128">Orificio de</text>
  <text class="esq-fn-et" x="64" y="158" data-ym="154">compensación ↘</text>
  <text class="esq-fn-et" x="96" y="262" data-xm="70" data-ym="266">Resorte</text>
  <text class="esq-fn-et" x="214" y="262" data-ym="266">Pistón y copas</text>
  <text class="esq-fn-et esq-claro" x="380" y="134" data-xm="350" data-ym="128">Manigueta</text>
  <text class="esq-fn-et" x="300" y="286" data-xm="300" data-ym="296" text-anchor="end">Interruptor →</text>
  <text class="esq-fn-et" x="380" y="326" data-xm="300" data-ym="320">Luz de freno</text>
  <!-- rueda: manguera y cáliper (en el celular baja debajo de la bomba) -->
  <g id="fnCorte">
    <path class="esq-solo-movil" d="M520,38 L520,90" fill="none" stroke="#151515" stroke-width="12"/>
    <path class="esq-solo-movil esq-fn26-fl" d="M520,38 L520,90" fill="none" stroke="#e8a92a" stroke-width="4"/>
    <path class="esq-solo-pc" d="M520,152 L520,130 Q520,118 532,118 L558,118 Q570,118 570,130 L570,152" fill="none" stroke="#151515" stroke-width="12"/>
    <path class="esq-solo-pc esq-fn26-fl" d="M520,152 L520,130 Q520,118 532,118 L558,118 Q570,118 570,130 L570,152" fill="none" stroke="#e8a92a" stroke-width="4"/>
    <path class="esq-solo-movil" d="M520,90 L520,130 Q520,118 532,118 L558,118 Q570,118 570,130 L570,152" fill="none" stroke="#151515" stroke-width="12"/>
    <path class="esq-solo-movil esq-fn26-fl" d="M520,90 L520,130 Q520,118 532,118 L558,118 Q570,118 570,130 L570,152" fill="none" stroke="#e8a92a" stroke-width="4"/>
    <path class="esq-solo-pc" d="M480,296 L520,296 L520,152" fill="none" stroke="#151515" stroke-width="12"/>
    <path class="esq-solo-pc esq-fn26-fl" d="M480,296 L520,296 L520,152" fill="none" stroke="#e8a92a" stroke-width="4"/>
    <path d="M570,152 L570,250 Q570,262 582,262 L640,262" fill="none" stroke="#151515" stroke-width="12"/>
    <path class="esq-fn26-fl" d="M570,152 L570,250 Q570,262 582,262 L640,262" fill="none" stroke="#e8a92a" stroke-width="4"/>
    <text class="esq-fn-et" x="528" y="324" data-xm="478" data-ym="232">Manguera</text>
    <path d="M640,200 L800,200 Q812,200 812,212 L812,342 Q812,352 800,352 L760,352 L760,226 L700,226 L700,352 L652,352 Q640,352 640,340 Z" fill="url(#fn26Cuerpo)" stroke="#6c7479" stroke-width="1.5"/>
    <rect x="652" y="236" width="48" height="96" fill="#e8a92a" opacity=".9"/>
    <g id="fn26Cal" style="transition:transform .7s cubic-bezier(.5,0,.3,1)">
      <rect x="664" y="240" width="36" height="88" rx="4" fill="url(#fn26Cromo)"/>
      <rect x="700" y="236" width="7" height="96" rx="2" fill="#8f979b"/><rect x="707" y="240" width="16" height="88" rx="3" fill="url(#fn26Fric)"/>
    </g>
    <rect x="726" y="196" width="12" height="190" fill="#c9ced1"/>
    <rect x="741" y="240" width="16" height="88" rx="3" fill="url(#fn26Fric)"/><rect x="757" y="236" width="3" height="96" fill="#8f979b"/>
    <text class="esq-fn-et esq-claro" x="640" y="186">Cáliper</text>
    <text class="esq-fn-et" x="744" y="412" text-anchor="middle">Disco y pastillas</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  $("fn26Lever").style.transform=`rotate(${s.lever}deg)`;
  $("fn26Pist").style.transform=`translateX(${-s.pist}px)`;
  $("fn26Res").style.transform=`translateX(0) scaleX(${(140-s.pist)/140})`;$("fn26Res").style.transformOrigin="66px 200px";
  $("fn26Emb").style.transform=`translateY(${s.luz?-8:0}px)`;
  $("fn26Luz").setAttribute("fill",s.luz?"#ff4b2b":"#3a1d1a");
  $("fn26Camara").setAttribute("fill",s.presion?"#ff9a3c":"#e8a92a");
  $("fn26Liq").style.transform=`translateY(${s.nivel}px)`;$("fn26Diaf").style.transform=`translateY(${s.nivel}px)`;
  $("fn26Cal").style.transform=`translateX(${s.cal}px)`;
  $("fn26Burb").style.opacity=s.aire?1:0;
  const fl=$("esq-fn26-flecha"),fp=$("esq-fn26-flechaP");fl.style.opacity=s.flujo?1:0;fp.setAttribute("d",s.flujo==="sube"?"M196,176 L196,128":"M196,128 L196,176");
  document.querySelectorAll("#fn .esq-fn26-fl").forEach(e=>{e.classList.toggle("esq-pulso",!!s.presion);e.setAttribute("stroke",s.presion?"#ff9a3c":"#e8a92a")});
}
const arteCable19=()=>`<g filter="url(#b26Sombra)"><path d="M206,170 C204,200 182,222 128,232" fill="none" stroke="#0d0d0d" stroke-width="6" stroke-linecap="round"/>
  <path d="M206,170 C204,200 182,222 128,232" fill="none" stroke="#4a4a4a" stroke-width="1.6" stroke-linecap="round" transform="translate(-1 -1.5)"/>
  <rect x="100" y="222" width="30" height="18" rx="3" fill="#2a2f33" stroke="#5b6267"/><rect x="92" y="226" width="9" height="10" rx="2" fill="#7c858a"/></g>`;
return {defs:DEFS,arteABS,arteAbrazadera,arteCable19,arteBase46,arteBomba,arteDiafragma,arteGrapa37,arteGrapa41,arteGrapa45,arteInterruptor,arteKit,arteManguera1,arteManguera2,arteManguera3,arteManguera4,arteManigueta,arteManubrio,artePlaca,arteSoporte42,arteSoporte44,arteSoporte48,arteTapa,arteTope,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();

ESQ_ARTE["apache-freno"]=unirApacheFreno(ESQ_ARTE._apacheCal,ESQ_ARTE._apacheBomba);delete ESQ_ARTE._apacheCal;delete ESQ_ARTE._apacheBomba;
