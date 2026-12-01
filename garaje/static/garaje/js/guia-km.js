// Guía pública por kilometraje: con los km de la moto muestra el próximo mantenimiento; tocar un punto de la línea
// de tiempo cambia la tarjeta. Recuerda los km en este navegador (localStorage). Sin JS: el primer hito y anclas.
(() => {
  const caja = document.querySelector("[data-km]");
  if (!caja) return;
  const pasos = [...caja.querySelectorAll("[data-km-paso]")];
  const puntos = [...caja.querySelectorAll("[data-km-ir]")];
  const campo = caja.querySelector("#km-actual");
  const LLAVE = "tallerya:km:" + location.pathname;

  function ver(km, desplazar) {
    for (const p of pasos) p.hidden = p.dataset.kmPaso !== km;
    for (const a of puntos) {
      const si = a.dataset.kmIr === km;
      if (si) a.setAttribute("aria-current", "step"); else a.removeAttribute("aria-current");
      if (si && desplazar) a.scrollIntoView({ block: "nearest", inline: "center" });
    }
  }

  function segunKm() {
    const n = parseInt(campo.value, 10);
    if (Number.isNaN(n)) return;
    const prox = pasos.find((p) => +p.dataset.kmPaso > n) || pasos[pasos.length - 1];
    ver(prox.dataset.kmPaso, true);
    try { localStorage.setItem(LLAVE, String(n)); } catch (e) { /* modo privado */ }
  }

  for (const a of puntos) {
    a.addEventListener("click", (e) => { e.preventDefault(); ver(a.dataset.kmIr, true); });
  }
  campo.addEventListener("input", segunKm);
  for (const b of caja.querySelectorAll("[data-km-rapido]")) {
    b.addEventListener("click", () => { campo.value = b.dataset.kmRapido; segunKm(); });
  }
  caja.querySelector("[data-km-pregunta]").hidden = false;
  let guardado = null;
  try { guardado = localStorage.getItem(LLAVE); } catch (e) { /* sin almacenamiento */ }
  if (guardado) { campo.value = guardado; segunKm(); }
})();
