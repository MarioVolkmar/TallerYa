// Despiece público de un conjunto (/despiece/<moto>/<sistema>/): lista compacta junto al dibujo.
// Una ficha abierta a la vez; la pieza elegida se resalta en el dibujo (número en lava y anillo que late en la
// pieza). Tocar un número del dibujo abre su ficha en la lista. Sin JS: los <details> se abren solos.
(() => {
  const raiz = document.querySelector("[data-dc]");
  if (!raiz) return;
  const lienzo = raiz.querySelector("[data-dc-lienzo]");
  const anillo = raiz.querySelector("[data-dc-anillo]");
  const fichas = [...raiz.querySelectorAll(".dc-pieza")];
  const nums = new Map([...raiz.querySelectorAll(".dc-num")].map((n) => [n.dataset.ref, n]));
  const lineas = [...raiz.querySelectorAll(".dc-lineas line")];
  const quieto = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let actual = null;

  function resaltar(ref) {
    for (const n of nums.values()) n.classList.toggle("activo", n.dataset.ref === ref);
    for (const l of lineas) l.classList.toggle("activa", l.dataset.ref === ref);
    lienzo.classList.toggle("con-activo", !!ref);
    const n = ref && nums.get(ref);
    anillo.hidden = !n;
    if (!n) return;
    anillo.style.left = n.dataset.ax + "%";
    anillo.style.top = n.dataset.ay + "%";
    // Reinicia la animación del anillo en cada elección
    anillo.classList.remove("late");
    void anillo.offsetWidth;
    anillo.classList.add("late");
  }

  function abrir(ficha, desdeDibujo) {
    const grupo = ficha.closest(".dc-grupo");
    if (grupo) grupo.open = true;
    ficha.open = true;
    if (desdeDibujo) ficha.scrollIntoView({ block: "nearest", behavior: quieto ? "auto" : "smooth" });
  }

  for (const f of fichas) {
    f.addEventListener("toggle", () => {
      if (f.open) {
        if (actual && actual !== f) actual.open = false;
        actual = f;
        resaltar(f.dataset.ref);
      } else if (actual === f) {
        actual = null;
        resaltar(null);
      }
    });
  }

  for (const n of nums.values()) {
    n.addEventListener("click", (e) => {
      e.preventDefault();
      const f = raiz.querySelector(`.dc-pieza[data-ref="${n.dataset.ref}"]`);
      if (!f) return;
      if (f.open) f.open = false;
      else abrir(f, true);
    });
  }

  // «Ver más» abre la ficha completa en una ventana, tomada de la página de la pieza; si algo falla, se va a ella
  const modal = document.getElementById("dc-modal");
  if (modal && typeof modal.showModal === "function") {
    const titulo = modal.querySelector("#dc-modal-titulo");
    const info = modal.querySelector("[data-dc-info]");
    const funciona = modal.querySelector("[data-dc-funciona]");
    let pedido = 0;
    raiz.addEventListener("click", async (e) => {
      const a = e.target.closest("[data-dc-mas]");
      if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      const turno = ++pedido;
      titulo.textContent = a.closest(".dc-pieza").querySelector(".dc-nombre").firstChild.textContent.trim();
      info.innerHTML = '<p class="dp-texto">Cargando…</p>';
      funciona.hidden = true;
      modal.showModal();
      modal.querySelector(".dx-cuerpo").scrollTop = 0;
      try {
        const r = await fetch(a.href);
        if (!r.ok) throw new Error(r.status);
        const doc = new DOMParser().parseFromString(await r.text(), "text/html");
        const texto = doc.querySelector(".dp-ficha > div");
        if (!texto) throw new Error("sin ficha");
        if (turno !== pedido || !modal.open) return;
        info.replaceChildren(...texto.children);
        const f = doc.querySelector(".dp-funciona-enlace");
        if (f) {
          funciona.href = f.getAttribute("href");
          funciona.hidden = false;
        }
      } catch {
        if (turno === pedido && modal.open) location.assign(a.href);
      }
    });
    modal.addEventListener("click", (e) => {
      if (e.target === modal || e.target.closest("[data-cierra-dialogo]")) modal.close();  // el fondo también cierra
    });
  }

  // Llegar con #pieza-N abre esa ficha
  const h = location.hash.match(/^#pieza-(\d+)$/);
  if (h) {
    const f = document.getElementById(`pieza-${h[1]}`);
    if (f) abrir(f, true);
  }
})();
