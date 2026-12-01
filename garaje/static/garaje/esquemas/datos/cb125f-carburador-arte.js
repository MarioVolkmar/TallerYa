/* Arte del carburador de vacío Keihin AVK3BY A de la Honda CB 125F (fig. E-17-1 del catálogo Honda), dibujos propios de TallerYa.
   Vista de lado: el paso del aire va horizontal (motor a la izquierda, filtro a la derecha) y la torre vertical, con la cámara del diafragma arriba:
   tapa → resorte → pistón de vacío con su membrana → aguja; la taza con su flotador abajo; a los lados el cebador, la válvula de corte de aire,
   el soporte del cable y el calentador con su arnés. Cada función recibe (x,y) = centro.
   Exporta las funciones que nombra el JSON, las defs y «Cómo funciona» con aplicar(s,$). */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["cb125f-carburador"]=(function(){
"use strict";
const f=n=>Math.round(n*10)/10;
const DEFS=`
<radialGradient id="gFondo" cx="48%" cy="48%" r="70%"><stop offset="0" stop-color="#232c2f"/><stop offset="1" stop-color="#111517"/></radialGradient>
<linearGradient id="cbAlum" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d7dcdf"/><stop offset=".35" stop-color="#a9b1b6"/><stop offset=".7" stop-color="#7d868c"/><stop offset="1" stop-color="#4c5459"/></linearGradient>
<linearGradient id="cbAlumV" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#596268"/><stop offset=".35" stop-color="#d3d8db"/><stop offset=".65" stop-color="#9ea7ac"/><stop offset="1" stop-color="#4c5459"/></linearGradient>
<linearGradient id="cbLaton" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a5b1c"/><stop offset=".4" stop-color="#f0cf72"/><stop offset="1" stop-color="#8d6a22"/></linearGradient>
<linearGradient id="cbAcero" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4c5459"/><stop offset=".4" stop-color="#d0d6d9"/><stop offset="1" stop-color="#3f464b"/></linearGradient>
<linearGradient id="cbPlast" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1efe6"/><stop offset="1" stop-color="#b9b5a6"/></linearGradient>
<linearGradient id="cbNegro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4f53"/><stop offset="1" stop-color="#16191b"/></linearGradient>
<linearGradient id="cbGas" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2c14e" stop-opacity=".55"/><stop offset="1" stop-color="#b9821b" stop-opacity=".8"/></linearGradient>
<filter id="cbSombra" x="-30%" y="-20%" width="160%" height="150%"><feDropShadow dx="4" dy="6" stdDeviation="4" flood-color="#000" flood-opacity=".55"/></filter>
`;
const toque=(x,y,w,h)=>`<rect x="${f(x)}" y="${f(y)}" width="${w}" height="${h}" fill="#000" fill-opacity="0" pointer-events="all"/>`;
const rosca=(x,y,w,n,paso)=>Array.from({length:n},(_,k)=>`<line x1="${f(x)}" y1="${f(y+k*paso)}" x2="${f(x+w)}" y2="${f(y+k*paso+paso*.6)}" stroke="#2a3034" stroke-width=".9"/>`).join("");

/* ---------- cuerpo (13): paso del aire, torre con la mitad de abajo de la cámara del diafragma, bloque de los boquereles ---------- */
function arteCuerpo(x,y){
  const X=x-130, Y=y-28;   // el paso del aire va de X a X+230, alto 56
  return `<g filter="url(#cbSombra)">
  <rect x="${X-18}" y="${y-48}" width="14" height="96" rx="3" fill="url(#cbAlumV)" stroke="#2c3236"/>
  <circle cx="${X-11}" cy="${y-38}" r="4" fill="#15191b"/><circle cx="${X-11}" cy="${y+38}" r="4" fill="#15191b"/>
  <rect x="${X-4}" y="${Y}" width="234" height="56" fill="url(#cbAlum)" stroke="#2c3236"/>
  <path d="M${X+230} ${Y-8} h20 v72 h-20 Z" fill="url(#cbAlum)" stroke="#2c3236"/>
  <ellipse cx="${X+250}" cy="${y}" rx="6" ry="34" fill="#1c2124" stroke="#8d969b"/>
  <rect x="${x-30}" y="${y-96}" width="60" height="72" fill="url(#cbAlumV)" stroke="#2c3236"/>
  <path d="M${x-60} ${y-118} h120 v14 q0 8 -10 10 h-100 q-10 -2 -10 -10 Z" fill="url(#cbAlum)" stroke="#2c3236"/>
  <line x1="${x-56}" y1="${y-113}" x2="${x+56}" y2="${y-113}" stroke="#eef1f2" stroke-opacity=".5" stroke-width="1.5"/>
  <rect x="${x-35}" y="${y+26}" width="70" height="40" rx="4" fill="url(#cbAlum)" stroke="#2c3236"/>
  <path d="M${x+35} ${y+44} h34 l6 -6" stroke="#9aa3a8" stroke-width="7" fill="none" stroke-linecap="round"/>
  <path d="M${X+236} ${y-30} l14 -14" stroke="#c3c9cc" stroke-width="5" stroke-linecap="round"/>
  <line x1="${X+20}" y1="${Y+8}" x2="${X+200}" y2="${Y+8}" stroke="#eef1f2" stroke-opacity=".6" stroke-width="2"/></g>`;
}
/* ---------- taza (4) con su tornillo de drenaje ---------- */
function arteTaza(x,y){
  return `<g filter="url(#cbSombra)"><path d="M${x-52} ${y-33} h104 v44 q0 22 -22 22 h-60 q-22 0 -22 -22 Z" fill="url(#cbAlum)" stroke="#2c3236"/>
  <rect x="${x-58}" y="${y-36}" width="116" height="8" rx="2" fill="#c3c9cc" stroke="#2c3236"/>
  <rect x="${x-48}" y="${y+26}" width="10" height="16" fill="#9aa3a8" stroke="#2c3236"/>
  <line x1="${x-40}" y1="${y-20}" x2="${x+40}" y2="${y-20}" stroke="#eef1f2" stroke-opacity=".5" stroke-width="2"/></g>`;
}
const arteOringLado=(x,y)=>`<g><ellipse cx="${x}" cy="${y}" rx="4" ry="32" fill="none" stroke="#0b0b0b" stroke-width="5"/><ellipse cx="${x}" cy="${y}" rx="4" ry="32" fill="none" stroke="#454545" stroke-width="2"/>${toque(x-12,y-34,24,68)}</g>`;
/* ---------- tornillos de lado: dir 1 = cabeza a la izquierda; con resorte (5, 6) ---------- */
function arteTornillo(x,y,dir=1,largo=40,resorte=0,cab=9){
  const s=dir, hx=x, tx=x+s*largo;
  const res=resorte?Array.from({length:6},(_,k)=>`<ellipse cx="${f(hx+s*(12+k*4))}" cy="${y}" rx="1.8" ry="6" fill="none" stroke="#c9cfd2" stroke-width="1.6"/>`).join(""):"";
  return `<g filter="url(#cbSombra)"><rect x="${f(Math.min(hx,tx))}" y="${y-3.5}" width="${largo}" height="7" fill="url(#cbAcero)" stroke="#2a3034" stroke-width=".8"/>
  ${res}<rect x="${f(s>0?hx-8:hx)}" y="${y-cab}" width="8" height="${2*cab}" rx="1.5" fill="url(#cbAcero)" stroke="#2a3034"/>
  <line x1="${f(hx-s*4)}" y1="${y-cab+2}" x2="${f(hx-s*4)}" y2="${y+cab-2}" stroke="#2a3034" stroke-width="1.5"/>${toque(Math.min(hx,tx)-12,y-13,largo+24,26)}</g>`;
}
/* tornillo vertical de la taza (29), cabeza abajo */
function arteTornTaza(x,y){
  return `<g filter="url(#cbSombra)"><rect x="${x-3}" y="${y-26}" width="6" height="26" fill="url(#cbAcero)" stroke="#2a3034" stroke-width=".8"/>
  <rect x="${x-8}" y="${y}" width="16" height="7" rx="2" fill="url(#cbAcero)" stroke="#2a3034"/><line x1="${x}" y1="${y+1}" x2="${x}" y2="${y+6}" stroke="#2a3034" stroke-width="1.4"/>${toque(x-13,y-26,26,38)}</g>`;
}
/* ---------- aguja (2) ---------- */
function arteAguja(x,y){
  return `<g class="esq-oculto-arm" filter="url(#cbSombra)"><path d="M${x-2} ${y-32} h4 v22 l-1.2 40 h-1.6 l-1.2 -40 Z" fill="url(#cbAcero)" stroke="#2a3034" stroke-width=".7"/>
  ${[0,4,8].map(k=>`<line x1="${x-3}" y1="${y-29+k}" x2="${x+3}" y2="${y-29+k}" stroke="#2a3034" stroke-width=".8"/>`).join("")}
  <rect x="${x-6}" y="${y-26}" width="12" height="3" rx="1" fill="#d9a441"/>${toque(x-12,y-34,24,68)}</g>`;
}
/* ---------- boquerel de alta (34), boquerel de baja (22), aguja del flotador (18), flotador (3) ---------- */
function arteChicle(x,y){
  return `<g class="esq-oculto-arm" filter="url(#cbSombra)"><rect x="${x-5}" y="${y-32}" width="10" height="30" fill="url(#cbLaton)" stroke="#5a4313" stroke-width=".8"/>
  ${[0,1,2,3].map(k=>`<circle cx="${x}" cy="${y-26+k*7}" r="1.3" fill="#3a2a0a"/>`).join("")}
  <path d="M${x-10} ${y-2} h20 v6 h-20 Z" fill="url(#cbLaton)" stroke="#5a4313"/>
  <path d="M${x-7} ${y+4} h14 l-2 10 h-10 Z" fill="url(#cbLaton)" stroke="#5a4313"/><line x1="${x-5}" y1="${y+12}" x2="${x+5}" y2="${y+12}" stroke="#3a2a0a" stroke-width="1.4"/>${toque(x-13,y-34,26,50)}</g>`;
}
function arteBoquerel(x,y){
  return `<g class="esq-oculto-arm" filter="url(#cbSombra)"><rect x="${x-3.5}" y="${y-18}" width="7" height="24" fill="url(#cbLaton)" stroke="#5a4313" stroke-width=".8"/>
  ${rosca(x-3.5,y-6,7,4,3)}<rect x="${x-6}" y="${y-22}" width="12" height="6" rx="1" fill="url(#cbLaton)" stroke="#5a4313"/>
  <line x1="${x-4}" y1="${y-19}" x2="${x+4}" y2="${y-19}" stroke="#3a2a0a" stroke-width="1.3"/>${toque(x-12,y-24,24,34)}</g>`;
}
function arteAgujaFlota(x,y){
  return `<g class="esq-oculto-arm" filter="url(#cbSombra)"><path d="M${x-3} ${y-10} l3 -6 l3 6 Z" fill="#1d1d1d"/><rect x="${x-3}" y="${y-10}" width="6" height="16" fill="url(#cbAcero)" stroke="#2a3034" stroke-width=".7"/>
  <rect x="${x-1}" y="${y+6}" width="2" height="5" fill="#9aa3a8"/>${toque(x-12,y-17,24,30)}</g>`;
}
function arteFlota(x,y){
  return `<g class="esq-oculto-arm" filter="url(#cbSombra)"><rect x="${x-44}" y="${y-14}" width="36" height="30" rx="8" fill="url(#cbPlast)" stroke="#6d6a5e"/>
  <rect x="${x+8}" y="${y-14}" width="36" height="30" rx="8" fill="url(#cbPlast)" stroke="#6d6a5e"/>
  <rect x="${x-8}" y="${y-10}" width="16" height="8" fill="#d8d4c6" stroke="#6d6a5e"/>
  <path d="M${x-6} ${y-14} v-8 h12 v8" fill="none" stroke="#6d6a5e" stroke-width="2"/><circle cx="${x}" cy="${y-20}" r="2.4" fill="#4a4f53"/></g>`;
}

/* ---------- tapa (14), membrana (15), pistón de vacío (15), platina de la aguja (7), porta pulverizador (20) ---------- */
function arteTapaDiaf(x,y){
  return `<g filter="url(#cbSombra)"><path d="M${x-62} ${y} v-10 q0 -22 26 -26 h72 q26 4 26 26 v10 Z" fill="url(#cbAlum)" stroke="#2c3236"/>
  <rect x="${x-78}" y="${y-8}" width="156" height="8" rx="3" fill="#c3c9cc" stroke="#2c3236"/>
  <path d="M${x-30} ${y-30} q30 -6 60 0" stroke="#eef1f2" stroke-opacity=".6" stroke-width="2" fill="none"/>
  <circle cx="${x+40}" cy="${y-18}" r="3" fill="#2c3236"/></g>`;
}
function arteDiafragma(x,y){
  return `<g filter="url(#cbSombra)"><path d="M${x-62} ${y-3} h124 v6 h-124 Z" fill="#1b1e20" stroke="#6d777c" stroke-width=".8"/>
  <g class="esq-oculto-arm"><path d="M${x-56} ${y} q12 12 28 12 h56 q16 0 28 -12" fill="none" stroke="#2b2f31" stroke-width="3.5"/>
  <rect x="${x-34}" y="${y+9}" width="68" height="5" rx="2" fill="#3a3f42" stroke="#6d777c" stroke-width=".6"/></g>${toque(x-64,y-9,128,22)}</g>`;
}
function arteCampana(x,y){
  return `<g class="esq-oculto-arm" filter="url(#cbSombra)"><path d="M${x-24} ${y-36} h48 v66 q0 10 -10 10 h-28 q-10 0 -10 -10 Z" fill="url(#cbAcero)" stroke="#2a3034"/>
  <path d="M${x-34} ${y-44} h68 v8 h-68 Z" fill="#aeb6ba" stroke="#2a3034"/>
  <ellipse cx="${x}" cy="${y-36}" rx="16" ry="4" fill="#1b1f22"/>
  <circle cx="${x+12}" cy="${y+30}" r="3.4" fill="#14181a" stroke="#6d777c" stroke-width=".6"/>
  <rect x="${x-3}" y="${y+8}" width="6" height="30" fill="#2a3034" opacity=".6"/></g>`;
}
function arteSoporte(x,y){
  return `<g class="esq-oculto-arm" filter="url(#cbSombra)"><rect x="${x-7}" y="${y-5}" width="14" height="10" rx="2" fill="url(#cbAcero)" stroke="#2a3034"/><circle cx="${x}" cy="${y}" r="2" fill="#1b1f22"/>${toque(x-12,y-12,24,24)}</g>`;
}
function artePulv(x,y){
  return `<g class="esq-oculto-arm" filter="url(#cbSombra)"><rect x="${x-3.5}" y="${y-16}" width="7" height="30" fill="url(#cbLaton)" stroke="#5a4313" stroke-width=".8"/>
  ${[0,1,2].map(k=>`<circle cx="${x}" cy="${y-8+k*7}" r="1.1" fill="#3a2a0a"/>`).join("")}<rect x="${x-6}" y="${y+12}" width="12" height="4" fill="url(#cbLaton)" stroke="#5a4313"/>${toque(x-12,y-18,24,36)}</g>`;
}

/* ---------- piezas propias de la CB 125F: taza con drenaje (4), cebador (17, 8), válvula de corte de aire (9), soporte del cable (16), calentador (11) y su arnés (26) ---------- */
const arteTazaCB=(x,y)=>arteTaza(x,y)+arteTornillo(x+64,y+19,-1,20,0,6);
function arteCebador(x,y){
  return `<g filter="url(#cbSombra)"><rect x="${x-24}" y="${y-12}" width="6" height="24" fill="url(#cbAlumV)" stroke="#2c3236"/>
  <rect x="${x-18}" y="${y-18}" width="36" height="36" rx="5" fill="url(#cbAlum)" stroke="#2c3236"/>
  <circle cx="${x}" cy="${y}" r="7" fill="#1c2124" stroke="#8d969b"/>
  <line x1="${x-12}" y1="${y-13}" x2="${x+12}" y2="${y-13}" stroke="#eef1f2" stroke-opacity=".5" stroke-width="1.5"/>${toque(x-26,y-20,52,40)}</g>`;
}
function arteValvCebo(x,y){
  return `<g filter="url(#cbSombra)"><g class="esq-oculto-arm"><rect x="${x-4}" y="${y+12}" width="8" height="22" rx="3" fill="url(#cbAcero)" stroke="#2a3034"/></g>
  <rect x="${x-6}" y="${y-4}" width="12" height="16" fill="url(#cbAcero)" stroke="#2a3034"/>
  <path d="M${x} ${y-2} l26 -14" stroke="#3a3f42" stroke-width="6" stroke-linecap="round"/>
  <circle cx="${x+26}" cy="${y-16}" r="5" fill="#1b1e20" stroke="#6d777c"/>${toque(x-12,y-26,46,40)}</g>`;
}
function arteCorteAire(x,y){
  return `<g filter="url(#cbSombra)"><path d="M${x+22} ${y-20} h-24 q-18 0 -18 20 q0 20 18 20 h24 Z" fill="url(#cbAlum)" stroke="#2c3236"/>
  <rect x="${x-24}" y="${y-14}" width="6" height="28" rx="2" fill="#c3c9cc" stroke="#2c3236"/>
  <g class="esq-oculto-arm"><path d="M${x-6} ${y-8} l8 4 l-8 4 l8 4" stroke="#9fb0b8" stroke-width="2" fill="none"/><rect x="${x+8}" y="${y-14}" width="3" height="28" fill="#1b1e20"/></g>
  <line x1="${x-8}" y1="${y-15}" x2="${x+18}" y2="${y-15}" stroke="#eef1f2" stroke-opacity=".5" stroke-width="1.5"/>${toque(x-28,y-22,52,44)}</g>`;
}
function arteSoporteCable(x,y){
  return `<g filter="url(#cbSombra)"><path d="M${x-22} ${y+18} v-30 h30 v-8 h14 v14 h-30 v24 Z" fill="url(#cbAcero)" stroke="#2a3034"/>
  <circle cx="${x+15}" cy="${y-17}" r="3" fill="#1b1f22"/>${toque(x-26,y-26,52,48)}</g>`;
}
function arteCalentador(x,y){
  return `<g filter="url(#cbSombra)"><rect x="${x-5}" y="${y-22}" width="10" height="14" fill="url(#cbLaton)" stroke="#5a4313"/>${rosca(x-5,y-21,10,4,3)}
  <path d="M${x-9} ${y-8} h18 v10 h-18 Z" fill="url(#cbAcero)" stroke="#2a3034"/>
  <rect x="${x-4}" y="${y+2}" width="8" height="10" fill="#1b1e20" stroke="#6d777c"/>${toque(x-13,y-24,26,38)}</g>`;
}
function arteArnes(x,y){
  const p=`M${x} ${y} q0 30 -40 36 t-40 30`;
  return `<g filter="url(#cbSombra)"><path d="${p}" stroke="#141617" stroke-width="5" fill="none"/><path d="${p}" stroke="#4a4f53" stroke-width="2" fill="none"/>
  <rect x="${x-96}" y="${y+60}" width="20" height="14" rx="2" fill="#2a2d2f" stroke="#7b8388"/>${toque(x-100,y+20,104,58)}</g>`;
}
/* pares: tornillos de la taza (29); empaque de canto (19) */
const arteTornTaza2=(x,y,dx)=>arteTornTaza(x,y)+arteTornTaza(x+dx,y);
const arteAnilloH=(x,y,r,oc)=>`<g${oc?' class="esq-oculto-arm"':""}><ellipse cx="${x}" cy="${y}" rx="${r}" ry="4.5" fill="none" stroke="#0b0b0b" stroke-width="5"/><ellipse cx="${x}" cy="${y}" rx="${r}" ry="4.5" fill="none" stroke="#4a4a4a" stroke-width="2"/>${toque(x-r-2,y-12,2*r+4,24)}</g>`;

/* ---------- Cómo funciona: corte del carburador de vacío ---------- */
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Corte del carburador de vacío: el acelerador abre la mariposa, el vacío sube el pistón con su membrana y su aguja, y el flotador cierra la entrada de gasolina cuando la taza se llena</title>
  <style>
    #cbf-camp,#cbf-flota{transition:transform .8s cubic-bezier(.5,0,.3,1)}
    #cbf-mar{transition:transform .8s;transform-origin:90px 145px}
    #cbf-res{transition:transform .8s;transform-origin:200px 6px}
    #cbf-diaf{transition:d .8s}
    #cbf-gas{transition:y .8s,height .8s}
    #cbf-acel,#cbf-vacb{transition:width .8s}
    .esq-cbf-on{transition:opacity .5s}
  </style>
  <rect width="900" height="440" fill="#151a1c"/>
  <!-- paso del aire -->
  <rect x="16" y="110" width="444" height="70" fill="#22292c" stroke="#8f989d" stroke-width="2"/>
  <g class="esq-cbf-on" id="cbf-aire"><path d="M450 145 h-90 m12 -9 l-12 9 l12 9" stroke="#7fd0ff" stroke-width="4" fill="none"/><path d="M140 145 h-100 m12 -9 l-12 9 l12 9" stroke="#7fd0ff" stroke-width="4" fill="none"/></g>
  <!-- torre y cámara del diafragma: arriba la tapa (vacío), abajo el aire a presión normal -->
  <rect x="160" y="52" width="80" height="60" fill="#2a3235" stroke="#8f989d" stroke-width="2"/>
  <path d="M110 52 V22 Q110 6 128 6 H272 Q290 6 290 22 V52 Z" fill="#2a3235" stroke="#8f989d" stroke-width="2"/>
  <rect x="110" y="52" width="180" height="14" fill="#262d30" stroke="#8f989d" stroke-width="2"/>
  <path d="M410 110 V60 H290" stroke="#7fd0ff" stroke-width="3" fill="none" stroke-dasharray="6 4" opacity=".75"/>
  <!-- taza con la gasolina -->
  <path d="M60 215 h300 v135 q0 20 -20 20 h-260 q-20 0 -20 -20 Z" fill="#20272a" stroke="#8f989d" stroke-width="2"/>
  <rect id="cbf-gas" x="64" y="246" width="292" height="120" fill="url(#cbGas)"/>
  <!-- pulverizador y boquerel de alta -->
  <rect x="193" y="180" width="14" height="84" fill="#8d6a22" stroke="#f0cf72"/>
  <path d="M187 262 h26 v16 h-26 Z" fill="url(#cbLaton)" stroke="#5a4313"/>
  <!-- boquerel de baja y su conducto, que sale junto a la mariposa -->
  <path d="M100 300 V196 H120 V180" stroke="#f0cf72" stroke-width="7" fill="none"/>
  <rect x="94" y="268" width="12" height="34" fill="url(#cbLaton)" stroke="#5a4313"/>
  <!-- entrada de gasolina y asiento de la aguja del flotador -->
  <path d="M470 197 H310 V206" stroke="#9aa3a8" stroke-width="10" fill="none"/>
  <g class="esq-cbf-on" id="cbf-entra" opacity="0"><path d="M292 206 v22 m-7 -9 l7 9 l7 -9" stroke="#ffd36b" stroke-width="4" fill="none"/></g>
  <g id="cbf-flota"><rect x="230" y="232" width="100" height="30" rx="9" fill="url(#cbPlast)" stroke="#6d6a5e"/>
    <rect x="304" y="206" width="12" height="26" fill="#c9cfd2" stroke="#2a3034"/><path d="M304 206 l6 -6 l6 6 Z" fill="#1d1d1d"/></g>
  <!-- mariposa: la abre el cable del acelerador -->
  <g id="cbf-mar"><rect x="86" y="114" width="8" height="62" rx="3" fill="#c9cfd2" stroke="#2a3034"/></g>
  <circle cx="90" cy="145" r="4" fill="#5d676d"/>
  <!-- campana con su aguja: la sube el vacío -->
  <g id="cbf-camp"><rect x="166" y="52" width="68" height="122" fill="#b6bec2" stroke="#2a3034"/>
    <circle cx="214" cy="164" r="5" fill="#14181a"/>
    <path d="M198 174 h4 l-1 70 h-2 Z" fill="#dfe4e6" stroke="#2a3034" stroke-width=".6"/>
    <g class="esq-cbf-on" id="cbf-vac" opacity="0"><path d="M214 156 V70" stroke="#ff8a7a" stroke-width="3" stroke-dasharray="5 5"/><path d="M207 80 l7 -10 l7 10" stroke="#ff8a7a" stroke-width="3" fill="none"/></g></g>
  <path id="cbf-diaf" d="M110 54 Q150 54 166 54 H234 Q250 54 290 54" stroke="#0d0f10" stroke-width="5" fill="none"/>
  <path id="cbf-res" d="M185 8 L215 14 L185 20 L215 26 L185 32 L215 38 L185 44 L200 50" stroke="#9fb0b8" stroke-width="3" fill="none"/>
  <g class="esq-cbf-on" id="cbf-roto" opacity="0"><path d="M252 44 l10 10 m0 -10 l-10 10" stroke="#ff5d4d" stroke-width="4"/></g>
  <!-- cebador: paso aparte de mezcla rica que entra después de la mariposa -->
  <g class="esq-cbf-on" id="cbf-cebo" opacity="0"><path d="M74 330 V196 H48 V184" stroke="#ffb347" stroke-width="5" fill="none" stroke-dasharray="7 4"/><circle cx="48" cy="170" r="4" fill="#ffb347"/><circle cx="38" cy="160" r="3" fill="#ffb347"/></g>
  <!-- rocío de gasolina -->
  <g class="esq-cbf-on" id="cbf-baja" opacity="0"><circle cx="118" cy="168" r="4" fill="#ffd36b"/><circle cx="108" cy="160" r="3" fill="#ffd36b"/><circle cx="98" cy="152" r="2.5" fill="#ffd36b"/></g>
  <g class="esq-cbf-on" id="cbf-alta" opacity="0"><circle cx="196" cy="165" r="5" fill="#ffd36b"/><circle cx="180" cy="152" r="4" fill="#ffd36b"/><circle cx="160" cy="146" r="4" fill="#ffd36b"/><circle cx="140" cy="140" r="3" fill="#ffd36b"/><circle cx="120" cy="148" r="3" fill="#ffd36b"/></g>
  <g class="esq-cbf-on" id="cbf-rebose" opacity="0"><path d="M352 372 q6 12 0 18 q-6 -6 0 -18Z" fill="#ffd36b"/><path d="M340 392 q5 10 0 15 q-5 -5 0 -15Z" fill="#ffd36b"/></g>
  <!-- rótulos -->
  <text class="esq-fn-et" x="300" y="44">Membrana</text>
  <text class="esq-fn-et" x="300" y="98">Pistón</text>
  <text class="esq-fn-et" x="420" y="98" data-xm="400" data-ym="98">Aire</text>
  <text class="esq-fn-et" x="16" y="56">Al motor</text>
  <text class="esq-fn-et" x="16" y="98">Mariposa</text>
  <text class="esq-fn-et" x="330" y="230" data-xm="320" data-ym="200">Gasolina</text>
  <text class="esq-fn-et" x="16" y="402">Boquerel de baja</text>
  <text class="esq-fn-et" x="190" y="428">Boquerel de alta</text>
  <text class="esq-fn-et" x="262" y="402">Flotador</text>
  <text class="esq-fn-et" x="248" y="196" data-xm="380" data-ym="434">Aguja del flotador</text>
  <path d="M100 384 V304 M206 408 V280 M300 384 V300" stroke="#8f989d" stroke-width="1.5" stroke-dasharray="3 3"/>
  <g id="fnCorte">
    <text id="cbf-pct" class="esq-fn-et" x="500" y="164">Acelerador 0 %</text>
    <rect x="500" y="176" width="280" height="26" rx="6" fill="#22292c" stroke="#5d676d"/>
    <rect id="cbf-acel" x="504" y="180" width="0" height="18" rx="3" fill="#e2b33f"/>
    <text class="esq-fn-et" x="500" y="246">Vacío sobre la membrana</text>
    <rect x="500" y="258" width="280" height="26" rx="6" fill="#22292c" stroke="#5d676d"/>
    <rect id="cbf-vacb" x="504" y="262" width="0" height="18" rx="3" fill="#ff8a7a"/>
    <text class="esq-fn-et" x="500" y="324">Cebador (paso naranja)</text>
    <text id="cbf-est" class="esq-fn-et" x="500" y="370">En reposo</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const c=(v,m)=>Math.max(0,Math.min(m||1,v));
  const a=c(s.acel||0), v=c(s.vacio||0), n=c(s.nivel==null?1:s.nivel,1.15), r=f(v*34);
  $("cbf-camp").style.transform=`translate(0px,${-r}px)`;
  $("cbf-res").style.transform=`scaleY(${((46-r)/46).toFixed(3)})`;
  $("cbf-diaf").setAttribute("d",`M110 54 Q150 54 166 ${f(54-r)} H234 Q250 54 290 54`);
  $("cbf-mar").style.transform=`rotate(${f(8+a*76)}deg)`;
  const top=366-n*120; $("cbf-gas").setAttribute("y",f(top)); $("cbf-gas").setAttribute("height",f(370-top));
  $("cbf-flota").style.transform=`translate(0px,${f((1-Math.min(n,1))*120)}px)`;
  $("cbf-acel").setAttribute("width",f(a*272)); $("cbf-vacb").setAttribute("width",f(v*272));
  $("cbf-pct").textContent="Acelerador "+Math.round(a*100)+" %";
  $("cbf-est").textContent=s.estado||"";
  $("cbf-aire").style.opacity=s.aire===false?0:1;
  for(const k of ["entra","baja","alta","rebose","vac","roto","cebo"]) $("cbf-"+k).style.opacity=s[k]?1:0;
}
return {defs:DEFS,arteCuerpo,arteTaza,arteTazaCB,arteOringLado,arteTornillo,arteTornTaza,arteTapaDiaf,arteDiafragma,arteCampana,arteAguja,arteChicle,arteBoquerel,arteAgujaFlota,arteFlota,arteTornTaza2,arteAnilloH,arteSoporte,artePulv,arteCebador,arteValvCebo,arteCorteAire,arteSoporteCable,arteCalentador,arteArnes,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
