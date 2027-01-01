// Le décor : tout est très pâle, derrière la page, et ne prend aucune place. Pas d'éclat : des fondus de plusieurs secondes, coupés en mode calme.
import * as B from './base.js';
import { dessine } from './pas.js';
import { commune, silhouettes } from './album.js';
import { km } from './mois.js';
const ROSE = `<svg class="deco rose" viewBox="-100 -100 200 200" aria-hidden="true"><circle r="92"/><circle r="84"/><circle r="52"/><circle r="8"/>${Array.from({ length: 72 }, (_, i) => `<path d="M0 -84V-${i % 6 ? 88 : 92}" transform="rotate(${i * 5})"/>`).join('')}${[45, 135, 225, 315].map(a => `<path class="pl" d="M0 -58 7 -10 0 0-7 -10Z" transform="rotate(${a})"/>`).join('')}${[0, 90, 180, 270].map(a => `<path d="M0 -80 11 -12 0 0-11 -12Z" transform="rotate(${a})"/><path class="pl" d="M0 -80V0L-11 -12Z" transform="rotate(${a})"/>`).join('')}<text y="-66" x="14">N</text></svg>`;
const PAS = { carnet: 1, apprendre: 1, lieux: 1, '': 1, explorer: 1, traces: 1, plus: 1, croiser: 1, quete: 1, balade: 1, album: 1, herbier: 1 }, MARCHE = ['Vulpes vulpes', 'Meles meles', 'Capreolus capreolus', 'Lutra lutra', 'Erinaceus europaeus'];
let tic, z; const calme = X => X.REG.calme || matchMedia('(prefers-reduced-motion:reduce)').matches;
export async function decore(a, b, X) {
  z ||= document.body.insertBefore(Object.assign(document.createElement('div'), { id: 'deco' }), document.body.firstChild); z.setAttribute('aria-hidden', 'true'); clearInterval(tic); z.className = ''; z.innerHTML = '';
  if (X.REG.lum === 'affut') return; if (a === 'carte' || a === 'meteo') { z.innerHTML = ROSE; z.className = 'd-' + a; return; }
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
// Petites gravures : une locomotive à vapeur, un avion à hélice.
const TRAIN = '<svg viewBox="0 0 46 22" aria-hidden="true"><path d="M2 3h12v2H13v2h17V4h-1V2h5v2h-1v3h3.5c2 0 3 1.5 3 3.5v3.500l3.500 4H39l-1.500-2H4V5H2ZM6 6.500v3.500h4.500V6.500ZM20.500 5c0-1.500 1-2.300 2.300-2.300S25 3.500 25 5v2h-4.500Z"/><g style="fill:var(--p)" stroke="currentColor" stroke-width="1.5"><circle cx="8" cy="17" r="3.600"/><circle cx="17" cy="17" r="3.600"/><circle cx="26" cy="17" r="3.600"/><circle cx="34.500" cy="18.400" r="2.200"/></g><path d="M8 17h18" stroke="currentColor" stroke-width="1.300"/></svg>'.replace(/(\.\d)00/g, '$1'), AVION = '<svg viewBox="0 0 46 22" aria-hidden="true"><path d="M2 4h3l4 5.500 22-.8c5 0 9 1.300 10 3.300-1 2-5 3.500-10 3.500H14c-5 0-8-1.500-9-4ZM14 5h15v1.400H14ZM12 17h17v1.400H12Z"/><path d="M16 6v11.500M26 6v11.500M43 6.500v11" fill="none" stroke="currentColor" stroke-width="1.200"/><circle cx="21" cy="19.500" r="1.800"/></svg>'.replace(/(\.\d)00/g, '$1');
const court = d => new Date(d).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short', year: 'numeric' });
// Un ticket cartonné de guichet : papier teinté, filets doubles, fond guilloché, numéro rouge dans l'ordre des voyages, cachet à l'encre et trou de la pince du contrôleur.
const nom = (e, t) => { e.textContent = t; e.dataset.t = t.length > 24 ? 3 : t.length > 15 ? 2 : 1; };
export async function billets(boite, obs, X) {
  const V = await voyages(obs, X); if (!V.length || !boite) return;
  boite.innerHTML = `<h3>Tes voyages</h3><div class="billets">${V.slice(0, 12).map((v, i) => { const d = new Date(v.a.quand), f = new Date(v.z.quand), un = d.toDateString() === f.toDateString(), j = (x, o) => x.toLocaleDateString('fr-FR', o), dates = un ? court(f) : d.getMonth() === f.getMonth() && d.getFullYear() === f.getFullYear() ? `${d.getDate()} au ${court(f)}` : `${j(d, { day: 'numeric', month: 'short' })} au ${court(f)}`;
    return `<a class="billet" href="#/o/${v.a.id}" data-c="${(V.length - i - 1) % 4}"><span class="bi"><span class="bi-c"><span class="bi-h">${v.d > 900 ? AVION : TRAIN}<i>Chemins de traverse</i></span><b data-v="${i}"></b><span class="bi-d">${dates}</span><span class="bi-e">${v.n} espèce${v.n > 1 ? 's' : ''}<u></u>${Math.round(v.d).toLocaleString('fr-FR')} km</span><span class="bi-t" aria-hidden="true"><em>${j(f, { month: 'short' }).replace('.', '')}</em>${f.getFullYear()}</span></span><span class="bi-s"><i>N° ${String(V.length - i).padStart(4, '0')}</i></span></span></a>`; }).join('')}</div>`;
  V.slice(0, 12).forEach((v, i) => nom(boite.querySelector(`[data-v="${i}"]`), v.a.lieu.nom || '…'));
  for (const [i, v] of V.slice(0, 12).entries()) if (!v.a.lieu.nom) { const n = await commune(v.a.lieu), e = boite.querySelector(`[data-v="${i}"]`); if (!e) return; nom(e, n || `À ${Math.round(v.d)} km de chez toi`); }
}
