// Reconnaissance des photos, dans le téléphone. Deux yeux : BioCLIP (rapide, 87 Mo) et BioCLIP 2 (précis, 307 Mo), Imageomics Institute, licence MIT.
import * as ort from '../moteur-ia/ort.wasm.min.mjs';
import { assemble } from './outils-ia.js';
const MOY = [.48145466, .4578275, .40821073], ECT = [.26862954, .26130258, .27577711];
ort.env.wasm.wasmPaths = new URL('../moteur-ia/', import.meta.url).href;
ort.env.wasm.numThreads = self.crossOriginIsolated ? Math.min(4, Math.max(1, (navigator.hardwareConcurrency || 4) - 2)) : 1;
let S = null, quel = null, T = {};
async function prepare(n, t = n) {
  if (!T[t]) { let b; if (t === n) { const r = await fetch(new URL(`../ia/table-${n}.bin?v=2`, import.meta.url)); if (!r.ok) throw new Error('table ' + r.status); b = await r.arrayBuffer(); } else b = await assemble(t); const [k, d] = new Uint32Array(b, 0, 2); T[t] = { k, d, ids: new Uint32Array(b, 8, k), e: new Float32Array(b, 8 + 4 * k, k), q: new Int8Array(b, 8 + 8 * k) }; }
  if (quel !== n) { await S?.release?.(); S = null; quel = null; S = await ort.InferenceSession.create(await assemble(n), { executionProviders: ['wasm'], graphOptimizationLevel: 'all' }); quel = n; }
}
async function empreinte(px) {
  const d = new Float32Array(3 * 224 * 224); for (let i = 0; i < 224 * 224; i++) for (let c = 0; c < 3; c++) d[c * 50176 + i] = (px[i * 4 + c] / 255 - MOY[c]) / ECT[c];
  const r = await S.run({ [S.inputNames[0]]: new ort.Tensor('float32', d, [1, 3, 224, 224]) }), e = r[S.outputNames[0]].data; let s = 0; for (const v of e) s += v * v; s = Math.sqrt(s); return Float32Array.from(e, v => v / s);
}
// Les demandes passent une par une. Entre deux regards, on laisse arriver l'ordre d'arrêter.
const STOP = new Set(); let suite = Promise.resolve();
self.onmessage = ({ data }) => { if (data.annule) return void STOP.add(data.annule); suite = suite.then(() => STOP.has(data.no) ? 0 : fais(data)); };
async function fais(data) {
  const dis = m => postMessage({ ...m, no: data.no }), souffle = async () => { await new Promise(r => setTimeout(r)); if (STOP.has(data.no)) throw new Error('remplacé'); };
  try {
    // Plusieurs regards d'un coup (série ou vidéo) : on garde l'empreinte de chacun, et ses notes sur une ou deux listes d'espèces.
    if (data.regards) {
      const L = data.tables || [data.modele]; for (const t of L) await prepare(data.modele, t); dis({ pret: 1 }); const E = [], N = [];
      for (let j = 0; j < data.regards.length; j++) { await souffle(); const v = await empreinte(data.regards[j]); E.push(v); N.push(L.map(t => { const { k, d, e, q } = T[t], c = new Float32Array(k); for (let a = 0, p = 0; a < k; a++) { let x = 0; for (let i = 0; i < d; i++) x += v[i] * q[p++]; c[a] = 100 * x * e[a]; } return c; })); dis({ avance: (j + 1) / data.regards.length }); }
      return dis({ E, N, ids: L.map(t => T[t].ids) });
    }
    await prepare(data.modele, data.table); dis({ pret: 1 }); const { k, d, ids, e, q } = T[data.table || data.modele], moy = new Float32Array(d);
    for (let j = 0; j < data.vues.length; j++) { await souffle(); const v = await empreinte(data.vues[j]); for (let i = 0; i < d; i++) moy[i] += v[i]; dis({ avance: (j + 1) / data.vues.length }); }
    let s = 0; for (const v of moy) s += v * v; s = Math.sqrt(s); const c = new Float32Array(k); for (let j = 0, p = 0; j < k; j++) { let x = 0; for (let i = 0; i < d; i++) x += moy[i] / s * q[p++]; c[j] = 100 * x * e[j]; }
    dis({ scores: c, ids, fils: ort.env.wasm.numThreads });
  } catch (x) { dis({ erreur: String(x?.message || x) }); }
}
