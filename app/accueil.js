// L'écran d'accueil : un paysage différent chaque jour, la lumière qui reste, la balade préférée, une actualité, la leçon du jour.
import { loin } from './ailleurs.js';
import { ouEsTu } from './endroits.js';
import { aSavoir } from './alertes.js';
import { enQuete } from './quete.js';
import A from './ciel.js';
import * as B from './base.js';
import { saison, saisonDe, SAISONS } from './saison.js';

import { leconDuJour } from './apprendre.js';
import { actus } from './actus.js';
import { enBalade } from './balade.js';
const jourN = d => Math.floor((d - d.getTimezoneOffset() * 6e4) / 864e5);
let PAY; const paysages = async () => PAY ||= await (await fetch('donnees/paysages.json')).json();
// L'ordre du carrousel : de l'eau une fois sur trois (mer, lac, rivière à tour de rôle), des oiseaux, des mammifères, des insectes, la montagne et la forêt. Une anémone ou un corail, rarement : un seul toutes les 24 photos.
const TOUR = 'obmlfirbmofilbmrfi'; function ordre(l, n) {
  const G = {}; for (const p of l) (G[p.c || (p.a ? 'b' : 'f')] ||= []).push(p); const k = {}, L = [], x = G.x || []; for (const c in G) k[c] = 0;
  const prend = c => { const g = G[c]; if (!g || k[c] >= g.length) return null; return g[(k[c]++ + n * (c === 'x' ? 5 : 7)) % g.length]; };
  for (let i = 0, vide = 0; vide < TOUR.length; i++) { const p = prend(TOUR[(i + n * 5) % TOUR.length]); if (p) { L.push(p); vide = 0; } else vide++; if (x.length && L.length % 24 === 9 + n % 9 && p) { const q = prend('x'); if (q) L.push(q); } } return L;
}
export async function paysageDuJour(REG, d = new Date()) { const s = saison(REG), l = (await paysages()).filter(p => p.s.includes(s)), n = jourN(d), o = ordre(l, n); return o[0]; } // une photo différente chaque jour
export const balade = REG => REG.balade || { nom: 'Forêt d’Ahetze', lat: 43.405, lon: -1.572, approx: true };
const hm = ms => { const m = Math.round(ms / 6e4); return m < 60 ? `${m}\u00a0min` : `${m / 60 | 0}\u00a0h\u00a0${String(m % 60).padStart(2, '0')}`; }, h = t => new Date(t).toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' }).replace(':', '\u00a0h\u00a0');
export function lumiereDuJour(p, t = Date.now()) {
  const m = new Date(t); m.setHours(0, 0, 0, 0); const s = A.sunTimes(+m, p), dm = A.sunTimes(+m + 864e5, p);
  if (t < s.up) return [`Le jour se lève dans ${hm(s.up - t)}`, `lever du soleil à ${h(s.up)}`]; if (t < s.dn) return [`Encore ${hm(s.dn - t)} de lumière`, `coucher du soleil à ${h(s.dn)}`]; return [`Nuit jusqu’à ${h(dm.up)}`, `soleil couché à ${h(s.dn)}`];
}
// Ce que d'autres ont vu autour, sur iNaturalist. On montre NOS photos des espèces, déjà contrôlées, jamais les leurs.
export async function autour(p, X, rayon = 2) {
  const s = saisonDe(new Date()), cle = `autour:${p.lat},${p.lon}`, g = await B.lis('reglages', cle); if (g && g.s === s && Date.now() - g.le < 3 * 864e5) return g;
  try { const u = (c, q) => fetch(`https://api.inaturalist.org/v1/observations${c}?lat=${p.lat}&lng=${p.lon}&radius=${rayon}&${q}`).then(r => { if (!r.ok) throw r.status; return r.json(); }), [a, b, c] = await Promise.all([u('', 'per_page=0'), u('/species_counts', 'per_page=0'), u('/species_counts', `per_page=200&month=${SAISONS[s].mois}`)]); const o = { s, le: Date.now(), n: a.total_results, e: b.total_results, l: c.results.map(x => [x.taxon.id, x.count]).filter(x => X.parId.has(x[0])) }; await B.mets('reglages', o, cle); return o; } catch { return g || null; }
}
// Le carrousel : la photo du jour d'abord, puis toutes les autres de la saison. Il ne bouge que sous le doigt.
const diapo = (p, X) => `<figure><img src="paysages/${p.f}" alt="${X.esc(p.a ? X.nom(X.parId.get(p.a)) : 'Paysage : ' + p.l)}" style="object-position:${p.x || 50}% ${p.y || 50}%"><a class="cr" ${p.a ? `href="#/e/${p.a}"` : p.o ? `href="https://www.inaturalist.org/observations/${p.o}" target="_blank" rel="noopener"` : ''}>${X.esc(p.a ? X.nom(X.parId.get(p.a)) : p.l)}. Photo : ${p.q ? X.esc(p.q) + ', ' : ''}${X.LIC[p.k] || p.k}</a></figure>`;
async function carrousel(z, p, X) {
  const fg = z.parentNode.querySelector('.fl.g'), fd = z.parentNode.querySelector('.fl.d'), im = z.querySelector('img'); if (im) im.onerror = async () => { im.onerror = null; const k = await (await caches.open('paysages')).keys().catch(() => []); if (k.length) { im.src = k[jourN(new Date()) % k.length].url; z.querySelector('.cr').textContent = ''; } else im.remove(); };
  const s = saison(X.REG), n = jourN(new Date()), L = ordre((await paysages().catch(() => [])).filter(q => q.s.includes(s)), n).filter(q => q.f !== p?.f); let k = 0;
  const ici = () => Math.round(z.scrollLeft / z.clientWidth), plus = () => { while (k < L.length && z.children.length < ici() + 4) z.insertAdjacentHTML('beforeend', diapo(L[k++], X)); fg.hidden = !ici(); fd.hidden = ici() >= z.children.length - 1; }, va = d => z.scrollTo({ left: (ici() + d) * z.clientWidth, behavior: X.REG.calme ? 'auto' : 'smooth' });
  if (im && !im.complete) await new Promise(r => { im.addEventListener('load', r, { once: true }); im.addEventListener('error', r, { once: true }); setTimeout(r, 4000); }); if (!z.isConnected) return; plus(); let t; z.addEventListener('scroll', () => { clearTimeout(t); t = setTimeout(plus, 70); }, { passive: true }); fg.onclick = () => va(-1); fd.onclick = () => va(1);
}
const SY = {"quete": "<circle cx=\"12\" cy=\"12\" r=\"8.5\"/><circle cx=\"12\" cy=\"12\" r=\"4.6\"/><circle cx=\"12\" cy=\"12\" r=\".9\"/>", "croiser": "<path d=\"M2.5 12s3.5-6.5 9.5-6.5 9.5 6.5 9.5 6.5-3.5 6.5-9.5 6.5S2.5 12 2.5 12Z\"/><circle cx=\"12\" cy=\"12\" r=\"3\"/>", "balade": "<circle cx=\"6\" cy=\"18.5\" r=\"2\"/><circle cx=\"18\" cy=\"5.5\" r=\"2\"/><path d=\"M8 18.5h6.5a3.3 3.3 0 0 0 0-6.6h-5a3.2 3.2 0 0 1 0-6.4H16\"/>", "aube": "<path d=\"M3 19h18M7 19a5 5 0 0 1 10 0M12 5v5M4.8 11.8l1.8 1.6M19.2 11.8l-1.8 1.6M9.8 7l2.2-2.2L14.2 7\"/>", "carte": "<path d=\"m3.5 6.5 5.5-2 6 2 5.5-2v13l-5.5 2-6-2-5.5 2ZM9 4.5v13M15 6.5v13\"/>", "meteo": "<path d=\"M8 4.5V3M3.8 6.3 2.7 5.2M12.2 6.3l1.1-1.1M2.5 10.5H1.5M5.2 13a3.6 3.6 0 1 1 6-3.8\"/><path d=\"M8.5 20h8.7a3.6 3.6 0 0 0 .3-7.2 5 5 0 0 0-9.5 1.3A3 3 0 0 0 8.5 20Z\"/>"};
export async function accueil(X) {
  const { vue, esc, maj, nom, vignette, REG, LIC } = X, b = balade(REG), [t1, t2] = lumiereDuJour(b), p = await paysageDuJour(REG).catch(() => null);
  vue.innerHTML = `<header class="pay"><div class="car" tabindex="0" aria-label="Photos à faire glisser">${p ? diapo(p, X) : ''}</div><button class="fl g" aria-label="Photo précédente" hidden><svg viewBox="0 0 24 24"><path d="m14.5 6-6 6 6 6"/></svg></button><button class="fl d" aria-label="Photo suivante"><svg viewBox="0 0 24 24"><path d="m9.5 6 6 6-6 6"/></svg></button></header>
  <div class="nappe"><div class="w"><h1>${t1}</h1><p>${esc(b.nom)}, ${t2}</p><div class="deux ico"><label class="btn p" aria-label="Analyser une photo ou une vidéo">${X.ic('<path d="M4 8h3.2L8.8 5.5h6.4L16.8 8H20v11H4Z"/><circle cx="12" cy="13.2" r="3.4"/>')}${X.ic('<rect x="3" y="7" width="12.500" height="10.500" rx="2.500"/><path d="m15.500 11 5.500-3v9l-5.500-3"/>'.replace(/(\.\d)00/g, '$1'))}<input type="file" accept="image/*,video/*" multiple id="a-ph" hidden></label><label class="btn" aria-label="Analyser un enregistrement">${X.ic('<path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 10.5v3"/>')}<input type="file" accept="audio/*,.m4a,.mp3,.wav,.ogg,.aac,.flac" multiple id="a-so" hidden></label></div></div></div>
  <div class="w suite"><div id="h-v"></div><section id="h-o"></section><section class="dehors sy"><a href="#/quete" id="h-q">${X.ic(SY.quete)}<b>Quête du jour</b></a><a href="#/croiser">${X.ic(SY.croiser)}<b>Qui croiser</b></a><a href="#/balade">${X.ic(SY.balade)}<b>${enBalade() ? 'Balade en cours' : 'Partir en balade'}</b></a><a href="#/aube">${X.ic(SY.aube)}<b>Écoute de l’aube</b></a><a href="#/carte">${X.ic(SY.carte)}<b>Carte</b></a><a href="#/meteo">${X.ic(SY.meteo)}<b>Météo et ciel</b></a></section><section id="h-b"></section><section id="h-a"></section><section id="h-l"></section></div>`;
  // Les deux boutons d'analyse sont entiers dès l'ouverture : la photo prend la place qui reste, quel que soit le téléphone.
  const cale = () => { const p = vue.querySelector('.pay'), d = vue.querySelector('.deux.ico'), n = document.querySelector('body > nav, nav'); if (!p || !d) return removeEventListener('resize', cale); const sous = d.getBoundingClientRect().bottom - p.getBoundingClientRect().bottom; p.style.height = Math.round(Math.max(210, Math.min(640, innerHeight - (n?.offsetHeight || 0) - sous - 20))) + 'px'; };
  cale(); document.fonts?.ready.then(cale); addEventListener('resize', cale);
  enQuete().then(q => { const h = document.querySelector('#h-q'); if (q && h) h.querySelector('b').textContent = q.faite ? 'Quête réussie' : 'Quête en cours'; });
  carrousel(vue.querySelector('.car'), p, X);
  document.querySelector('#a-ph').onchange = e => X.importe(e.target, 'photo'); document.querySelector('#a-so').onchange = e => X.importe(e.target, 'son');
  const H = '#/' === (location.hash || '#/') || location.hash === ''; if (!H) return;
  if (!REG.accueilli && !REG.lieu && !REG.balade && !(await B.tout('obs')).length) ouEsTu(document.querySelector('#h-o'), X, () => accueil(X));
  aSavoir(document.querySelector('#h-v'), X).catch(() => { });
  const z = document.querySelector('#h-b'), mes = (await B.tout('obs')).filter(o => o.lieu && Math.hypot(o.lieu.lat - b.lat, (o.lieu.lon - b.lon) * .73) < .02);
  z.innerHTML = `<h2>${esc(b.nom)}</h2><p class="petit" id="b-t">Je regarde ce que d’autres ont vu autour…</p><div id="b-v"></div><div class="nb" id="b-n"></div><div class="rang"><a class="btn" href="#/carte/balade">Voir sur la carte</a></div>`;
  autour(b, X).then(o => {
    const t = document.querySelector('#b-t'); if (!t) return; if (!o) { t.textContent = navigator.onLine ? 'iNaturalist ne répond pas pour le moment.' : 'Sans réseau, je ne peux pas voir ce que d’autres ont noté.'; } else {
      const l = o.l.map(([i, n]) => [X.parId.get(i), n]).filter(([r]) => r && vignette(r) && (loin(b) || X.dedans(r))), k = jourN(new Date()), v = X.melange(l.map(x => x[0]), 'b' + k).sort((a, b) => (X.C.g[a[3]] === 'Aves' || X.C.g[a[3]] === 'Mammalia' ? 0 : 1) - (X.C.g[b[3]] === 'Aves' || X.C.g[b[3]] === 'Mammalia' ? 0 : 1)).slice(0, 3);
      t.textContent = v.length ? 'Vu autour par d’autres, en cette saison' : 'Personne n’a encore rien noté ici en cette saison. À toi !';
      if (v.length === 3) document.querySelector('#b-v').innerHTML = `<div class="trio">${v.map(r => `<a href="#/e/${r[0]}"><img crossorigin="anonymous" src="${vignette(r)}" alt=""><span>${esc(nom(r))}</span></a>`).join('')}</div>`;
    }
    document.querySelector('#b-n').innerHTML = `${o ? `<span><b>${o.n.toLocaleString('fr-FR')}</b>observations</span><span><b>${o.e.toLocaleString('fr-FR')}</b>espèces</span>` : ''}<a href="#/bilan"><b>${mes.length}</b>par toi</a>`;
  });
  const N = (await actus().catch(() => [])).filter((x, i) => !x.auto || x.p && Date.now() - new Date(x.d) < 21 * 864e5).slice(0, 9), a = N[jourN(new Date()) % (N.length || 1)]; if (a && document.querySelector('#h-a')) document.querySelector('#h-a').innerHTML = `<a class="une" href="#/actus"><h2>${esc(a.t)}</h2><p>${esc(a.s)}.${a.x ? ' ' + esc(a.x) : ''}</p><b>Toutes les actualités</b></a>`;
  const L = await leconDuJour(X).catch(() => null); if (L && document.querySelector('#h-l')) document.querySelector('#h-l').innerHTML = L;
}
