// Les outils de reconnaissance sont rangés à côté de l'appli, en morceaux. Ils arrivent tout seuls, et une coupure ne fait rien recommencer.
const P = 8388608; export const LISTE = { son: [4, 32269307], vite: [11, 87384964], pas: [3, 24446700], fin: [37, 306927209], vfaune: [2, 13231408], vflore: [1, 4272328], ffaune: [3, 23297080], fflore: [1, 7974960] };
const cle = (n, i) => new URL(`../ia/${n}-${i}.bin`, import.meta.url).href, coffre = () => caches.open('ia').catch(() => null);
const pause = t => new Promise(r => setTimeout(r, t));
async function un(n, i, c) {
  const u = cle(n, i), g = await c?.match(u); if (g) return g; let e;
  for (let k = 0; k < 4; k++) { try { const r = await fetch(u, { signal: AbortSignal.timeout?.(9e4) }); if (!r.ok) throw new Error('réponse ' + r.status); const b = await r.arrayBuffer(), t = Math.min(P, LISTE[n][1] - i * P); if (b.byteLength !== t) throw new Error('morceau incomplet'); await c?.put(u, new Response(b)).catch(() => { }); return new Response(b); } catch (x) { e = x; await pause(700 * (k + 1)); } } throw e;
}
export async function complet(n) { const c = await coffre(); if (!c) return false; const k = new Set((await c.keys()).map(r => r.url)); return Array.from({ length: LISTE[n][0] }, (_, i) => cle(n, i)).every(u => k.has(u)); }
// Met tous les morceaux dans le téléphone, deux à la fois. Un seul passage à la fois par outil ; chacun peut suivre l'avancée.
const enCours = {};
export function prepare(n, suivi) {
  const E = enCours[n] ||= { s: new Set(), fait: 0, p: null }; if (suivi) { E.s.add(suivi); suivi(E.fait / LISTE[n][0]); }
  return E.p ||= (async () => { const c = await coffre(); let i = 0; const t = LISTE[n][0], bras = async () => { while (i < t) { const j = i++; await un(n, j, c); E.fait++; E.s.forEach(f => f(E.fait / t)); } }; try { await Promise.all([bras(), bras()]); } finally { delete enCours[n]; } })();
}
// Pour le travailleur : le fichier entier, remis bout à bout.
export async function assemble(n) { const c = await coffre(), b = new Uint8Array(LISTE[n][1]); for (let i = 0; i < LISTE[n][0]; i++) b.set(new Uint8Array(await (await un(n, i, c)).arrayBuffer()), i * P); return b.buffer; }
export const wifi = () => { const c = navigator.connection; return !c || (c.type ? c.type === 'wifi' || c.type === 'ethernet' : false) && !c.saveData; };
// En fond, sans rien demander : l'oreille, l'œil rapide, puis l'œil précis quand il y a du Wi-Fi.
export async function enFond() {
  const c = await coffre(); c?.delete('/modele'); c?.delete('/modele-son'); if (!navigator.onLine) return;
  try { for (const n of ['son', 'vite', 'pas']) if (!await complet(n)) await prepare(n); if (wifi() && !await complet('fin')) await prepare('fin'); } catch { }
}
