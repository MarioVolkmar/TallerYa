// Arranque del visor 3D. Va con `defer` (no frena la lectura del HTML): three.js, moto3d.js y construir.js ya
// empezaron a bajar por los <link rel="modulepreload"> de la plantilla; aquí se precargan los demás módulos y,
// cuando el visor está a la vista (o por aparecer), se arranca moto3d.js.
(function () {
  var visor = document.getElementById("visor");
  if (!visor) return;
  var script = document.currentScript;
  var modulo = script.dataset.modulo;
  // three.js y sus addons salen del importmap de la página (nuestros estáticos, con su huella en producción)
  var mapa = {};
  try { mapa = JSON.parse(document.querySelector('script[type="importmap"]').textContent).imports || {}; } catch (e) {}
  var librerias = ["three", "three/addons/controls/OrbitControls.js", "three/addons/utils/BufferGeometryUtils.js"]
    .map(function (k) { return mapa[k]; }).filter(Boolean);
  // Módulos propios que importa moto3d.js (sin precarga se piden en cascada: uno, luego sus importados...).
  // Van sin huella de versión, igual que como los pide moto3d.js con su import relativo.
  var carpeta = modulo.replace(/moto3d(\.[0-9a-f]+)?\.js(\?.*)?$/, "moto3d/");
  var propios = ["construir.js", "rasgos.js", "texturas.js", "geometria.js", "comun.js", "cache.js", "glb.js"].map(function (n) { return carpeta + n; });
  var cargado = false;
  // Vista previa mientras se arma la moto: la foto de la visita anterior (la guarda moto3d.js) reemplaza la
  // silueta que trae la página. Va en el aviso de carga, así se va con él.
  var aviso = document.getElementById("visor-cargando");
  var previa = null;
  try { previa = localStorage.getItem("ty3d-previa:" + location.pathname); } catch (e) {}
  if (aviso && previa && previa.indexOf("data:image/") === 0) {
    aviso.classList.remove("visor-silueta");
    aviso.classList.add("visor-previa");
    aviso.style.backgroundImage = 'url("' + previa + '")';
  }

  function precargar(url, cruzado) {
    var l = document.createElement("link");
    l.rel = "modulepreload";
    l.href = url;
    if (cruzado) l.crossOrigin = "";
    document.head.appendChild(l);
  }
  function arrancar() {
    var m = document.createElement("script");
    m.type = "module";
    m.src = modulo;
    document.body.appendChild(m);
  }
  // El 3D es lo primero que se ve en la ficha: arranca apenas la página terminó de leerse y se pintó un cuadro.
  // (El esquema del despiece está más abajo y lo espera: ver despiece.js.)
  function empezar() {
    requestAnimationFrame(function () { setTimeout(arrancar, 0); });
  }
  function adelantarModelo() {
    var datos;
    try { datos = JSON.parse(document.getElementById("datos-moto").textContent); } catch (e) { return; }
    // (el mismo módulo que importa moto3d.js; si falla, moto3d.js lo pide como siempre)
    import(carpeta + "glb.js").then(function (m) { m.adelantarGlb(datos.linea); }).catch(function () {});
  }
  function cargar() {
    if (cargado) return;
    cargado = true;
    (window.tyM = window.tyM || []).push(["visor_3d", { origen: "moto" }]);
    librerias.forEach(function (url) { precargar(url, false); });
    precargar(modulo, false);
    propios.forEach(function (url) { precargar(url, false); });
    // (con DOMContentLoaded ya está el bloque #datos-moto, que va más abajo en la plantilla)
    function listo() { adelantarModelo(); empezar(); }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", listo);
    else listo();
  }

  var caja = visor.getBoundingClientRect();
  // (innerHeight 0: ventana sin tamaño todavía, como una pestaña oculta; ahí el vigía no avisa, se carga de una)
  var yaSeVe = !innerHeight || (caja.top < innerHeight + 300 && caja.bottom > -300);
  if (yaSeVe || !("IntersectionObserver" in window)) return cargar();
  // Mientras espera, el aviso de "sin conexión" de la página no debe saltar
  window.__moto3dEsperando = true;
  var vigia = new IntersectionObserver(function (entradas) {
    if (entradas.some(function (e) { return e.isIntersecting; })) { vigia.disconnect(); cargar(); }
  }, { rootMargin: "300px" });
  vigia.observe(visor);
})();
