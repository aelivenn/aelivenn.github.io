// Travailleur de reconnaissance : tout se passe dans le téléphone, la photo ne part nulle part.
// Modèle BioCLIP 2 (Imageomics Institute, licence MIT), partie image, version 8 bits.
import * as ort from '../moteur-ia/ort.wasm.min.mjs';
const MODELE = 'https://huggingface.co/fushanbobfan/bioclip2-vitl14-image-onnx/resolve/main/bioclip2_vitl14_image_int8.onnx', TAILLE = 306927209;
const MOY = [.48145466, .4578275, .40821073], ECT = [.26862954, .26130258, .27577711];
ort.env.wasm.wasmPaths = new URL('../moteur-ia/', import.meta.url).href;
ort.env.wasm.numThreads = self.crossOriginIsolated ? Math.min(4, Math.max(1, (navigator.hardwareConcurrency || 4) - 2)) : 1;
let session, table;
async function octets(suivi) {
  const c = await caches.open('ia'), g = await c.match('/modele'); if (g) return g.arrayBuffer();
  const r = await fetch(MODELE); if (!r.ok) throw new Error('téléchargement refusé ' + r.status);
  const b = new Uint8Array(TAILLE), l = r.body.getReader(); let n = 0, t = 0;
  for (;;) { const { done, value } = await l.read(); if (done) break; if (n + value.length > TAILLE) throw new Error('fichier inattendu'); b.set(value, n); n += value.length; if (Date.now() - t > 250) { t = Date.now(); suivi(n / TAILLE); } }
  if (n !== TAILLE) throw new Error('téléchargement incomplet');
  await c.put('/modele', new Response(new Blob([b]), { headers: { 'Content-Length': TAILLE } })); return b.buffer;
}
async function prepare(suivi) {
  if (!table) { const b = await (await fetch('../donnees/empreintes.bin')).arrayBuffer(), n = new Uint32Array(b, 0, 1)[0]; table = { n, ids: new Uint32Array(b, 4, n), k: new Float32Array(b, 4 + 4 * n, n), q: new Int8Array(b, 4 + 8 * n) }; }
  if (!session) { const m = await octets(suivi); suivi(1); session = await ort.InferenceSession.create(m, { executionProviders: ['wasm'], graphOptimizationLevel: 'all' }); }
}
async function empreinte(px) {
  const d = new Float32Array(3 * 224 * 224); for (let i = 0; i < 224 * 224; i++) for (let c = 0; c < 3; c++) d[c * 50176 + i] = (px[i * 4 + c] / 255 - MOY[c]) / ECT[c];
  const r = await session.run({ [session.inputNames[0]]: new ort.Tensor('float32', d, [1, 3, 224, 224]) }), e = r[session.outputNames[0]].data; let s = 0; for (const v of e) s += v * v; s = Math.sqrt(s); return Float32Array.from(e, v => v / s);
}
self.onmessage = async ({ data }) => {
  try {
    await prepare(p => postMessage({ p })); if (!data.vues) return postMessage({ pret: true });
    const t0 = performance.now(), moy = new Float32Array(768); for (const v of data.vues) { const e = await empreinte(v); for (let i = 0; i < 768; i++) moy[i] += e[i]; } let s = 0; for (const v of moy) s += v * v; s = Math.sqrt(s); for (let i = 0; i < 768; i++) moy[i] /= s;
    const c = new Float32Array(table.n); for (let j = 0, p = 0; j < table.n; j++) { let x = 0; for (let i = 0; i < 768; i++) x += moy[i] * table.q[p++]; c[j] = 100 * x * table.k[j]; }
    postMessage({ scores: c, ids: table.ids, ms: performance.now() - t0, fils: ort.env.wasm.numThreads });
  } catch (e) { postMessage({ erreur: String(e?.message || e) }); }
};
