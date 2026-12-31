// Une série peut mélanger plusieurs êtres vivants : tu photographies une chouette, un renard passe. On compare les photos deux à deux et on ne sépare que si l'écart est net.
// I : une entrée par photo, { v : empreinte normée, l : [[probabilité, espèce]…] triées }. rang(e, 'o') : ordre de l'espèce. Rend le numéro de groupe de chaque photo.
export function range(I, rang) {
  const masse = I.map(x => { const o = {}, s = {}; for (const [p, e] of x.l) { const k = rang(e); o[k] = (o[k] || 0) + p; s[e[0]] = p; } const m = Object.entries(o).sort((a, b) => b[1] - a[1])[0] || [0, 0]; return { o, s, ok: m[0], om: m[1], es: x.l[0]?.[1][0], ep: x.l[0]?.[0] || 0 }; });
  const cos = (a, b) => { let s = 0; for (let i = 0; i < a.length; i++) s += a[i] * b[i]; return s; }, rec = (a, b) => { let s = 0; for (const k in a) if (b[k]) s += Math.sqrt(a[k] * b[k]); return s; };
  // -1 : sûrement deux êtres différents. 1 : sûrement le même. Entre les deux : on ne sait pas.
  const lien = (i, j) => { const a = masse[i], b = masse[j], c = cos(I[i].v, I[j].v), O = rec(a.o, b.o), S = rec(a.s, b.s); if (c > .82 || S > .5) return 1; if (a.om > .7 && b.om > .7 && a.ok !== b.ok && O < .3 && c < .72) return -1; if (a.ep > .8 && b.ep > .8 && a.es !== b.es && S < .12 && c < .66) return -1; return (O - .5) * .4 + (c - .6) * .5; };
  const n = I.length, G = I.map((_, i) => [i]), L = I.map((_, i) => I.map((_, j) => i === j ? 1 : lien(i, j)));
  // On réunit les plus proches d'abord. Deux groupes ne se joignent pas si la plupart de leurs photos disent le contraire.
  for (; G.length > 1;) { let m = -9, A, B; for (let a = 0; a < G.length; a++) for (let b = a + 1; b < G.length; b++) { let s = 0; for (const i of G[a]) for (const j of G[b]) s += L[i][j] + (Math.abs(i - j) === 1 ? .08 : 0); s /= G[a].length * G[b].length; if (s > m) { m = s; A = a; B = b; } } if (m < -.2) break; G[A].push(...G.splice(B, 1)[0]); }
  G.sort((a, b) => Math.min(...a) - Math.min(...b)); const o = Array(n); G.forEach((g, k) => g.forEach(i => o[i] = k)); return o;
}
