// Revenir sur ses pas : on suit à l'envers le chemin de l'aller, dans l'ordre, sans jamais couper. Aucun réseau nécessaire.
const R2 = Math.PI / 180, PAS = 8;
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
// Le chemin mis à plat, en mètres, et redécoupé tous les 8 mètres. s = distance depuis le départ.
export function prepare(pts) {
  const o = pts[0], k = Math.cos(o[0] * R2) * 111320, xy = p => [(p[1] - o[1]) * k, (p[0] - o[0]) * 111320], G = pts.map(xy), P = [G[0]]; let reste = 0;
  for (let i = 1; i < G.length; i++) { const a = G[i - 1], b = G[i], d = dist(a, b); if (!d) continue; let u = PAS - reste; while (u <= d) { P.push([a[0] + (b[0] - a[0]) * u / d, a[1] + (b[1] - a[1]) * u / d]); u += PAS; } reste = d - (u - PAS); }
  if (dist(P.at(-1), G.at(-1)) > 1) P.push(G.at(-1)); return { o, k, P, i: P.length - 1, hors: 0 };
}
const latlon = (R, p) => [R.o[0] + p[1] / 111320, R.o[1] + p[0] / R.k];
const cap = (a, b) => (Math.atan2(b[0] - a[0], b[1] - a[1]) / R2 + 360) % 360, ecartA = (a, b) => ((a - b + 540) % 360) - 180;
// On cherche seulement juste derrière et un peu devant : si le chemin se croise, on ne saute pas d'une branche à l'autre.
export function avance(R, lat, lon, precision = 10) {
  const p = [(lon - R.o[1]) * R.k, (lat - R.o[0]) * 111320], seuil = Math.max(30, precision * 1.5), { P } = R, bas = Math.max(0, R.i - 25), haut = Math.min(P.length - 1, R.i + 6); let b = R.i, m = 1e9;
  for (let j = haut; j >= bas; j--) { const c = dist(p, P[j]) + Math.abs(R.i - j) * .6; if (c < m) { m = c; b = j; } }
  const d = dist(p, P[b]); if (d <= seuil) { R.i = b; R.hors = 0; } else R.hors++;
  const perdu = R.hors > 1; let but = Math.max(0, R.i - 3), plusLoin = null;
  if (perdu) { let q = 1e9; for (let j = haut; j >= Math.max(0, R.i - 60); j--) { const c = dist(p, P[j]); if (c < q) { q = c; but = j; } } for (let j = R.i - 26; j >= 0; j--) if (dist(p, P[j]) < 14) { plusLoin = j; break; } }
  // Le prochain vrai virage : on compare la direction sur 24 mètres avant et après.
  let virage = null; for (let j = R.i - 2; j > 3 && R.i - j < 40; j--) { const a = cap(P[Math.min(P.length - 1, j + 3)], P[j]), z = cap(P[j], P[j - 3]), e = ecartA(z, a); if (Math.abs(e) > 42) { let f = j, g = Math.abs(e); for (let q = j - 1; q > Math.max(3, j - 4); q--) { const w = Math.abs(ecartA(cap(P[q], P[q - 3]), cap(P[q + 3], P[q]))); if (w > g) { g = w; f = q; } } const s = ecartA(cap(P[f], P[Math.max(0, f - 4)]), cap(P[Math.min(P.length - 1, f + 4)], P[f])); virage = { m: (R.i - f) * PAS, sens: s > 0 ? 'à droite' : 'à gauche', fort: Math.abs(s) > 130 }; break; } }
  return { perdu, ecart: Math.round(d), cap: cap(p, P[but]), m: Math.round(dist(p, P[but])), but: latlon(R, P[but]), reste: R.i * PAS, virage, plusLoin, arrive: !perdu && R.i * PAS < 20 && dist(p, P[0]) < Math.max(20, precision) };
}
export const chemin = R => R.P.slice(0, R.i + 1).map(p => latlon(R, p));
