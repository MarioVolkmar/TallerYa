/* Arranca una lámina del esquema pedagógico en el sitio (plantilla garaje/despiece_publico/esquema.html).
   El motor (garaje/static/garaje/esquemas/, lo genera `manage.py publicar_esquemas`) ya está cargado: aquí solo se
   leen los datos de la lámina, se llama a Esquema.iniciar y se acomoda lo que en el sitio va distinto que en la prueba
   suelta (origen y fuentes en una sola línea plegable, «¿Varado?» dentro de «Si falla»). No cambia el formato de datos. */
// «Talleres» de la ficha: la lista de talleres de la marca en una ventana (sin ella, sigue el enlace)
document.addEventListener("click", (e) => {
  const d = document.getElementById("esq-talleres");
  if (!d || !e.target.closest) return;
  if (e.target.closest(".esq-a-talleres")) { e.preventDefault(); if (!d.open) d.showModal(); }
  else if (e.target === d || e.target.closest("#esq-talleres .dx-cerrar")) d.close();
}, true);

(async () => {
  const s = document.getElementById("esq-cargador");
  try {
    const r = await fetch(s.dataset.datos);
    if (!r.ok) throw new Error(r.status);
    const D = await r.json();
    Esquema.iniciar(D, ESQ_ARTE[D.arte]);
    // Señal de «esquema pintado», la misma del visor del garaje (la usan las mediciones de velocidad)
    document.getElementById("despiece")?.classList.add("despiece-listo");
    // Ajustes del pie: si fallan, el esquema ya está pintado y no se muestra el mensaje de error
    try { ordenarOrigen(); varadoEnFallas(); } catch (e) { console.warn("esquema_sitio:", e); }
  } catch (e) {
    const m = document.querySelector(".dp-esq-cargando");
    // El aviso reemplaza la silueta de carga: sin ella no quedan cajas vacías
    if (m) { m.textContent = "No pudimos cargar el esquema. Revisa tu conexión y recarga la página."; m.closest(".dp-esq-espera")?.replaceWith(m); }
  }

  // El aviso de la cabecera y el pie del motor dicen casi lo mismo («Dibujos propios de TallerYa…»): en el sitio van
  // juntos, sin repetirse, dentro del plegable de fuentes, que queda como una línea gris discreta al pie del esquema.
  function ordenarOrigen() {
    const sitio = document.querySelector(".esq-sitio");
    const det = sitio?.querySelector(".esq-fuentes-plegadas");
    if (!det) return;
    const aviso = sitio.querySelector(".esq-aviso"), pie = sitio.querySelector("footer");
    // Por frases: «Dibujo propio de TallerYa» ya lo dice la línea; el catálogo se nombra una sola vez; «datos sin fuente
    // marcados como aproximados» lo explica la lista «Aproximado» del plegable.
    const frases = (h) => (h || "").trim().replace(/(?<!\bfig)\.\s+(?=[A-ZÁÉÍÓÚÑ¿])/g, ".\u0000").split("\u0000")
      .map((f) => f.trim().replace(/^(dibujos?\s+propios?|esquema\s+pedag[oó]gico)(\s+de\s+tallerya)?\s*[.;,:]?\s*/i, "")
        .replace(/^./, (c) => c.toUpperCase())).filter((f) => f && !/sin fuente.*aproximad/i.test(f));
    const cita = /cat[aá]logo/i, textos = [];
    let hayCatalogo = false;
    [...frases(aviso?.innerHTML), ...frases(pie?.innerHTML)].forEach((f) => {
      if (cita.test(f)) { if (hayCatalogo) return; hayCatalogo = true; }
      if (!textos.includes(f)) textos.push(f);
    });
    if (textos.length) textos.splice(0, textos.length, textos.join(" "));
    aviso?.remove(); pie?.remove();
    const resumen = det.querySelector("summary");
    resumen.innerHTML = 'Dibujo propio de TallerYa<span class="dp-esq-origen-ver">De dónde sale la información'
      + ' <span aria-hidden="true">›</span></span>';
    if (textos.length) resumen.insertAdjacentHTML("afterend", `<div class="dp-esq-origen">${textos.map((t) => `<p>${t}</p>`).join("")}</div>`);
    det.classList.remove("esq-papel");
    det.classList.add("dp-esq-origen-plegable");
  }

  // «¿Varado? Talleres y grúas cerca» aporta donde se leen las fallas, no suelto al pie de la página
  function varadoEnFallas() {
    const panel = document.getElementById("p-cadenas"), url = window.P3_CFG && P3_CFG.emergencias;
    if (!panel || !url || panel.querySelector(".dp-esq-varado")) return;
    panel.insertAdjacentHTML("beforeend", `<p class="dp-esq-varado-fila"><a class="dp-esq-varado enlace-accion" href="${url}">¿Varado? Talleres y grúas cerca <span aria-hidden="true">→</span></a></p>`);
  }
})();
