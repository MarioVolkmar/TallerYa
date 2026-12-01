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
