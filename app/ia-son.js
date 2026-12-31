// Reconnaissance des chants dans le téléphone. Modèle BirdNET v2.4 (Cornell Lab et TU Chemnitz, licence CC BY-NC-SA 4.0), version ONNX de tphakala.
import * as ort from '../moteur-ia/ort.wasm.min.mjs';
import { assemble } from './outils-ia.js';
ort.env.wasm.wasmPaths = new URL('../moteur-ia/', import.meta.url).href; ort.env.wasm.numThreads = self.crossOriginIsolated ? Math.min(4, Math.max(1, (navigator.hardwareConcurrency || 4) - 2)) : 1;
let s;
self.onmessage = async ({ data }) => { try { if (!s) { s = await ort.InferenceSession.create(await assemble('son'), { executionProviders: ['wasm'], graphOptimizationLevel: 'all' }); } 
  const x = data.son, N = 144000, pas = x.length > N * 40 ? N : 72000, D = []; for (let d = 0; d < Math.max(1, x.length - pas / 2); d += pas) D.push(d); const best = new Map();
  for (let k = 0; k < D.length; k++) { const t = new Float32Array(N); t.set(x.subarray(D[k], D[k] + N)); const r = await s.run({ [s.inputNames[0]]: new ort.Tensor('float32', t, [1, N]) }), o = r[s.outputNames[0]].data; for (const i of data.idx) { const v = 1 / (1 + Math.exp(-o[i])); if (v > .03) { const b = best.get(i); if (!b || v > b[0]) best.set(i, [v, D[k] / 48000]); } } postMessage({ avance: (k + 1) / D.length }); }
  postMessage({ l: [...best].map(([i, [v, t]]) => [i, v, t]) }); } catch (e) { postMessage({ erreur: String(e?.message || e) }); } };
