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
