// Le décor : tout est très pâle, derrière la page, et ne prend aucune place. Pas d'éclat : des fondus de plusieurs secondes, coupés en mode calme.
import * as B from './base.js';
import { dessine } from './pas.js';
import { commune, silhouettes } from './album.js';
import { km } from './mois.js';
const ROSE = `<svg class="deco rose" viewBox="-100 -100 200 200" aria-hidden="true"><circle r="92"/><circle r="84"/><circle r="52"/><circle r="8"/>${Array.from({ length: 72 }, (_, i) => `<path d="M0 -84V-${i % 6 ? 88 : 92}" transform="rotate(${i * 5})"/>`).join('')}${[45, 135, 225, 315].map(a => `<path class="pl" d="M0 -58 7 -10 0 0-7 -10Z" transform="rotate(${a})"/>`).join('')}${[0, 90, 180, 270].map(a => `<path d="M0 -80 11 -12 0 0-11 -12Z" transform="rotate(${a})"/><path class="pl" d="M0 -80V0L-11 -12Z" transform="rotate(${a})"/>`).join('')}<text y="-66" x="14">N</text></svg>`;
const LIGNES = { carnet: 1, o: 1, bilan: 1, lieux: 1, garder: 1 }, PAS = { '': 1, explorer: 1, traces: 1, plus: 1, croiser: 1, quete: 1, balade: 1, album: 1, herbier: 1 }, MARCHE = ['Vulpes vulpes', 'Meles meles', 'Capreolus capreolus', 'Lutra lutra', 'Erinaceus europaeus'];
let tic, z; const calme = X => X.REG.calme || matchMedia('(prefers-reduced-motion:reduce)').matches;
export async function decore(a, b, X) {
  z ||= document.body.insertBefore(Object.assign(document.createElement('div'), { id: 'deco' }), document.body.firstChild); z.setAttribute('aria-hidden', 'true'); clearInterval(tic); z.className = ''; z.innerHTML = '';
  if (X.REG.lum === 'affut') return; if (a === 'carte' || a === 'meteo') { z.innerHTML = ROSE; z.className = 'd-' + a; return; } if (LIGNES[a]) { z.className = 'lignes'; return; }
  if ((a === 'section' || a === 'groupe') && b) { const l = await silhouettes(a === 'section' ? b : { Aves: 'rapaces-nuit', Mammalia: 'renards', Insecta: 'papillons-jour', Plantae: 'fougeres', Fungi: 'chapeaux', Reptilia: 'lezards', Amphibia: 'grenouilles', Arachnida: 'epeires', Mollusca: 'mollusques', Animalia: 'mer', Actinopterygii: 'mer' }[b] || b).catch(() => []); if (l.length && z.innerHTML === '') z.innerHTML = `<svg class="deco sil" viewBox="0 0 200 200"><path d="${l[Math.floor(Math.random() * l.length)]}" fill-rule="evenodd"/></svg>`; return; }
  if (PAS[a || ''] && !calme(X)) { const p = () => { if (!document.hidden) marche(); }; tic = setInterval(p, 32e3); setTimeout(() => { if (z.innerHTML === '') p(); }, 2500); }
}
function marche() {
  const L = innerWidth, H = innerHeight, g = Math.random() < .5, q = MARCHE[Math.floor(Math.random() * MARCHE.length)], n = 7, x0 = g ? L * .08 : L * .92, y0 = H * (.82 - Math.random() * .2), a = (g ? 1 : -1) * (28 + Math.random() * 22), r = a * Math.PI / 180, pas = Math.min(74, H / 11);
  z.innerHTML = Array.from({ length: n }, (_, i) => { const c = i % 2 ? 11 : -11, x = x0 + Math.sin(r) * pas * i + Math.cos(r) * c, y = y0 - Math.cos(r) * pas * i + Math.sin(r) * c; return `<span style="left:${x.toFixed(0)}px;top:${y.toFixed(0)}px;--a:${a.toFixed(0)}deg;animation-delay:${(i * 1.5).toFixed(1)}s">${dessine(q)}</span>`; }).join('');
}
// Un vieux billet poinçonné par voyage : des observations à plus de 80 km de chez toi, à quelques jours d'écart.
export async function voyages(obs, X) {
  const O = obs.filter(o => o.lieu?.lat).sort((a, b) => a.quand < b.quand ? -1 : 1); if (!O.length) return [];
  const chez = X.lieu(), V = [];
  for (const o of O) { if (km(chez, o.lieu) < 80) continue; const v = V.at(-1); if (v && new Date(o.quand) - new Date(v.z.quand) < 5 * 864e5 && km(v.a.lieu, o.lieu) < 200) { v.z = o; v.l.push(o); } else V.push({ a: o, z: o, l: [o] }); }
  return V.map(v => ({ ...v, d: km(chez, v.a.lieu), n: new Set(v.l.filter(o => o.e).map(o => o.e.i)).size })).reverse();
}
const TRAIN = '<path d="M7 4h10a2 2 0 0 1 2 2v9a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3V6a2 2 0 0 1 2-2ZM5 11h14M9 14.800v.1M15 14.800v.1M8.500 18 6.500 21M15.500 18l2 3"/>'.replace(/\.(\d)00/g, '.$1'), AVION = '<path d="M21 12c0-.8-.8-1.300-1.800-1.300H14L9.500 4H7.800l2.200 6.700H6L4.300 8.500H3L4 12l-1 3.500h1.300L6 13.300h4L7.800 20h1.700l4.500-6.700h5.200c1 0 1.800-.5 1.800-1.300Z"/>'.replace(/\.(\d)00/g, '.$1');
const court = d => new Date(d).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short', year: 'numeric' });
export async function billets(boite, obs, X) {
  const V = await voyages(obs, X); if (!V.length || !boite) return; boite.innerHTML = `<h2>Tes voyages</h2><div class="billets">${V.slice(0, 12).map((v, i) => `<a class="billet" href="#/o/${v.a.id}"><span class="tr">${X.ic(v.d > 900 ? AVION : TRAIN)}</span><b data-v="${i}">${X.esc(v.a.lieu.nom || '…')}</b><small>${new Date(v.z.quand) - new Date(v.a.quand) > 864e5 ? new Date(v.a.quand).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short' }) + ' au ' : ''}${court(v.z.quand)}</small><em>${v.n} espèce${v.n > 1 ? 's' : ''}</em></a>`).join('')}</div>`;
  for (const [i, v] of V.slice(0, 12).entries()) if (!v.a.lieu.nom) { const n = await commune(v.a.lieu), e = boite.querySelector(`[data-v="${i}"]`); if (!e) return; e.textContent = n || `À ${Math.round(v.d)} km de chez toi`; }
}
