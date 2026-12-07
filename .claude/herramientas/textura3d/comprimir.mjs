// Aligera la descarga de un GLB «textura pintable» ya armado (la geometría no cambia):
//   node comprimir.mjs entrada.glb salida.glb
// - une vértices iguales tras redondear, ordena triángulos y vértices (caché de GPU y compresión), y
// - guarda la malla con EXT_meshopt_compression (glTF estándar; el visor baja su decodificador, ~9 KB, solo con estos GLB).
// Redondeos por debajo de lo visible: posición a 14 bits por nodo, normal a 7 bits, UV a 1/4 de téxel del atlas.
import { readFileSync, writeFileSync } from "node:fs";
import { MeshoptEncoder as E } from "meshoptimizer";
await E.ready;
const [, , ent, sal] = process.argv, d = readFileSync(ent), nj = d.readUInt32LE(12), g = JSON.parse(d.subarray(20, 20 + nj)), base = 28 + nj;
const T = { 5120: Int8Array, 5121: Uint8Array, 5122: Int16Array, 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array }, C = { SCALAR: 1, VEC2: 2, VEC3: 3 };
const leer = (i) => { const a = g.accessors[i], v = g.bufferViews[a.bufferView], t = T[a.componentType], c = C[a.type], b = t.BYTES_PER_ELEMENT, paso = v.byteStride || b * c, out = new t(a.count * c);
  const dv = new DataView(d.buffer, d.byteOffset + base + (v.byteOffset || 0) + (a.byteOffset || 0)), L = { 5120: "getInt8", 5121: "getUint8", 5122: "getInt16", 5123: "getUint16", 5125: "getUint32", 5126: "getFloat32" }[a.componentType];
  for (let k = 0; k < a.count; k++) for (let j = 0; j < c; j++) out[k * c + j] = dv[L](k * paso + j * b, true); return out; };
const trozos = [], vistas = [], accs = []; let largo = 0, crudo = 0;
const poner = (b) => { const r = largo % 4; if (r) { trozos.push(Buffer.alloc(4 - r)); largo += 4 - r; } const o = largo; trozos.push(Buffer.from(b.buffer, b.byteOffset, b.byteLength)); largo += b.byteLength; return o; };
const vista = (datos, n, paso, modo, target) => {     // datos: Uint8Array n*paso
  const cod = E.encodeGltfBuffer(datos, n, paso, modo), o = poner(cod);
  const bv = { buffer: 1, byteOffset: crudo, byteLength: n * paso, target, extensions: { EXT_meshopt_compression: { buffer: 0, byteOffset: o, byteLength: cod.length, byteStride: paso, count: n, mode: modo } } };
  if (modo === "ATTRIBUTES") bv.byteStride = paso;
  crudo += Math.ceil(n * paso / 4) * 4; vistas.push(bv); return vistas.length - 1;
};
const bytes = (a) => new Uint8Array(a.buffer, a.byteOffset, a.byteLength);
let v0 = 0, v1 = 0;
for (const m of g.meshes) for (const p of m.primitives) {
  const at = p.attributes, P = leer(at.POSITION), N = at.NORMAL === undefined ? null : leer(at.NORMAL), U = at.TEXCOORD_0 === undefined ? null : leer(at.TEXCOORD_0), I = leer(p.indices), n = P.length / 3; v0 += n;
  const aP = g.accessors[at.POSITION], entero = P instanceof Int16Array;
  if (entero) for (let i = 0; i < P.length; i++) P[i] = Math.max(-32767, Math.min(32767, Math.round(P[i] / 4) * 4));
  if (U) for (let i = 0; i < U.length; i++) U[i] = Math.min(65535, Math.round(U[i] / 8) * 8);
  if (!entero || (N && !(N instanceof Int8Array)) || (U && !(U instanceof Uint16Array))) throw new Error("formato no previsto");
  const uno = new Map(), re = new Uint32Array(n); const ori = [];
  for (let i = 0; i < n; i++) { const k = P[3 * i] + "," + P[3 * i + 1] + "," + P[3 * i + 2] + (N ? "|" + N[3 * i] + "," + N[3 * i + 1] + "," + N[3 * i + 2] : "") + (U ? "|" + U[2 * i] + "," + U[2 * i + 1] : ""); let q = uno.get(k); if (q === undefined) { q = ori.length; uno.set(k, q); ori.push(i); } re[i] = q; }
  let J = []; for (let t = 0; t < I.length; t += 3) { const a = re[I[t]], b = re[I[t + 1]], c = re[I[t + 2]]; if (a !== b && b !== c && c !== a) J.push(a, b, c); }
  J = new Uint32Array(J); const [mapa, total] = E.reorderMesh(J, true, true); v1 += total;
  const P2 = new Int16Array(total * 4), N2 = new Int8Array(total * 4), U2 = new Uint16Array(total * 2);
  for (let k = 0; k < ori.length; k++) { const q = mapa[k], i = ori[k]; if (q >= total) continue; for (let j = 0; j < 3; j++) { P2[4 * q + j] = P[3 * i + j]; if (N) N2[4 * q + j] = N[3 * i + j]; } if (U) { U2[2 * q] = U[2 * i]; U2[2 * q + 1] = U[2 * i + 1]; } }
  const mn = [32767, 32767, 32767], mx = [-32767, -32767, -32767]; for (let q = 0; q < total; q++) for (let j = 0; j < 3; j++) { mn[j] = Math.min(mn[j], P2[4 * q + j]); mx[j] = Math.max(mx[j], P2[4 * q + j]); }
  const acc = (o) => accs.push({ byteOffset: 0, ...o }) - 1;
  const sale = { POSITION: acc({ bufferView: vista(bytes(P2), total, 8, "ATTRIBUTES", 34962), componentType: 5122, normalized: aP.normalized, count: total, type: "VEC3", min: mn, max: mx }) };
  if (N) sale.NORMAL = acc({ bufferView: vista(bytes(N2), total, 4, "ATTRIBUTES", 34962), componentType: 5120, normalized: true, count: total, type: "VEC3" });
  if (U) sale.TEXCOORD_0 = acc({ bufferView: vista(bytes(U2), total, 4, "ATTRIBUTES", 34962), componentType: 5123, normalized: true, count: total, type: "VEC2" });
  const J16 = total <= 65535 ? Uint16Array.from(J) : J; p.indices = acc({ bufferView: vista(bytes(J16), J.length, J16.BYTES_PER_ELEMENT, "TRIANGLES", 34963), componentType: total <= 65535 ? 5123 : 5125, count: J.length, type: "SCALAR" }); p.attributes = sale;
}
for (const im of g.images || []) { const v = g.bufferViews[im.bufferView]; const o = poner(d.subarray(base + (v.byteOffset || 0), base + (v.byteOffset || 0) + v.byteLength)); vistas.push({ buffer: 0, byteOffset: o, byteLength: v.byteLength }); im.bufferView = vistas.length - 1; }
while (largo % 4) { trozos.push(Buffer.alloc(1)); largo++; }
g.accessors = accs; g.bufferViews = vistas; g.buffers = [{ byteLength: largo }, { byteLength: crudo, extensions: { EXT_meshopt_compression: { fallback: true } } }];
for (const k of ["extensionsUsed", "extensionsRequired"]) g[k] = [...new Set([...(g[k] || []), "EXT_meshopt_compression"])];
let js = Buffer.from(JSON.stringify(g)); js = Buffer.concat([js, Buffer.alloc((4 - js.length % 4) % 4, 32)]);
const cab = Buffer.alloc(20); [0x46546c67, 2, 28 + js.length + largo, js.length, 0x4e4f534a].forEach((v, i) => cab.writeUInt32LE(v, i * 4)); const cb = Buffer.alloc(8); cb.writeUInt32LE(largo, 0); cb.writeUInt32LE(0x004e4942, 4);
writeFileSync(sal, Buffer.concat([cab, js, cb, ...trozos]));
console.log(`comprimir: ${Math.round(d.length / 1000)} -> ${Math.round((28 + js.length + largo) / 1000)} KB, vértices ${v0} -> ${v1}`);
