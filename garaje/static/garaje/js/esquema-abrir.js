// «▶ Cómo funciona» (a.boton-funciona): abre la lámina del conjunto en una ventana, en el garaje y en la página
// pública del despiece. El botón es un enlace a la página de la lámina (sirve sin JS y con Ctrl+clic); con un toque
// normal se abre encima y se cierra con ✕, Esc o Atrás sin perder lo que se estaba viendo.
(() => {
  let ventana = null;
  let origen = null;

  function abrir(boton) {
    const titulo = document.createElement("h2");
    titulo.className = "titulo esq-ventana-titulo";
    titulo.id = "esq-ventana-titulo";
    titulo.textContent = `Cómo funciona · ${boton.dataset.nombre}`;
    const d = (ventana = document.createElement("dialog"));
    d.className = "esq-ventana";
    d.setAttribute("aria-labelledby", titulo.id);
    const x = document.createElement("button");
    x.type = "button";
    x.className = "esq-ventana-cerrar";
    x.textContent = "✕";
    x.setAttribute("aria-label", "Cerrar y volver al despiece");
    const barra = document.createElement("div");
    barra.className = "esq-ventana-barra";
    barra.append(titulo, x);
    // El iframe se crea con su dirección puesta y se destruye al cerrar: así no deja pasos en el historial
    const marco = document.createElement("iframe");
    marco.className = "esq-ventana-marco";
    marco.title = titulo.textContent;
    marco.src = `${boton.getAttribute("href")}?ventana=1`;
    marco.addEventListener("load", () => {
      // Esc con el foco dentro de la lámina (si no hay una ficha emergente suya por cerrar primero)
      marco.contentWindow?.addEventListener("keydown", (e) => {
        const hoja = marco.contentDocument.getElementById("hoja");
        if (e.key === "Escape" && (!hoja || hoja.hidden)) history.back();
      }, true);
    });
    d.append(barra, marco);
    x.addEventListener("click", () => history.back());
    d.addEventListener("cancel", (e) => { e.preventDefault(); history.back(); });
    document.body.appendChild(d);
    origen = boton;
    history.pushState({ ...history.state, esquema: true }, "");
    document.documentElement.classList.add("esq-abierta");
    d.showModal();
  }

  document.addEventListener("click", (e) => {
    const boton = e.target.closest?.("a.boton-funciona");
    if (!boton || ventana || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || !window.HTMLDialogElement) return;
    e.preventDefault();
    abrir(boton);
  });

  window.addEventListener("popstate", () => {
    if (!ventana) return;
    const d = ventana;
    ventana = null;
    d.close();
    d.remove();
    document.documentElement.classList.remove("esq-abierta");
    origen?.focus({ preventScroll: true });
  });
})();
