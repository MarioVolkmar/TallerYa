// Ventana de una falla o un mantenimiento (página de la falla y de la moto). Sin JS los enlaces llevan a su página.
// Se cierra con la X, Esc, tocando fuera o con «Atrás».
(() => {
  if (typeof HTMLDialogElement !== "function") return;
  // Varias vistas en la misma ventana: resumen, diagnóstico completo y «Describe la falla»
  const ver = (d, vista) => {
    d.querySelectorAll("[data-dx-vista]").forEach((v) => { v.hidden = v.dataset.dxVista !== vista; });
    const pie = d.querySelector(".dx-pie");
    if (pie) {
      pie.querySelectorAll("[data-dx-ir]").forEach((b) => { b.hidden = b.dataset.dxIr === vista; });
      pie.hidden = vista === "describe" || !pie.querySelector("[data-dx-ir]:not([hidden])");  // un solo botón principal
    }
    d.querySelector(".dx-cuerpo").scrollTop = 0;
  };
  // origen: el enlace tocado con clic o dedo; al cerrar se le quita el foco para que no quede enmarcado
  const abrir = (d, origen) => {
    ver(d, "resumen");
    d.showModal();
    history.pushState({ ventana: 1 }, "");
    d.addEventListener("close", () => {
      if (history.state?.ventana) history.back();
      if (origen && document.activeElement === origen) origen.blur();
    }, { once: true });
  };
  window.addEventListener("popstate", () => document.getElementById("dx-falla")?.close());

  // En la página de la moto la ventana no viene puesta: se pide a la página del enlace (?ventana=1)
  let pidiendo = false;
  const traer = async (enlace, conPuntero) => {
    if (pidiendo) return;
    pidiendo = true;
    enlace.setAttribute("aria-busy", "true");
    try {
      const url = new URL(enlace.href);
      url.searchParams.set("ventana", "1");
      const r = await fetch(url, { credentials: "same-origin" });
      const molde = document.createElement("template");
      molde.innerHTML = r.ok ? await r.text() : "";
      const d = molde.content.querySelector("dialog");
      if (!d) throw new Error("sin ventana");
      const guion = d.querySelector("script[src]");   // «Describe la falla»: se vuelve a crear para que corra
      const ruta = guion?.getAttribute("src");
      guion?.remove();
      document.getElementById("dx-falla")?.remove();
      document.body.append(d);
      if (ruta) d.append(Object.assign(document.createElement("script"), { src: ruta }));
      abrir(d, conPuntero ? enlace : null);
    } catch {
      location.assign(enlace.href);
    } finally {
      pidiendo = false;
      enlace.removeAttribute("aria-busy");
    }
  };

  document.addEventListener("click", (e) => {
    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey) return;
    const enlace = e.target.closest("a[data-ventana]");
    if (enlace) { e.preventDefault(); traer(enlace, e.detail > 0); return; }
    if (e.target.closest("[data-abre-dialogo='dx-falla']")) {
      const d = document.getElementById("dx-falla");
      if (d) { e.preventDefault(); abrir(d); }
      return;
    }
    const d = e.target.closest("dialog.dx-falla");
    if (!d) return;
    const ir = e.target.closest("[data-dx-ir]");
    if (ir) {
      const vista = ir.dataset.dxIr;
      ver(d, vista);
      const campo = vista === "describe" && d.querySelector("[data-dx-vista='describe'] textarea");
      if (campo) campo.focus({ preventScroll: true });
      // Con teclado, el foco pasa al primer control de la vista; con clic o toque no se pinta ningún aro
      else if (e.detail === 0) d.querySelector(`[data-dx-vista='${vista}'] [data-dx-ir], .dx-pie [data-dx-ir]:not([hidden])`)?.focus({ preventScroll: true });
      else { const cuerpo = d.querySelector(".dx-cuerpo"); cuerpo.tabIndex = -1; cuerpo.focus({ preventScroll: true }); }
      return;
    }
    if (e.target.closest("[data-cierra-dialogo]") || e.target === d) d.close();  // clic en el fondo también cierra
  });
})();
