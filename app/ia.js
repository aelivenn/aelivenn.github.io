// Reconnaissance des photos, dans le téléphone. Deux yeux : BioCLIP (rapide, 87 Mo) et BioCLIP 2 (précis, 307 Mo), Imageomics Institute, licence MIT.
import * as ort from '../moteur-ia/ort.wasm.min.mjs';
import { assemble } from './outils-ia.js';
const MOY = [.48145466, .4578275, .40821073], ECT = [.26862954, .26130258, .27577711];
ort.env.wasm.wasmPaths = new URL('../moteur-ia/', import.meta.url).href;
ort.env.wasm.numThreads = self.crossOriginIsolated ? Math.min(4, Math.max(1, (navigator.hardwareConcurrency || 4) - 2)) : 1;
let S = null, quel = null, T = {};
async function prepare(n, t = n) {
  if (!T[t]) { let b; if (t === n) { const r = await fetch(new URL(`../ia/table-${n}.bin?v=3`, import.meta.url)); if (!r.ok) throw new Error('table ' + r.status); b = await r.arrayBuffer(); } else b = await assemble(t); const [k, d] = new Uint32Array(b, 0, 2); T[t] = { k, d, ids: new Uint32Array(b, 8, k), e: new Float32Array(b, 8 + 4 * k, k), q: new Int8Array(b, 8 + 8 * k) }; }
  if (quel !== n) { await S?.release?.(); S = null; quel = null; S = await ort.InferenceSession.create(await assemble(n), { executionProviders: ['wasm'], graphOptimizationLevel: 'all' }); quel = n; }
}
async function empreinte(px) {
  const d = new Float32Array(3 * 224 * 224); for (let i = 0; i < 224 * 224; i++) for (let c = 0; c < 3; c++) d[c * 50176 + i] = (px[i * 4 + c] / 255 - MOY[c]) / ECT[c];
  const r = await S.run({ [S.inputNames[0]]: new ort.Tensor('float32', d, [1, 3, 224, 224]) }), e = r[S.outputNames[0]].data; let s = 0; for (const v of e) s += v * v; s = Math.sqrt(s); return Float32Array.from(e, v => v / s);
}
// Traces : DINOv2 lit l'image par petits morceaux ; deux têtes regardent les morceaux utiles (la sorte de trace, l'animal).
const MI = [.485, .456, .406], EI = [.229, .224, .225]; let TT;
async function tetes() { if (TT) return TT; const J = await (await fetch(new URL('../ia/pas.json?v=2', import.meta.url))).json(), b = await (await fetch(new URL('../ia/table-pas.bin?v=2', import.meta.url))).arrayBuffer(); let o = 0; const l = n => { const v = new Float32Array(b, o, n); o += n * 4; return v; }; TT = J.map(({ noms, H, d }) => ({ noms, H, d, m: l(d), e: l(d), Q: l(H * d), W: l(H * d * noms.length), b: l(noms.length) })); return TT; }
// Crottes, plumes et nids : trois têtes par sorte, rangées en entiers courts.
let TI; async function tetesIndices() { if (TI) return TI; const J = await (await fetch(new URL('../ia/indices.json', import.meta.url))).json(), b = await (await fetch(new URL('../ia/table-indices.bin', import.meta.url))).arrayBuffer(); let o = 0; TI = J.map(({ sorte, noms, H, d, g }) => { const [m, e, Q, W, B] = [d, d, H * d, H * d * noms.length, noms.length].map((n, i) => { const v = Float32Array.from(new Int16Array(b, o, n), x => x * g[i]); o += n * 2; return v; }); return { sorte, noms, H, d, m, e, Q, W, b: B }; }); return TI; }
async function morceaux(px) {
  const n = 336, d = new Float32Array(3 * n * n); for (let i = 0; i < n * n; i++) for (let c = 0; c < 3; c++) d[c * n * n + i] = (px[i * 4 + c] / 255 - MI[c]) / EI[c];
  const r = await S.run({ [S.inputNames[0]]: new ort.Tensor('float32', d, [1, 3, n, n]) }), h = r[S.outputNames[0]].data, D = 384, o = new Float32Array(145 * D); o.set(h.subarray(0, D));
  for (let y = 0; y < 24; y++) for (let x = 0; x < 24; x++) { const a = (1 + y * 24 + x) * D, b = (1 + (y >> 1) * 12 + (x >> 1)) * D; for (let i = 0; i < D; i++) o[b + i] += h[a + i] / 4; } return o;
}
function avis({ H, d, m, e, Q, W, b, noms }, M) {
  const N = M.length / d, K = noms.length, L = Float64Array.from(b), X = new Float32Array(M.length); for (let t = 0; t < N; t++) for (let i = 0; i < d; i++) X[t * d + i] = (M[t * d + i] - m[i]) / e[i];
  for (let q = 0; q < H; q++) { const a = new Float64Array(N); let mx = -1e9; for (let t = 0; t < N; t++) { let s = 0; for (let i = 0; i < d; i++) s += X[t * d + i] * Q[q * d + i]; a[t] = s / Math.sqrt(d); if (a[t] > mx) mx = a[t]; } let S = 0; for (let t = 0; t < N; t++) S += a[t] = Math.exp(a[t] - mx); const z = new Float64Array(d); for (let t = 0; t < N; t++) { const w = a[t] / S / H; for (let i = 0; i < d; i++) z[i] += w * X[t * d + i]; } for (let i = 0; i < d; i++) for (let k = 0, p = (q * d + i) * K; k < K; k++) L[k] += z[i] * W[p + k]; }
  const mx = Math.max(...L); let s = 0; for (let k = 0; k < K; k++) s += L[k] = Math.exp(L[k] - mx); return L.map(v => Math.log(v / s + 1e-7));
}
// Les demandes passent une par une. Entre deux regards, on laisse arriver l'ordre d'arrêter.
const STOP = new Set(); let suite = Promise.resolve();
self.onmessage = ({ data }) => { if (data.annule) return void STOP.add(data.annule); suite = suite.then(() => STOP.has(data.no) ? 0 : fais(data)); };
async function fais(data) {
  const dis = m => postMessage({ ...m, no: data.no }), souffle = async () => { await new Promise(r => setTimeout(r)); if (STOP.has(data.no)) throw new Error('remplacé'); };
  try {
    if (data.pas) {
      const E = await tetes(), F = await tetesIndices().catch(() => []), Z = F.map(t => new Float64Array(t.noms.length)); if (quel !== 'pas') { await S?.release?.(); S = null; quel = null; S = await ort.InferenceSession.create(await assemble('pas'), { executionProviders: ['wasm'], graphOptimizationLevel: 'all' }); quel = 'pas'; } dis({ pret: 1 }); const A = E.map(t => new Float64Array(t.noms.length));
      for (let j = 0; j < data.pas.length; j++) { await souffle(); const M = await morceaux(data.pas[j]); E.forEach((t, k) => avis(t, M).forEach((v, i) => A[k][i] += v / data.pas.length)); F.forEach((t, k) => avis(t, M).forEach((v, i) => Z[k][i] += v / data.pas.length / (t.sorte === '*' ? 1 : 3))); dis({ avance: (j + 1) / data.pas.length }); }
      // La première tête dit la sorte de trace. Les autres, apprises séparément, votent pour l'animal : la moyenne est plus stable qu'un seul avis. 1,4 : réglage pour que les pourcentages annoncés soient justes.
      const V = E.length - 1; A[1] = A[1].map((_, i) => { let x = 0; for (let k = 1; k <= V; k++) x += A[k][i]; return 1.4 * x / V; });
      const I = {}; F.forEach((t, k) => { const q = I[t.sorte] ||= { noms: t.noms, s: new Float64Array(t.noms.length) }; Z[k].forEach((v, i) => q.s[i] += v); });
      // La sorte de trace : l'avis appris en janvier 2027 compte pour deux tiers, le premier pour un tiers.
      if (I['*']) A[0] = A[0].map((v, i) => v / 3 + I['*'].s[i] * 2 / 3);
      const [K, P] = E.slice(0, 2).map((t, k) => { const mx = Math.max(...A[k]), e = Array.from(A[k], v => Math.exp(v - mx)), s = e.reduce((a, x) => a + x, 0); return t.noms.map((n, i) => [n, e[i] / s]).sort((a, b) => b[1] - a[1]); }); return dis({ K, P, I });
    }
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
