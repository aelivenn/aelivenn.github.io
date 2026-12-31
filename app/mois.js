// La carte des douze mois : une carte à plat, des taches de couleur, un fondu lent. Et où l'espèce a été vue, au plus précis.
import { leaflet, carte } from './lieux.js';
import { commune } from './album.js';
const MOIS = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre'];
const MERS = [['Océan Atlantique', -38, 32], ['Océan Atlantique', -14, -18], ['Océan Pacifique', -145, 12], ['Océan Pacifique', 165, 22], ['Océan Indien', 78, -18], ['Méditerranée', 17.5, 35.2], ['Mer du Nord', 3.2, 56.4], ['Mer Noire', 34.5, 43.2], ['Océan Arctique', 10, 76.5]];
let PAYS; export const pays = () => PAYS ||= fetch('donnees/pays.json').then(r => r.json()).catch(e => { PAYS = null; throw e; });
const sombre = () => document.documentElement.dataset.lum !== 'jour';
// Un verrou : tant qu'il est fermé, le doigt fait défiler la page et ne bouge pas la carte.
export function verrou(m, boite) { const G = [m.dragging, m.touchZoom, m.doubleClickZoom, m.scrollWheelZoom], b = document.createElement('button'); let libre = false; b.className = 'verrou'; const dit = () => { b.innerHTML = libre ? '<svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.5-2"/></svg>' : '<svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'; b.setAttribute('aria-label', libre ? 'Bloquer la carte' : 'Débloquer la carte pour la déplacer'); G.forEach(g => g?.[libre ? 'enable' : 'disable']()); }; b.onclick = () => { libre = !libre; dit(); }; dit(); boite.append(b); }
export async function fondMonde(el) {
  const L = await leaflet(), D = await pays(), s = sombre(), m = L.map(el, { zoomControl: false, attributionControl: false, minZoom: 1, maxZoom: 7, zoomSnap: .25, worldCopyJump: true, maxBounds: [[-72, -220], [84, 220]], preferCanvas: true });
  el.style.background = s ? '#10212b' : '#d3e1e8'; const R = L.canvas({ padding: .3 }), col = { renderer: R, stroke: true, weight: .8, color: s ? '#3a5347' : '#c2ccbd', fillColor: s ? '#24382f' : '#f7f6ee', fillOpacity: 1, interactive: false };
  for (const p of D.p) L.polygon(p.map(r => { const o = []; for (let i = 0; i < r.length; i += 2) o.push([r[i + 1] / 20, r[i] / 20]); return [o]; }), col).addTo(m);
  m.createPane('noms').style.zIndex = 450; m.createPane('taches').style.zIndex = 430; m.getPane('noms').style.pointerEvents = 'none'; const G = L.layerGroup().addTo(m), mot = (t, y, x, c) => L.marker([y, x], { pane: 'noms', interactive: false, icon: L.divIcon({ className: 'nompays ' + c, html: t, iconSize: [110, 16], iconAnchor: [55, 8] }) }).addTo(G);
  const noms = () => { G.clearLayers(); const z = m.getZoom(), min = z < 2.2 ? 700 : z < 3 ? 130 : z < 4 ? 28 : z < 5 ? 6 : 0; if (z > 1.6) for (const [n, x, y, a] of D.n) if (a >= min) mot(n === 'France' ? n : n, n === 'France' ? 46.6 : y, n === 'France' ? 2.6 : x, ''); for (const [n, x, y] of MERS) if (z < 5 && z > 1.6) mot(n, y, x, 'mer'); }; m.on('zoomend', noms); m.noms = noms; return { m, L };
}
const Y = la => Math.asinh(Math.tan(la * Math.PI / 180)) * 180 / Math.PI;
const TEINTES = [[0, 255, 190, 110, 0], [.1, 255, 176, 90, 90], [.3, 247, 138, 70, 165], [.55, 226, 72, 92, 205], [.8, 164, 48, 146, 225], [1, 106, 43, 192, 238]];
const LUT = (() => { const o = new Uint8ClampedArray(1024); for (let i = 0; i < 256; i++) { const v = i / 255; let k = 1; while (k < TEINTES.length - 1 && TEINTES[k][0] < v) k++; const a = TEINTES[k - 1], b = TEINTES[k], t = (v - a[0]) / (b[0] - a[0]); for (let c = 0; c < 4; c++) o[i * 4 + c] = a[c + 1] + (b[c + 1] - a[c + 1]) * t; } return o; })();
// Chaque mois devient une image : on additionne des taches floues, puis on les colore.
async function images(M) {
  const max = Math.max(1, ...M.flat().map(c => c[2])), T = M.flat(), W0 = Math.max(-180, Math.min(...T.map(c => c[0])) - 5), E0 = Math.min(180, Math.max(...T.map(c => c[0])) + 5), S0 = Math.max(-70, Math.min(...T.map(c => c[1])) - 5), N0 = Math.min(80, Math.max(...T.map(c => c[1])) + 5), k = Math.min(9, 1300 / (E0 - W0), 1300 / (Y(N0) - Y(S0))), w = Math.ceil((E0 - W0) * k), h = Math.ceil((Y(N0) - Y(S0)) * k), U = [];
  for (const l of M) {
    const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d', { willReadFrequently: true });
    for (const [lo, la, n] of l) { const v = Math.log1p(n) / Math.log1p(max), px = (lo - W0) * k, py = (Y(N0) - Y(la)) * k, r = (1.5 + 1.3 * v) * k / Math.cos(Math.min(68, Math.abs(la)) * Math.PI / 180), g = x.createRadialGradient(px, py, 0, px, py, r); g.addColorStop(0, `rgba(0,0,0,${(.1 + .52 * v * v).toFixed(3)})`); g.addColorStop(.55, `rgba(0,0,0,${(.05 + .26 * v * v).toFixed(3)})`); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(px - r, py - r, 2 * r, 2 * r); }
    const d = x.getImageData(0, 0, w, h), a = d.data; for (let i = 0; i < a.length; i += 4) { const q = a[i + 3] * 4; if (!q) continue; a[i] = LUT[q]; a[i + 1] = LUT[q + 1]; a[i + 2] = LUT[q + 2]; a[i + 3] = LUT[q + 3]; } x.putImageData(d, 0, 0);
    U.push(URL.createObjectURL(await new Promise(r => c.toBlob(r)))); await new Promise(r => setTimeout(r));
  }
  return { U, B: [[S0, W0], [N0, E0]] };
}
// lit(suivi) rend les douze listes [[lon, lat, nombre]…].
export async function carteMois(boite, lit, { calme }) {
  boite.innerHTML = `<div class="cm"><div class="cm-c"></div><div class="cm-l"><span>Peu noté</span><i></i><span>Très noté</span></div><b class="cm-m">Je lis les douze mois…</b><div class="cm-b"><button aria-label="Lire les mois"></button><div><input type="range" min="0" max="11" step="1" aria-label="Mois"><p>${['janv.', 'mars', 'mai', 'juil.', 'sept.', 'nov.'].map(t => `<span>${t}</span>`).join('')}</p></div></div></div>`;
  const q = s => boite.querySelector(s), { m, L } = await fondMonde(q('.cm-c')); m.setView([46, 8], 3); m.noms(); verrou(m, q('.cm')); setTimeout(() => m.invalidateSize(), 60);
  const M = await lit((i, n) => { const e = q('.cm-m'); if (e) e.textContent = `Je lis les douze mois… ${Math.round(i / n * 100)} %`; }); if (!boite.isConnected) return; const T = M.flat(), mot = q('.cm-m'); if (!T.length) { mot.textContent = 'Aucune observation avec un lieu'; q('.cm-b').hidden = true; return; }
  { const S = [...T].sort((a, b) => b[2] - a[2]), tot = S.reduce((a, c) => a + c[2], 0); let s = 0; const P = []; for (const c of S) { P.push([c[1], c[0]]); if ((s += c[2]) > tot * .9) break; } m.fitBounds(L.latLngBounds(P).pad(.12), { maxZoom: 5, animate: false }); }
  const { U, B } = await images(M); if (!boite.isConnected) return U.forEach(URL.revokeObjectURL); const O = U.map(u => L.imageOverlay(u, B, { pane: 'taches', opacity: 0, className: 'cm-i' + (calme ? ' net' : ''), interactive: false }).addTo(m)), cur = q('input'), bt = q('.cm-b button'); let n = new Date().getMonth(), tic = 0;
  const va = k => { n = (k + 12) % 12; O.forEach((o, i) => o.setOpacity(i === n ? 1 : 0)); cur.value = n; const s = M[n].reduce((a, c) => a + c[2], 0); mot.innerHTML = `${MOIS[n]}<small>${s.toLocaleString('fr-FR')} observation${s > 1 ? 's' : ''}</small>`; }, dit = () => { bt.innerHTML = tic ? '<svg viewBox="0 0 24 24"><path d="M8 5v14M16 5v14" stroke-width="3"/></svg>' : '<svg viewBox="0 0 24 24"><path d="M8 5l11 7-11 7Z" fill="currentColor"/></svg>'; bt.setAttribute('aria-label', tic ? 'Pause' : 'Lire les mois'); }, stop = () => { clearInterval(tic); tic = 0; dit(); };
  cur.oninput = () => { stop(); va(+cur.value); }; bt.onclick = () => { if (tic) return stop(); tic = setInterval(() => { if (!boite.isConnected) { clearInterval(tic); U.forEach(URL.revokeObjectURL); return; } va(n + 1); }, 2600); dit(); va(n + 1); }; dit(); va(n);
}
/* ---------- Où, précisément ---------- */
export const jr = d => new Date(d + 'T12:00').toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' }).replace(/^1 /, '1er ');
export const km = (a, b) => { const R = Math.PI / 180, x = (b.lon - a.lon) * R * Math.cos((a.lat + b.lat) / 2 * R), y = (b.lat - a.lat) * R; return Math.hypot(x, y) * 6371; };
export const vers = (a, b) => ['au nord', 'au nord-est', 'à l’est', 'au sud-est', 'au sud', 'au sud-ouest', 'à l’ouest', 'au nord-ouest'][Math.round((Math.atan2((b.lon - a.lon) * Math.cos(a.lat * Math.PI / 180), b.lat - a.lat) * 180 / Math.PI + 360) / 45) % 8];
export const court = g => (g || '').replace(/^\d+[a-z]?\s+/i, '').split(',').map(x => x.trim()).filter(x => x && !/^(FR|France|Fr|\d{5}|[A-Z]{2}|Nouvelle-Aquitaine|Aquitaine|Pyrénées-Atlantiques.*)$/.test(x) && !/^-?\d+\.\d+/.test(x) && !/^[2-9A-Z]{4}\+/.test(x)).map(x => x.replace(/^\d{5}\s+/, '')).slice(0, 2).join(', ');
