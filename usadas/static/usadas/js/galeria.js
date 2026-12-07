/* Galería de una moto usada: pista con scroll-snap (se desliza con el dedo), flechas, contador, miniaturas,
   teclado, video que se carga al tocar y pantalla completa en un <dialog>. */
(function () {
  var raiz = document.querySelector("[data-galeria]");
  if (!raiz) return;
  var pantalla = document.querySelector("[data-pantalla]");

  function controlar(marco, alCambiar) {
    var pista = marco.querySelector("[data-pista]");
    var items = pista.children;
    var contador = marco.querySelector("[data-contador]");
    var actual = 0;
    function indice() { return Math.round(pista.scrollLeft / Math.max(1, pista.clientWidth)); }
    function ir(n, suave) {
      n = (n + items.length) % items.length;
      pista.scrollTo({ left: n * pista.clientWidth, behavior: suave === false ? "auto" : "smooth" });
    }
    function marcar() {
      var n = indice();
      if (n === actual) return;
      detenerVideos(items[actual]);
      actual = n;
      if (contador) contador.textContent = (n + 1) + "/" + items.length;
      if (alCambiar) alCambiar(n);
    }
    var espera;
    pista.addEventListener("scroll", function () { clearTimeout(espera); espera = setTimeout(marcar, 60); }, { passive: true });
    var ant = marco.querySelector("[data-ant]"), sig = marco.querySelector("[data-sig]");
    if (ant) ant.addEventListener("click", function () { ir(indice() - 1); });
    if (sig) sig.addEventListener("click", function () { ir(indice() + 1); });
    pista.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { e.preventDefault(); ir(indice() - 1); }
      if (e.key === "ArrowRight") { e.preventDefault(); ir(indice() + 1); }
    });
    pista.querySelectorAll("[data-video], [data-video-archivo]").forEach(prepararVideo);
    return { ir: ir, indice: indice, pista: pista };
  }

  function prepararVideo(b) {
    b.addEventListener("click", function () {
      if (b.dataset.videoArchivo) {  // subido a TallerYa: se descarga solo al tocar (preload none hasta aquí)
        var v = document.createElement("video");
        v.src = b.dataset.videoArchivo;
        v.controls = true;
        v.autoplay = true;
        v.playsInline = true;
        v.className = "gl-iframe";
        b.hidden = true;
        b.parentNode.appendChild(v);
        return;
      }
      var src = b.dataset.video;
      if (!src || src === "None") return;
      var f = document.createElement("iframe");
      f.src = src;
      f.title = "Video de la moto";
      f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      f.allowFullscreen = true;
      f.referrerPolicy = "strict-origin-when-cross-origin";
      f.className = "gl-iframe";
      b.hidden = true;
      b.parentNode.appendChild(f);
    });
  }
  function detenerVideos(contenedor) {
    if (!contenedor) return;
    contenedor.querySelectorAll(".gl-iframe").forEach(function (f) {
      var b = f.parentNode.querySelector("[data-video], [data-video-archivo]");
      if (b) b.hidden = false;
      f.remove();
    });
  }

  var minis = raiz.querySelectorAll("[data-ir]");
  function marcarMini(n) {
    minis.forEach(function (m) {
      var si = Number(m.dataset.ir) === n;
      m.classList.toggle("activa", si);
      if (si) m.setAttribute("aria-current", "true"); else m.removeAttribute("aria-current");
      if (si && m.parentNode.scrollWidth > m.parentNode.clientWidth) {
        m.parentNode.scrollTo({ left: m.offsetLeft - m.parentNode.clientWidth / 2 + m.clientWidth / 2, behavior: "smooth" });
      }
    });
  }
  var principal = controlar(raiz.querySelector(".gl-marco"), marcarMini);
  principal.pista.scrollLeft = 0;  // el navegador a veces restaura el desplazamiento al volver a la página
  marcarMini(0);
  minis.forEach(function (m) { m.addEventListener("click", function () { principal.ir(Number(m.dataset.ir)); }); });

  if (!pantalla || !pantalla.showModal) return;
  function abrir() {
    var n = principal.indice();
    detenerVideos(principal.pista);
    var copia = raiz.querySelector(".gl-marco").cloneNode(true);
    copia.querySelectorAll("[data-expandir]").forEach(function (x) { x.remove(); });
    copia.querySelectorAll("img[loading]").forEach(function (i) { i.removeAttribute("loading"); });
    copia.classList.add("gl-grande");
    pantalla.appendChild(copia);
    pantalla.showModal();
    var c = controlar(copia, function (k) { principal.ir(k, false); });
    c.ir(n, false);
    c.pista.focus();
  }
  raiz.querySelectorAll("[data-ampliar], [data-expandir]").forEach(function (b) { b.addEventListener("click", abrir); });
  pantalla.querySelector("[data-cerrar]").addEventListener("click", function () { pantalla.close(); });
  pantalla.addEventListener("close", function () {
    pantalla.querySelectorAll(".gl-grande").forEach(function (x) { x.remove(); });
    raiz.querySelector("[data-pista]").focus({ preventScroll: true });
  });
  pantalla.addEventListener("click", function (e) { if (e.target === pantalla) pantalla.close(); });
})();
