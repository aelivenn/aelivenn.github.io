// L'écran d'accueil : un paysage différent chaque jour, la lumière qui reste, la balade préférée, une actualité, la leçon du jour.
import { loin } from './ailleurs.js';
import { enQuete } from './quete.js';
import A from './ciel.js';
import * as B from './base.js';
import { saison, saisonDe, SAISONS } from './saison.js';
import { blocLieu } from './lieux.js';
import { leconDuJour } from './apprendre.js';
import { actus } from './actus.js';
import { enBalade } from './balade.js';
const jourN = d => Math.floor((d - d.getTimezoneOffset() * 6e4) / 864e5);
let PAY; const paysages = async () => PAY ||= await (await fetch('donnees/paysages.json')).json();
export async function paysageDuJour(REG, d = new Date()) { const s = saison(REG), l = (await paysages()).filter(p => p.s.includes(s)), n = jourN(d), T = [l.filter(p => !p.a), l.filter(p => p.a)][n % 2]; return T[(n >> 1) % T.length]; } // un jour un paysage, le lendemain un oiseau ou un mammifère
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
export async function accueil(X) {
  const { vue, esc, maj, nom, vignette, REG, LIC } = X, b = balade(REG), [t1, t2] = lumiereDuJour(b), p = await paysageDuJour(REG).catch(() => null);
  vue.innerHTML = `<header class="pay">${p ? `<img src="paysages/${p.f}" alt="${esc(p.a ? nom(X.parId.get(p.a)) : 'Paysage : ' + p.l)}" style="object-position:${p.x || 50}% ${p.y || 50}%"><a class="cr" ${p.a ? `href="#/e/${p.a}"` : `href="https://www.inaturalist.org/observations/${p.o}" target="_blank" rel="noopener"`}>${esc(p.a ? nom(X.parId.get(p.a)) : p.l)}. Photo : ${p.q ? esc(p.q) + ', ' : ''}${LIC[p.k] || p.k}</a>` : ''}</header>
  <div class="nappe"><div class="w"><h1>${t1}</h1><p>${esc(b.nom)}, ${t2}</p><div class="deux"><label class="btn p">${X.ic('<path d="M4 8h3.2L8.8 5.5h6.4L16.8 8H20v11H4Z"/><circle cx="12" cy="13.2" r="3.4"/>')}<span>Analyser une photo</span><input type="file" accept="image/*" multiple id="a-ph" hidden></label><label class="btn">${X.ic('<path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 10.5v3"/>')}<span>Analyser un son</span><input type="file" accept="audio/*,.m4a,.mp3,.wav,.ogg,.aac,.flac" multiple id="a-so" hidden></label></div></div></div>
  <div class="w suite"><section class="dehors"><a href="#/quete" id="h-q"><b>Quête du jour</b><span>Si tu en as envie</span></a><a href="#/croiser"><b>Qui croiser maintenant</b><span>Selon l’endroit et l’heure</span></a><a href="#/balade"><b>${enBalade() ? 'Balade en cours' : 'Partir en balade'}</b><span>${enBalade() ? 'Touche pour y revenir' : 'Le chemin et tes prises'}</span></a><a href="#/aube"><b>Écoute de l’aube</b><span>Il note qui chante</span></a><a href="#/carte"><b>Carte</b><span>Qui vit dans un endroit</span></a><a href="#/meteo"><b>Météo et ciel</b><span>15 jours, Lune, télescope</span></a></section><section id="h-b"></section><section id="h-a"></section><section id="h-l"></section></div>`;
  enQuete().then(q => { const h = document.querySelector('#h-q'); if (q && h) h.innerHTML = `<b>${q.faite ? 'Quête réussie' : 'Quête en cours'}</b><span>${esc(q.titre)}</span>`; });
  const im = document.querySelector('.pay img'); if (im) { im.onerror = async () => { im.onerror = null; const k = await (await caches.open('paysages')).keys().catch(() => []); if (k.length) { im.src = k[jourN(new Date()) % k.length].url; document.querySelector('.pay .cr').textContent = ''; } else im.remove(); }; im.onload = () => { for (let i = 1; i < 6; i++) paysageDuJour(REG, new Date(Date.now() + i * 864e5)).then(q => fetch('paysages/' + q.f)).catch(() => { }); im.onload = null; }; } // les cinq prochains sont gardés pour les jours sans réseau
  document.querySelector('#a-ph').onchange = e => X.importe(e.target, 'photo'); document.querySelector('#a-so').onchange = e => X.importe(e.target, 'son');
  const H = '#/' === (location.hash || '#/') || location.hash === ''; if (!H) return;
  const z = document.querySelector('#h-b'), mes = (await B.tout('obs')).filter(o => o.lieu && Math.hypot(o.lieu.lat - b.lat, (o.lieu.lon - b.lon) * .73) < .02);
  z.innerHTML = `<h2>${esc(b.nom)}</h2><p class="petit" id="b-t">Je regarde ce que d’autres ont vu autour…</p><div id="b-v"></div><div class="nb" id="b-n"></div><div class="rang"><a class="btn" href="#/carte/balade">Voir sur la carte</a><button class="btn" id="b-c">${b.approx ? 'Placer ma forêt au bon endroit' : 'Changer de lieu'}</button></div><div id="b-l"></div>`;
  document.querySelector('#b-c').onclick = () => blocLieu(document.querySelector('#b-l'), b.approx ? null : b, async v => { if (v) { await X.regle('balade', { nom: v.nom || b.nom, lat: v.lat, lon: v.lon }); X.mot('Balade enregistrée.'); accueil(X); } }, X);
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
