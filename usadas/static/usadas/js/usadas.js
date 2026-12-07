/* Motos usadas: separador de miles en [data-miles] (filtros y formulario) y, en «Vende tu moto»,
   vista previa de fotos y del video (avisa si pasa el peso o la duración; el servidor valida igual), sugerencias
   tocables de la descripción, «no está en la lista», contador y confirmar al quitar foto. */
(function () {
  var fmt = new Intl.NumberFormat("es-CO");

  document.querySelectorAll("[data-miles]").forEach(function (el) {
    function poner() {
      var d = el.value.replace(/\D/g, "");
      el.value = d ? fmt.format(Number(d)) : "";
    }
    el.addEventListener("input", function () {
      var antes = el.value.length - el.selectionStart;
      poner();
      var pos = Math.max(0, el.value.length - antes);
      el.setSelectionRange(pos, pos);
    });
    poner();
  });

  var form = document.getElementById("vt-form");
  if (!form) return;
  var archivos = form.querySelector("[data-fotos]");
  var vista = form.querySelector("[data-vista-fotos]");
  if (archivos && vista) {
    archivos.addEventListener("change", function () {
      vista.querySelectorAll("img").forEach(function (i) { URL.revokeObjectURL(i.src); });
      vista.innerHTML = "";
      var max = Number(archivos.dataset.fotos) || 8;
      var actuales = form.querySelectorAll(".vt-fotos:not([data-vista-fotos]) li").length;
      Array.prototype.slice.call(archivos.files, 0, max).forEach(function (f, n) {
        var li = document.createElement("li");
        var img = document.createElement("img");
        img.src = URL.createObjectURL(f);
        img.alt = "Foto nueva " + (n + 1);
        li.appendChild(img);
        if (n === 0 && !actuales) {
          var s = document.createElement("span");
          s.className = "vt-portada";
          s.textContent = "Portada";
          li.appendChild(s);
        }
        vista.appendChild(li);
      });
      if (archivos.files.length + actuales > max) {
        var p = document.createElement("li");
        p.className = "error vt-aviso";
        p.textContent = "Máximo " + max + " fotos en total: quita algunas.";
        vista.appendChild(p);
      }
    });
  }

  var linea = form.querySelector("select[name=linea]");
  var otra = form.querySelector("[data-otra-linea]");
  var verOtra = form.querySelector("[data-ver-otra]");
  if (linea && otra && verOtra) {
    var abierta = !!otra.querySelector(".error") || [].some.call(otra.querySelectorAll("input"), function (i) { return i.value; });
    function ver() {
      otra.hidden = !!linea.value || !abierta;
      verOtra.hidden = !!linea.value || abierta;
    }
    linea.addEventListener("change", ver);
    verOtra.addEventListener("click", function () { abierta = true; ver(); otra.querySelector("input").focus(); });
    ver();
  }

  form.querySelectorAll("[data-contador]").forEach(function (c) {
    var t = document.getElementById(c.dataset.contador);
    if (!t) return;
    var max = t.maxLength > 0 ? t.maxLength : 1500;
    function contar() { c.textContent = t.value.length + " / " + max; }
    t.addEventListener("input", contar);
    contar();
  });

  var video = form.querySelector("[data-video-archivo]");
  var vistaVideo = form.querySelector("[data-vista-video]");
  if (video && vistaVideo) {
    var reproductor = vistaVideo.querySelector("video");
    var info = vistaVideo.querySelector("[data-video-info]");
    video.addEventListener("change", function () {
      if (reproductor.src) URL.revokeObjectURL(reproductor.src);
      var f = video.files[0];
      vistaVideo.hidden = !f;
      if (!f) { reproductor.removeAttribute("src"); return; }
      var mb = f.size / 1048576, maxMb = Number(video.dataset.videoArchivo), maxS = Number(video.dataset.videoSegundos);
      info.className = "text-xs text-suave mt-1.5";
      info.textContent = f.name + " · " + mb.toFixed(1).replace(".", ",") + " MB";
      function aviso(t) { info.className = "error"; info.textContent = t; }
      if (mb > maxMb) aviso("Pesa " + Math.round(mb) + " MB; el máximo es " + maxMb + " MB. Grábalo más corto o en 720p o 1080p.");
      reproductor.onloadedmetadata = function () {
        var s = reproductor.duration;
        if (!isFinite(s) || mb > maxMb) return;
        if (s > maxS + 1.5) aviso("Dura " + Math.round(s) + " s; el máximo es " + maxS + " s. Recórtalo en el celular antes de subirlo.");
        else info.textContent += " · " + Math.round(s) + " s";
      };
      reproductor.src = URL.createObjectURL(f);
    });
  }

  form.querySelectorAll("[data-sugerencias]").forEach(function (caja) {
    var t = document.getElementById(caja.dataset.sugerencias);
    if (!t) return;
    caja.querySelectorAll("[data-linea]").forEach(function (b) {
      b.addEventListener("click", function () {
        var linea = b.dataset.linea;
        var ya = t.value.indexOf(linea.trim());
        if (ya >= 0) {  // ya está: el cursor va al final de esa línea para completarla
          var fin = t.value.indexOf("\n", ya);
          fin = fin < 0 ? t.value.length : fin;
          t.focus();
          t.setSelectionRange(fin, fin);
          return;
        }
        var texto = t.value.replace(/\s+$/, "");
        var nuevo = (texto ? texto + "\n" : "") + linea;
        if (t.maxLength > 0 && nuevo.length > t.maxLength) return;
        t.value = nuevo;
        t.focus();
        t.setSelectionRange(nuevo.length, nuevo.length);
        t.scrollTop = t.scrollHeight;
        t.dispatchEvent(new Event("input"));
      });
    });
  });

  form.querySelectorAll("[data-confirmar-boton]").forEach(function (b) {
    b.addEventListener("click", function (e) { if (!confirm(b.dataset.confirmarBoton)) e.preventDefault(); });
  });
})();
