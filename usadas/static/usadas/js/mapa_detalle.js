/* Detalle: mapa con el pin que el vendedor eligió mostrar. Leaflet se carga solo aquí y solo cuando el mapa está por
   verse (o ya a la vista), así no pesa en la primera carga. */
(function () {
  var el = document.querySelector("[data-mapa-detalle]");
  if (!el) return;
  var base = el.dataset.leaflet, listo = false;
  function montar() {
    if (listo) return;
    listo = true;
    var css = document.createElement("link");
    css.rel = "stylesheet";
    css.href = base + "leaflet.css";
    document.head.appendChild(css);
    var js = document.createElement("script");
    js.src = base + "leaflet.js";
    js.onload = function () {
      var ll = [Number(el.dataset.lat), Number(el.dataset.lng)];
      el.innerHTML = "";
      L.Icon.Default.imagePath = base + "images/";
      var m = L.map(el, { scrollWheelZoom: false }).setView(ll, 16);
      L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", { maxZoom: 19,
        attribution: '© <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>' }).addTo(m);
      L.marker(ll, { keyboard: false, interactive: false }).addTo(m);
    };
    document.head.appendChild(js);
  }
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (e, o) { if (e[0].isIntersecting) { o.disconnect(); montar(); } }, { rootMargin: "300px" }).observe(el);
  } else montar();
})();
