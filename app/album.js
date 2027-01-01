// L'album des animaux et l'herbier : une silhouette grise par espèce d'ici, qui prend ses couleurs quand tu la rencontres.
import * as B from './base.js';
const LIVRES = { album: ['Ton album', 'Les animaux d’ici', ['Aves', 'Mammalia', 'Reptilia', 'Amphibia', 'Insecta', 'Arachnida', 'Mollusca', 'Animalia', 'Actinopterygii']], herbier: ['Ton herbier', 'Les arbres, les plantes et les champignons d’ici', ['Plantae', 'Fungi', 'Protozoa', 'Chromista']] };
export const livreDe = (r, X) => LIVRES.herbier[2].includes(X.C.g[r[3]]) ? 'herbier' : 'album';
const LOTS = {}, sil = k => LOTS[k] ||= fetch(`donnees/silhouettes/${k}.json`).then(r => r.ok ? r.json() : {}).then(d => { for (const i in d) if (typeof d[i] === 'number') d[i] = d[d[i]]; return d; }).catch(() => { delete LOTS[k]; return {}; });
export const silhouettes = async k => Object.values(await sil(k)).filter(d => typeof d === 'string' && d.length > 60);
// Toutes les rencontres, par espèce : la première, celle qui a une photo, et combien.
export async function rencontres() { const M = new Map(); for (const o of (await B.tout('obs')).filter(o => o.e).sort((a, b) => a.quand < b.quand ? -1 : 1)) { const v = M.get(o.e.i); if (!v) M.set(o.e.i, { un: o, ph: o.photos?.[0] ? o : null, n: 1 }); else { v.n++; v.ph ||= o.photos?.[0] ? o : null; } } return M; }
const jour = d => new Date(d).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' });
// Le nom de la commune, demandé une seule fois par endroit et gardé.
let file = Promise.resolve();
export const commune = l => file = file.then(async () => {
  const k = `ville:${l.lat.toFixed(2)},${l.lon.toFixed(2)}`, g = await B.lis('reglages', k).catch(() => null); if (g) return g; if (!navigator.onLine) return null; const lis = u => fetch(u, { signal: AbortSignal.timeout?.(6000) }).then(r => r.json()); let v = null;
  const { enFrance } = await import('./lieux.js');
  if (enFrance(l.lat, l.lon)) try { v = (await lis(`https://data.geopf.fr/geocodage/reverse?lon=${l.lon}&lat=${l.lat}&limit=1`)).features?.[0]?.properties?.city; } catch { }
  if (!v) try { const a = (await lis(`https://nominatim.openstreetmap.org/reverse?lat=${l.lat.toFixed(3)}&lon=${l.lon.toFixed(3)}&format=json&zoom=10&accept-language=fr`)).address || {}; v = a.city || a.town || a.village || a.municipality || a.county || a.country; await new Promise(r => setTimeout(r, 1100)); } catch { }
  if (v) await B.mets('reglages', v, k); return v || null;
}).catch(() => null);
const lieuDit = l => !l ? 'lieu non noté' : l.nom || `${l.lat.toFixed(2)}, ${l.lon.toFixed(2)}`;
const FEUILLE = 'M100,192C40,160 26,110 38,70C50,34 80,20 100,6C120,20 150,34 162,70C174,110 160,160 100,192Z', ombre = d => `<svg class="om" viewBox="-6 -6 212 212" aria-hidden="true"><path d="${d || FEUILLE}" fill-rule="evenodd"/></svg>`;
export async function pageAlbum(livre, cle, X) {
  const { vue, esc, nom, nomG, GRP, C, lien } = X, [titre, sous, gs] = LIVRES[livre], M = await rencontres(), par = {}; if (cle) return page(livre, cle, M, X);
  for (const r of C.e) if (X.dedans(r)) (par[GRP.e[r[0]]] ||= []).push(r);
  const S = gs.map(g => [g, GRP.g.map((x, k) => [x, k, par[k] || []]).filter(([x, , l]) => x[0] === g && l.length).sort((a, b) => GRP.o.indexOf(a[0][3]) - GRP.o.indexOf(b[0][3]))]).filter(x => x[1].length), tout = S.flatMap(x => x[1].flatMap(y => y[2])), vus = tout.filter(r => M.has(r[0])).length, loin = [...M.keys()].map(i => X.parId.get(i)).filter(r => r && !X.dedans(r) && livreDe(r, X) === livre);
  vue.innerHTML = `<div class="w tete"><h1>${titre}</h1><p>${sous}. Chaque silhouette attend que tu la croises. Dès que tu notes une espèce dans ton carnet, elle prend ses couleurs, avec ta photo, la date et le lieu.</p><p class="gros"><b>${vus}</b> rencontré${livre === 'herbier' ? 'e' : ''}${vus > 1 ? 's' : ''}</p><div class="rang"><a class="btn" href="#/${livre === 'album' ? 'herbier' : 'album'}">${livre === 'album' ? 'Ouvrir l’herbier' : 'Ouvrir l’album'}</a></div>
  ${loin.length ? `<section><h2>En voyage</h2><a class="alb" href="#/${livre}/voyage"><span class="mini" data-l="${loin.slice(0, 4).map(r => r[0]).join()}"></span><b>Rencontrés ailleurs</b><small>${loin.length}</small></a></section>` : ''}
  ${S.map(([g, l]) => `<section><h2>${esc(nomG(g))}</h2>${l.map(([x, k, L]) => { const n = L.filter(r => M.has(r[0])).length; return `<a class="alb" href="#/${livre}/${x[1]}"><span class="mini" data-k="${x[1]}" data-l="${ordre(L, M).slice(0, 4).map(r => r[0]).join()}"></span><b>${esc(x[2])}</b><small>${n ? `<strong>${n}</strong> sur ` : ''}${L.length}</small></a>`; }).join('')}</section>`).join('')}<p class="src">Silhouettes tirées des photos des fiches. Quand la photo d’une espèce ne donnait rien de net, c’est la silhouette d’une proche parente.</p></div>`;
  const met = async z => { const D = z.dataset.k ? await sil(z.dataset.k) : {}; z.innerHTML = z.dataset.l.split(',').map(i => { const r = X.parId.get(+i), v = M.get(+i); return v ? `<img alt="" ${v.ph ? '' : 'crossorigin="anonymous" '}src="${v.ph ? lien(v.ph.photos[0]) : X.vignette(r, 'small') || ''}">` : ombre(D[i]); }).join(''); };
  const io = new IntersectionObserver(l => l.forEach(e => { if (e.isIntersecting) { io.unobserve(e.target); met(e.target); } }), { rootMargin: '300px' }); vue.querySelectorAll('.mini').forEach(z => io.observe(z));
}
const ordre = (l, M) => [...l].sort((a, b) => M.has(b[0]) - M.has(a[0]) || b[6] - a[6]);
async function page(livre, cle, M, X) {
  const { vue, esc, nom, GRP, C, lien } = X, voyage = cle === 'voyage', k = GRP.g.findIndex(x => x[1] === cle), L = ordre(voyage ? [...M.keys()].map(i => X.parId.get(i)).filter(r => r && !X.dedans(r) && livreDe(r, X) === livre) : C.e.filter(r => GRP.e[r[0]] === k), M), D = voyage ? {} : await sil(cle), titre = voyage ? 'Rencontrés ailleurs' : GRP.g[k][2], n = L.filter(r => M.has(r[0])).length;
  let noms = !!await B.lis('reglages', 'album-noms'); const deja = new Set(await B.lis('reglages', 'album-vus') || []), neufs = [];
  vue.innerHTML = `<div class="w tete"><div class="fil"><a href="#/${livre}">${LIVRES[livre][0]}</a></div><h1>${esc(titre)}</h1><p>${voyage ? `${n} espèce${n > 1 ? 's' : ''} loin du Pays basque.` : n ? `${n} sur ${L.length}.` : `${L.length} à croiser.`}</p>${voyage || n === L.length ? '' : `<div class="puces"><button id="al-n" aria-pressed="${noms}">Montrer les noms</button></div>`}<div class="planche${noms ? ' noms' : ''}" id="al"></div><button class="btn l" id="al-p" style="margin:18px 0" hidden>En voir plus</button></div>`;
  const z = vue.querySelector('#al'), plus = vue.querySelector('#al-p'); let j = 0;
  const carte = r => { const v = M.get(r[0]), d = D[r[0]]; if (!v) return `<button class="cv" data-i="${r[0]}" aria-label="Pas encore croisé">${ombre(d)}<b>${esc(nom(r))}</b></button>`;
    const o = v.ph || v.un, l = v.un.lieu, neuf = !deja.has(r[0]); if (neuf) neufs.push(r[0]);
    return `<a class="cv vu${neuf ? ' arrive' : ''}" href="#/o/${o.id}"><span class="im">${neuf && d ? ombre(d) : ''}<img alt="" ${v.ph ? '' : 'crossorigin="anonymous" '}src="${v.ph ? lien(o.photos[0]) : X.vignette(r) || ''}"></span><b>${esc(nom(r))}</b><small>${jour(v.un.quand)}<br><span ${l && !l.nom ? `data-v="${l.lat},${l.lon}"` : ''}>${esc(lieuDit(l))}</span>${v.n > 1 ? `<br>${v.n} rencontres` : ''}${v.ph ? '' : `<br><i>${v.un.entendu ? 'entendu, ' : ''}photo de sa fiche</i>`}</small></a>`; };
  const suite = () => { z.insertAdjacentHTML('beforeend', L.slice(j, j + 60).map(carte).join('')); j += 60; plus.hidden = j >= L.length; if (neufs.length) B.mets('reglages', [...deja, ...neufs], 'album-vus'); z.querySelectorAll('[data-v]').forEach(async e => { const [lat, lon] = e.dataset.v.split(',').map(Number); e.removeAttribute('data-v'); const c = await commune({ lat, lon }); if (c && e.isConnected) e.textContent = c; }); };
  suite(); plus.onclick = suite; const b = vue.querySelector('#al-n'); if (b) b.onclick = () => { noms = !noms; B.mets('reglages', noms, 'album-noms'); b.setAttribute('aria-pressed', noms); z.classList.toggle('noms', noms); };
  z.onclick = e => { const c = e.target.closest('button.cv'); if (!c) return; if (c.classList.contains('dit') || noms) { location.hash = '#/e/' + c.dataset.i; return; } z.querySelectorAll('.dit').forEach(x => x.classList.remove('dit')); c.classList.add('dit'); };
}
