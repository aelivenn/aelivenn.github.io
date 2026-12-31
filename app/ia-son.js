// Reconnaissance des chants dans le téléphone. Modèle BirdNET v2.4 (Cornell Lab et TU Chemnitz, licence CC BY-NC-SA 4.0), version ONNX de tphakala.
// BirdNET ne connaît que les oiseaux d'ici. On lui a ajouté une deuxième liste (outils/voix.py) : grenouilles, criquets, cigales et quelques mammifères, apprise sur des sons d'iNaturalist.
import * as ort from '../moteur-ia/ort.wasm.min.mjs';
import { assemble } from './outils-ia.js';
ort.env.wasm.wasmPaths = new URL('../moteur-ia/', import.meta.url).href; ort.env.wasm.numThreads = self.crossOriginIsolated ? Math.min(4, Math.max(1, (navigator.hardwareConcurrency || 4) - 2)) : 1;
// Ces octets, collés à la fin du modèle, font aussi sortir l'empreinte du son (1024 nombres) : la même oreille sert aux deux listes.
const PLUS = '3a3462320a2a6d6f64656c2f474c4f42414c5f4156475f504f4f4c2f4d65616e5f53717565657a655f5f313639313a3012040a020801', N = 144000;
let s, v;
async function prete() {
  if (s) return; const m = new Uint8Array(await assemble('son')), q = Uint8Array.from(PLUS.match(/../g), x => parseInt(x, 16)), b = new Uint8Array(m.length + q.length); b.set(m); b.set(q, m.length); s = await ort.InferenceSession.create(b, { executionProviders: ['wasm'], graphOptimizationLevel: 'all' });
  // voix.bin : [classes][1024][numéros d'espèce, 0 = rien][échelle][biais][poids sur 8 bits]
  try { const r = await fetch(new URL('../ia/voix.bin?v=2', import.meta.url)); if (r.ok) { const b = await r.arrayBuffer(), [n, d] = new Uint32Array(b, 0, 2); v = { n, d, ids: new Uint32Array(b, 8, n), e: new Float32Array(b, 8 + 4 * n, n), b: new Float32Array(b, 8 + 8 * n, n), p: new Int8Array(b, 8 + 12 * n, n * d) }; } } catch { }
}
function autres(x) { if (!v) return []; let q = 0; for (const a of x) q += a * a; q = 1 / (Math.sqrt(q) || 1); const z = new Float64Array(v.n); let mx = -1e9; for (let c = 0; c < v.n; c++) { let t = 0; const o = c * v.d; for (let i = 0; i < v.d; i++) t += v.p[o + i] * x[i]; z[c] = t * q * v.e[c] + v.b[c]; if (z[c] > mx) mx = z[c]; } let S = 0; for (let c = 0; c < v.n; c++) S += z[c] = Math.exp(z[c] - mx); const l = []; for (let c = 0; c < v.n; c++) if (v.ids[c] && z[c] / S > .05) l.push([v.ids[c], z[c] / S]); return l; }
async function tranche(t, idx) { const r = await s.run({ [s.inputNames[0]]: new ort.Tensor('float32', t, [1, N]) }), o = r[s.outputNames[0]].data, l = []; for (const i of idx) { const p = 1 / (1 + Math.exp(-o[i])); if (p > .03) l.push([i, p]); } return [l, s.outputNames[1] ? autres(r[s.outputNames[1]].data) : []]; }
self.onmessage = async ({ data }) => { try { await prete(); if (data.chauffe) return postMessage({ prete: true });
  const x = data.son; if (data.direct) { const [l, a] = await tranche(x, data.idx); return postMessage({ l, a, n: data.n }); }
  const pas = x.length > N * 40 ? N : 72000, D = []; for (let d = 0; d < Math.max(1, x.length - pas / 2); d += pas) D.push(d); const best = new Map(), best2 = new Map(), F = [], mets = (M, l, d) => { for (const [i, p] of l) { const b = M.get(i); if (!b || p > b[0]) M.set(i, [p, d / 48000]); } };
  for (let k = 0; k < D.length; k++) { const t = new Float32Array(N); t.set(x.subarray(D[k], D[k] + N)); const [l, a] = await tranche(t, data.idx); mets(best, l, D[k]); mets(best2, a, D[k]); if (data.fil) F.push([D[k] / 48000, l.filter(x => x[1] > .2), a.filter(x => x[1] > .4)]); postMessage({ avance: (k + 1) / D.length }); }
  const f = M => [...M].map(([i, [p, t]]) => [i, p, t]); postMessage({ l: f(best), a: f(best2), fil: data.fil ? F : undefined }); } catch (e) { postMessage({ erreur: String(e?.message || e) }); } };
