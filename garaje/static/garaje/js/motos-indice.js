// Índice público /motos/: busca por nombre y filtra por tipo sobre las tarjetas ya pintadas.
// Cada marca es un <details> cerrado; al buscar o filtrar se abren las que tienen coincidencias y al limpiar se cierran.
(() => {
  const caja = document.querySelector("[data-mi-buscar]");
  if (!caja) return;
  const llano = (s) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
  const pegado = (s) => s.replace(/[^a-z0-9]/g, "");
  const texto = caja.querySelector("input");
  const borrar = caja.querySelector("[data-mi-borrar]");
  const botones = [...caja.querySelectorAll("button[data-tipo]")];
  const cuenta = caja.querySelector("[data-mi-cuenta]");
  const vacio = document.querySelector("[data-mi-vacio]");
  const marcas = [...document.querySelectorAll("[data-mi-marca]")].map((seccion) => ({
    seccion,
    n: seccion.querySelector(".mi-marca-n"),
    nTotal: seccion.querySelector(".mi-marca-n").textContent,
    motos: [...seccion.querySelectorAll("li[data-tipo]")].map((li) => {
      const nombre = llano(li.dataset.nombre);
      return { li, tipo: li.dataset.tipo, nombre, junto: pegado(nombre) };
    }),
  }));
  let tipo = "";

  function filtrar() {
    borrar.hidden = !texto.value;
    const q = llano(texto.value).trim();
    const palabras = q.split(/\s+/);
    const junto = pegado(q);
    const activo = q !== "" || tipo !== "";
    let total = 0;
    for (const m of marcas) {
      let n = 0;
      for (const x of m.motos) {
        // «nkd125» y «NKD 125» encuentran lo mismo
        const si = (!tipo || x.tipo === tipo) &&
          (!q || palabras.every((p) => x.nombre.includes(p)) || (junto !== "" && x.junto.includes(junto)));
        x.li.hidden = !si;
        if (si) n++;
      }
      m.seccion.hidden = !n;
      m.seccion.open = activo && n > 0;
      m.n.textContent = activo ? (n === 1 ? "1 moto" : `${n} motos`) : m.nTotal;
      total += n;
    }
    vacio.hidden = total > 0;
    cuenta.textContent = total === 1 ? "1 moto" : `${total} motos`;
  }

  function elegir(nuevo) {
    tipo = nuevo;
    for (const b of botones) b.setAttribute("aria-pressed", String(b.dataset.tipo === tipo));
    filtrar();
  }

  texto.addEventListener("input", filtrar);
  borrar.addEventListener("click", () => { texto.value = ""; filtrar(); texto.focus(); });
  for (const b of botones) b.addEventListener("click", () => elegir(b.dataset.tipo));
  vacio.querySelector("[data-mi-limpiar]").addEventListener("click", () => { texto.value = ""; elegir(""); texto.focus(); });
  caja.hidden = false;
  if (texto.value) filtrar(); // (el navegador puede devolver lo escrito al volver atrás)
})();
