/* ---------- neumático (26): el tubo de caucho que va adentro de la llanta ---------- */
function arteNeumatico(x,y){
  return `<g><path d="${aro(x,y,106,116)}" fill-rule="evenodd" fill="#3a2f2a" stroke="#6b5a50" stroke-width="1"/>
    <rect x="${x-3}" y="${y+100}" width="6" height="16" fill="#9aa3a8"/></g>`;
}
/* ---------- llanta (25): la de afuera, con el labrado ---------- */
function arteLlanta(x,y){
  let s=`<g filter="url(#ntSombra)">${extruir(aro(x,y,106,128),14,"#151819")}<path d="${aro(x,y,106,128)}" fill-rule="evenodd" fill="url(#ntCaucho)" stroke="#5a6064" stroke-width="1.2"/>`;
  for(let k=0;k<40;k++){const a=rad(k*9);s+=`<line x1="${f(x+120*Math.cos(a))}" y1="${f(y+120*Math.sin(a))}" x2="${f(x+128*Math.cos(a+.05))}" y2="${f(y+128*Math.sin(a+.05))}" stroke="#0a0b0c" stroke-width="3"/>`}
  return s+`</g>`;
}
