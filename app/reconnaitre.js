// Reconnaître une photo : une question, l'analyse, un résultat à la fois. Fiabilité mesurée sur 655 photos récentes (voir JOURNAL.md).
const PHOTOS = { Aves: 'de profil, avec la tête et l’aile bien visibles', Mammalia: 'de profil, avec la tête et la queue', Reptilia: 'de la tête vue de côté et du dos, sans t’approcher', Amphibia: 'du dos, puis de la tête de côté', Insecta: 'du dessus, bien nette, puis de côté', Arachnida: 'du dessus, avec le dessin de l’abdomen', Mollusca: 'de la coquille de face, puis de l’ouverture', Animalia: 'd’ensemble, puis d’un détail de près', Plantae: 'de la fleur de face, puis d’une feuille entière', Fungi: 'du dessous du chapeau, puis du pied entier', Protozoa: 'de très près' };
import { ouvre } from './rogne.js';
import { resultats } from './resultat.js';
import { complet, prepare, wifi } from './outils-ia.js';
import { traces } from './traces.js';
import { dessine } from './pas.js';
import { loin, selon } from './ailleurs.js';
// Un seul travail à la fois : un nouvel appui remplace l'ancien. Sans nouvelles pendant 75 secondes, on coupe et on le dit, au lieu de rester bloqué.
let w, no = 0; const VU = new Map(), tombe = e => { w?.terminate(); w = null; for (const p of VU.values()) { clearTimeout(p.t); p.ko(e); } VU.clear(); };
export function travaille(msg, suivi) {
  for (const [k, p] of VU) { w?.postMessage({ annule: k }); clearTimeout(p.t); p.ko(new Error('remplacé')); } VU.clear();
  if (!w) { w = new Worker(new URL('./ia.js', import.meta.url), { type: 'module' }); w.onmessage = ({ data }) => { const p = VU.get(data.no); if (!p) return; p.bat(); if (data.pret || 'avance' in data) return p.suivi?.(data); VU.delete(data.no); clearTimeout(p.t); data.erreur ? p.ko(new Error(data.erreur)) : p.ok(data); }; w.onerror = e => tombe(new Error(e.message || 'le moteur ne démarre pas')); }
  return new Promise((ok, ko) => { const p = { ok, ko, suivi, bat: () => { clearTimeout(p.t); p.t = setTimeout(() => tombe(new Error('trop long')), 75e3); } }; VU.set(++no, p); p.bat(); w.postMessage({ ...msg, no }); });
}
const SVG = d => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
export const SORTES = { faune: ['Faune', SVG('<path d="M4 15.5c0-5 3.5-8.5 8-8.5 1.2-2 3.3-2.7 5-1.8 1.3.7 1.7 1.8 1.7 2.8L21 9.3l-2.4.9c-.3 5-3.6 8.3-8.6 8.3H3.5M12 18.5V21M8.5 18.5V21M8 12.5c1 2.5 3.5 3.2 6 2.5"/>')], flore: ['Flore et champignons', SVG('<path d="M12 21v-9M12 14c-4.5.5-7.5-2-7.5-7.5 5-.5 7.5 2.5 7.5 7.5ZM12 11.5c0-4.5 2.5-7 7.5-7 0 5-2.5 7.5-7.5 7Z"/>')], trace: ['Empreintes et autres', dessine('Vulpes vulpes')] };
export const FLORE = ['Plantae', 'Fungi', 'Protozoa', 'Chromista'];
// Une seule question : de quoi s'agit-il ? L'analyse part dès le choix. Le bouton « Analyser » la relance si rien ne bouge.
export async function demande(o, z, X, montre) {
  z.innerHTML = `<h2>${o.photos.length > 1 ? 'Sur ces images, c’est' : 'Sur cette photo, c’est'}</h2><div class="sortes">${Object.entries(SORTES).map(([k, [t, d]]) => `<button data-k="${k}" aria-pressed="${o.sorte === k}">${d}<b>${t}</b></button>`).join('')}</div><button class="ana" data-go${o.sorte ? '' : ' disabled'}>Analyser</button><div id="rep"></div>`;
  const go = z.querySelector('[data-go]'); let tour = 0;
  const part = async k => { const moi = ++tour, rep = z.querySelector('#rep'); rep.moi = null; go.disabled = false; go.textContent = 'Analyse en cours…'; rep.innerHTML = '<p>Je regarde ta photo…</p><div class="barre2" style="--p:3%"></div>'; try { await (k === 'trace' ? traces(rep, X, o) : X.plusieurs ? X.plusieurs() : analyse(o, rep, X, k)); } catch (e) { console.error(e); if (moi === tour && rep.isConnected) rep.innerHTML = '<p>L’analyse s’est arrêtée. Appuie sur « Analyser » pour la relancer.</p>'; } if (moi === tour) go.textContent = 'Analyser de nouveau'; };
  go.onclick = () => o.sorte && part(o.sorte);
  z.querySelector('.sortes').onclick = e => { const b = e.target.closest('[data-k]'); if (!b) return; z.querySelectorAll('[data-k]').forEach(x => x.setAttribute('aria-pressed', x === b)); o.sorte = b.dataset.k; X.sorte(b.dataset.k); part(b.dataset.k); };
  if (montre) z.scrollIntoView({ behavior: 'smooth', block: 'start' }); if (o.sorte && !o.e) part(o.sorte);
}
export const carre = (b, cx, cy, s) => { const v = document.createElement('canvas'); v.width = v.height = 224; const y = v.getContext('2d', { willReadFrequently: true }); y.imageSmoothingQuality = 'high'; y.fillStyle = '#7a7468'; y.fillRect(0, 0, 224, 224); y.drawImage(b, cx - s / 2, cy - s / 2, s, s, 0, 0, 224, 224); return y.getImageData(0, 0, 224, 224).data; };
async function vuesDe(o) { const V = []; for (const p of o.photos.slice(-4)) { const b = await ouvre(p), m = Math.min(b.width, b.height); V.push(carre(b, b.width / 2, b.height / 2, m), carre(b, b.width / 2, b.height / 2, m * .6)); b.close?.(); } return V; }
async function analyse(o, rep, X, sorte, vues, oblige) {
  const moi = rep.moi = {}, encore = () => rep.isConnected && rep.moi === moi, dit = (t, p) => { if (encore()) rep.innerHTML = `<p>${t}</p><div class="barre2" style="--p:${p * 100}%"></div>`; };
  let n = oblige || (await complet('fin') ? 'fin' : 'vite'); rep.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  if (!o.lieu) { dit('Je cherche où tu es…', .02); o.lieu = await X.lieuDe(); if (!encore()) return; }
  const ail = loin(o.lieu), table = ail ? (n === 'fin' ? 'f' : 'v') + (sorte === 'flore' ? 'flore' : 'faune') : undefined;
  try {
    if (!await complet(n)) await prepare(n, p => dit('J’apprête l’œil de l’appli. Ça n’arrive qu’une fois.', p));
    if (ail && !await complet(table)) await prepare(table, p => dit('J’apprends les espèces d’ailleurs. Ça n’arrive qu’une fois.', p));
  } catch { if (encore()) rep.innerHTML = '<p><b>Pas de réseau pour l’instant.</b> Ta photo est gardée dans le carnet. Ouvre-la dès que tu captes et choisis de nouveau.</p>'; return; }
  try {
    dit('Je regarde…', .08); const S0 = ail ? selon(o.lieu, o.quand, sorte, X) : null, V = vues || await vuesDe(o), r = await travaille({ modele: n, table, vues: V }, d => dit('Je regarde…', d.pret ? .2 : .2 + .8 * d.avance)); if (!encore()) return;
    const pres = await S0; if (!encore()) return; const m = new Date(o.quand).getMonth(), F = sorte === 'flore', T = n === 'fin' ? 1.25 : 1.4, l = []; let mx = -1e9;
    r.ids.forEach((id, i) => { const e = X.parId.get(id); if (!e || FLORE.includes(X.C.g[e[3]]) !== F) return; const q = pres?.n(e), s = (r.scores[i] + (pres ? q === null ? .4 * Math.log(e[5] + 1) : Math.log(q + 1) - (q ? 0 : 5) : .7 * Math.log(e[6] + 1) + 1.5 * (e[7] >> m & 1))) / T; l.push([s, e]); if (s > mx) mx = s; });
    let S = 0; for (const x of l) S += x[0] = Math.exp(x[0] - mx); for (const x of l) x[0] /= S; l.sort((a, b) => b[0] - a[0]); montre(o, rep, X, sorte, l, n, pres);
  } catch (e) { if (!encore()) return; console.error(e); if (n === 'fin') return analyse(o, rep, X, sorte, vues, 'vite'); /* l'œil précis est trop lourd : on passe tout seul au rapide */ rep.innerHTML = '<p>L’analyse s’est arrêtée. Ferme les autres applis, puis appuie sur « Analyser ».</p>'; }
}
// Une plume, une galle, un nid… : BioCLIP compare avec les espèces dont l'appli connaît cette sorte de trace.
// Pour les traces, les pourcentages sont adoucis : mesurés sur nos photos, « 40 % » y est juste 4 fois sur 10.
export async function parmi(o, X, garde) {
  const n = await complet('fin') ? 'fin' : 'vite'; if (!await complet(n)) await prepare(n); const r = await travaille({ modele: n, vues: await vuesDe(o) }), l = []; let mx = -1e9;
  const doux = n === 'fin' ? 1.9 : 2.45; r.ids.forEach((id, i) => { const e = X.parId.get(id); if (!e || !garde(e)) return; const s = (r.scores[i] + .5 * Math.log(e[6] + 1)) / doux; l.push([s, e]); if (s > mx) mx = s; }); let S = 0; for (const x of l) S += x[0] = Math.exp(x[0] - mx); for (const x of l) x[0] /= S; return l.sort((a, b) => b[0] - a[0]);
}
const nbIA = () => (9380).toLocaleString('fr-FR');
function montre(o, rep, X, sorte, l, n, pres) {
  const { C, esc, maj, MOIS, choisir, garde } = X, [p, e] = l[0], g = C.g[e[3]], ge = e[1].split(' ')[0], pc = q => Math.min(99, Math.round(q * 100)) + ' %', som = f => l.slice(0, 60).filter(f).reduce((a, x) => a + x[0], 0), pg = som(x => x[1][1].startsWith(ge + ' ')), fa = e[4].at(-1), pf = som(x => x[1][4].includes(fa)), m = new Date(o.quand).getMonth();
  const bons = l.filter((x, i) => i < 4 || x[0] > .02).slice(0, 8); garde(bons.slice(0, 5).map(x => ({ i: x[1][0], l: x[1][1], f: x[1][2], p: +x[0].toFixed(3) })));
  const titre = p >= .75 ? 'Très probable' : p >= .5 ? 'Probable' : 'Plusieurs espèces possibles', aide = p >= .75 ? '' : pg > .75 && pg > p + .1 ? `<p>Le genre <i>${esc(ge)}</i> est presque sûr (${pc(pg)}). L’espèce reste à confirmer.</p>` : pf > .75 && C.a[fa] ? `<p>La famille est presque sûre : ${esc(maj(C.a[fa][2] || C.a[fa][1]))} (${pc(pf)}). L’espèce reste à confirmer.</p>` : '';
  const champi = bons.some(x => C.g[x[1][3]] === 'Fungi') ? '<p style="margin-top:14px"><b>Ne mange jamais un champignon sur la foi de cette appli.</b> Montre-le à un pharmacien ou à une société mycologique.</p>' : '';
  resultats(rep, bons.map(([q, r]) => ({ r, p: q, d: pres ? pres.dit(r) : `${r[6] ? `Vu ${r[6].toLocaleString('fr-FR')} fois dans les Pyrénées-Atlantiques${r[7] >> m & 1 ? `, déjà en ${MOIS[m]}` : ''}` : X.dedans(r) ? X.combien(r) : 'Pas encore noté ici'}` })), { X, choisir, parle: r => X.sonDe(r[0]), intro: `<h2>${titre}</h2>${aide}${p < .75 ? `<p>Une autre photo ${PHOTOS[g]} aiderait à choisir.</p>` : ''}`, note: champi, apres: `<div class="rang"><button class="btn" data-cadre>Mieux cadrer</button><button class="btn" data-main>Comparer à la main</button>${n === 'vite' ? '<button class="btn" data-fin>Demander l’avis précis</button>' : ''}</div>${o.lieu ? '' : '<button class="lien" data-ou>Photo prise loin d’ici ? Indique le lieu, le tri sera meilleur</button>'}<details class="plier" style="margin-top:16px"><summary>Comment c’est calculé</summary><p class="src" data-src>${n === 'vite' ? `Premier avis, rapide : BioCLIP. Il trouve la bonne espèce du premier coup environ deux fois sur trois. L’avis précis a raison presque neuf fois sur dix${wifi() ? ' et arrive tout seul en fond' : ' ; il pèse 307 Mo et attend le Wi-Fi, ou ton accord'}.` : 'Avis précis : BioCLIP 2. Il trouve la bonne espèce du premier coup presque neuf fois sur dix, et elle est dans les trois premières dans 95 cas sur 100.'} ${pres ? 'Loin du Pays basque, je trie avec ce que d’autres ont noté autour du lieu. Premier avis essayé sur 540 photos de Madrid, Nairobi et Montréal : juste environ 7 fois sur 10.' : 'Mesuré sur 574 photos d’espèces d’ici, prises au hasard. Il connaît ${nbIA()} espèces des Pyrénées-Atlantiques.'} Imageomics Institute, licence MIT. Tout se passe dans ton téléphone.</p></details>` });
  rep.apres = () => { const q = s => rep.querySelector(s); q('[data-ou]')?.addEventListener('click', () => X.ou()); q('[data-main]').onclick = () => guide(o, rep, X); q('[data-cadre]').onclick = () => cadre(o, rep, X, sorte); const f = q('[data-fin]'); if (f) f.onclick = () => analyse(o, rep, X, sorte, null, 'fin'); }; rep.apres();
}
// Pour un animal loin ou perdu dans le décor : on le place soi-même dans le carré.
async function cadre(o, z, X, sorte) {
  z.moi = null; const b = await ouvre(o.photos.at(-1)); let k = 1, cx = b.width / 2, cy = b.height / 2; const mn = Math.min(b.width, b.height);
  z.innerHTML = `<h2>Place-le dans le carré</h2><p>Glisse et zoome pour qu'il le remplisse.</p><canvas id="cad" width="672" height="672" style="width:100%;aspect-ratio:1;border-radius:12px;touch-action:none;background:#000"></canvas><label class="champ" style="margin:10px 0">Zoom<input id="zo" type="range" min="1" max="8" step=".05" value="1" style="padding:0;accent-color:var(--vif);height:44px"></label><button class="btn p l" id="go">Analyser ce cadre</button>`;
  const c = z.querySelector('#cad'), x = c.getContext('2d'), zo = z.querySelector('#zo'), trace = () => { const s = mn / k; cx = Math.max(s / 2, Math.min(b.width - s / 2, cx)); cy = Math.max(s / 2, Math.min(b.height - s / 2, cy)); x.drawImage(b, cx - s / 2, cy - s / 2, s, s, 0, 0, 672, 672); }; trace();
  zo.oninput = () => { k = +zo.value; trace(); }; const doigts = new Map(); let d0 = 0, k0 = 1;
  c.onpointerdown = e => { doigts.set(e.pointerId, [e.clientX, e.clientY]); c.setPointerCapture(e.pointerId); if (doigts.size === 2) { const [p, q] = [...doigts.values()]; d0 = Math.hypot(p[0] - q[0], p[1] - q[1]); k0 = k; } };
  c.onpointermove = e => { const p = doigts.get(e.pointerId); if (!p) return; if (doigts.size === 1) { const r = mn / k / c.clientWidth; cx -= (e.clientX - p[0]) * r; cy -= (e.clientY - p[1]) * r; } doigts.set(e.pointerId, [e.clientX, e.clientY]); if (doigts.size === 2 && d0) { const [p, q] = [...doigts.values()]; k = Math.max(1, Math.min(8, k0 * Math.hypot(p[0] - q[0], p[1] - q[1]) / d0)); zo.value = k; } trace(); };
  c.onpointerup = c.onpointercancel = e => { doigts.delete(e.pointerId); d0 = 0; };
  z.querySelector('#go').onclick = () => analyse(o, z, X, sorte, [carre(b, cx, cy, mn / k), carre(b, cx, cy, mn / k * .75)]);
}

// Comparaison à la main avec ce qui a été noté ici ce mois-ci.
const GROUPES = [['Aves', 'Un oiseau'], ['Mammalia', 'Un mammifère'], ['Insecta', 'Un insecte'], ['Arachnida', 'Une araignée'], ['Reptilia', 'Un reptile'], ['Amphibia', 'Un amphibien'], ['Mollusca', 'Un escargot, une limace'], ['Animalia', 'Un autre animal'], ['Plantae', 'Une plante, un arbre'], ['Fungi', 'Un champignon, un lichen']];
export function guide(o, z, X) {
  const { C, parId, img, nom, esc, MOIS, choisir } = X; z.moi = null;
  const m = new Date(o.quand).getMonth();
  z.innerHTML = `<h2>Qu'est-ce que tu as vu ?</h2><p>Compare avec ce qui a été noté ici en ${MOIS[m]}.</p><div class="sous">${GROUPES.map(([g, t]) => `<button class="btn" data-g="${g}">${t}</button>`).join('')}</div><div id="cmp"></div>`;
  z.onclick = e => {
    const b = e.target.closest('[data-g],[data-s],[data-plus]'); if (!b) return;
    if (b.dataset.s) return choisir(parId.get(+b.dataset.s));
    if (b.dataset.g) { z.g = b.dataset.g; z.n = 0; z.l = C.e.filter(r => X.dedans(r) && C.g[r[3]] === z.g && r[7] >> m & 1 && r[9]).sort((a, b) => b[6] - a[6]); z.querySelector('#cmp').innerHTML = `<h3>${z.l.length} espèces possibles, les plus vues d'abord</h3><div class="prop"></div><button class="btn l" data-plus style="margin:14px 0">En comparer d'autres</button>`; }
    z.querySelector('.prop').insertAdjacentHTML('beforeend', z.l.slice(z.n, z.n + 6).map(r => `<article>${img(r)}<div><b>${esc(nom(r))}</b><br><span class="latin">${esc(r[1])}</span><div class="rang" style="padding:0"><button class="btn p" data-s="${r[0]}">C'est ça</button><a class="btn" href="#/e/${r[0]}">Fiche</a></div></div></article>`).join('')); z.n += 6;
    z.querySelector('[data-plus]').hidden = z.n >= z.l.length;
  };
}
