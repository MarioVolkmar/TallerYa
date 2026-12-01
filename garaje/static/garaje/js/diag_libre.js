// «Describe la falla»: busca sin recargar (?parte=libre), prepara el buscador semántico en el navegador si está prendido
// y el equipo puede (si no, busca el servidor) y pide la explicación de la IA local cuando la caja existe.
(function () {
  var form = document.querySelector("[data-diag-libre]");
  if (!form) return;
  var caja = document.getElementById("diag-libre-caja");
  var estado = form.querySelector("[data-semantico-estado]");
  var worker = null, listo = false, pendientes = {}, n = 0;

  function puedeSemantico() {
    if (!form.dataset.semantico || !window.Worker || typeof WebAssembly !== "object") return false;
    var c = navigator.connection || {};
    if (c.saveData || c.type === "cellular") return false;   // ~120 MB: solo con wifi o cable
    // En pantallas táctiles sin forma de saber la red (iPhone) no se arriesgan los datos: busca el servidor
    if (c.type !== "wifi" && c.type !== "ethernet" && window.matchMedia && matchMedia("(pointer: coarse)").matches) return false;
    if (navigator.deviceMemory && navigator.deviceMemory < 2) return false;
    return true;
  }
  function decir(texto) { if (estado) { estado.textContent = texto; estado.hidden = !texto; } }

  function preparar() {
    if (worker || !puedeSemantico()) return;
    try { worker = new Worker(form.dataset.semantico, { type: "module" }); } catch (e) { worker = null; return; }
    decir("Preparando el buscador en tu equipo (se baja una sola vez).");
    worker.onmessage = function (e) {
      var d = e.data;
      if (d.tipo === "listo") { listo = true; decir("Buscador en tu equipo listo."); }
      else if (d.tipo === "progreso") decir("Preparando el buscador en tu equipo: " + d.pct + " %.");
      else if (d.tipo === "vector" || d.tipo === "error") {
        if (d.tipo === "error" && !listo) { decir(""); worker.terminate(); worker = null; }
        var cb = pendientes[d.id]; delete pendientes[d.id];
        if (cb) cb(d.tipo === "vector" ? d.qv : "");
      }
    };
    worker.onerror = function () { decir(""); worker = null; listo = false; };
    worker.postMessage({ tipo: "preparar" });
  }

  function vector(texto, cb) {
    if (!worker || !listo) return cb("");
    var id = ++n, hecho = false;
    var fin = function (qv) { if (!hecho) { hecho = true; cb(qv); } };
    pendientes[id] = fin;
    setTimeout(function () { fin(""); }, 1500);   // si el equipo tarda, responde el servidor
    worker.postMessage({ tipo: "vector", texto: texto, id: id });
  }

  function pedirIA() {
    var c = caja && caja.querySelector("[data-diag-ia]");
    if (!c || !window.fetch || c.dataset.pedido) return;
    c.dataset.pedido = "1";
    var datos = new FormData();
    ["q", "ids", "moto", "despiece", "t"].forEach(function (k) { if (c.dataset[k]) datos.append(k, c.dataset[k]); });
    var token = (document.cookie.match(/(?:^|; )csrftoken=([^;]+)/) || [])[1] || "";
    var corte = new AbortController(), reloj = setTimeout(function () { corte.abort(); }, 10000);
    c.hidden = false;
    fetch(c.dataset.diagIa, { method: "POST", body: datos, signal: corte.signal, credentials: "same-origin",
                              headers: { "X-CSRFToken": decodeURIComponent(token) } })
      .then(function (r) { return r.status === 200 ? r.text() : ""; })
      .then(function (html) {
        if (!html) { c.hidden = true; return; }
        c.innerHTML = html;
        var el = c.querySelector("[data-elegido]");
        var li = el && caja.querySelector('.diag-libre-item[data-clave="' + el.dataset.elegido + '"]');
        if (li) li.classList.add("diag-libre-elegida");
      })
      .catch(function () { c.hidden = true; })
      .finally(function () { clearTimeout(reloj); });
  }

  var campo = form.querySelector("textarea[name=q]");
  campo.addEventListener("focus", preparar);
  form.addEventListener("submit", function (ev) {
    if (!window.fetch || !caja) return;   // sin fetch: GET normal
    ev.preventDefault();
    var boton = form.querySelector("button");
    boton.disabled = true; boton.setAttribute("aria-busy", "true");
    vector(campo.value, function (qv) {
      var params = new URLSearchParams(new FormData(form));
      var visible = form.action.split("#")[0] + "?" + params.toString();
      if (qv) params.set("qv", qv);
      params.set("parte", "libre");
      fetch(form.action.split("#")[0] + "?" + params.toString(), { credentials: "same-origin" })
        .then(function (r) { if (!r.ok) throw r; return r.text(); })
        .then(function (html) { caja.innerHTML = html; if (!("enVentana" in form.dataset)) history.replaceState(null, "", visible + "#describe"); pedirIA(); })
        .catch(function () { form.submit(); })
        .finally(function () { boton.disabled = false; boton.removeAttribute("aria-busy"); });
    });
  });
  pedirIA();
})();
