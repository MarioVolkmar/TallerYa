// Formulario de campo del perito: una sección a la vez, autoguardado por punto (con cola si se cae la señal),
// fotos que suben solas y resumen de pendientes. Sin JS, todo se ve y cada punto tiene su botón «Guardar».
(() => {
  const raiz = document.querySelector("[data-campo]");
  if (!raiz) return;
  raiz.classList.add("ins-js");
  // La barra de avance se pega debajo de la cabecera del sitio (también fija)
  const cabecera = document.getElementById("cabecera");
  const barraCampo = raiz.querySelector(".ins-barra-campo");
  const ajustarBarra = () => { if (cabecera && barraCampo) barraCampo.style.top = `${cabecera.getBoundingClientRect().height}px`; };
  ajustarBarra();
  window.addEventListener("resize", ajustarBarra);
  const CLAVE = `ins-cola-${raiz.dataset.inspeccion}`;
  const total = +raiz.dataset.total || 0;
  const estadoGuardado = raiz.querySelector("[data-guardado]");
  const pasos = [...raiz.querySelectorAll("[data-paso]")];
  const chips = [...raiz.querySelectorAll("[data-chip]")];
  const pendientesEnvio = new Map(); // id del punto -> FormData (fotos incluidas, solo en memoria)

  // ---------- Pasos (secciones) ----------
  function activar(id, punto) {
    const paso = pasos.find((p) => p.id === id) || pasos[0];
    if (!paso) return;
    pasos.forEach((p) => p.classList.toggle("activo", p === paso));
    chips.forEach((c) => {
      const si = c.dataset.chip === paso.id;
      c.classList.toggle("activo", si);
      if (si) { c.setAttribute("aria-current", "step"); c.scrollIntoView({ block: "nearest", inline: "center" }); }
      else c.removeAttribute("aria-current");
    });
    if (paso.id === "fin") resumen();
    const destino = punto ? document.getElementById(punto) : null;
    (destino || paso).scrollIntoView({ block: "start" });
    if (destino) destino.querySelector("input")?.focus({ preventScroll: true });
  }
  function desdeHash() {
    const h = location.hash.slice(1);
    if (!h) return activar(pasos[0]?.id);
    const el = document.getElementById(h);
    if (!el) return activar(pasos[0]?.id);
    const paso = el.closest("[data-paso]");
    activar(paso ? paso.id : h, paso && paso.id !== h ? h : null);
  }
  window.addEventListener("hashchange", desdeHash);
  desdeHash();

  // «Siguiente»: la sección no se cierra con fotos obligatorias o puntos pendientes; un segundo toque sigue igual
  raiz.addEventListener("click", (ev) => {
    const sig = ev.target.closest("[data-siguiente]");
    if (!sig) return;
    const paso = sig.closest("[data-paso]");
    const falta = paso && paso.querySelector("[data-falta]");
    if (!falta) return;
    const { sinCalificar, sinFoto } = faltantes(paso);
    if ((sinCalificar.length || sinFoto.length) && sig.dataset.avisado !== "1") {
      ev.preventDefault();
      const partes = [];
      if (sinFoto.length) partes.push(`${sinFoto.length} foto${sinFoto.length > 1 ? "s" : ""} obligatoria${sinFoto.length > 1 ? "s" : ""}`);
      if (sinCalificar.length) partes.push(`${sinCalificar.length} punto${sinCalificar.length > 1 ? "s" : ""} sin calificar`);
      falta.textContent = `Para cerrar la sección faltan ${partes.join(" y ")}. Toca otra vez para seguir y volver luego.`;
      falta.hidden = false;
      sig.dataset.avisado = "1";
      (sinFoto[0] || sinCalificar[0]).scrollIntoView({ block: "center" });
    }
  });

  function faltantes(contenedor) {
    const puntos = [...contenedor.querySelectorAll("[data-punto]")];
    return {
      sinCalificar: puntos.filter((f) => !f.querySelector("input[type=radio]:checked")),
      sinFoto: puntos.filter((f) => f.hasAttribute("data-foto-obl") && !f.hasAttribute("data-tiene-foto")
        && f.querySelector("input[type=radio]:checked")?.value !== "no_aplica"),
    };
  }

  // ---------- Progreso ----------
  function pintarProgreso() {
    let hechos = 0;
    raiz.querySelectorAll("[data-seccion]").forEach((paso) => {
      const puntos = paso.querySelectorAll("[data-punto]");
      const { sinCalificar, sinFoto } = faltantes(paso);
      const n = puntos.length - sinCalificar.length;
      hechos += n;
      raiz.querySelectorAll(`[data-cuenta="${paso.dataset.seccion}"]`).forEach((c) => { c.textContent = `${n}/${puntos.length}`; });
      raiz.querySelector(`[data-chip="${paso.id}"]`)?.classList.toggle("completa", !sinCalificar.length && !sinFoto.length);
      if (!sinCalificar.length && !sinFoto.length) {
        const falta = paso.querySelector("[data-falta]");
        if (falta) falta.hidden = true;
      }
    });
    raiz.querySelector("[data-hechos-texto]").textContent = `${hechos} de ${total} puntos`;
    const barra = raiz.querySelector("[data-barra]");
    barra.style.width = `${total ? Math.round((hechos / total) * 100) : 0}%`;
    barra.parentElement.setAttribute("aria-valuenow", hechos);
  }

  function resumen() {
    const lista = raiz.querySelector("[data-pendientes]");
    const otros = [...lista.querySelectorAll("[data-otro]")];
    lista.replaceChildren();
    const { sinCalificar, sinFoto } = faltantes(raiz);
    const filas = [...new Set([...sinCalificar, ...sinFoto])].sort((a, b) => (a.compareDocumentPosition(b) & 2 ? 1 : -1));
    filas.forEach((f) => {
      const li = document.createElement("li");
      const a = document.createElement("a");
      a.href = `#${f.id}`;
      a.textContent = `${f.querySelector(".ins-p-cod").textContent} ${f.querySelector(".ins-p-texto").textContent}`;
      li.append(a, sinCalificar.includes(f) ? " · sin calificar" : " · falta la foto");
      lista.append(li);
    });
    otros.forEach((o) => lista.append(o));
    if (pendientesEnvio.size) {
      const li = document.createElement("li");
      li.textContent = `${pendientesEnvio.size} cambio${pendientesEnvio.size > 1 ? "s" : ""} sin enviar (sin señal).`;
      lista.prepend(li);
    }
    const listo = !lista.children.length;
    raiz.querySelector("[data-listo]").hidden = !listo;
    raiz.querySelector("[data-terminar]").disabled = !listo;
  }

  // ---------- Autoguardado ----------
  function avisoGuardado(texto, tipo) {
    estadoGuardado.textContent = texto;
    estadoGuardado.dataset.tipo = tipo || "";
  }
  function guardarCola() {
    const ligera = {};
    pendientesEnvio.forEach((datos, id) => { ligera[id] = { estado: datos.get(`r${id}-estado`) || "", nota: datos.get(`r${id}-nota`) || "" }; });
    try { localStorage.setItem(CLAVE, JSON.stringify(ligera)); } catch (e) { /* sin almacenamiento */ }
  }
  function datosDe(form) {
    const datos = new FormData(form);
    const archivo = form.querySelector("input[type=file]");
    if (archivo && !archivo.files.length) datos.delete(archivo.name);
    return datos;
  }

  async function enviar(form, datos) {
    const id = form.dataset.punto;
    pendientesEnvio.set(id, datos);
    avisoGuardado("Guardando…");
    try {
      const r = await fetch(form.action, { method: "POST", body: datos, credentials: "same-origin", headers: { "X-Requested-With": "fetch" } });
      const json = await r.json().catch(() => null);
      if (!json) throw new Error("respuesta");
      pendientesEnvio.delete(id);
      guardarCola();
      if (!json.ok) { avisoGuardado(json.errores.join(" ") || "No se pudo guardar.", "error"); form.querySelector("input[type=file]").value = ""; return; }
      if (json.foto) {
        form.setAttribute("data-tiene-foto", "");
        const mini = form.querySelector("[data-mini]");
        mini.src = json.foto; mini.hidden = false;
        form.querySelector("[data-foto-texto]").textContent = "Foto tomada · cambiar";
        form.querySelector(".ins-foto-obl, .ins-foto-op")?.classList.add("tiene");
      }
      form.querySelector("input[type=file]").value = "";
      pintarAvisos(form);
      pintarProgreso();
      avisoGuardado(pendientesEnvio.size ? `Sin señal: ${pendientesEnvio.size} por enviar` : "Guardado", pendientesEnvio.size ? "error" : "ok");
    } catch (e) {
      guardarCola();
      avisoGuardado(`Sin señal: ${pendientesEnvio.size} por enviar. Se envía al volver la conexión.`, "error");
    }
  }

  function reintentar() {
    if (!pendientesEnvio.size) return;
    pendientesEnvio.forEach((datos, id) => {
      const form = document.getElementById(`r${id}`);
      if (form) enviar(form, datos);
    });
  }
  window.addEventListener("online", reintentar);
  setInterval(() => { if (navigator.onLine !== false) reintentar(); }, 20000);

  function pintarAvisos(form) {
    const estado = form.querySelector("input[type=radio]:checked")?.value;
    const avisoFoto = form.querySelector("[data-aviso]");
    if (avisoFoto) avisoFoto.hidden = !(estado && estado !== "no_aplica" && form.hasAttribute("data-foto-obl") && !form.hasAttribute("data-tiene-foto"));
    const avisoCritico = form.querySelector("[data-aviso-critico]");
    if (avisoCritico) avisoCritico.hidden = !(form.hasAttribute("data-critico") && estado === "mal");
  }

  const esperas = new Map();
  raiz.addEventListener("change", (ev) => {
    const form = ev.target.closest("[data-punto]");
    if (form) {
      if (ev.target.type === "file" && ev.target.files.length) {
        const mini = form.querySelector("[data-mini]");
        mini.src = URL.createObjectURL(ev.target.files[0]); mini.hidden = false;
        form.querySelector("[data-foto-texto]").textContent = "Subiendo foto…";
      }
      pintarAvisos(form);
      pintarProgreso();
      if (ev.target.type !== "textarea") enviar(form, datosDe(form));
      return;
    }
    const llegada = ev.target.closest("[data-llegada]");
    if (llegada && ev.target.files?.length) subirLlegada(llegada, ev.target);
  });
  raiz.addEventListener("input", (ev) => {
    const form = ev.target.closest("[data-punto]");
    if (!form || ev.target.tagName !== "TEXTAREA") return;
    clearTimeout(esperas.get(form));
    esperas.set(form, setTimeout(() => enviar(form, datosDe(form)), 900));
  });
  // Sin JS cada punto tiene su botón; con JS, Enter o el botón no recargan la página
  raiz.addEventListener("submit", (ev) => {
    const form = ev.target.closest("[data-punto]");
    if (form) { ev.preventDefault(); enviar(form, datosDe(form)); }
  });

  async function subirLlegada(form, input) {
    const texto = form.querySelector("[data-foto-texto]");
    const nombre = texto.textContent.replace(" ✓", "");
    const mini = form.querySelector("[data-mini]");
    mini.src = URL.createObjectURL(input.files[0]); mini.hidden = false;
    texto.textContent = "Subiendo…";
    try {
      const r = await fetch(form.action, { method: "POST", body: new FormData(form), credentials: "same-origin", headers: { "X-Requested-With": "fetch" } });
      const json = await r.json();
      if (!json.ok) throw new Error(json.errores.join(" "));
      mini.src = json.foto;
      form.classList.add("tiene");
      texto.textContent = `${nombre} ✓`;
      avisoGuardado("Foto guardada", "ok");
    } catch (e) {
      texto.textContent = nombre;
      avisoGuardado(e.message && e.message !== "Failed to fetch" ? e.message : "Sin señal: vuelve a tomar la foto cuando haya conexión.", "error");
    }
    input.value = "";
  }

  // Lo que quedó sin enviar en una visita anterior (sin señal): se vuelve a marcar y a enviar
  try {
    const cola = JSON.parse(localStorage.getItem(CLAVE) || "{}");
    Object.entries(cola).forEach(([id, v]) => {
      const form = document.getElementById(`r${id}`);
      if (!form) return;
      const radio = form.querySelector(`input[type=radio][value="${v.estado}"]`);
      if (radio) radio.checked = true;
      const nota = form.querySelector("textarea");
      if (nota && v.nota) nota.value = v.nota;
      pendientesEnvio.set(id, datosDe(form));
    });
    if (pendientesEnvio.size) { pintarProgreso(); reintentar(); }
  } catch (e) { /* */ }
})();
