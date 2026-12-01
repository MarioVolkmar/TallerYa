/* ---------- tambor centrífugo (2): cara cerrada hacia ti, borde hondo y el piñón primario atrás ---------- */
function arteTambor(x,y){
  const [gx,gy]=atras(x,y,30);
  let s=`<g filter="url(#akSombra)">${extruir(dentado(gx,gy,18,26,32),7,"#3d454a")}
    <path d="${dentado(gx,gy,18,26,32)}" fill="url(#akAcero)" stroke="#262c30" stroke-width=".8"/>
    ${cil(x,y,56,24,"url(#akCampana)","url(#akLado)")}
    <circle cx="${x}" cy="${y}" r="47" fill="none" stroke="#6c7479" stroke-width="1.5"/>
    <circle cx="${x}" cy="${y}" r="20" fill="url(#akAlum)" stroke="#2b3135"/><circle cx="${x}" cy="${y}" r="9" fill="#0e1113"/>`;
  for(let k=0;k<6;k++){const a=rad(k*60+15);s+=`<circle cx="${f(x+33*Math.cos(a))}" cy="${f(y+33*Math.sin(a))}" r="4" fill="#1b2023"/>`}
  return s+`<path d="M${x-42} ${y-30} A52 52 0 0 1 ${x+4} ${y-51}" fill="none" stroke="#fff" stroke-opacity=".26" stroke-width="5" stroke-linecap="round"/></g>`;
}
function arco(cx,cy,r1,r2,a0,a1){const P=(r,a)=>`${f(cx+r*Math.cos(rad(a)))} ${f(cy+r*Math.sin(rad(a)))}`;
  return `M${P(r1,a0)} A${r1} ${r1} 0 0 1 ${P(r1,a1)} L${P(r2,a1)} A${r2} ${r2} 0 0 0 ${P(r2,a0)} Z`}
/* ---------- soporte de zapatas (3): plato con tres zapatas de forro café que se abren con las rpm (va dentro del tambor) ---------- */
function arteSoporte(x,y){
  let s=`<g class="esq-oculto-arm" filter="url(#akSombra)">${cil(x,y,22,10,"url(#akAcero)","url(#akLado)")}
    <circle cx="${x}" cy="${y}" r="9" fill="url(#akEstrias)"/>`;
  for(let k=0;k<3;k++){const a0=k*120+12, a1=a0+96;
    s+=`<path d="${arco(x,y,34,48,a0,a1)}" fill="#7d858a" stroke="#2b3135"/><path d="${arco(x,y,43,48,a0+4,a1-4)}" fill="url(#akFric)"/>
      <circle cx="${f(x+28*Math.cos(rad(a0+10)))}" cy="${f(y+28*Math.sin(rad(a0+10)))}" r="4" fill="#d4d9dc" stroke="#2b3135"/>`}
  return s+`</g>`;
}
/* ---------- copa del embrague unidireccional (6): anillo con rampas por dentro ---------- */
function arteCopa(x,y){
  let s=`<g class="esq-oculto-arm" filter="url(#akSombra)">${cil(x,y,27,8,"url(#akAlum)","url(#akLado)")}<circle cx="${x}" cy="${y}" r="17" fill="#14181a"/>`;
  for(let k=0;k<3;k++){const a=rad(k*120+40);s+=`<path d="M${f(x+17*Math.cos(a))} ${f(y+17*Math.sin(a))} L${f(x+23*Math.cos(a+.5))} ${f(y+23*Math.sin(a+.5))}" stroke="#5d666b" stroke-width="3"/>`}
  for(let k=0;k<3;k++){const a=rad(k*120+90);s+=`<circle cx="${f(x+22*Math.cos(a))}" cy="${f(y+22*Math.sin(a))}" r="2.6" fill="#20262a"/>`}
  return s+`</g>`;
}
/* ---------- jaula (7): aro delgado con tres ventanas para los rodillos ---------- */
function arteJaula(x,y){
  let s=`<g class="esq-oculto-arm">${cil(x,y,21,6,"#c9a227","#7a6418")}<circle cx="${x}" cy="${y}" r="15" fill="#14181a"/>`;
  for(let k=0;k<3;k++){const a=k*120+40, cx=x+18*Math.cos(rad(a)), cy=y+18*Math.sin(rad(a));
    s+=`<rect x="${f(cx-3)}" y="${f(cy-5)}" width="6" height="10" rx="1.5" fill="#14181a" transform="rotate(${a} ${f(cx)} ${f(cy)})"/>`}
  return s+`</g>`;
}
/* ---------- esfera (27): la bola de acero entre las dos varillas ---------- */
function arteEsfera(x,y){
  return `<g class="esq-oculto-arm"><circle cx="${x}" cy="${y}" r="6" fill="url(#akCromo)" stroke="#2b3135" stroke-width=".8"/><circle cx="${x-2}" cy="${y-2}" r="1.8" fill="#fff" fill-opacity=".7"/></g>`;
}

/* ---------- «Cómo funciona»: corte del multidisco (izquierda) y, de frente, el centrífugo del cigüeñal (derecha) ---------- */
const CY=170;   // eje de la caja en el corte
function discos(){
  let s="";
  for(let i=0;i<4;i++){const xf=150+i*22;
    s+=`<g class="esq-akf-d" data-i="${i}" style="transition:transform .6s"><rect x="${xf}" y="${CY-96}" width="7" height="192" rx="2" fill="url(#akfFric)" stroke="#2b2119"/></g>`;}
  for(let i=0;i<3;i++){const xm=161+i*22;
    s+=`<g class="esq-akf-d" data-i="${i+.5}" style="transition:transform .6s"><rect x="${xm}" y="${CY-80}" width="5" height="160" fill="#b8bfc3" stroke="#4f585e"/></g>`;}
  return s;
}
function zapatas(){let s="";for(let k=0;k<3;k++){const a=k*120-90;
  s+=`<g class="esq-akf-zap" data-a="${a}" style="transition:transform .6s"><path d="${arco(704,190,38,50,a-48,a+48)}" fill="#7d858a" stroke="#2b3135"/><path d="${arco(704,190,45,50,a-44,a+44)}" fill="url(#akfFric)"/></g>`}return s}
const FN_SVG=`<svg id="fn" viewBox="0 0 900 320" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Corte del multidisco del Crypton (campana, discos, cubo, plato de presión, resortes y la varilla que los separa) y, a la derecha, el embrague centrífugo del cigüeñal con sus zapatas, el tambor y las rpm</title>
  <defs>
    <pattern id="akfFric" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#6b5442"/><circle cx="1.5" cy="2" r=".8" fill="#9a8068"/></pattern><pattern id="akEstriasF" width="16" height="6" patternUnits="userSpaceOnUse"><rect width="16" height="6" fill="#8c959a"/><rect width="8" height="6" fill="#5d666b"/></pattern>
  </defs>
  <rect x="10" y="${CY-9}" width="300" height="18" rx="3" fill="#59646a"/>
  <text class="esq-fn-et" x="14" y="${CY+36}">Eje de</text><text class="esq-fn-et" x="14" y="${CY+58}">la caja</text>
  <g id="akf-corona">
    <path d="M118 ${CY-112} L270 ${CY-112} L270 ${CY-102} L130 ${CY-102} L130 ${CY+102} L270 ${CY+102} L270 ${CY+112} L118 ${CY+112} Z" fill="#59646a" stroke="#2b3135"/>
    <rect x="104" y="${CY-124}" width="16" height="248" fill="url(#akEstriasF)" stroke="#2b3135"/>
  </g>
  <text class="esq-fn-et esq-claro" x="80" y="${CY-132}" text-anchor="middle" data-xm="96">Campana</text>
  <rect x="136" y="${CY-82}" width="10" height="164" fill="#aeb5b9" stroke="#2b3135"/>
  <rect x="146" y="${CY-60}" width="140" height="5" fill="#4f585e"/><rect x="146" y="${CY+55}" width="140" height="5" fill="#4f585e"/>
  ${discos()}
  <g id="akf-mueve" style="transition:transform .6s">
    <rect x="284" y="${CY-70}" width="9" height="140" fill="#c3c9cd" stroke="#2b3135"/>
  </g>
  <g id="akf-res"><path id="akf-res1" d="" fill="none" stroke="#e8a92a" stroke-width="3"/><path id="akf-res2" d="" fill="none" stroke="#e8a92a" stroke-width="3"/></g>
  <text class="esq-fn-et" x="214" y="${CY-118}" text-anchor="middle">Cubo y plato</text>
  <text class="esq-fn-et" x="160" y="${CY+132}" text-anchor="middle" data-ym="${CY+130}">Discos</text>
  <text class="esq-fn-et" x="300" y="${CY+100}" data-ym="${CY+98}">Resortes</text>
  <g id="akf-imp" style="transition:transform .6s"><rect x="293" y="${CY-5}" width="60" height="10" rx="3" fill="#c3c9cd" stroke="#2b3135"/></g>
  <g id="akf-leva" style="transition:transform .6s;transform-origin:372px ${CY}px"><rect x="356" y="${CY-30}" width="32" height="60" rx="10" fill="#59646a" stroke="#2b3135"/><rect x="368" y="${CY+20}" width="8" height="70" fill="#9aa3a8"/></g>
  <text class="esq-fn-et" x="330" y="${CY-48}" text-anchor="middle">Varilla</text>
  <text class="esq-fn-et" x="400" y="${CY+122}" text-anchor="middle" data-ym="${CY+120}">Brazo</text>
  <g id="fnCorte">
    <rect x="470" y="34" width="420" height="276" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="484" y="62">Centrífugo, de frente</text>
    <circle cx="704" cy="190" r="62" fill="#3a4246" stroke="#6c7479" stroke-width="2"/>
    <g class="esq-giro" id="akf-gtam"><circle cx="704" cy="190" r="58" fill="none" stroke="#b8bfc3" stroke-width="5" stroke-dasharray="5 7"/></g>
    <circle cx="704" cy="190" r="54" fill="#14181a"/>
    <g class="esq-giro" id="akf-gsop">${zapatas()}<circle cx="704" cy="190" r="16" fill="#8c959a" stroke="#2b3135"/></g>
    <text class="esq-fn-et" x="704" y="284" text-anchor="middle">Tambor</text>
    <text class="esq-fn-et" x="560" y="200" text-anchor="middle">Zapatas</text>
    <rect x="812" y="86" width="22" height="160" rx="6" fill="#20272b" stroke="#3a4246"/>
    <rect id="akf-barra" x="814" y="244" width="18" height="0" rx="4" fill="#f2611d" style="transition:all .6s"/>
    <text class="esq-fn-et" x="823" y="76" text-anchor="middle">rpm</text>
    <text class="esq-fn-et esq-claro" id="akf-rpm" x="823" y="274" text-anchor="middle">1.500</text>
    <text class="esq-fn-et esq-claro" id="akf-estado" x="484" y="94">Ralentí: el tambor no gira</text>
    <text class="esq-fn-et" id="akf-pedal" x="484" y="300">Pedal: suelto</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const L=s.pedal, Z=s.zapatas;          // pedal 0..1; zapatas 0 (recogidas) .. 1 (contra el tambor)
  const g=f(10*L);
  $("akf-mueve").style.transform=`translate(${g}px,0)`;
  $("akf-imp").style.transform=`translate(${g}px,0)`;
  $("akf-leva").style.transform=`rotate(${f(18*L)}deg)`;
  document.querySelectorAll("#fn .esq-akf-d").forEach(e=>{const i=+e.dataset.i;e.style.transform=`translate(${f(L*(i+.5)*2.4)}px,0)`});
  const x0=258, x1=f(284+g), paso=(x1-x0)/8;
  [CY-40,CY+40].forEach((yy,k)=>{let d=`M${x0} ${yy}`;for(let i=1;i<=8;i++)d+=` L${f(x0+paso*i)} ${yy+(i%2?-7:7)}`;$("akf-res"+(k+1)).setAttribute("d",d)});
  document.querySelectorAll("#fn .esq-akf-zap").forEach(e=>{const a=rad(+e.dataset.a), d=-7+7*Z;e.style.transform=`translate(${f(d*Math.cos(a))}px,${f(d*Math.sin(a))}px)`;
    e.querySelectorAll("path")[1].setAttribute("stroke",Z>=1?"#f2611d":"none")});
  const h=f(156*Math.min(1,s.rpm/8000));$("akf-barra").setAttribute("height",h);$("akf-barra").setAttribute("y",f(244-h));
  $("akf-rpm").textContent=s.rpmTxt;
  $("akf-estado").textContent=s.estado;$("akf-pedal").textContent="Pedal: "+(L?"pisado":"suelto");$("akf-pedal").setAttribute("fill",L?"#f2611d":"#9aa3a8");
  const vel=(id,v)=>{const e=$(id);e.classList.remove("esq-lento","esq-quieto");if(v)e.classList.add("esq-"+v)};
  vel("akf-gsop",s.cig);vel("akf-gtam",s.tambor);
}
return {defs:DEFS,arteCampana,arteManzana,arteTambor,arteSoporte,arteCopa,arteJaula,arteEsfera,funciona:{svg:FN_SVG,aplicar:fnAplicar}};
})();
