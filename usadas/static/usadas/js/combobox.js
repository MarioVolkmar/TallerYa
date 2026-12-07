/* Combobox con búsqueda sobre un <select data-combobox>: mejora progresiva (sin JS queda el select con sus optgroups).
   Filtra sin importar mayúsculas ni tildes, en el grupo (marca, municipio) y en la opción; opciones agrupadas con
   encabezado; teclado y aria de combobox (flechas, Enter, Esc, Inicio/Fin). El select sigue siendo el que se envía.
   Atributos: data-buscar = placeholder; data-otra = selector del botón «no está en la lista» que se ofrece sin resultados;
   data-todas = texto de la opción vacía que se puede escoger (filtros). Dispara «change» en el select al elegir. */
(function () {
  var cuenta = 0;
  function plano(t) { return t.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase(); }

  function montar(sel) {
    var id = "cb" + (++cuenta);
    var items = [];
    var vacia = null;
    function leer(padre, grupo) {
      Array.prototype.forEach.call(padre.children, function (n) {
        if (n.tagName === "OPTGROUP") return leer(n, n.label);
        if (n.value === "") { vacia = n.textContent; return; }
        items.push({ valor: n.value, texto: n.textContent.trim(), grupo: grupo || "", busca: plano((grupo || "") + " " + n.textContent) });
      });
    }
    leer(sel, "");
    var envoltura = document.createElement("div");
    envoltura.className = "cb";
    var entrada = document.createElement("input");
    entrada.type = "text";
    entrada.className = "campo cb-entrada";
    entrada.id = id + "-in";
    entrada.autocomplete = "off";
    entrada.spellcheck = false;
    entrada.placeholder = sel.dataset.buscar || "Escribe para buscar";
    entrada.setAttribute("role", "combobox");
    entrada.setAttribute("aria-autocomplete", "list");
    entrada.setAttribute("aria-expanded", "false");
    entrada.setAttribute("aria-controls", id + "-lista");
    var lista = document.createElement("ul");
    lista.className = "cb-lista";
    lista.id = id + "-lista";
    lista.setAttribute("role", "listbox");
    lista.hidden = true;
    var borrar = document.createElement("button");
    borrar.type = "button";
    borrar.className = "cb-borrar";
    borrar.setAttribute("aria-label", "Quitar la selección");
    borrar.textContent = "✕";
    borrar.hidden = true;
    if (sel.id) { var et = document.querySelector('label[for="' + sel.id + '"]'); if (et) et.setAttribute("for", entrada.id); }
    if (sel.getAttribute("aria-describedby")) entrada.setAttribute("aria-describedby", sel.getAttribute("aria-describedby"));
    if (sel.required) { entrada.required = true; sel.required = false; }  // el servidor valida igual
    envoltura.appendChild(entrada);
    envoltura.appendChild(borrar);
    envoltura.appendChild(lista);
    sel.parentNode.insertBefore(envoltura, sel);
    sel.hidden = true;
    sel.tabIndex = -1;
    sel.setAttribute("aria-hidden", "true");

    var visibles = [], activo = -1;
    function etiqueta(it) { return it.grupo ? it.grupo + " " + it.texto : it.texto; }
    function porValor(v) { for (var i = 0; i < items.length; i++) if (items[i].valor === v) return items[i]; return null; }
    function mostrarActual() {
      var it = porValor(sel.value);
      entrada.value = it ? (sel.dataset.sinGrupo === undefined ? etiqueta(it) : it.texto) : "";
      borrar.hidden = !it;
    }
    function pintar() {
      var q = plano(entrada.value.trim()).split(/\s+/).filter(Boolean);
      visibles = items.filter(function (it) { return q.every(function (p) { return it.busca.indexOf(p) >= 0; }); });
      lista.innerHTML = "";
      activo = -1;
      var grupo = null, n = 0;
      if (sel.dataset.todas !== undefined && !q.length) {
        visibles.unshift({ valor: "", texto: sel.dataset.todas || vacia || "Todas", grupo: "" });
      }
      visibles.forEach(function (it) {
        if (it.grupo !== grupo) {
          grupo = it.grupo;
          if (grupo) {
            var h = document.createElement("li");
            h.className = "cb-grupo";
            h.setAttribute("role", "presentation");
            h.textContent = grupo;
            lista.appendChild(h);
          }
        }
        var li = document.createElement("li");
        li.id = id + "-o" + n;
        li.className = "cb-op";
        li.setAttribute("role", "option");
        li.setAttribute("aria-selected", it.valor === sel.value ? "true" : "false");
        li.dataset.n = n++;
        li.textContent = it.texto;
        lista.appendChild(li);
      });
      if (!visibles.length) {
        var v = document.createElement("li");
        v.className = "cb-vacio";
        v.setAttribute("role", "presentation");
        v.textContent = "No encontramos «" + entrada.value.trim() + "».";
        var otra = sel.dataset.otra && document.querySelector(sel.dataset.otra);
        if (otra) {
          var b = document.createElement("button");
          b.type = "button";
          b.className = "enlace-accion min-h-[44px]";
          b.textContent = "Mi moto no está en la lista";
          b.addEventListener("mousedown", function (e) { e.preventDefault(); });
          b.addEventListener("click", function () { cerrar(); otra.click(); });
          v.appendChild(document.createElement("br"));
          v.appendChild(b);
        }
        lista.appendChild(v);
      }
    }
    function marcar(n, desplazar) {
      var ops = lista.querySelectorAll(".cb-op");
      if (activo >= 0 && ops[activo]) ops[activo].classList.remove("cb-activa");
      activo = n;
      if (n >= 0 && ops[n]) {
        ops[n].classList.add("cb-activa");
        entrada.setAttribute("aria-activedescendant", ops[n].id);
        if (desplazar) ops[n].scrollIntoView({ block: "nearest" });
      } else entrada.removeAttribute("aria-activedescendant");
    }
    function abrir() {
      if (!lista.hidden) return;
      pintar();
      lista.hidden = false;
      entrada.setAttribute("aria-expanded", "true");
      var i = visibles.findIndex(function (it) { return it.valor === sel.value; });
      if (i >= 0) marcar(i, true);
    }
    function cerrar() {
      lista.hidden = true;
      entrada.setAttribute("aria-expanded", "false");
      entrada.removeAttribute("aria-activedescendant");
      mostrarActual();
    }
    function elegir(it) {
      sel.value = it ? it.valor : "";
      sel.dispatchEvent(new Event("change", { bubbles: true }));
      cerrar();
    }
    entrada.addEventListener("focus", function () { entrada.select(); abrir(); });
    entrada.addEventListener("click", abrir);
    entrada.addEventListener("input", function () {
      if (lista.hidden) { lista.hidden = false; entrada.setAttribute("aria-expanded", "true"); }
      pintar();
      if (visibles.length) marcar(0, false);
    });
    entrada.addEventListener("blur", function () { setTimeout(cerrar, 120); });
    entrada.addEventListener("keydown", function (e) {
      var k = e.key;
      if (k === "ArrowDown" || k === "ArrowUp") {
        e.preventDefault();
        if (lista.hidden) { abrir(); return; }
        if (!visibles.length) return;
        marcar(k === "ArrowDown" ? Math.min(visibles.length - 1, activo + 1) : Math.max(0, activo - 1), true);
      } else if (k === "Home" || k === "End") {
        if (!lista.hidden && visibles.length && e.ctrlKey) { e.preventDefault(); marcar(k === "Home" ? 0 : visibles.length - 1, true); }
      } else if (k === "Enter") {
        if (!lista.hidden && activo >= 0) { e.preventDefault(); elegir(visibles[activo]); }
      } else if (k === "Escape") {
        if (!lista.hidden) { e.preventDefault(); cerrar(); }
      } else if (k === "Tab") cerrar();
    });
    lista.addEventListener("mousedown", function (e) { e.preventDefault(); });
    lista.addEventListener("click", function (e) {
      var li = e.target.closest(".cb-op");
      if (li) elegir(visibles[Number(li.dataset.n)]);
    });
    borrar.addEventListener("click", function () { elegir(null); entrada.focus(); });
    sel.addEventListener("change", mostrarActual);
    mostrarActual();
  }

  document.querySelectorAll("select[data-combobox]").forEach(montar);
})();
