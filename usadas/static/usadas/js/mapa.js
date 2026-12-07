/* Mapa opcional del formulario: Leaflet + OpenStreetMap se cargan solo al abrir «Marcar el punto en el mapa».
   Toca o arrastra el pin, o «Usar mi ubicación». Guarda lat/lng en los campos ocultos; el servidor solo los conserva
   si la casilla «Mostrar el punto exacto» está marcada. data-mapa-leaflet = carpeta estática de Leaflet. */
(function () {
  var caja = document.querySelector("[data-mapa-form]");
  if (!caja) return;
  var det = caja.closest("details") || caja;
  var lat = document.getElementById("id_lat"), lng = document.getElementById("id_lng");
  var barrio = document.getElementById("id_barrio");
  var casilla = document.getElementById("id_punto_exacto");
  var lienzo = caja.querySelector("[data-mapa-lienzo]");
  var estado = caja.querySelector("[data-mapa-estado]");
  var centros = JSON.parse(document.getElementById("vt-centros").textContent);
  var base = caja.dataset.mapaLeaflet;
  var mapa = null, pin = null, cargando = false;

  function texto(t) { estado.textContent = t; }
  function cargar(listo) {
    if (window.L) return listo();
    if (cargando) return;
    cargando = true;
    var css = document.createElement("link");
    css.rel = "stylesheet";
    css.href = base + "leaflet.css";
    document.head.appendChild(css);
    var js = document.createElement("script");
    js.src = base + "leaflet.js";
    js.onload = listo;
    js.onerror = function () { cargando = false; texto("No se pudo cargar el mapa. Puedes publicar sin el punto exacto."); };
    document.head.appendChild(js);
  }
  function centro() {
    if (lat.value && lng.value) return [Number(lat.value), Number(lng.value)];
    var c = centros[barrio.value];
    return c || [6.2442, -75.5812];
  }
  function poner(ll, mover) {
    lat.value = ll.lat.toFixed(5);
    lng.value = ll.lng.toFixed(5);
    if (!pin) {
      pin = L.marker(ll, { draggable: true, keyboard: true, alt: "Pin de la moto" }).addTo(mapa);
      pin.on("dragend", function () { poner(pin.getLatLng(), false); });
    } else pin.setLatLng(ll);
    if (mover) mapa.setView(ll, Math.max(mapa.getZoom(), 16));
    casilla.checked = true;
    texto("Punto marcado. Toca otro lugar o arrastra el pin para moverlo.");
    quitar.hidden = false;
  }
  var quitar = caja.querySelector("[data-mapa-quitar]");
  function iniciar() {
    if (mapa) { mapa.invalidateSize(); return; }
    L.Icon.Default.imagePath = base + "images/";
    mapa = L.map(lienzo, { scrollWheelZoom: false }).setView(centro(), lat.value ? 16 : (centros[barrio.value] ? 15 : 12));
    L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
      maxZoom: 19, attribution: '© <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>'
    }).addTo(mapa);
    mapa.on("click", function (e) { poner(e.latlng, false); });
    if (lat.value && lng.value) poner(L.latLng(Number(lat.value), Number(lng.value)), false);
  }
  function abrir() { cargar(iniciar); }
  if (det.tagName === "DETAILS") {
    det.addEventListener("toggle", function () { if (det.open) abrir(); });
    if (det.open) abrir();
  } else abrir();

  barrio.addEventListener("change", function () {
    var c = centros[barrio.value];
    if (mapa && c && !pin) mapa.setView(c, 15);
  });
  quitar.addEventListener("click", function () {
    lat.value = lng.value = "";
    casilla.checked = false;
    if (pin) { mapa.removeLayer(pin); pin = null; }
    quitar.hidden = true;
    texto("Sin punto: en tu publicación se verá solo la zona aproximada.");
  });
  caja.querySelector("[data-mapa-ubicacion]").addEventListener("click", function () {
    if (!navigator.geolocation) return texto("Tu navegador no puede darnos la ubicación. Toca el mapa.");
    texto("Buscando tu ubicación…");
    navigator.geolocation.getCurrentPosition(function (p) {
      cargar(function () { iniciar(); poner(L.latLng(p.coords.latitude, p.coords.longitude), true); });
    }, function () { texto("No pudimos obtener tu ubicación. Toca el mapa para marcar el punto."); }, { enableHighAccuracy: true, timeout: 10000 });
  });
  if (!lat.value) quitar.hidden = true;
})();
