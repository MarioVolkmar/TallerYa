/* Arte de la culata y el cilindro de la Yamaha Crypton FI 115 (BF24), fig. 1 del catálogo Yamaha Colombia: dibujos propios de TallerYa.
   Parte de la lámina hermana cb125f-culata (DEFS, culata, bujía, guías, empaque y «Cómo funciona»); tapa, cilindro y empaques nuevos. */
window.ESQ_ARTE=window.ESQ_ARTE||{};
ESQ_ARTE["crypton-culata"]=(function(){
const f=n=>Math.round(n*10)/10;
const AT=[0.5,-0.32];
function extruir(d,t,pasos,fill){pasos=Math.max(pasos,Math.round(t/4));let r=`<path d="${d}" transform="translate(${f(AT[0]*t)} ${f(AT[1]*t)})" fill="${fill}" stroke="#23282b" stroke-width="1.2"/>`;for(let i=pasos-1;i>=1;i--)r+=`<path d="${d}" transform="translate(${f(AT[0]*t*i/pasos)} ${f(AT[1]*t*i/pasos)})" fill="${fill}"/>`;return r}
const DEFS=`
<linearGradient id="hcAlum" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e6e8"/><stop offset=".45" stop-color="#a7afb4"/><stop offset=".75" stop-color="#c6ccd0"/><stop offset="1" stop-color="#626a6f"/></linearGradient>
<linearGradient id="hcAlumOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#40474b"/></linearGradient>
<linearGradient id="hcNegro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6a7177"/><stop offset=".5" stop-color="#3a3f44"/><stop offset="1" stop-color="#1b1e21"/></linearGradient>
<linearGradient id="hcCeram" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#dfe2e4"/><stop offset="1" stop-color="#a9afb3"/></linearGradient>
<linearGradient id="hcAcero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9ecee"/><stop offset=".5" stop-color="#9aa2a7"/><stop offset="1" stop-color="#5a6166"/></linearGradient>
<linearGradient id="hcHierro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6a7378"/><stop offset="1" stop-color="#1e2326"/></linearGradient>
<linearGradient id="hcHierroAl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a9398"/><stop offset="1" stop-color="#3c4347"/></linearGradient>
<linearGradient id="hcPlata" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1f3f4"/><stop offset=".5" stop-color="#b9c0c4"/><stop offset="1" stop-color="#727a7f"/></linearGradient>
<filter id="hcSombra" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".55"/></filter>
<linearGradient id="hcBronce" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a6a32"/><stop offset=".5" stop-color="#e0b866"/><stop offset="1" stop-color="#7a5a26"/></linearGradient>
<linearGradient id="hcCaucho" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a5055"/><stop offset="1" stop-color="#16191b"/></linearGradient>
`;
/* ---------- culata (1): aluminio con aletas de enfriamiento por aire, vista de tres cuartos ---------- */
const HC=[450,395];
function arteCulata(){
  const [x,y]=HC,w=240,h=110,x0=x-w/2,y0=y-h/2,P=`M${x0+10} ${y0} L${x0+w-10} ${y0} Q${x0+w} ${y0} ${x0+w} ${y0+10} L${x0+w} ${y0+h} L${x0} ${y0+h} L${x0} ${y0+10} Q${x0} ${y0} ${x0+10} ${y0} Z`;
  let al="";for(let k=0;k<6;k++){const yy=y0+22+k*15;al+=`<rect x="${x0-8}" y="${yy}" width="${w+16}" height="7" rx="3" fill="url(#hcAlum)" stroke="#23282b" stroke-width="1"/><path d="M${x0-4} ${yy+1.5} L${x0+w+4} ${yy+1.5}" stroke="#fff" stroke-opacity=".5" stroke-width="1.4"/>`;}
  return `<g filter="url(#hcSombra)">
    ${extruir(P,60,6,"#5f686e")}
    <path d="${P}" fill="url(#hcAlum)" stroke="#23282b" stroke-width="1.6"/>
    <path d="M${x0} ${y0} L${x0+30} ${y0-19} L${x0+w+30} ${y0-19} L${x0+w} ${y0} Z" fill="#8d969b" stroke="#23282b"/>
    <path d="M${x0+14} ${y0-3} L${x0+38} ${y0-16} L${x0+w+18} ${y0-16} L${x0+w-8} ${y0-3} Z" fill="#2b3034" stroke="#5f676c"/>
    ${al}
    <path d="M${x0+18} ${y0+6} L${x0+w-18} ${y0+6}" stroke="#fff" stroke-opacity=".6" stroke-width="2.2"/>
    <ellipse cx="${x-65}" cy="${y0+h-8}" rx="22" ry="12" fill="#15181a" stroke="#8b949a" stroke-width="2"/>
    <text x="${x-65}" y="${y0+h+14}" font-size="10" fill="#c9ced1" text-anchor="middle" font-family="sans-serif">escape</text>
  </g>`;
}
/* ---------- tapa de la culata (7): tapa de aluminio sobre los balancines, con dos tornillos ---------- */
const TP=[468,316];
function arteTapa(){
  const [x,y]=TP,P=`M${x-96} ${y+18} L${x-84} ${y-14} Q${x-80} ${y-22} ${x-70} ${y-22} L${x+70} ${y-22} Q${x+80} ${y-22} ${x+84} ${y-14} L${x+96} ${y+18} Z`;
  return `<g filter="url(#hcSombra)">
    ${extruir(P,30,5,"#6b747a")}
    <path d="${P}" fill="url(#hcPlata)" stroke="#23282b" stroke-width="1.5"/>
    <path d="M${x-40} ${y-18} L${x+40} ${y-18} L${x+46} ${y+4} L${x-46} ${y+4} Z" fill="url(#hcAlumOsc)" stroke="#5f676c"/>
    ${[-58,58].map(d=>`<ellipse cx="${x+d}" cy="${y-8}" rx="12" ry="6" fill="#8d969b" stroke="#23282b"/>`).join("")}
    <path d="M${x-80} ${y-17} L${x+80} ${y-17}" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>
    <path d="M${x-96} ${y+18} L${x+96} ${y+18}" stroke="#23282b" stroke-width="2"/>
  </g>`;
}
/* ---------- empaque de la tapa (10): cordón de caucho con la forma del borde de la tapa; armado no se ve ---------- */
function arteEmpaqueTapa(){
  const [x,y]=[TP[0],TP[1]+20];
  return `<g class="esq-oculto-arm" filter="url(#hcSombra)">
    <path d="M${x-96} ${y+4} L${x+96} ${y+4} L${x+112} ${y-8} L${x-80} ${y-8} Z" fill="none" stroke="url(#hcCaucho)" stroke-width="6" stroke-linejoin="round"/>
    <path d="M${x-96} ${y+4} L${x+96} ${y+4} L${x+112} ${y-8} L${x-80} ${y-8} Z" fill="none" stroke="#6a7177" stroke-width="1"/>
  </g>`;
}
/* ---------- guías de válvula (2, dos piezas): tubitos de bronce metidos a presión; armadas no se ven ---------- */
function arteGuia(x,y){
  return `<rect x="${x-5}" y="${y-22}" width="10" height="44" rx="2" fill="url(#hcBronce)" stroke="#5a4320"/>
    <rect x="${x-7}" y="${y-8}" width="14" height="3" fill="#c9ced1" stroke="#4b5256" stroke-width=".8"/>
    <ellipse cx="${x}" cy="${y-22}" rx="5" ry="2" fill="#2b2216"/>`;
}
const arteGuias=()=>`<g class="esq-oculto-arm" filter="url(#hcSombra)">${arteGuia(410,350)}${arteGuia(490,350)}</g>`;
/* ---------- bujía (12): de lado, entra inclinada en la culata ---------- */
function arteBujia(){
  const x=356,y=262;
  return `<g filter="url(#hcSombra)" transform="rotate(20 ${x} ${y+40})">
    <rect x="${x-3}" y="${y-8}" width="6" height="10" rx="1.5" fill="url(#hcAcero)" stroke="#2b3135"/>
    <rect x="${x-6}" y="${y}" width="12" height="28" rx="3" fill="url(#hcCeram)" stroke="#8a9196"/>
    <path d="M${x-6} ${y+8} L${x+6} ${y+8} M${x-6} ${y+14} L${x+6} ${y+14} M${x-6} ${y+20} L${x+6} ${y+20}" stroke="#9aa1a6" stroke-width="1"/>
    <rect x="${x-10}" y="${y+28}" width="20" height="16" rx="1.5" fill="url(#hcAcero)" stroke="#2b3135"/>
    <path d="M${x-4} ${y+28} L${x-4} ${y+44} M${x+4} ${y+28} L${x+4} ${y+44}" stroke="#2b3135" stroke-opacity=".6"/>
    <rect x="${x-11}" y="${y+44}" width="22" height="3" rx="1" fill="#c9ced1" stroke="#2b3135" stroke-width=".8"/>
    <rect x="${x-6}" y="${y+47}" width="12" height="17" fill="url(#hcAcero)" stroke="#2b3135"/>
    <path d="M${x-6} ${y+50} L${x+6} ${y+52} M${x-6} ${y+55} L${x+6} ${y+57} M${x-6} ${y+60} L${x+6} ${y+62}" stroke="#4b5256"/>
    <path d="M${x-1} ${y+64} L${x-1} ${y+70} M${x+4} ${y+64} L${x+4} ${y+70} L${x+1} ${y+70}" stroke="#c9ced1" stroke-width="1.6" fill="none"/>
  </g>`;
}
/* ---------- empaques planos (13 culata, 17 base): lámina vista de canto en perspectiva con el hueco del cilindro ---------- */
function empaque(x,y,a){
  return `<g filter="url(#hcSombra)">
    <path d="M${x-a} ${y+8} L${x+a} ${y+8} L${x+a+30} ${y-12} L${x-a+30} ${y-12} Z" fill="url(#hcAcero)" stroke="#2b3135" stroke-width="1.2"/>
    <ellipse cx="${x+15}" cy="${y-2}" rx="${Math.round(a*0.52)}" ry="7" fill="#1a1d20" stroke="#c9ced1" stroke-width="1.4"/>
    <path d="M${x-a} ${y+8} L${x+a} ${y+8} L${x+a} ${y+11} L${x-a} ${y+11} Z" fill="#5a6166"/>
  </g>`;
}
const arteEmpaque=()=>empaque(450,459,120);
const arteEmpaqueBase=()=>empaque(450,572,96);
/* ---------- cilindro (16): bloque de aluminio con aletas y el túnel de la cadena de distribución a la derecha ---------- */
function arteCilindro(){
  const x=450,y0=466,w=196,h=92,x0=x-w/2,P=`M${x0} ${y0} L${x0+w} ${y0} L${x0+w} ${y0+h} L${x0} ${y0+h} Z`;
  let al="";for(let k=0;k<4;k++){const yy=y0+8+k*22;al+=`<rect x="${x0-10}" y="${yy}" width="${w+20}" height="12" rx="4" fill="url(#hcHierroAl)" stroke="#23282b" stroke-width="1"/><path d="M${x0-6} ${yy+1.5} L${x0+w+6} ${yy+1.5}" stroke="#fff" stroke-opacity=".5" stroke-width="1.4"/>`;}
  return `<g filter="url(#hcSombra)">
    ${extruir(P,56,6,"#5f686e")}
    <path d="${P}" fill="url(#hcHierro)" stroke="#23282b" stroke-width="1.6"/>
    ${al}
    <rect x="${x0+w-34}" y="${y0+2}" width="26" height="${h-4}" rx="3" fill="#23282b" stroke="#5f676c"/>
  </g>`;
}
const C1=[235,350], R1=34, L1=120;
const leva1=(cx,cy)=>`M${cx-12} ${cy} A12 12 0 0 1 ${cx+12} ${cy} L${cx+5} ${cy+22} A5.5 5.5 0 0 1 ${cx-5} ${cy+22} Z`;
const TIEMPOS=[["Admisión","#4f8fc0"],["Compresión","#2f6aa0"],["Fuerza","#f08a24"],["Escape","#7a7f84"]];
const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Corte del cilindro y la culata con los cuatro tiempos: el cigüeñal gira, el pistón sube y baja, las levas abren las válvulas de admisión y de escape por turnos, la bujía hace la chispa y las aletas pasan el calor al aire; a la derecha, el ángulo del cigüeñal de 0 a 720° y la punta de la bujía</title>
  <style>
    @keyframes esqhfluye{to{stroke-dashoffset:-30}}
    .esq-fh-agua{stroke-dasharray:8 22;animation:esqhfluye 1s linear infinite;transition:opacity .6s}
    #fh-chispa,#fh-chispa2,#fh-gap,#fh-portA,#fh-portE{transition:opacity .25s}
    @media(max-width:700px){#fh-der{transform:translate(-480px,430px)}}
    @media(prefers-reduced-motion:reduce){.esq-fh-agua{animation:none!important}}
  </style>
  <defs>
    <linearGradient id="fhAcero" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9ecee"/><stop offset=".5" stop-color="#9aa2a7"/><stop offset="1" stop-color="#5a6166"/></linearGradient>
    <linearGradient id="fhAlum" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e6e8"/><stop offset=".45" stop-color="#a7afb4"/><stop offset=".75" stop-color="#c6ccd0"/><stop offset="1" stop-color="#626a6f"/></linearGradient>
    <linearGradient id="fhAlumOsc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ba3a8"/><stop offset="1" stop-color="#40474b"/></linearGradient>
    <linearGradient id="fhCeram" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#dfe2e4"/><stop offset="1" stop-color="#a9afb3"/></linearGradient>
    <linearGradient id="fhCorte" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2125"/><stop offset="1" stop-color="#101417"/></linearGradient>
    <linearGradient id="fhPiston" x1="0" x2="1"><stop offset="0" stop-color="#6c7479"/><stop offset=".5" stop-color="#dfe3e5"/><stop offset="1" stop-color="#6c7479"/></linearGradient>
    <linearGradient id="fhAgua" x1="0" x2="1"><stop offset="0" stop-color="#1f5a80"/><stop offset=".5" stop-color="#4aa3d8"/><stop offset="1" stop-color="#1f5a80"/></linearGradient>
    <radialGradient id="fhLlama" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#fff1b0"/><stop offset=".4" stop-color="#f08a24"/><stop offset="1" stop-color="#9c2f14"/></radialGradient>
  </defs>
  <text class="esq-fn-et esq-claro" x="14" y="30">Cilindro en corte</text>
  <!-- cilindro con aletas -->
  <rect x="128" y="138" width="214" height="166" fill="url(#fhAlumOsc)" stroke="#5a6266" stroke-width="2"/>
  <rect x="104" y="150" width="26" height="9" rx="3" fill="#9aa3a8" stroke="#5a6266"/><rect x="104" y="174" width="26" height="9" rx="3" fill="#9aa3a8" stroke="#5a6266"/><rect x="104" y="198" width="26" height="9" rx="3" fill="#9aa3a8" stroke="#5a6266"/><rect x="104" y="222" width="26" height="9" rx="3" fill="#9aa3a8" stroke="#5a6266"/><rect x="104" y="246" width="26" height="9" rx="3" fill="#9aa3a8" stroke="#5a6266"/><rect x="104" y="270" width="26" height="9" rx="3" fill="#9aa3a8" stroke="#5a6266"/>
  <rect x="340" y="150" width="26" height="9" rx="3" fill="#9aa3a8" stroke="#5a6266"/><rect x="340" y="174" width="26" height="9" rx="3" fill="#9aa3a8" stroke="#5a6266"/><rect x="340" y="198" width="26" height="9" rx="3" fill="#9aa3a8" stroke="#5a6266"/><rect x="340" y="222" width="26" height="9" rx="3" fill="#9aa3a8" stroke="#5a6266"/><rect x="340" y="246" width="26" height="9" rx="3" fill="#9aa3a8" stroke="#5a6266"/><rect x="340" y="270" width="26" height="9" rx="3" fill="#9aa3a8" stroke="#5a6266"/>
  <rect x="160" y="138" width="150" height="166" fill="url(#fhCorte)"/>
  <path class="esq-fh-agua" id="fh-aguaF" d="M96,292 L96,150 M374,150 L374,292" stroke="#f3f7fa" stroke-width="3" fill="none" opacity="0"/>
  <!-- cárter con el cigüeñal -->
  <path d="M120,304 L350,304 L350,370 Q350,412 300,412 L170,412 Q120,412 120,370 Z" fill="url(#fhAlumOsc)" stroke="#5a6266" stroke-width="2"/>
  <path d="M132,306 L338,306 L338,368 Q338,400 298,400 L172,400 Q132,400 132,368 Z" fill="url(#fhCorte)"/>
  <g id="fh-cig"><path d="M${C1[0]-48},${C1[1]} A48 48 0 0 0 ${C1[0]+48},${C1[1]} L${C1[0]+24},${C1[1]} A24 24 0 0 1 ${C1[0]-24},${C1[1]} Z" fill="url(#fhAlum)" stroke="#2a2f33"/></g>
  <!-- gas en la cámara (color según el tiempo) -->
  <rect id="fh-gas" x="160" y="140" width="150" height="40" fill="#4f8fc0" opacity=".6"/>
  <!-- biela y pistón -->
  <line id="fh-biela" x1="235" y1="316" x2="235" y2="196" stroke="#a7afb4" stroke-width="13" stroke-linecap="round"/>
  <circle id="fh-muneq" cx="235" cy="316" r="10" fill="#9aa3a8" stroke="#2a2f33"/>
  <circle cx="${C1[0]}" cy="${C1[1]}" r="11" fill="url(#fhAcero)" stroke="#2a2f33"/>
  <g id="fh-piston"><rect x="164" y="166" width="142" height="54" rx="4" fill="url(#fhPiston)" stroke="#40474c"/><line x1="164" y1="176" x2="306" y2="176" stroke="#40474c"/><line x1="164" y1="183" x2="306" y2="183" stroke="#40474c"/><circle cx="235" cy="196" r="7" fill="#59646a"/></g>
  <!-- culata con los ductos, las válvulas, las levas y la bujía -->
  <path d="M112,138 L112,74 Q235,46 358,74 L358,138 Z" fill="url(#fhAlumOsc)" stroke="#9aa2a7" stroke-width="2"/>
  <path d="M112,100 L170,100 L196,136" fill="none" stroke="#101417" stroke-width="18"/>
  <path d="M358,100 L300,100 L274,136" fill="none" stroke="#101417" stroke-width="18"/>
  <path id="fh-portA" d="M112,100 L170,100 L196,136" fill="none" stroke="#4f8fc0" stroke-width="10" opacity="0"/>
  <path id="fh-portE" d="M358,100 L300,100 L274,136" fill="none" stroke="#7a7f84" stroke-width="10" opacity="0"/>
  <path class="esq-fh-agua" id="fh-aguaC" d="M140,126 Q235,96 330,126" stroke="#f3f7fa" stroke-width="5" fill="none" opacity="0"/>
  <g id="fh-vadm"><rect x="194" y="56" width="6" height="80" fill="url(#fhAcero)"/><path d="M180,140 L214,140 L203,132 L191,132 Z" fill="#c9ced1" stroke="#40474c"/></g>
  <g id="fh-vesc"><rect x="270" y="56" width="6" height="80" fill="url(#fhAcero)"/><path d="M256,140 L290,140 L279,132 L267,132 Z" fill="#c9ced1" stroke="#40474c"/></g>
  <path id="fh-levaA" d="${leva1(197,40)}" fill="url(#fhAcero)" stroke="#2a2f33"/>
  <path id="fh-levaE" d="${leva1(273,40)}" fill="url(#fhAcero)" stroke="#2a2f33"/>
  <circle cx="197" cy="40" r="4" fill="#3a4246"/><circle cx="273" cy="40" r="4" fill="#3a4246"/>
  <rect x="229" y="22" width="12" height="44" rx="3" fill="url(#fhCeram)" stroke="#9aa2a7"/>
  <rect x="226" y="66" width="18" height="16" fill="url(#fhAcero)"/><rect x="231" y="82" width="8" height="54" fill="#9aa2a7"/>
  <path id="fh-chispa" d="M235,138 L227,152 L236,149 L230,166 L246,144 L237,147 Z" fill="#ffd54a" opacity="0"/>
  <text class="esq-fn-et" x="14" y="88">Admisión</text>
  <text class="esq-fn-et" x="362" y="88">Escape</text>
  <text class="esq-fn-et" x="252" y="22">Bujía</text>
  <text class="esq-fn-et" x="296" y="50">Levas</text>
  <text class="esq-fn-et" x="4" y="320">Aletas: aire</text>
  <text class="esq-fn-et" x="346" y="232">Pistón</text>
  <text class="esq-fn-et" x="356" y="380">Cigüeñal</text>
  <g id="fh-der">
    <!-- ángulo del cigüeñal: dos vueltas = un ciclo -->
    <rect x="490" y="12" width="400" height="190" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="38">Ángulo del cigüeñal</text>
    <text class="esq-fn-et esq-claro" id="fh-ang" x="504" y="76">0°</text>
    <text class="esq-fn-et esq-claro" id="fh-fase" x="600" y="76">Admisión</text>
    ${TIEMPOS.map(([n,c],i)=>`<rect x="${504+i*93}" y="94" width="93" height="26" fill="${c}" opacity=".85" stroke="#161b1e" stroke-width="2"/>`).join("")}
    ${["Adm.","Comp.","Fuerza","Esc."].map((n,i)=>`<text class="esq-fn-et" x="${550+i*93}" y="146" text-anchor="middle">${n}</text>`).join("")}
    <g id="fh-marca"><path d="M504,90 L497,80 L511,80 Z" fill="#f2e6c8"/><line x1="504" y1="90" x2="504" y2="124" stroke="#f2e6c8" stroke-width="3"/></g>
    <text class="esq-fn-et" x="504" y="182">0°</text>
    <text class="esq-fn-et" x="690" y="182" text-anchor="middle">360°</text>
    <text class="esq-fn-et" x="876" y="182" text-anchor="end">720°</text>
    <!-- la bujía de cerca -->
    <rect x="490" y="214" width="400" height="218" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="240">La bujía, de cerca</text>
    <rect x="562" y="252" width="36" height="64" rx="6" fill="url(#fhCeram)" stroke="#9aa2a7"/>
    <path d="M550,316 L610,316 L614,334 L610,352 L550,352 L546,334 Z" fill="url(#fhAcero)" stroke="#40474c"/>
    <rect x="562" y="352" width="36" height="40" fill="url(#fhAcero)" stroke="#40474c"/>
    ${[358,366,374,382].map(y=>`<line x1="562" y1="${y}" x2="598" y2="${y+4}" stroke="#59646a" stroke-width="2"/>`).join("")}
    <rect x="576" y="392" width="8" height="12" fill="#c9ced1"/>
    <path d="M596,392 L604,392 L604,418 L572,418 L572,412 L598,412 L598,392 Z" fill="#c9ced1" stroke="#59646a"/>
    <path id="fh-gap" d="M566,404 L594,404 M566,412 L594,412" stroke="#ffd54a" stroke-width="2" opacity=".35"/>
    <path id="fh-chispa2" d="M580,404 L576,408 L583,407 L579,412" stroke="#ffd54a" stroke-width="3" fill="none" opacity="0"/>
    <text class="esq-fn-et" x="632" y="290">NGK CR6HSA</text>
    <text class="esq-fn-et" x="632" y="380">Separación</text>
    <text class="esq-fn-et esq-claro" x="632" y="408">0,6–0,7 mm</text>
  </g>
</svg>`;
const GAS1=a=>a<180?["#4f8fc0",.55]:a<345?["#2f6aa0",.55+.3*(a-180)/165]:a<480?["url(#fhLlama)",.9]:a<540?["#f08a24",.6]:["#7a7f84",.5];
let est1={ang:0,anim:0};
function dibujar1(ang){
  const $=id=>document.getElementById(id); if(!$("fh-cig"))return;
  const a=((ang%720)+720)%720, r=a*Math.PI/180, px=C1[0]+R1*Math.sin(r), py=C1[1]-R1*Math.cos(r);
  const pinY=py-Math.sqrt(L1*L1-Math.pow(px-C1[0],2)), top=pinY-30;
  $("fh-cig").setAttribute("transform",`rotate(${f(a)} ${C1[0]} ${C1[1]})`);
  $("fh-muneq").setAttribute("cx",f(px));$("fh-muneq").setAttribute("cy",f(py));
  $("fh-biela").setAttribute("x1",f(px));$("fh-biela").setAttribute("y1",f(py));$("fh-biela").setAttribute("y2",f(pinY));
  $("fh-piston").setAttribute("transform",`translate(0 ${f(pinY-196)})`);
  const g=$("fh-gas"),[col,op]=GAS1(a);g.setAttribute("height",f(Math.max(4,top-140)));g.setAttribute("fill",col);g.setAttribute("opacity",op);
  // levas: una vuelta cada dos del cigüeñal; la válvula baja cuando el lóbulo la empuja
  // tiempos ideales de 180°, más el cruce: la admisión empieza a abrir a 690° y el escape termina de cerrar a 20° (las dos abiertas un instante)
  const liftA=a<=180?12*Math.sin(Math.PI*a/180):a>=690?4*(a-690)/30:0, liftE=a>=540?12*Math.sin(Math.PI*(a-540)/180):a<20?4*(20-a)/20:0;
  $("fh-levaA").setAttribute("transform",`rotate(${f((a-90)/2)} 197 40)`);$("fh-levaE").setAttribute("transform",`rotate(${f((a-630)/2)} 273 40)`);
  $("fh-vadm").setAttribute("transform",`translate(0 ${f(liftA)})`);$("fh-vesc").setAttribute("transform",`translate(0 ${f(liftE)})`);
  $("fh-portA").style.opacity=liftA>1?.9:0;$("fh-portE").style.opacity=liftE>1?.9:0;
  const chispa=a>=335&&a<=365;$("fh-chispa").style.opacity=chispa?1:0;$("fh-chispa2").style.opacity=chispa?1:0;$("fh-gap").style.opacity=chispa?1:.35;
  $("fh-marca").setAttribute("transform",`translate(${f(372*a/720)} 0)`);
  $("fh-ang").textContent=Math.round(a)+"°";$("fh-fase").textContent=TIEMPOS[Math.min(3,Math.floor(a/180))][0]+(liftA>1&&liftE>1?" · cruce":"");
}
function fnAplicar(s,$){
  const quieto=matchMedia("(prefers-reduced-motion:reduce)").matches;
  ["fh-aguaF","fh-aguaC"].forEach(id=>$(id).style.opacity=s.agua?1:0);
  clearTimeout(est1.anim);
  const ini=est1.ang, fin=s.ang, t0=performance.now(), dur=quieto?0:Math.min(1600,300+Math.abs(fin-ini)*3);
  // temporizador y no requestAnimationFrame: así termina aunque la pestaña esté oculta
  const paso=()=>{const p=dur?Math.min(1,(performance.now()-t0)/dur):1, e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;est1.ang=ini+(fin-ini)*e;dibujar1(est1.ang);
    if(p<1)est1.anim=setTimeout(paso,16)};
  paso();
}
return {defs:DEFS,arteCulata,arteTapa,arteEmpaqueTapa,arteGuias,arteBujia,arteEmpaque,arteEmpaqueBase,arteCilindro,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
