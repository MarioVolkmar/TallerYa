// Despiece público de una moto: las fichas de sistema filtran el mosaico de dibujos (sin JS se ven todos).
(() => {
  const caja = document.querySelector("[data-dp-filtro]");
  if (!caja) return;
  const botones = [...caja.querySelectorAll("button[data-sistema]")];
  const tarjetas = [...document.querySelectorAll(".dp-mosaico li[data-sistema]")];
  for (const b of botones) b.addEventListener("click", () => {
    const s = b.dataset.sistema;
    for (const x of botones) x.setAttribute("aria-pressed", String(x === b));
    for (const t of tarjetas) t.hidden = !!s && t.dataset.sistema !== s;
    b.scrollIntoView({ block: "nearest", inline: "nearest" });   // en celular la cápsula se desplaza
  });
  if (botones.length > 2) caja.hidden = false;
})();
