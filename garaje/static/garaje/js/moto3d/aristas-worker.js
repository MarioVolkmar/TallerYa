// Líneas de Rayos X fuera del hilo de la página. En los modelos de Tripo costaban varios segundos en un celular y
// congelaban la pantalla. Es el mismo cálculo de THREE.EdgesGeometry (r160), sin cargar three.js aquí.
// Entra: { mallas: [{ P: Float32Array de posiciones, I: índices o null }], angulo }. Sale: una Float32Array por malla.
function aristas(P, I, angulo) {
  const precision = 1e4, limite = Math.cos((Math.PI / 180) * angulo);
  const n = I ? I.length : P.length / 3;
  const vistas = new Map(), salida = [];
  const linea = (a, b) => salida.push(P[a * 3], P[a * 3 + 1], P[a * 3 + 2], P[b * 3], P[b * 3 + 1], P[b * 3 + 2]);
  const id = [0, 0, 0], clave = ["", "", ""];
  for (let i = 0; i < n; i += 3) {
    for (let j = 0; j < 3; j++) {
      const v = (id[j] = I ? I[i + j] : i + j);
      clave[j] = `${Math.round(P[v * 3] * precision)},${Math.round(P[v * 3 + 1] * precision)},${Math.round(P[v * 3 + 2] * precision)}`;
    }
    if (clave[0] === clave[1] || clave[1] === clave[2] || clave[2] === clave[0]) continue; // triángulo sin área
    const a = id[0] * 3, b = id[1] * 3, c = id[2] * 3;
    const ux = P[c] - P[b], uy = P[c + 1] - P[b + 1], uz = P[c + 2] - P[b + 2];
    const vx = P[a] - P[b], vy = P[a + 1] - P[b + 1], vz = P[a + 2] - P[b + 2];
    let x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx;
    const largo = Math.hypot(x, y, z) || 1;
    x /= largo; y /= largo; z /= largo;
    for (let j = 0; j < 3; j++) {
      const k = (j + 1) % 3;
      const ida = `${clave[j]}_${clave[k]}`, vuelta = `${clave[k]}_${clave[j]}`;
      const otra = vistas.get(vuelta);
      if (otra) {
        if (x * otra.x + y * otra.y + z * otra.z <= limite) linea(id[j], id[k]);
        vistas.set(vuelta, null);
      } else if (!vistas.has(ida)) {
        vistas.set(ida, { a: id[j], b: id[k], x, y, z });
      }
    }
  }
  for (const e of vistas.values()) if (e) linea(e.a, e.b); // bordes de un solo triángulo
  return new Float32Array(salida);
}

self.onmessage = (e) => {
  const { mallas, angulo } = e.data;
  const listas = mallas.map((m) => aristas(m.P, m.I, angulo));
  self.postMessage(listas, listas.map((a) => a.buffer));
};
