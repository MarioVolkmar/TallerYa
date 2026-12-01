// Worker del buscador semántico de «Describe la falla»: multilingual-e5-small cuantizado (Transformers.js, mismo modelo
// que el índice del servidor). El modelo se baja una vez de Hugging Face y queda en la caché del navegador.
import { pipeline, env } from "../vendor/transformers/transformers.min.js";

env.allowLocalModels = false;
env.backends.onnx.wasm.wasmPaths = new URL("../vendor/transformers/", import.meta.url).href;
env.backends.onnx.wasm.numThreads = 1;
let extractor = null;

self.onmessage = async (e) => {
  const { tipo, texto, id } = e.data;
  try {
    if (!extractor) {
      extractor = await pipeline("feature-extraction", "Xenova/multilingual-e5-small", {
        dtype: "q8",
        progress_callback: (p) => { if (p.status === "progress" && p.file && p.file.endsWith(".onnx")) self.postMessage({ tipo: "progreso", pct: Math.round(p.progress || 0) }); },
      });
    }
    if (tipo === "preparar") { self.postMessage({ tipo: "listo" }); return; }
    // Igual que el servidor (diagnostico_libre.plano): sin tildes, minúsculas, solo ASCII
    const plano = texto.normalize("NFKD").replace(/[̀-ͯ]/g, "").replace(/[^\x00-\x7f]/g, "").toLowerCase();
    const salida = await extractor("query: " + plano, { pooling: "mean", normalize: true });
    const v = salida.data, q = new Int8Array(v.length);
    let maximo = 0;
    for (let i = 0; i < v.length; i++) maximo = Math.max(maximo, Math.abs(v[i]));
    for (let i = 0; i < v.length; i++) q[i] = Math.round((v[i] / (maximo || 1)) * 127);
    let bin = "";
    for (let i = 0; i < q.length; i++) bin += String.fromCharCode(q[i] & 255);
    self.postMessage({ tipo: "vector", id, qv: btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "") });
  } catch (err) {
    self.postMessage({ tipo: "error", id, msg: String(err && err.message || err) });
  }
};
