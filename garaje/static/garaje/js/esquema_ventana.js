/* La lámina dentro de la ventana del despiece (esquema_ventana.html): los enlaces que salen de la lámina no se quedan
   en la ventana (los del sitio abren la página completa y los externos, otra pestaña) y los internos (#…) no suman
   pasos al historial, para que Atrás cierre la ventana. */
document.addEventListener("click", (e) => {
  const a = e.target.closest && e.target.closest("a[href]");
  if (!a) return;
  const href = a.getAttribute("href");
  if (href.startsWith("#")) {
    if (!e.defaultPrevented) {
      e.preventDefault();
      document.getElementById(href.slice(1))?.scrollIntoView({ block: "start" });
    }
  } else if (a.origin === location.origin) a.target = "_top";
  else { a.target = "_blank"; a.rel = "noopener"; }
});
