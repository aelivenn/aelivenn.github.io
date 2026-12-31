import { pageBalade, reprend } from './balade.js';
import { pageCroiser } from './croiser.js';
import { pageAube } from './aube.js';
import { pageTraces, tousIndices, CAT } from './traces.js';
import * as Mo from './moteur.js';
import * as B from './base.js';
import A from './ciel.js';
import { spectre } from './globe.js';
import { carteMois, ouVu } from './mois.js';
import * as ZO from './zone.js';
import { extrait } from './film.js';
import { aAnalyser, vivants } from './vivants.js';
import { pageAlertes, arme, previens } from './alertes.js';
import { pageCoin } from './coin.js';
import { decore, billets } from './decor.js';
import { pageEndroits, appuiLong, demande } from './endroits.js';
import { pageMeteo } from './meteo.js';
import { pageGarder, rappel } from './garde.js';
import { loin, charge as chargeMonde, cherche as chercheMonde, portrait } from './ailleurs.js';
import { pageAlbum, livreDe, rencontres } from './album.js';
import { pageQuete } from './quete.js';
import { blocLieu, mesLieux, oteLieu, gardeLieu, position as positionne, carte, point } from './lieux.js';
import { bilan, contacts } from './bilan.js';
import { saison, SAISONS } from './saison.js';
import { accueil } from './accueil.js';
import { apprendre } from './apprendre.js';
import { pageActus } from './actus.js';
import { terrain } from './terrain.js';
import { proteges, protection } from './proteges.js';
import { brancheSos } from './sos.js';
import { joue, arrete, tampon } from './audio.js';
import { appareil, micro } from './capture.js';
import { enFond } from './outils-ia.js';

const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const MOIS = 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split(' '), COURT = 'J F M A M J J A S O N D'.split(' ');
const maj = s => s ? s[0].toUpperCase() + s.slice(1) : '';
const plat = s => (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/œ/g, 'oe').replace(/[-'’]/g, ' ');
const nf = n => Number(n || 0).toLocaleString('fr-FR');
const LIC = { cc0: 'domaine public', 'cc-by': 'CC BY', 'cc-by-sa': 'CC BY-SA', 'cc-by-nc': 'CC BY-NC', 'cc-by-nc-sa': 'CC BY-NC-SA', 'cc-by-nd': 'CC BY-ND', 'cc-by-nc-nd': 'CC BY-NC-ND' };
const vue = $('#vue'), feuille = $('#feuille');
const ic = d => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
const RET = ic('<path d="M15 5l-7 7 7 7"/>'), X = ic('<path d="M6 6l12 12M18 6 6 18"/>'), JOUE = ic('<path d="M8 5l11 7-11 7Z"/>'), PAUSE = ic('<path d="M8 5v14M16 5v14"/>');
let mt; const mot = t => { const m = $('#mot'); m.textContent = t; m.className = 'v'; clearTimeout(mt); mt = setTimeout(() => m.className = '', 3200); };

/* ---------- Données de départ ---------- */
let C, ME, GRP, SONS = new Map(), QUI = new Map(), LOIN = {}, OTE = new Set(), parId, REG = {}, retirees = new Set(), PRETES = new Set(), INDICES = new Set(), TRACES = {};
// Indices d'animaux (plumes, traces, crottes, nids, œufs) : seules les photos vérifiées une par une s'affichent.
const INDICE = new Set(['plume', 'empreinte', 'crotte', 'construction', 'œuf']);
const G = { AN: 'Animalia' };
const GR = [
  ['Aves', 'Oiseaux'], ['Mammalia', 'Mammifères'], ['Insecta', 'Insectes'], ['Plantae', 'Plantes et arbres'], ['Fungi', 'Champignons et lichens'], ['Reptilia', 'Reptiles'], ['Amphibia', 'Grenouilles, crapauds, tritons'], ['Arachnida', 'Araignées et cousins'], ['Mollusca', 'Escargots, limaces et coquillages'], ['Animalia', 'Vie marine et petites bêtes du sol'], ['Actinopterygii', 'Poissons'], ['Chromista', 'Algues brunes'], ['Protozoa', 'Myxomycètes, dont les blobs']];
const nomG = g => GR.find(x => x[0] === g)?.[1] || g;
const RANG = { p: 'embranchement', c: 'classe', o: 'ordre', f: 'famille' };
const nomA = a => { const x = C.a[a]; return x ? maj(x[2] || x[1]) : ''; };
const nom = r => maj(r[2] || r[1]);
const vignette = (r, t = 'medium') => r[9] && !retirees.has(r[9][0]) ? `https://inaturalist-open-data.s3.amazonaws.com/photos/${r[9][0]}/${t}.${r[9][1]}` : null;
const img = (r, t = 'medium') => { const u = vignette(r, t); return u ? `<img loading="lazy" crossorigin="anonymous" src="${u}" alt="">` : `<span class="vide">photo à trouver</span>`; };
// Tous les enregistrements d'une espèce : ceux de l'appli d'abord, puis ceux de sa fiche.
async function sonsDe(id) { const l = (SONS.get(id) || []).map(u => ({ u })); if (!PRETES.has(id)) return l; const f = await B.lis('fiches', id) || await fetch(`donnees/fiches/${id}.json`).then(r => r.json()).catch(() => null); const S = (f?.sons?.liste || []).map(s => ({ u: s.loc || s.f, q: s.q, k: s.k })); return S.length >= l.length ? S : l; }
// Rien sur iNaturalist ? On donne la page de l'enregistrement dans une archive sonore : ces sites ne se laissent pas lire depuis une autre appli.
const ailleurs = id => (LOIN[id] || []).map(s => `<a class="btn l" href="${esc(s.u)}" target="_blank" rel="noopener">L’écouter sur ${esc(s.s)}</a><p class="petit">${esc(s.q)}, ${LIC[s.k]}. S’ouvre dans Chrome, il faut du réseau.</p>`).join(''), tousSons = f => { const S = f.sons?.liste || [], v = new Set(S.map(s => s.loc)), P = (SONS.get(f.i) || []).filter(u => !v.has(u)).map(u => QUI.get(u)); return S.some(s => s.loc) ? S : [...P, ...S]; };
const etiq = r => ME.e[r[1]]?.t || (r[11] ? r[11].split(' ') : []), dedans = r => !!r && GRP.e[r[0]] !== undefined; // dedans : vit dans les Pyrénées-Atlantiques

async function depart() {
  const j = u => fetch(u).then(r => r.json());
  [C, ME, GRP] = await Promise.all([j('donnees/catalogue.json'), j('donnees/mesures.json'), j('donnees/groupes.json')]); OTE = new Set(GRP.ote);
  j('donnees/jeux.json').then(d => { for (const [i, u, q, k, o] of d.sons) { QUI.set(u, { i, loc: u, q, k, o }); SONS.has(i) ? SONS.get(i).push(u) : SONS.set(i, [u]); } }).catch(() => { }); j('donnees/sons-liens.json').then(d => LOIN = d).catch(() => { });
  GRP.r = new Map(C.e.map((r, i) => [r[0], GRP.f[i]])); C.e = C.e.filter(r => !OTE.has(r[0])); parId = new Map(C.e.map(r => [r[0], r])); C.m = []; F.ou = await B.lis('reglages', 'portee') || 0; await ZO.rouvre().catch(() => { });
  try { for (const o of await B.tout('obs')) if (o.e?.g !== undefined && !parId.has(o.e.i)) { const r = [o.e.i, o.e.l, o.e.f || 0, o.e.g, o.e.a || [], 0, 0, 0, 0, o.e.p || 0, -1, null, 1]; parId.set(r[0], r); C.m.push(r); } } catch { } // espèces d'ailleurs déjà au carnet
  for (const k of ['lum', 'calme', 'lieu', 'niveau', 'saison', 'meteo', 'balade', 'pas', 'accueilli', 'alertes']) REG[k] = await B.lis('reglages', k);
  retirees = new Set([...await B.cles('retirees'), ...await j('donnees/photos-retirees.json').catch(() => [])]);
  TRACES = await tousIndices().catch(() => ({}));
  INDICES = new Set(await j('donnees/indices-ok.json').catch(() => []));
  PRETES = new Set(await j('donnees/fiches/liste.json').catch(() => []));
  const ch = location.hash; tousNoms = Promise.all([...F.ou === 2 || /^#\/(explorer|section|groupe|e\/)/.test(ch) ? [] : [new Promise(r => setTimeout(r, 2500))], j('donnees/mots.json').then(d => MOTS = d).catch(() => { }), j('donnees/noms.json').then(d => NOMS = d).catch(() => { })]).then(() => chargeMonde(OUT)).catch(() => { }).then(() => { C.m.pret = true; index = null; }); if (F.ou === 2) await tousNoms;
  saison(REG); lumiere(); setInterval(lumiere, 6e4); addEventListener('hashchange', route); route();
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => { });
  navigator.storage?.persist?.();
}
const lieu = () => REG.lieu || { lat: 43.44, lon: -1.59, nom: 'Bidart', defaut: true };
const regle = (k, v) => { REG[k] = v; return B.mets('reglages', v, k); };
function lumiere() {
  const p = lieu(), h = A.hor(A.sun(Date.now()), Date.now(), p).alt; const v = REG.lum && REG.lum !== 'auto' ? REG.lum : h > -2 ? 'jour' : 'soir';
  document.documentElement.dataset.lum = v; REG.calme ? document.documentElement.dataset.calme = 1 : delete document.documentElement.dataset.calme;
  $('meta[name=theme-color]').content = getComputedStyle(document.documentElement).getPropertyValue('--f').trim();
}

/* ---------- Navigation ---------- */
let passage = 0; const defil = {};
let avant = '';
async function route() {
  const h = decodeURI(location.hash.slice(1) || '/'), [, a, b] = h.split('/'), moi = ++passage; defil[avant] = scrollY; avant = h; fermer(true); stopSon();
  const o = { '': 'accueil', section: 'explorer', groupe: 'explorer', traces: 'explorer', endroits: 'explorer', coin: 'carnet', e: 'explorer', o: 'carnet', lieux: 'carnet', bilan: 'carnet', album: 'carnet', herbier: 'carnet', jeux: 'apprendre' }[a || ''] || a; $$('#barre a').forEach(l => l.dataset.o === o ? l.setAttribute('aria-current', 'page') : l.removeAttribute('aria-current')); $('#haut').className = !a ? 'ac' : a === 'e' ? 'im' : '';
  document.documentElement.style.removeProperty('--h');
  const v = { '': () => accueil(OUT), explorer, section, groupe, e: fiche, carnet, o: observation, outils, sources, hors: horsLigne, ciel: () => pageMeteo('ciel', OUT), plus, lieux: pageLieux, apprendre: b => apprendre(b, OUT), jeux: () => apprendre('jeux', OUT), actus: () => pageActus(OUT), carte: b => terrain(b, OUT), proteges: () => proteges(OUT), traces: b => pageTraces(b, OUT), balade: b => pageBalade(b, OUT), croiser: b => pageCroiser(b, OUT), aube: b => pageAube(b, OUT), album: b => pageAlbum('album', b, OUT), herbier: b => pageAlbum('herbier', b, OUT), quete: () => pageQuete(OUT), garder: () => pageGarder(OUT), endroits: () => pageEndroits(OUT), alertes: () => pageAlertes(OUT), coin: b => pageCoin(b, OUT), meteo: b => pageMeteo(b, OUT), bilan: b => bilan(b, OUT), aider }[a || ''] || (() => accueil(OUT));
  decore(a, b, OUT).catch(() => { });
  try { await v(b, () => moi === passage); } catch (e) { console.error(e); vue.innerHTML = `<div class="w tete"><h1>Cette page n'a pas pu s'ouvrir</h1><p>${navigator.onLine ? 'Une base de données ne répond pas. Réessaie dans un moment.' : 'Tu es sans réseau, et cette page n’est pas encore gardée dans ton téléphone.'}</p><a class="btn" href="#/">Retour à l'accueil</a></div>`; }
  if (moi === passage) { scrollTo(0, ['explorer', 'section', 'groupe', 'apprendre', 'traces', 'album', 'herbier'].includes(a) ? defil[h] || 0 : 0); }
}

/* ---------- Accueil ---------- */
const lignePuce = (l, vide = '') => l.length ? `<div class="bande">${l.map(r => `<a class="carte" href="#/e/${r[0]}">${img(r)}<b>${esc(nom(r))}</b><span class="latin">${esc(r[1])}</span></a>`).join('')}</div>` : `<p class="petit">${vide}</p>`;
const hache = s => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return h >>> 0; };
const melange = (l, g) => l.map(r => [hache(g + r[0]), r]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
const ici = (g, m) => C.e.filter(r => dedans(r) && C.g[r[3]] === g && r[7] >> m & 1 && vignette(r));
const ordre = (r, n) => r[4].some(a => C.a[a]?.[1] === n);
/* ---------- Ciel ---------- */
const ETOILES = [['Quadrantides', 0, 3, 4], ['Lyrides', 3, 22, 23], ['Êta aquarides', 4, 5, 6], ['Perséides', 7, 12, 13], ['Orionides', 9, 21, 22], ['Léonides', 10, 17, 18], ['Géminides', 11, 13, 14], ['Ursides', 11, 22, 23]];
const prochaine = () => { const n = new Date(); n.setHours(0, 0, 0, 0); return [0, 1].flatMap(a => ETOILES.map(e => [e, new Date(n.getFullYear() + a, e[1], e[2])])).filter(e => e[1] >= n)[0]; };
const heure = t => t ? new Date(t).toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' }) : '–';
const nomLune = f => ['nouvelle lune', 'premier croissant', 'premier quartier', 'lune gibbeuse croissante', 'pleine lune', 'lune gibbeuse décroissante', 'dernier quartier', 'dernier croissant'][Math.round(f * 8) % 8];
function syzygie() { let t = Date.now(), a = A.phase(t) * 2 % 1; for (let i = 0; i < 24 * 16; i++) { t += 36e5; const b = A.phase(t) * 2 % 1; if (b < a - .5) return t; a = b; } return t; }
const sols = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return A.sunTimes(+d, lieu()); };
function blocCiel() {
  const s = sols(), e = prochaine(), sy = new Date(syzygie()), jours = Math.round((e[1] - new Date().setHours(0, 0, 0, 0)) / 864e5);
  return `<div class="ciel"><canvas class="cv-ciel"></canvas><dl><div><dt>Soleil</dt><dd>${heure(s.up)} à ${heure(s.dn)}</dd></div><div><dt>Lune</dt><dd>${maj(nomLune(A.phase(Date.now())))}</dd></div><div><dt>Étoiles filantes</dt><dd>${e[0][0]}, ${jours <= 0 ? 'cette nuit' : jours === 1 ? 'demain' : 'dans ' + jours + ' jours'}</dd></div><div><dt>Prochaines grandes marées</dt><dd>vers le ${sy.toLocaleDateString('fr-FR', { day: 'numeric', month: 'long' })}</dd></div></dl></div>`;
}
function dessineCiel(haut = 150, ou) {
  for (const c of $$('.cv-ciel')) {
    const d = Math.min(2, devicePixelRatio || 1), W = c.clientWidth, H = haut; c.width = W * d; c.height = H * d; const x = c.getContext('2d'); x.scale(d, d);
    let t = new Date(); t.setHours(22, 0, 0, 0); t = +t; const p = ou || lieu(), g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0a1420'); g.addColorStop(1, '#1f3a55'); x.fillStyle = g; x.fillRect(0, 0, W, H);
    const pos = o => { const h = A.hor(o, t, p); return h.alt < 0 ? null : [((h.az - 90 + 360) % 360) / 180 * W, H - 14 - h.alt / 75 * (H - 20)]; };
    x.strokeStyle = '#ffffff40'; x.lineWidth = 1; for (const [, ...lg] of A.C) for (const l of lg) { let q = null; for (const n of l.split(' ')) { const r = A.S[n] ? pos(A.star(n)) : null; if (q && r && Math.abs(q[0] - r[0]) < W / 2 && r[0] <= W && q[0] <= W) { x.beginPath(); x.moveTo(...q); x.lineTo(...r); x.stroke(); } q = r; } }
    x.fillStyle = '#fff'; for (const n in A.S) { const r = pos(A.star(n)); if (r && r[0] <= W) { x.globalAlpha = Math.max(.4, 1 - A.S[n][2] / 5); x.beginPath(); x.arc(r[0], r[1], Math.max(.8, 2.4 - A.S[n][2] * .5), 0, 7); x.fill(); } } x.globalAlpha = 1;
    x.font = '12px IS, sans-serif'; if (H > 200) for (const [n, ...lg] of A.C) { const e = [...new Set(lg.join(' ').split(' '))].filter(k => A.S[k]).map(k => pos(A.star(k))).filter(r => r && r[0] <= W); if (e.length > 2) { x.fillStyle = '#ffffff90'; x.fillText(n, Math.min(W - 70, Math.max(4, e.reduce((a, r) => a + r[0], 0) / e.length - 20)), Math.max(14, Math.min(...e.map(r => r[1])) - 8)); } }
    x.font = '13px IS, sans-serif'; for (const n of A.planets) { const r = pos(A.planet(n, t)); if (r && r[0] <= W) { x.fillStyle = '#ffd9a0'; x.beginPath(); x.arc(r[0], r[1], 3, 0, 7); x.fill(); x.fillText(n, Math.min(r[0] + 6, W - 50), r[1] + 4); } }
    x.fillStyle = '#0a1210'; x.beginPath(); x.moveTo(0, H); for (let i = 0; i <= 60; i++) x.lineTo(i / 60 * W, H - 9 - 5 * Math.sin(i * .5) - 3 * Math.sin(i * 1.3)); x.lineTo(W, H); x.fill(); x.fillStyle = '#ffffffaa'; x.fillText('est', 8, H - 3); x.fillText('sud', W / 2 - 10, H - 3); x.fillText('ouest', W - 40, H - 3);
  }
}
// Où regarder, en mots simples, et ce qu'on peut voir à l'œil nu cette nuit.
const versOu = z => ['nord', 'nord-est', 'est', 'sud-est', 'sud', 'sud-ouest', 'ouest', 'nord-ouest'][Math.round(z / 45) % 8], haut = a => a > 60 ? 'presque au-dessus de ta tête' : a > 35 ? 'haut dans le ciel' : a > 18 ? 'à mi-hauteur' : 'bas sur l’horizon';
const ASTRES = { Vénus: 'Très brillante, blanche. Elle ne scintille pas.', Jupiter: 'Très brillante, crème. Avec des jumelles, on voit ses lunes.', Mars: 'Orangée.', Saturne: 'Jaune pâle, calme.', Mercure: 'Discrète, toujours près du soleil.' };
const FIGURES = { Orion: 'Trois étoiles bien alignées : c’est sa ceinture.', 'Grand Chien': 'Prolonge la ceinture d’Orion vers la gauche : tu tombes sur Sirius, l’étoile la plus brillante de la nuit.', Gémeaux: 'Deux étoiles jumelles, Castor et Pollux, côte à côte.', Taureau: 'Une étoile orange, Aldébaran, et un petit amas serré, les Pléiades.', Cocher: 'Un grand pentagone avec Capella, très brillante.', 'Grande Ourse': 'Une casserole. Les deux étoiles du bord montrent l’étoile polaire, donc le nord.', Cassiopée: 'Un W ou un M, en face de la Grande Ourse.', Pégase: 'Un grand carré presque vide.', Cygne: 'Une grande croix, qui vole le long de la Voie lactée.', Bouvier: 'Suis la queue de la casserole : tu arrives à Arcturus, orangée.', Lion: 'Un point d’interrogation à l’envers, avec Régulus en bas.', Scorpion: 'Bas au sud l’été, avec Antarès, rouge.' };
function nuit(p = lieu()) {
  const t0 = new Date(); if (t0.getHours() < 12 && A.hor(A.sun(+t0), +t0, p).alt < -6) t0.setDate(t0.getDate() - 1); t0.setHours(15, 0, 0, 0); const pas = 20 * 6e4, S = []; for (let i = 0; i < 54; i++) { const t = +t0 + i * pas; if (A.hor(A.sun(t), t, p).alt < -7) S.push(t); }
  const P = A.planets.map(n => { const v = S.filter(t => A.hor(A.planet(n, t), t, p).alt > 8); if (!v.length) return null; const m = v.reduce((a, t) => A.hor(A.planet(n, t), t, p).alt > A.hor(A.planet(n, a), a, p).alt ? t : a), h = A.hor(A.planet(n, m), m, p); return [n, `De ${heure(v[0])} à ${heure(v.at(-1))}. Au plus haut vers ${heure(m)}, au ${versOu(h.az)}, ${haut(h.alt)}.`]; }).filter(Boolean);
  const t = +new Date(t0).setHours(22, 0, 0, 0), F = A.C.filter(c => FIGURES[c[0]]).map(([n, ...l]) => { const e = [...new Set(l.join(' ').split(' '))].filter(x => A.S[x]).map(x => A.hor(A.star(x), t, p)); const a = e.reduce((q, h) => q + h.alt, 0) / e.length, x = e.reduce((q, h) => q + Math.cos(h.az * Math.PI / 180), 0), y = e.reduce((q, h) => q + Math.sin(h.az * Math.PI / 180), 0); return [n, a, (Math.atan2(y, x) * 180 / Math.PI + 360) % 360]; }).filter(x => x[1] > 20).sort((a, b) => b[1] - a[1]).slice(0, 6); return { P, F };
}
// Planètes, constellations et étoiles filantes, pour la page du ciel.
function blocsCiel(p) {
  const { P, F } = nuit(p), l = (n, d, e) => `<div class="astre"><b>${n}</b><span>${d}</span><span class="petit">${e}</span></div>`; setTimeout(() => { $$('.cv-ciel').forEach(c => c.style.height = '300px'); dessineCiel(300, p); });
  return `<h2>Vers le sud, à 22 h</h2><div class="ciel" style="margin-bottom:34px"><canvas class="cv-ciel"></canvas></div><h2>Planètes cette nuit</h2>${P.map(([n, d]) => l(n, d, ASTRES[n])).join('') || '<p>Aucune planète visible à l’œil nu cette nuit.</p>'}<h2 style="margin-top:34px">À reconnaître vers 22 h</h2>${F.map(([n, a, z]) => l(n, `${maj(versOu(z))}, ${haut(a)}.`, FIGURES[n])).join('')}<h2 style="margin-top:34px">Étoiles filantes</h2><ul class="liste">${ETOILES.map(e => `<li style="padding:12px 0;border-bottom:1px solid var(--trait)"><b>${e[0]}</b> nuit du ${e[2]} au ${e[3]} ${MOIS[e[1]]}</li>`).join('')}</ul><p class="src">Soleil, Lune, étoiles et planètes : calcul fait dans ton téléphone. Dates des étoiles filantes : <a href="https://www.imo.net/resources/calendar/" target="_blank" rel="noopener">International Meteor Organization</a>.</p>`;
}

/* ---------- Explorer ---------- */
let tousNoms = Promise.resolve(); // les autres noms et le monde entier arrivent juste après l'ouverture
const F = { ou: 0, mois: false, tags: new Set(), q: '' };
const TAGS = [['nocturne', 'La nuit'], ['diurne', 'Le jour'], ['migrateur', 'Migrateurs'], ['sedentaire', 'Sédentaires'], ['foret', 'Forêt'], ['montagne', 'Montagne'], ['rocher', 'Rochers et falaises'], ['prairie', 'Prairie'], ['buisson', 'Buissons'], ['douce', 'Rivières et lacs'], ['marais', 'Marais'], ['roseliere', 'Roselières'], ['mer', 'Mer'], ['ville', 'Villes et villages']];
// Jusqu'où regarder : 0 le Pays basque et le Béarn, 1 toute la France, 2 le monde entier.
const duMonde = r => r[12] === 1;
const PORTEE = ['Ici', 'France', 'Monde'], LIEU = () => ['ici', 'en France', 'dans le monde', `dans « ${ZO.Z?.nom} »`][F.ou];
const groupeDe = r => GRP.e[r[0]] ?? GRP.r.get(r[0]) ?? r[10] ?? -1, titreG = k => F.ou && GRP.g[k][4] || GRP.g[k][2];
const fonds = () => F.ou >= 2 ? [...C.e, ...C.m] : C.e, dansPortee = r => F.ou === 3 ? ZO.Z.n.has(r[0]) && groupeDe(r) >= 0 : dedans(r) || !!F.ou && !!vignette(r) && groupeDe(r) >= 0;
const filtre = l => { const m = new Date().getMonth(); return l.filter(r => dansPortee(r) && (!F.mois || (F.ou === 3 && ZO.Z.mois[m + 1] ? ZO.Z.mois[m + 1].has(r[0]) : (r[7] || r[8]) >> m & 1)) && [...F.tags].every(t => etiq(r).includes(t))).sort((a, b) => F.ou ? vues(b) - vues(a) : poids(b) - poids(a)); };
const vues = r => F.ou === 3 ? ZO.Z.n.get(r[0]) || 0 : r[5] * (duMonde(r) ? 1 : F.ou === 2 ? 10 : 1); // les chiffres de France pèsent plus, sinon le monde passe toujours devant
let NZ = 0; const comptez = () => ZO.zones().then(l => { NZ = l.length; const e = $('#nz'); if (e) { e.hidden = !NZ; e.querySelector('b').textContent = NZ; } });
const barrePortee = () => `<div class="portee" id="portee">${PORTEE.map((t, i) => `<button data-p="${i}" aria-pressed="${F.ou === i}">${!i && loin(lieu()) ? 'Pays basque' : t}</button>`).join('')}</div><div class="zos">${ZO.Z && F.ou === 3 ? `<button class="zo" data-zo aria-pressed="true"><span>${ic('<path d="M12 21s7-6 7-11.500a7 7 0 0 0-14 0C5 15 12 21 12 21Z"/><circle cx="12" cy="9.500" r="2.500"/>'.replace(/\.500/g, '.5'))}${esc(ZO.Z.nom)}</span></button>` : '<a class="zo" href="#/carte"><span>Chercher un endroit précis</span></a>'}<a class="zo nz" id="nz" href="#/endroits" ${NZ ? '' : 'hidden'}><span>Mes endroits <b>${NZ}</b></span></a></div>`;
const branchePortee = f => { comptez(); const z = $('[data-zo]'); if (z) { z.onclick = () => { location.hash = '#/carte/zone'; }; appuiLong(z, '[data-zo]', () => demande(OUT, ZO.Z.nom, async () => { await ZO.oublie(ZO.Z.nom); F.ou = 0; B.mets('reglages', 0, 'portee'); route(); })); } brancheP(f); };
const brancheP = f => $('#portee').onclick = async e => { const b = e.target.closest('button'); if (!b) return; F.ou = +b.dataset.p; B.mets('reglages', F.ou, 'portee'); $$('#portee button').forEach(x => x.setAttribute('aria-pressed', x === b)); { const z = $('[data-zo]'); if (z) z.outerHTML = '<a class="zo" href="#/carte"><span>Chercher un endroit précis</span></a>'; } if (F.ou === 2 && !C.m.pret) { mot('J’ouvre le monde entier…'); try { await chargeMonde(OUT); } catch { mot('Il faut du réseau la première fois.'); } } f(); };
const an = r => { const M = r[7] || r[8], m = new Date().getMonth(); return `<span class="an" aria-label="Vu en ${MOIS.filter((_, i) => M >> i & 1).join(', ')}">${MOIS.map((_, i) => `<i class="${M >> i & 1 ? 'o' : ''}${i === m ? ' m' : ''}"></i>`).join('')}</span>`; };
const item = r => `<li><a href="#/e/${r[0]}">${img(r, 'small')}<span><b>${esc(nom(r))}</b><span class="latin">${esc(r[1])}</span>${r[7] || r[8] ? an(r) : ''}<span class="petit">${combien(r)}</span></span></a></li>`;
const poids = r => r[6] || (GRP.v[r[0]] || 0) / 1e4; // d'abord le département, puis les voisins
const combien = r => F.ou === 3 && ZO.Z.n.has(r[0]) ? `${nf(ZO.Z.n.get(r[0]))} observation${ZO.Z.n.get(r[0]) > 1 ? 's' : ''} dans cette zone` : r[6] ? `${nf(r[6])} observation${r[6] > 1 ? 's' : ''} ici` : GRP.v[r[0]] ? 'Vu à moins de 30 km du département' : dedans(r) ? 'Lieux tenus secrets, pour le protéger' : duMonde(r) ? 'Ailleurs dans le monde' : 'En France, pas noté ici';
function listeLongue(el, l, n = 60) { let k = 0; const suite = () => { el.insertAdjacentHTML('beforeend', l.slice(k, k + n).map(item).join('')); k += n; const b = el.nextElementSibling; if (b?.dataset.suite) b.hidden = k >= l.length; }; el.innerHTML = ''; suite(); const b = el.nextElementSibling; if (b?.dataset.suite) b.onclick = suite; }
const barreFiltres = (tags = true) => `<div class="puces" id="filtres"><button data-m aria-pressed="${F.mois}">En ${MOIS[new Date().getMonth()]}</button>${tags ? TAGS.map(([k, t]) => `<button data-t="${k}" aria-pressed="${F.tags.has(k)}">${t}</button>`).join('') : ''}</div>`;
const branche = f => $('#filtres').onclick = async e => { const b = e.target.closest('button'); if (!b) return; if ('m' in b.dataset) { F.mois = !F.mois; if (F.mois && F.ou === 3) { b.setAttribute('aria-pressed', true); mot('Je regarde ce mois-ci dans cette zone…'); await ZO.ceMois(OUT).catch(() => { }); } } else F.tags.has(b.dataset.t) ? F.tags.delete(b.dataset.t) : F.tags.add(b.dataset.t); $$('#filtres button').forEach(b => b.setAttribute('aria-pressed', 'm' in b.dataset ? F.mois : F.tags.has(b.dataset.t))); f(); };
// Recherche tolérante : accents, ordre des mots, petites fautes.
const dist = (a, b) => { if (Math.abs(a.length - b.length) > 2) return 9; let p = Array.from({ length: b.length + 1 }, (_, i) => i); for (let i = 1; i <= a.length; i++) { const c = [i]; for (let j = 1; j <= b.length; j++) c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] !== b[j - 1])); p = c; } return p[b.length]; };
// Ce qu'on garde d'une espèce dans une observation. Pour une espèce d'ailleurs, on garde aussi son groupe et sa photo.
const espece = r => ({ i: r[0], l: r[1], f: r[2], ...(duMonde(r) ? { g: r[3], a: r[4], p: r[9] } : {}) });
const PETITS = new Set(['a', 'au', 'aux', 'd', 'de', 'des', 'du', 'en', 'et', 'l', 'la', 'le', 'les', 'un', 'une']);
const debut = (t, w) => { for (let k = t.indexOf(w); k >= 0; k = t.indexOf(w, k + 1)) if (!k || /[^a-z]/.test(t[k - 1])) return true; return false; };
let NOMS = {}, MOTS = {}, index; function trouve(q) {
  const T = [...C.e, ...C.m]; index ||= T.map(r => { const a = NOMS[r[0]]; return [plat((r[2] || '') + ' ' + r[1]), a ? plat(a) : '', plat([...r[4].map(x => C.a[x] ? (C.a[x][2] || '') + ' ' + (MOTS[C.a[x][1]] || '') : ''), MOTS[r[1].split(' ')[0]] || '', MOTS[r[1]] || ''].join(' '))]; });
  const m = plat(q).replace(/['’-]/g, ' ').split(/\s+/).filter(w => w && !PETITS.has(w)).map(w => w.length > 4 ? w.replace(/[sx]$/, '') : w); if (!m.length) return [];
  // Un mot de tous les jours (« chouette ») désigne une famille. Les espèces qui portent juste ce mot dans leur nom (« salade de chouette ») passent à part.
  let o = [], vrai = false; T.forEach((r, i) => { const t = index[i]; let s = 0, fam = true; for (const w of m) { let b = 0; const f = debut(t[2], w); for (let j = 0; j < 3; j++) { const k = t[j].indexOf(w); if (k < 0) continue; const deb = debut(t[j], w); if (j === 2 && !deb) continue; b = (j === 2 ? 2 : j ? 4 : 6) + (deb ? 2 : 0) + (!j && !k ? 1 : 0); break; } if (!b) return; fam &&= f; s += b; } if (fam) vrai = true; o.push([s / m.length * 1.5 + Math.log10(1 + r[5]) + (vignette(r) ? 1 : 0), r, fam || t[0].startsWith(m[0])]); });
  if (!o.length) T.forEach((r, i) => { const T = (index[i][0] + ' ' + index[i][1].replaceAll('|', ' ')).split(' '); let s = 0; for (const w of m) { const d = Math.min(...T.map(t => dist(w, t))); if (d > (w.length > 5 ? 2 : 1)) return; s -= d; } o.push([s * 3 + Math.log10(1 + r[5]), r, true]); });
  o.sort((a, b) => dedans(b[1]) - dedans(a[1]) || b[0] - a[0]); const l = o.filter(x => !vrai || x[2]).map(x => x[1]); l.autres = vrai ? o.filter(x => !x[2]).map(x => x[1]) : []; return l;
}
const COUV = { Aves: 'Alcedo atthis', Mammalia: 'Vulpes vulpes', Insecta: 'Papilio machaon', Plantae: 'Fagus sylvatica', Fungi: 'Amanita muscaria', Reptilia: 'Lacerta bilineata', Amphibia: 'Hyla meridionalis' };
async function explorer(quoi) {
  if (quoi === 'zone' && ZO.Z) { if (!C.m.pret) await tousNoms; F.ou = 3; F.q = ''; history.replaceState(null, '', '#/explorer'); }
  vue.innerHTML = `<div class="w"><div class="cherche"><label for="q" hidden>Chercher</label><input id="q" type="search" autocomplete="off" placeholder="Un nom, même mal écrit" value="${esc(F.q)}">${barrePortee()}${barreFiltres()}</div><div id="res"></div></div>`; tousNoms.then(() => F.q && $('#res') && rend());
  const res = $('#res'); let mond;
  const rend = () => {
    if (F.q.trim().length > 1) {
      const T = trouve(F.q), dans = r => F.ou === 2 || dansPortee(r) || !F.ou && dedans(r), l = T.filter(dans), hors = T.filter(r => !dans(r)), n = x => `${nf(x)} espèce${x > 1 ? 's' : ''}`, lieu = LIEU();
      res.innerHTML = `<p class="petit">${l.length ? `${n(l.length)} ${lieu}` : hors.length ? `Pas notée ${lieu}. Mais je la connais ailleurs :` : 'Rien sous ce nom dans l’appli.'}</p><ul class="liste" id="l"></ul><button class="btn l" data-suite="1" style="margin:16px 0">En voir plus</button>${l.length && hors.length ? `<button class="btn l" id="ail" style="margin-top:6px">Voir aussi ${n(hors.length)} ailleurs</button>` : ''}${T.autres?.filter(dans).length ? `<section><h2>Portent aussi ce mot dans leur nom</h2><ul class="liste">${T.autres.filter(dans).slice(0, 12).map(item).join('')}</ul></section>` : ''}<section><h2>Toujours pas trouvé ?</h2><div id="monde"><button class="btn p" id="bm">Chercher « ${esc(F.q)} » sur toute la planète</button></div></section>`; listeLongue($('#l'), l.length ? l : hors, 30);
      const ail = $('#ail'); if (ail) ail.onclick = () => { ail.outerHTML = `<h2 style="margin-top:22px">Ailleurs</h2><ul class="liste">${hors.slice(0, 60).map(item).join('')}</ul>`; };
      $('#bm').onclick = async () => { $('#monde').innerHTML = '<p class="petit">Recherche…</p>'; try { const w = await Mo.chercher(F.q); $('#monde').innerHTML = `<ul class="liste">${w.map(t => `<li><a href="#/e/${t.i}">${t.p?.license_code ? `<img loading="lazy" src="${esc(t.p.square_url || t.p.url)}" alt="">` : '<span class="vide"></span>'}<span><b>${esc(maj(t.f || t.l))}</b><span class="latin">${esc(t.l)}</span></span></a></li>`).join('') || '<p>Rien trouvé.</p>'}</ul>`; } catch { $('#monde').innerHTML = '<p>Il faut du réseau pour chercher dans le monde entier.</p>'; } };
      return;
    }
    if (F.tags.size) { const l = filtre(fonds()); res.innerHTML = `<p class="petit">${nf(l.length)} espèces. Ces tris utilisent les bases de mesures : surtout des oiseaux, des mammifères, des reptiles et des amphibiens.</p><ul class="liste" id="l"></ul><button class="btn l" data-suite="1" style="margin:16px 0">En voir plus</button>`; listeLongue($('#l'), l); return; }
    res.innerHTML = `<div class="groupes" style="margin-top:14px">${GR.map(([g, t]) => { const l = filtre(fonds().filter(r => C.g[r[3]] === g)); if (!l.length) return ''; const c = l.find(r => r[1] === COUV[g] && vignette(r)) || l.find(r => vignette(r)); return `<a href="#/groupe/${g}">${c ? `<img loading="lazy" crossorigin="anonymous" src="${vignette(c)}" alt="">` : ''}<span>${t}<small>${nf(l.length)} espèce${l.length > 1 ? 's' : ''}</small></span></a>`; }).join('')}<a href="#/traces" class="large"><img loading="lazy" crossorigin="anonymous" src="https://inaturalist-open-data.s3.amazonaws.com/photos/285839124/large.jpeg" alt=""><span>Traces et indices<small>Empreintes, plumes, nids</small></span></a></div><a class="rl" href="#/proteges" style="margin-top:18px"><b>Espèces protégées</b><span>Celles de ton territoire</span></a><p class="src">${['Espèces confirmées dans les Pyrénées-Atlantiques, ou à moins de 30 km', 'Espèces confirmées en France métropolitaine et illustrées', 'Espèces de France, plus une sélection du monde entier : celles qui ont une photo et de quoi remplir leur fiche', `Espèces notées dans « ${esc(ZO.Z?.nom || '')} », d’après GBIF, qui réunit iNaturalist, les atlas et les muséums`][F.ou]}, sur iNaturalist, au ${new Date(C.maj).toLocaleDateString('fr-FR')}.</p>`;
  };
  let t; $('#q').oninput = e => { F.q = e.target.value; clearTimeout(t); t = setTimeout(rend, 180); }; branche(rend); branchePortee(rend); rend();
}
// Une page par section simple : « Rapaces nocturnes », « Petits oiseaux des jardins »…
async function section(cle) {
  const k = GRP.g.findIndex(x => x[1] === cle); if (k < 0) return explorer(); const g = GRP.g[k][0], t = titreG(k);
  vue.innerHTML = `<div class="w tete"><div class="fil"><a href="#/explorer">Explorer</a> › <a href="#/groupe/${g}">${nomG(g)}</a></div><h1 id="s-t">${esc(t)}</h1>${barrePortee()}${barreFiltres(['Aves', 'Mammalia'].includes(g))}<p class="petit" id="nb"></p><ul class="liste" id="l"></ul><button class="btn l" data-suite="1" style="margin:16px 0">En voir plus</button></div>`;
  const rend = () => { const l = filtre(fonds().filter(r => groupeDe(r) === k)); $('#s-t').textContent = titreG(k); $('#nb').textContent = `${nf(l.length)} espèce${l.length > 1 ? 's' : ''}, les plus vues d’abord.`; listeLongue($('#l'), l); }; branche(rend); branchePortee(rend); rend();
}
const carteS = ([, c, t, l]) => `<a href="#/section/${c}"><span class="im3">${l.filter(r => vignette(r)).slice(0, 3).map(r => `<img loading="lazy" crossorigin="anonymous" src="${vignette(r)}" alt="">`).join('')}</span><b>${esc(t)}</b><small>${nf(l.length)} espèce${l.length > 1 ? 's' : ''}</small></a>`;
async function groupe(id) {
  const par = {}; if (GR.some(x => x[0] === id)) for (const r of fonds()) if (C.g[r[3]] === id && dansPortee(r)) (par[groupeDe(r)] ||= []).push(r);
  const secs = GRP.g.map((x, k) => [x[0], x[1], titreG(k), (par[k] || []).sort((a, b) => F.ou ? vues(b) - vues(a) : poids(b) - poids(a)), x[3]]).filter(x => x[0] === id && x[3].length); if (secs.length === 1) return section(secs[0][1]);
  if (secs.length) { vue.innerHTML = `<div class="w tete"><div class="fil"><a href="#/explorer">Explorer</a></div><h1>${esc(nomG(id))}</h1><p>${nf(secs.reduce((a, x) => a + x[3].length, 0))} espèces ${['dans les Pyrénées-Atlantiques et juste à côté', 'en France', 'de France et du monde', LIEU()][F.ou]}.</p>${barrePortee()}${GRP.o.map(ch => { const l = secs.filter(x => x[4] === ch); return l.length ? `${ch ? `<h2 class="chp">${esc(ch)}</h2>` : ''}<div class="secs">${l.map(carteS).join('')}</div>` : ''; }).join('')}</div>`; branchePortee(() => groupe(id)); return; }
  const tax = +id, base = tax ? fonds().filter(r => r[4].includes(tax)) : fonds().filter(r => C.g[r[3]] === id), titre = tax ? nomA(tax) : nomG(id), x = C.a[tax];
  const haut = tax && base[0] ? base[0][4].slice(0, base[0][4].indexOf(tax)) : [], g = base[0] && C.g[base[0][3]];
  vue.innerHTML = `<div class="w tete"><div class="fil"><a href="#/explorer">Explorer</a>${tax ? `› <a href="#/groupe/${g}">${nomG(g)}</a>` : ''}${haut.filter(a => C.a[a]?.[0] === 'o').map(a => `› <a href="#/groupe/${a}">${esc(nomA(a))}</a>`).join('')}</div><h1>${esc(titre)}</h1>${x ? `<p class="latin">${esc(x[1])}, ${RANG[x[0]]}</p>` : ''}${barreFiltres(['Aves', 'Mammalia', 'Reptilia', 'Amphibia'].includes(g || id))}<div class="sous" id="sous"></div><p class="petit" id="nb"></p><ul class="liste" id="l"></ul><button class="btn l" data-suite="1" style="margin:16px 0">En voir plus</button></div>`;
  const rend = () => {
    const l = filtre(base), n = {}; const niv = tax ? { p: 'co', c: 'o', o: 'f', f: '' }[x[0]] : 'Animalia Chromista Protozoa Mollusca Fungi'.includes(id) ? 'c' : 'o';
    for (const r of l) { const a = r[4].find(a => a !== tax && niv.includes(C.a[a]?.[0])); if (a) n[a] = (n[a] || 0) + 1; }
    const s = Object.entries(n).sort((a, b) => b[1] - a[1]); $('#sous').innerHTML = s.length > 1 ? s.slice(0, 40).map(([a, k]) => `<a href="#/groupe/${a}">${esc(nomA(a))} <small>${k}</small></a>`).join('') : '';
    const nfr = F.ou ? 0 : base.filter(r => r[5]).length; $('#nb').textContent = `${nf(l.length)} espèce${l.length > 1 ? 's' : ''}, les plus vues d'abord.${nfr > l.length ? ` Il y en a ${nf(nfr)} dans toute la France.` : ''}`; listeLongue($('#l'), l);
  }; branche(rend); rend();
}

/* ---------- Fiche ---------- */
const UICN = { LC: 'Préoccupation mineure', NT: 'Quasi menacée', VU: 'Vulnérable', EN: 'En danger', CR: 'En danger critique', EW: 'Éteinte à l’état sauvage', EX: 'Éteinte', DD: 'Données insuffisantes', NE: 'Non évaluée' }, UC = { LEAST_CONCERN: 'LC' };
const LOTS = {}; const lot = n => LOTS[n] ||= fetch(`donnees/textes/${n}.json`).then(r => r.ok ? r.json() : {}).catch(() => { delete LOTS[n]; return {}; });
async function texteLocal(r) {
  const mo = duMonde(r), t = (await lot(mo ? 'm' + r[0] % 256 : r[0] % 128))[r[0]]; if (t?.me) ME.e[r[1]] ||= t.me; if (!t) return null; const mk = (t, de) => ({ titre: t.t, url: t.u, rev: t.d, licence: 'CC BY-SA 4.0', intro: t.intro, p: t.p, v: de ? null : t.v, de });
  if (!t.g) return t.t ? mk(t) : null; const g = (await lot((mo ? 'mg' : 'g') + [...t.g].reduce((a, c) => a + c.charCodeAt(0), 0) % 32))[t.g]; return g ? mk(g, [t.r === 'genus' ? 'genre' : 'famille', t.g]) : null;
}
// Ce que le téléphone sait déjà : nom, texte, chiffres, mois, portrait. S'affiche tout de suite.
async function local(r) { const t = await texteLocal(r), p = r[9]; return { i: r[0], l: r[1], f: r[2] || null, g: C.g[r[3]], lignee: r[4].filter(a => C.a[a]).map(a => ({ i: a, r: { p: 'phylum', c: 'class', o: 'order', f: 'family' }[C.a[a][0]], l: C.a[a][1], f: C.a[a][2] })), statuts: [], photos: p ? [{ i: p[0], e: p[1], u: 1, c: 'portrait', q: p[2], k: C.k[p[3]], o: null }] : [], texte: t, sons: null, gbif: null, maj: C.maj, partiel: true, manque: [] }; }
async function chargeFiche(id, suivi) {
  const r = parId.get(id), t = r && await texteLocal(r), fini = f => { if (t && (!f.texte || f.texte.intro.length < t.intro.length || t.v)) f.texte = t; f.manque = (f.manque || []).filter(k => k !== 'texte' && k !== 'chaine'); delete f.chaine; return f; };
  const g = await B.lis('fiches', id); if (g && (!g.manque?.length || !navigator.onLine)) return fini(g);
  if (PRETES.has(id)) { try { const f = fini(await (await fetch(`donnees/fiches/${id}.json`)).json()); B.mets('fiches', f); return f; } catch { } }
  if (g) return fini(g); const f = fini(await Mo.fiche(id, { suivi, sansTexte: !!t })); if (f.photos) B.mets('fiches', f); return f;
}
const court = (t, n) => t.length <= n ? t : t.slice(0, t.lastIndexOf(' ', n)).replace(/[ ,;:(]+$/, '') + '…';
const phrases = (t, n) => { const l = (t || '').replace(/\s*\n+\s*/g, ' ').match(/.+?(?:(?<![A-Z(]|\bcf|\benv|\bvar|\bsubsp|\bspp?|\bfl|\bL)[.!?](?=\s+[A-ZÀ-Ý«])|$)/g) || []; return l.slice(0, n).join('').trim(); };
// Mode simple : une ou deux phrases, le reste derrière « Lire la suite », en petits paragraphes.
const leger = x => {
  const P = x.split('\n').filter(l => l && !l.startsWith('== ')).join('\n'), T = []; for (let r = P, i = 0; r && i < 14; i++) { const p = phrases(r, 1); if (!p) break; T.push(p); r = r.replace(/\s*\n+\s*/g, ' ').trim().slice(p.length).trim(); }
  const l = T.map(p => p.replace(/\s*\((?:1[89]|20)\d\d\)/g, '')), n = l[0]?.length < 110 && l[1] ? 2 : 1, R = l.slice(n, 9), G = []; for (const p of R) G.length && G.at(-1).length + p.length < 190 ? G[G.length - 1] += ' ' + p : G.push(p);
  return `<p>${esc(l.slice(0, n).join(' '))}</p>${G.length ? `<details class="suite2"><summary>Lire la suite</summary>${G.map(p => `<p>${esc(p)}</p>`).join('')}</details>` : ''}`;
};
const paras = t => (t || '').split(/\n+/).filter(Boolean).map(p => /^=/.test(p) ? `<h3>${esc(p.replace(/=/g, '').trim())}</h3>` : `<p>${esc(p)}</p>`).join('');
const TITRES = { reconnaitre: 'Le reconnaître', confusions: 'Ne pas confondre', voix: 'Sa voix', vie: 'Sa vie', nourriture: 'Ce qu’il mange', petits: 'Naître et grandir', habitat: 'Où il vit', menaces: 'Menaces et protection', danger: 'Prudence' };
const lienObs = (o, t, i) => /^http/.test(o || '') ? `<a href="${esc(o)}" target="_blank" rel="noopener">${t}</a>` : o ? `<a href="https://www.inaturalist.org/observations/${o}" target="_blank" rel="noopener">${t}</a>` : `<a href="https://www.inaturalist.org/photos/${i}" target="_blank" rel="noopener">Voir la source</a>`;
async function fiche(ids, vivante) {
  const id = +ids; let r = parId.get(id); if (OTE.has(id)) return explorer(); if (!r) { await chargeMonde(OUT).catch(() => { }); r = parId.get(id); if (!vivante()) return; } if (r && !r[9] && duMonde(r)) portrait(r, OUT).then(ok => { if (ok && vivante() && fEnCours?.i === id) { const y = scrollY; rendFiche(fEnCours, r); scrollTo(0, y); } });
  if (r) { const f = await local(r); if (!vivante()) return; rendFiche(f, r); scrollTo(0, 0); }
  else vue.innerHTML = `<div class="heros"><a class="retour" href="#/explorer" aria-label="Retour">${RET}</a></div><div class="w nom"><h1>Recherche…</h1><p class="petit" id="etat">Je lis les bases scientifiques…</p></div>`;
  let f; try { f = await chargeFiche(id, f => { const e = $('#etat'); if (e && vivante()) e.textContent = 'Reçu : ' + ['photos', 'sons', 'gbif'].filter(k => f[k]).map(k => ({ gbif: 'cartes et statut' }[k] || k)).join(', ') + '…'; }); } catch (e) { if (!r) throw e; const z = $('#etat'); if (z) z.textContent = navigator.onLine ? 'La galerie et les sons ne répondent pas. Réessaie plus tard.' : 'Sans réseau : la galerie et les sons ne sont pas encore gardés.'; return; }
  if (!vivante()) return; const y = scrollY; rendFiche(f, r); scrollTo(0, y);
}
let fEnCours;
// Douze photos au plus, les plus différentes possible : une de chaque sorte d'abord.
const douze = (l, h) => { const o = h ? [h] : [], par = {}; for (const p of l) if (p !== h) (par[p.c + (p.s || '')] ||= []).push(p); const F = Object.values(par); while (o.length < 12 && F.some(x => x.length)) for (const x of F) if (x.length && o.length < 12) o.push(x.shift()); return o; };
function rendFiche(f, r) {
  if (f.lignee.some(a => a.l === 'Strigiformes')) for (const p of f.photos || []) if (p.c === 'crotte') p.c = 'pelote ou fiente';
  fEnCours = f; const sci = REG.niveau === 'sci', m0 = ME.e[f.l] || {}, tv = f.texte?.v || [], racine = v => v[0].split(/[ ,]/)[0], me = { ...m0, v: m0.v || tv.length ? [...(m0.v || []), ...tv.filter(v => !(m0.v || []).some(w => racine(w) === racine(v))).map(v => [...v, 'wk'])] : null }, sure = PRETES.has(f.i) || !['Aves', 'Mammalia', 'Reptilia', 'Amphibia'].includes(f.g), ph0 = (sure ? f.photos || [] : r?.[9] ? [{ i: r[9][0], e: r[9][1], u: 1, c: 'portrait', q: r[9][2], k: C.k[r[9][3]], o: null }] : []).filter(p => (!INDICE.has(p.c) || INDICES.has(p.i)) && !retirees.has(p.i)), h = ph0.find(p => p.c === 'portrait') || ph0[0], ph = douze(ph0, h), t = f.texte, m = new Date().getMonth(), NOM = maj(f.f || f.l), animal = ['animal', 'insecte'].includes(Mo.type(f.g));
  const u = f.gbif?.uicn || null, S = tousSons(f), src = new Set((me.v || []).map(v => v[2]).filter(k => k !== 'wk')); if (me.r) src.add('elt');
  const partie = k => { const x = t?.p[k]; if (!x) return ''; return `<section><h2>${animal ? TITRES[k] : { reconnaitre: 'La reconnaître', nourriture: 'Se nourrir', petits: 'Fleurir et se reproduire', habitat: 'Où elle pousse', vie: 'Sa vie', voix: '' }[k] || TITRES[k]}</h2>${k === 'nourriture' && me.r ? regime(me.r) : ''}${sci ? paras(x) : leger(x)}</section>`; };
  const regime = l => `<div class="reg">${l.map(([n, p]) => `<div style="--p:${p}%"><b>${n}</b><b>${p} %</b><span></span></div>`).join('')}</div>`;
  const ordre = ['reconnaitre', 'confusions', 'vie', 'nourriture', 'petits', 'habitat', 'menaces', 'danger'];
  const hist = (o, titre) => { const mx = Math.max(1, ...o.m); return `<h3>${titre}</h3><p class="petit">${nf(o.n)} observations</p><div class="hist">${o.m.map((n, i) => `<div class="${i === m ? 'm' : ''}" title="${MOIS[i]} : ${nf(n)}"><span style="height:${Math.round(n / mx * 104)}px"></span>${COURT[i]}</div>`).join('')}</div>`; };
  const TRV = TRACES[f.i] || [], dejaT = new Set(TRV.map(p => p[1])), indices = ph.filter(p => !dejaT.has(p.i) && ['plume', 'empreinte', 'crotte', 'pelote ou fiente', 'œuf', 'mue', 'construction'].includes(p.c));
  vue.innerHTML = `<article class="entre"><div class="heros">${h ? `<button class="im" data-ph="${ph.indexOf(h)}" aria-label="Voir les ${ph.length} photos"><img id="grand" crossorigin="anonymous" src="${Mo.url(h, 'large')}" alt="${esc(NOM)}"></button>` : ''}<a class="retour" href="#/explorer" aria-label="Retour">${RET}</a>${h ? `<div class="bas"><span class="credit">${esc(h.q)}, ${LIC[h.k]}</span><b>${ph.length} photo${ph.length > 1 ? 's' : ''}</b></div>` : ''}</div>
  <div class="w"><div class="nom"><h1>${esc(NOM)}</h1><span class="latin">${esc(f.l)}</span></div>
  <div class="etat">${u ? `<span><b class="uicn ${u}">${u}</b>${UICN[u] || u} dans le monde</span>` : '<span class="inconnu">Statut mondial : inconnu</span>'}${f.x ? '<span>Espèce disparue</span>' : ''}${me.t?.includes('nocturne') ? '<span>Actif la nuit</span>' : ''}${me.t?.includes('migrateur') ? '<span>Migrateur</span>' : ''}</div>
  ${r ? `<dl class="compte"><div><dt>Dans les Pyrénées-Atlantiques</dt><dd>${r[6] ? nf(r[6]) : GRP.v[r[0]] || !dedans(r) ? 0 : 'lieux secrets'}</dd></div><div><dt>${duMonde(r) ? 'Dans le monde' : 'En France'}</dt><dd>${nf(r[5])}</dd></div><div><dt>Par toi</dt><dd id="c-toi">0</dd></div></dl><p class="petit">Nombre d'observations sur iNaturalist${GRP.v[r[0]] ? `. Vu ${nf(GRP.v[r[0]])} fois à moins de 30 km du département` : r[6] || !dedans(r) ? '' : '. Ici, les lieux sont cachés pour protéger l’espèce'}.</p>` : ''}
  <div class="rang" style="margin-top:4px"><button class="btn p" data-n0="vu">Je l'ai vu</button>${animal ? '<button class="btn p" data-n0="entendu">Je l’ai entendu</button>' : ''}</div>
  ${f.partiel ? '<p class="petit charge" id="etat">Je complète la galerie, les sons et les cartes…</p>' : ''}
  ${t?.de ? `<p class="petit">Pas encore d'article en français sur cette espèce. Voici ce qu'on sait de son ${t.de[0]}, <i>${esc(t.de[1])}</i>.</p>` : ''}
  <p style="font-size:20px">${t ? esc(phrases(t.intro, sci ? 99 : 2)) : '<span class="inconnu">Aucun texte en français trouvé, ni sur l’espèce, ni sur son genre, ni sur sa famille.</span>'}</p>
  <div class="choix" role="group" aria-label="Niveau de lecture"><button data-n="simple" aria-pressed="${!sci}">Simple</button><button data-n="sci" aria-pressed="${sci}">Scientifique</button></div>
  ${animal && (f.sons?.liste || S.length || LOIN[f.i]) ? `<section><h2>L'écouter</h2>${S.length ? `<div class="sons">${S.slice(0, sci ? 12 : 3).map(son).join('')}</div>${sci ? '' : S.length > 3 ? `<p class="petit" style="margin-top:8px">${S.length - 3} autres sons en mode scientifique.</p>` : ''}` : ailleurs(f.i) || '<p class="inconnu">Aucun son libre et sûr trouvé pour cette espèce.</p>'}</section>` : ''}
  <section><h2>En chiffres</h2>${me.v ? `<dl class="chiffres">${(sci ? me.v : me.v.slice(0, 6)).map(v => `<div><dt>${v[0]}</dt><dd>${v[1]}</dd></div>`).join('')}</dl>` : '<p class="inconnu">Mesures inconnues dans les bases consultées. Regarde aussi la description plus bas.</p>'}</section>
  ${ph.length > 1 ? `<section><h2>En images</h2><div class="gal">${ph.map((p, i) => [p, i]).filter(([p]) => p !== h).slice(0, 11).map(([p, i]) => `<button data-ph="${i}"><img loading="lazy" crossorigin="anonymous" src="${Mo.url(p, 'small')}" alt="${esc(p.c)}"><span>${maj(p.c === 'portrait' && p.s ? p.s : p.c)}</span></button>`).join('')}</div></section>` : ''}
  ${sure || f.partiel ? '' : '<p class="petit">Les autres photos de cette espèce ne sont pas encore contrôlées une par une. Je ne te les montre pas tant que ce n’est pas fait.</p>'}
  ${TRV.length + indices.length ? `<section><h2>Ses indices</h2><p>${animal ? 'Ce qu’il laisse derrière lui' : 'Ce qu’on trouve de lui'}, photographié sur le terrain.</p><div class="bande">${TRV.filter((p, i) => TRV.slice(0, i).filter(q => q[0] === p[0]).length < 2).slice(0, 14).map(p => `<a class="carte" href="#/traces/${p[0]}.${f.i}"><img loading="lazy" crossorigin="anonymous" src="https://inaturalist-open-data.s3.amazonaws.com/photos/${p[1]}/medium.${p[2]}" alt=""><b>${CAT[p[0]][0]}</b></a>`).join('')}${indices.map(p => `<button class="carte" data-ph="${ph.indexOf(p)}"><img loading="lazy" crossorigin="anonymous" src="${Mo.url(p, 'medium')}" alt=""><b>${maj(p.c)}</b></button>`).join('')}</div></section>` : f.g === 'Mammalia' ? '<section><h2>Ses indices</h2><p class="inconnu">Aucune photo libre et sûre de ses traces pour l’instant.</p></section>' : ''}
  ${me.r && !t?.p.nourriture ? `<section><h2>Ce qu'il mange</h2>${regime(me.r)}</section>` : ''}
  ${(() => { const im = ph.filter(p => p !== h && !INDICE.has(p.c)).slice(-3); let j = 0, n = 0; return ordre.map(k => { const s = partie(k); if (!s) return ''; const p = n++ % 2 === 0 ? im[j++] : null; return s + (p ? `<button class="large2" data-ph="${ph.indexOf(p)}"><img loading="lazy" crossorigin="anonymous" src="${Mo.url(p, 'medium')}" alt="${esc(NOM)}"></button>` : ''); }).join(''); })()}
  <section id="proches"></section>
  <section id="ouvu"></section>
  <section><h2>Au fil de l’année</h2>${f.gbif ? `${f.gbif.fr.n ? hist(f.gbif.fr, 'En France') : '<p>Aucune observation en France dans GBIF.</p>'}<div style="height:20px"></div><div id="cm"></div>${sci ? '<div style="height:20px"></div>' + hist(f.gbif.monde, 'Dans le monde') : ''}<p class="petit" style="margin-top:10px">La carte et les barres montrent où et quand des gens l’ont noté. Une tache foncée veut aussi dire beaucoup d’observateurs, et un mois pâle, peu de sorties. Ce n’est pas un comptage des animaux.</p>` : `${f.partiel ? '' : '<p class="inconnu">Observations inconnues.</p>'}${r ? `<h3>Dans les Pyrénées-Atlantiques</h3>${r[7] ? moisLigne(r[7]) : '<p>Pas encore noté ici.</p>'}<h3 style="margin-top:16px">En France</h3>${moisLigne(r[8] || r[7])}` : ''}`}</section>
  ${f.chaine?.mange || f.chaine?.mangePar ? `<section><h2>Sa place dans la chaîne</h2>${[['mange', 'Il mange'], ['mangePar', 'Il est mangé par']].map(([k, l]) => f.chaine[k]?.length ? `<h3>${l}</h3><div class="sous">${f.chaine[k].slice(0, sci ? 25 : 8).map(x => { const s = C.e.find(r => r[1] === x); return s ? `<a href="#/e/${s[0]}">${esc(nom(s))}</a>` : sci ? `<a class="latin">${esc(x)}</a>` : ''; }).join('')}</div>` : '').join('')}</section>` : ''}
  ${sci ? `<section><h2>Sa place dans le vivant</h2><ul class="liste">${f.lignee.map(a => `<li style="padding:8px 0;border-bottom:1px solid var(--trait)"><b>${esc(maj(a.f || a.l))}</b><span class="latin">${esc(a.l)}</span></li>`).join('')}</ul></section>` : ''}
  <div class="rang"><button class="btn" id="garde">Garder sans réseau</button><button class="btn" id="part">Partager</button></div>
  <p class="src"><b>Sources.</b> ${t ? `Texte${t.v ? ' et certains chiffres' : ''} : <a href="${esc(t.url)}" target="_blank" rel="noopener">Wikipédia, « ${esc(t.titre)} »</a>, ${t.licence}, extraits${t.rev && isNaN(t.rev) ? ' de la version du ' + new Date(t.rev).toLocaleDateString('fr-FR') : ''}. ` : ''}Photos, sons et noms : <a href="https://www.inaturalist.org/taxa/${f.i}" target="_blank" rel="noopener">iNaturalist</a>. ${f.gbif ? `Observations : <a href="https://www.gbif.org/species/${f.gbif.k}" target="_blank" rel="noopener">GBIF</a>. ` : ''}${u ? `Statut : Liste rouge mondiale de l'UICN, via GBIF. ` : ''}${[...src].map(s => `Mesures : <a href="${ME.s[s][1]}" target="_blank" rel="noopener">${ME.s[s][0]}</a>.`).join(' ')} ${f.chaine?.mange ? 'Chaîne alimentaire : <a href="https://www.globalbioticinteractions.org/" target="_blank" rel="noopener">GloBI</a>. ' : ''}Fiche du ${new Date(f.maj).toLocaleDateString('fr-FR')}.</p></div></article>`;
  protection(f.i).then(p => { const e = $('.compte'); if (p && e && !$('.prot')) e.insertAdjacentHTML('beforebegin', `<p class="prot"><b>Espèce protégée dans ${p[0]}.</b> <a href="${p[2]}" target="_blank" rel="noopener">${maj(p[1])}</a>.</p>`); }).catch(() => { });
  B.tout('obs').then(l => { const e = $('#c-toi'); if (e) e.textContent = l.filter(o => o.e?.i === f.i).length; });
  const g = $('#grand'); if (g) { const c = () => couleur(g); g.complete ? c() : g.onload = c; }
  $$('[data-ph]').forEach(b => b.onclick = () => visionneuse(ph, +b.dataset.ph, f)); $$('[data-n]').forEach(b => b.onclick = () => { regle('niveau', b.dataset.n); const y = scrollY; rendFiche(f, r); scrollTo(0, y); });
  $$('.son').forEach((e, i) => brancheSon(e, S[i]));
  const cm = $('#cm'), vu = (e, f) => { if (!e) return; const io = new IntersectionObserver(l => { if (l.some(x => x.isIntersecting)) { io.disconnect(); f(); } }, { rootMargin: '250px' }); io.observe(e); };
  vu(cm, () => carteMois(cm, async s => { if (f.douze) return f.douze; const M = await Mo.douze(f.gbif.k, s); f.douze = M; B.mets('fiches', f); return M; }, { calme: !!REG.calme || matchMedia('(prefers-reduced-motion:reduce)').matches }).catch(e => { console.error(e); if (cm.isConnected) cm.innerHTML = '<p>Il faut du réseau pour la carte des mois.</p>'; }));
  if (r && !f.partiel) vu($('#ouvu'), () => ouVu($('#ouvu'), r, OUT));
  $$('[data-n0]').forEach(b => b.onclick = () => noter({ i: f.i, l: f.l, f: f.f }, b.dataset.n0 === 'entendu')); $('#garde').onclick = async e => { e.target.textContent = 'Je garde…'; const n = await garder(f); e.target.textContent = `Gardé, ${n} photos`; };
  $('#part').onclick = () => partager({ title: NOM, text: `${NOM} (${f.l}), dans Aëlivenn`, url: location.href });
  proches(f);
}
const moisLigne = M => `<div class="an gros" aria-label="${MOIS.filter((_, i) => M >> i & 1).join(', ')}">${COURT.map((c, i) => `<i class="${M >> i & 1 ? 'o' : ''}${i === new Date().getMonth() ? ' m' : ''}">${c}</i>`).join('')}</div>`;
async function proches(f) {
  if (f.partiel) return;
  const z = $('#proches'); if (!z) return; try { f.proches ||= await Mo.confusions(f.i); if (!z.isConnected) return; const l = f.proches.filter(p => p.i !== f.i).slice(0, 8); if (!l.length) return; B.mets('fiches', f); z.innerHTML = `<h2>On le confond avec</h2><p>Les espèces qu'on prend le plus souvent l'une pour l'autre, d'après les identifications corrigées.</p><div class="bande">${l.map(p => { const r = parId.get(p.i); return `<a class="carte" href="#/e/${p.i}">${r ? img(r) : '<span class="vide"></span>'}<b>${esc(maj(p.f || p.l))}</b><span class="latin">${esc(p.l)}</span></a>`; }).join('')}</div>`; } catch { }
}
// La couleur de la fiche vient de la photo.
function couleur(im) { try { const c = document.createElement('canvas'); c.width = c.height = 24; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0, 24, 24); const d = x.getImageData(0, 0, 24, 24).data, H = Array(24).fill(0); for (let i = 0; i < d.length; i += 4) { const [r, g, b] = [d[i], d[i + 1], d[i + 2]], M = Math.max(r, g, b), m = Math.min(r, g, b), s = M - m; if (s < 18) continue; const h = (M === r ? (g - b) / s + 6 : M === g ? (b - r) / s + 2 : (r - g) / s + 4) % 6 * 60; H[Math.floor(h / 15) % 24] += s * (1 - Math.hypot((i / 4 % 24) - 12, (i / 96) - 12) / 24); } const k = H.indexOf(Math.max(...H)); if (H[k] > 0) document.documentElement.style.setProperty('--h', k * 15 + 7); } catch { } }

function visionneuse(ph, i, f) {
  feuille.hidden = false; document.body.style.overflow = 'hidden'; feuille.innerHTML = `<div class="vis" tabindex="0">${ph.map((p, k) => `<figure><img loading="lazy" crossorigin="anonymous" src="${Mo.url(p, 'large')}" alt="${esc(p.c)}"><figcaption><b>${maj(p.c)}${p.s && p.s !== p.c ? ', ' + p.s : ''}</b> · ${k + 1} sur ${ph.length}<br>${esc(p.q)}, ${LIC[p.k]}. ${lienObs(p.o, 'Voir l’observation', p.i)}${p.d ? ' du ' + new Date(p.d).toLocaleDateString('fr-FR') : ''}<br><button data-r="${p.i}">Retirer cette photo pour toujours</button></figcaption></figure>`).join('')}</div><button class="fermer" aria-label="Fermer">${X}</button>`;
  const v = $('.vis', feuille); v.scrollLeft = i * v.clientWidth; requestAnimationFrame(() => { v.style.scrollBehavior = 'auto'; v.scrollLeft = i * v.clientWidth; v.focus(); }); v.onkeydown = e => { const k = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (k) v.scrollBy({ left: k * v.clientWidth, behavior: 'smooth' }); };
  $('.fermer', feuille).onclick = () => history.back(); history.pushState({ v: 1 }, ''); $$('[data-r]', feuille).forEach(b => b.onclick = async () => { const n = +b.dataset.r; retirees.add(n); await B.mets('retirees', 1, n); mot('Photo retirée. Tu ne la reverras plus.'); b.closest('figure').remove(); if (f) f.sale = 1; });
}
function fermer(muet) { document.querySelectorAll('.plein').forEach(d => d.remove()); if (feuille.hidden) return; feuille.hidden = true; feuille.innerHTML = ''; document.body.style.overflow = ''; if (fEnCours?.sale && !muet) { delete fEnCours.sale; rendFiche(fEnCours, parId.get(fEnCours.i)); } }
addEventListener('popstate', () => { if (!feuille.hidden && !feuille.dataset.tenir) fermer(); }); addEventListener('keydown', e => { if (e.key === 'Escape' && !feuille.hidden) history.back(); });

/* ---------- Sons ---------- */
let bSon; const stopSon = () => { arrete(); bSon = null; };
const son = s => `<div class="son"><div class="j"><button class="jouer" aria-label="Écouter">${JOUE}</button><div>${s.loc ? '<canvas></canvas>' : `<b>Enregistrement de terrain</b>`}</div></div><p class="petit" style="margin:8px 0 0">${s.n && REG.niveau === 'sci' ? `Note de l'auteur : « ${esc(s.n)} »<br>` : ''}${esc(s.q)}, ${LIC[s.k]}${s.d ? ', ' + new Date(s.d).toLocaleDateString('fr-FR') : ''}. ${lienObs(s.o, 'Source')}</p></div>`;
function brancheSon(e, s) {
  const b = $('.jouer', e), cv = $('canvas', e); b.onclick = () => { if (bSon === b) return stopSon(); joue(s.loc || s.f, v => { b.innerHTML = v ? PAUSE : JOUE; bSon = v ? b : null; }).catch(() => mot(navigator.onLine ? 'Ce son ne se lit pas sur ce téléphone.' : 'Il faut du réseau pour ce son.')); };
  if (cv) new IntersectionObserver((l, o) => { if (l[0].isIntersecting) { o.disconnect(); tampon(s.loc).then(a => spectre(cv, a, getComputedStyle(cv).color)).catch(() => { }); } }).observe(cv);
}

/* ---------- Garder sans réseau ---------- */
async function garder(f, tailles = ['large', 'small']) {
  const c = await caches.open('photos'); await B.mets('fiches', { ...f, garde: 1 }); let n = 0;
  await Promise.all((f.photos || []).slice(0, 14).map(async (p, i) => { for (const t of i ? ['medium', 'small'] : tailles) try { const u = Mo.url(p, t); if (!await c.match(u)) { const r = await fetch(u, { mode: 'cors' }); if (r.ok) await c.put(u, r); } } catch { return; } n++; }));
  for (const s of (f.sons?.liste || []).filter(s => s.loc)) try { await c.add(new URL(s.loc, location.href).href); } catch { } return n;
}
let paquet = null;
async function horsLigne() {
  const LISTES = [['Les 100 espèces les plus vues près de chez toi', () => C.e.filter(r => r[6]).sort((a, b) => b[6] - a[6]).slice(0, 100)], ['Tous les oiseaux des Pyrénées-Atlantiques', () => C.e.filter(r => r[6] && C.g[r[3]] === 'Aves')], ['Mammifères, reptiles et amphibiens d’ici', () => C.e.filter(r => r[6] && ['Mammalia', 'Reptilia', 'Amphibia'].includes(C.g[r[3]]))], ['Les 200 plantes les plus vues ici', () => C.e.filter(r => r[6] && C.g[r[3]] === 'Plantae').sort((a, b) => b[6] - a[6]).slice(0, 200)], ['Les 150 champignons et lichens les plus vus ici', () => C.e.filter(r => r[6] && C.g[r[3]] === 'Fungi').sort((a, b) => b[6] - a[6]).slice(0, 150)]];
  const q = await navigator.storage?.estimate?.() || {}, g = (await B.tout('fiches')).filter(f => f.garde).length;
  vue.innerHTML = `<div class="w tete"><a class="retour pl" href="#/outils" aria-label="Retour">${RET}</a><h1>Sans réseau</h1><p>${nf(g)} fiches gardées avec leurs photos. L'appli occupe ${(q.usage / 1e9 || 0).toFixed(2).replace('.', ',')} Go.</p><p>Choisis ce que tu emportes. Fais-le en Wi-Fi, laisse cette page ouverte et l'écran allumé. Tu peux arrêter et reprendre.</p><button class="ligne" id="tx">${ic('<path d="M12 4v11m-4-4 4 4 4-4M5 19h14"/>')}<b>Les textes de toutes les espèces</b><span class="petit">23 000 fiches sans leurs galeries, environ 21 Mo</span></button><div id="pq">${LISTES.map(([t, l], i) => { const n = l().length; return `<button class="ligne" data-i="${i}">${ic('<path d="M12 4v11m-4-4 4 4 4-4M5 19h14"/>')}<b>${t}</b><span class="petit">${n} espèces, environ ${Math.round(n * 2.2)} Mo et ${Math.max(1, Math.round(n * 13 / 60))} minutes</span></button>`; }).join('')}</div><div id="av"></div></div>`;
  $('#tx').onclick = async e => { const z = $('#tx .petit'), L = [...Array(128).keys(), ...Array.from({ length: 32 }, (_, i) => 'g' + i)]; let n = 0, ko = 0; for (const x of L) { try { if (!(await fetch(`donnees/textes/${x}.json`)).ok) ko++; } catch { ko++; } n++; z.textContent = `${n} sur ${L.length}`; } z.textContent = ko ? `${ko} morceaux manquants. Appuie encore pour réessayer.` : 'Tous les textes sont dans ton téléphone.'; };
  $$('[data-i]').forEach(b => b.onclick = async () => {
    if (paquet) return mot('Un téléchargement est déjà en cours.'); const l = LISTES[+b.dataset.i][1](); paquet = { stop: false }; let n = 0, ko = 0, verrou; try { verrou = await navigator.wakeLock?.request('screen'); } catch { }
    const av = () => { const z = $('#av'); if (z) { z.innerHTML = `<div class="barre2" style="--p:${n / l.length * 100}%;margin:18px 0 8px"></div><p>${n} sur ${l.length}${ko ? `, ${ko} à reprendre` : ''}</p>${paquet ? '<button class="btn" id="st">Arrêter</button>' : ''}`; const s = $('#st'); if (s) s.onclick = () => paquet.stop = true; } }; av();
    for (const r of l) { if (paquet.stop) break; try { const f0 = await B.lis('fiches', r[0]); if (!f0?.garde) await garder(await chargeFiche(r[0], () => { })); } catch { ko++; } n++; av(); }
    paquet = null; verrou?.release(); av(); mot('Téléchargement terminé.');
  });
}

/* ---------- Priorité au direct ---------- */
async function meteo(l) { try { const d = await (await fetch(`https://api.open-meteo.com/v1/forecast?latitude=${l.lat}&longitude=${l.lon}&current=temperature_2m,wind_speed_10m,wind_direction_10m,cloud_cover,precipitation`)).json(), c = d.current; return { t: c.temperature_2m, v: c.wind_speed_10m, d: c.wind_direction_10m, n: c.cloud_cover, p: c.precipitation }; } catch { return null; } }
async function nouvelle(o, auto = true) {
  const n = { id: Date.now(), quand: new Date().toISOString(), photos: [], sons: [], texte: '', nb: '', ...o }; await B.mets('obs', n); mot('Gardé dans ton carnet.'); location.hash = '#/o/' + n.id; if (!auto) return;
  const P = positionne(); attente.set(n.id, P); P.then(async l => { if (!l) return; const x = await B.lis('obs', n.id); if (!x) return; x.lieu = l; x.meteo = await meteo(l); if (ouverte?.id === x.id) { ouverte.lieu = x.lieu; ouverte.meteo = x.meteo; await B.mets('obs', ouverte); rafraichitLieu(ouverte); } else await B.mets('obs', x); });
}
// « Je l'ai vu », « Je l'ai entendu » : tout de suite sur le terrain, ou le soir au chaud.
const versLocal = d => { const x = new Date(d); return new Date(x - x.getTimezoneOffset() * 6e4).toISOString().slice(0, 16); };
async function noter(e, entendu) {
  const o = { id: Date.now(), quand: new Date().toISOString(), photos: [], sons: [], texte: '', nb: '1', e: parId.has(e.i) ? espece(parId.get(e.i)) : e, sur: true, entendu, lieu: null };
  feuille.hidden = false; document.body.style.overflow = 'hidden'; history.pushState({ v: 1 }, '');
  feuille.innerHTML = `<div class="w tete"><h1>${entendu ? 'Je l’ai entendu' : 'Je l’ai vu'}</h1><p style="font-size:20px">${esc(maj(e.f || e.l))}</p><h3>Où ?</h3><div id="n-l"></div><label class="champ">Quand ?<input type="datetime-local" id="n-q" value="${versLocal(o.quand)}" max="${versLocal(Date.now() + 6e4)}"></label><label class="champ">Combien ?<input id="n-n" inputmode="numeric" value="1"></label><label class="champ">Une note<textarea id="n-t" placeholder="Ce qu'il faisait, le milieu…"></textarea></label><div class="rang"><button class="btn p" id="n-ok">Garder dans mon carnet</button><button class="btn" id="n-x">Annuler</button></div></div>`;
  await blocLieu($('#n-l'), null, v => { o.lieu = v; }, OUT); $('#n-x').onclick = () => history.back();
  $('#n-ok').onclick = async () => { const q = new Date($('#n-q').value); if (!isNaN(q)) o.quand = q.toISOString(); o.nb = $('#n-n').value; o.texte = $('#n-t').value; if (o.lieu && Date.now() - new Date(o.quand) < 36e5) o.meteo = await meteo(o.lieu); await B.mets('obs', o); history.back(); mot(o.lieu ? 'Gardé dans ton carnet.' : 'Gardé, sans lieu. Tu pourras l’ajouter plus tard.'); };
}
// Une photo ou un son déjà pris : on garde sa vraie date, et l'analyse se lance toute seule.
let lance = null;
async function importe(inp, sorte) {
  const F = [...inp.files]; inp.value = ''; const f = F[0]; if (!f) return; let q = sorte === 'photo' ? await dateExif(f) : null; q ||= f.lastModified && Date.now() - f.lastModified > 6e4 ? new Date(f.lastModified) : new Date(); lance = sorte;
  const films = F.filter(f => f.type.startsWith('video/')).slice(0, 3), videos = []; if (films.length) { mot('J’ouvre la vidéo…'); for (const f of films) try { videos.push(await extrait(f)); } catch { mot('Cette vidéo ne se lit pas ici.'); } if (!videos.length && films.length === F.length) return; }
  await nouvelle({ ...(videos.length ? { videos } : {}), quand: q.toISOString(), photos: sorte === 'photo' ? await Promise.all(F.filter(f => !f.type.startsWith('video/')).slice(0, 20).map(reduit)) : [], sons: sorte === 'son' ? F.map(f => f.slice(0, f.size, f.type || 'audio/mpeg')) : [], entendu: sorte === 'son' }, false);
}
async function dateExif(f) { try { const b = new Uint8Array(await f.slice(0, 131072).arrayBuffer()); if (b[0] !== 255 || b[1] !== 216) return null; const m = /(\d{4}):(\d\d):(\d\d) (\d\d):(\d\d):(\d\d)/.exec(new TextDecoder('latin1').decode(b)); if (!m) return null; const d = new Date(+m[1], m[2] - 1, +m[3], +m[4], +m[5], +m[6]); return isNaN(d) || d > Date.now() || +m[1] < 1995 ? null : d; } catch { return null; } }
// Une même observation reçoit toutes les prises d'affilée. Elle n'est créée qu'à la première.
function carnetDirect(champ, id) {
  let o = null, file = Promise.resolve(); const fais = f => file = file.then(f, f);
  return { garde: b => fais(async () => { const p = champ === 'photos' ? await reduit(b) : b; if (!o) o = id ? await B.lis('obs', id) : { id: Date.now(), quand: new Date().toISOString(), photos: [], sons: [], texte: '', nb: '', entendu: champ === 'sons' }; o[champ].push(p); await B.mets('obs', o); if (!id && o[champ].length === 1) lieuApres(o); return () => fais(async () => { o[champ].splice(o[champ].indexOf(p), 1); await B.mets('obs', o); }); }),
    film: f => fais(async () => { if (!o) o = id ? await B.lis('obs', id) : { id: Date.now(), quand: new Date().toISOString(), photos: [], sons: [], texte: '', nb: '', entendu: false }; const neuf = !id && !o.photos.length && !o.videos?.length; (o.videos ||= []).push(f); await B.mets('obs', o); if (neuf) lieuApres(o); return () => fais(async () => { o.videos.splice(o.videos.indexOf(f), 1); await B.mets('obs', o); }); }),
    fin: async () => { await file; if (!o) return; if (!o.photos.length && !o.sons.length && !o.videos?.length && !o.texte) { await B.ote('obs', o.id); return; } lance = champ === 'photos' ? 'photo' : 'son'; mot(id ? 'Ajouté.' : 'Gardé dans ton carnet.'); if (location.hash === '#/o/' + o.id) observation(o.id); else location.hash = '#/o/' + o.id; } };
}
const attente = new Map(); // la position demandée au moment de la prise, par observation
function lieuApres(o) { const P = positionne(); attente.set(o.id, P); P.then(async l => { if (!l) return; o.lieu = l; const x = await B.lis('obs', o.id); if (!x) return; x.lieu = l; await B.mets('obs', x); o.meteo = x.meteo = await meteo(l); const y = await B.lis('obs', o.id); if (y) { y.lieu = l; y.meteo = x.meteo; await B.mets('obs', y); } if (ouverte?.id === o.id) { ouverte.lieu = l; ouverte.meteo = x.meteo; rafraichitLieu(ouverte); } }); }
async function photos(id) { const k = carnetDirect('photos', id); let tel = false; const n = await appareil({ feuille, X: { mot }, garde: k.garde, film: k.film, telephone: () => { tel = true; $('#f-photo').dataset.id = id || ''; $('#f-photo').click(); } }); if (n !== null && !(tel && !n)) await k.fin(); }
async function sons(id) { const k = carnetDirect('sons', id); await micro({ feuille, X: { mot }, garde: k.garde }); await k.fin(); }
$('#d-photo').onclick = () => photos(); $('#d-son').onclick = () => sons();
$('#f-photo').onchange = async e => { const l = [...e.target.files], id = +e.target.dataset.id || 0; e.target.value = ''; if (!l.length) return; const k = carnetDirect('photos', id); for (const f of l) await k.garde(f); await k.fin(); };
async function reduit(f) { try { const b = await createImageBitmap(f, { imageOrientation: 'from-image' }), k = Math.min(1, 2400 / Math.max(b.width, b.height)), c = document.createElement('canvas'); c.width = b.width * k; c.height = b.height * k; c.getContext('2d').drawImage(b, 0, 0, c.width, c.height); return await new Promise(r => c.toBlob(r, 'image/jpeg', .9)); } catch { return f; } }
/* ---------- Carnet ---------- */
const urls = []; const lien = b => { const u = URL.createObjectURL(b); urls.push(u); if (urls.length > 200) URL.revokeObjectURL(urls.shift()); return u; };
const date = d => new Date(d).toLocaleString('fr-FR', { day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' });
async function carnet(cat) {
  const l = (await B.tout('obs')).sort((a, b) => b.id - a.id), g = o => { const r = parId.get(o.e.i); return r ? C.g[r[3]] : 'Animalia'; }, par = {}, sans = l.filter(o => !o.e); for (const o of l) if (o.e) ((par[g(o)] ||= new Map()).get(o.e.i) || par[g(o)].set(o.e.i, []).get(o.e.i)).push(o);
  const vu = L => { const o = L.find(o => o.photos[0]) || L[0], r = o.e && parId.get(o.e.i); return `<a href="#/o/${o.id}">${o.photos[0] || o.videos?.[0]?.im?.[0] ? `<img loading="lazy" src="${lien(o.photos[0] || o.videos[0].im[o.videos[0].im.length >> 1].b)}" alt="">` : r && vignette(r) ? img(r, 'small') : `<span class="vide">${o.sons.length ? 'son' : 'note'}</span>`}<span>${o.e ? esc(maj(o.e.f || o.e.l)) : date(o.quand)}</span>${L.length > 1 ? `<b>${L.length}</b>` : ''}</a>`; };
  if (cat) {
    const titre = cat === 'inconnus' ? 'À identifier' : cat === 'dates' ? 'Tout, jour par jour' : nomG(cat); let corps;
    if (cat === 'dates') { const J = new Map(); for (const o of l) { const d = new Date(o.quand).toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }); (J.get(d) || J.set(d, []).get(d)).push([o]); } corps = [...J].map(([d, L]) => `<section><h2 class="jr">${maj(d)}</h2><div class="rangees">${L.map(vu).join('')}</div></section>`).join(''); }
    else if (cat === 'inconnus') corps = `<div class="rangees">${sans.map(o => vu([o])).join('')}</div>`;
    else { const S = new Map(); for (const [i, L] of par[cat] || []) { const r = parId.get(i), k = r ? groupeDe(r) : -1, t = k >= 0 ? titreG(k) : 'Autres'; (S.get(t) || S.set(t, []).get(t)).push(L); } corps = [...S].sort((a, b) => b[1].length - a[1].length).map(([t, L]) => `<section>${S.size > 1 ? `<h2 class="jr">${esc(t)}</h2>` : ''}<div class="rangees">${L.map(vu).join('')}</div></section>`).join(''); }
    vue.innerHTML = `<div class="w tete"><div class="fil"><a href="#/carnet">Ton carnet</a></div><h1>${esc(titre)}</h1>${corps || '<p>Rien ici pour l’instant.</p>'}</div>`; return;
  }
  const rap = await rappel().catch(() => 0), n = Object.values(par).reduce((a, m) => a + m.size, 0), ligne = (h, t, d, k) => `<a class="rl cat" href="#/${h}"><b>${t}</b><span>${d}</span>${k ? `<em>${nf(k)}</em>` : ''}</a>`;
  vue.innerHTML = `<div class="w tete"><h1>Ton carnet</h1><p>${l.length ? `${n} espèce${n > 1 ? 's' : ''} rencontrée${n > 1 ? 's' : ''}, ${l.length} observation${l.length > 1 ? 's' : ''}.` : 'Il est vide pour l’instant. Dès que tu croises quelque chose, appuie sur l’appareil photo ou sur le micro, en bas.'}</p>
  ${rap ? `<a class="rl cop" href="#/garder"><b>${rap} observations sans copie</b><span>Mets ton carnet à l’abri, ça prend une minute</span></a>` : ''}<section class="dehors"><a href="#/album"><b>Ton album</b><span>Les silhouettes des animaux</span></a><a href="#/herbier"><b>Ton herbier</b><span>Celles des plantes et champignons</span></a></section>
  <section>${sans.length ? ligne('carnet/inconnus', 'À identifier', 'Ce qui attend un nom', sans.length) : ''}${GR.filter(([g]) => par[g]).map(([g, t]) => { let o = 0; for (const L of par[g].values()) o += L.length; return ligne('carnet/' + g, t, `${o} observation${o > 1 ? 's' : ''}`, par[g].size); }).join('')}${l.length ? ligne('carnet/dates', 'Tout, jour par jour', 'Du plus récent au plus ancien') : ''}</section>
  <section id="c-b"></section><section>${ligne('bilan', 'Bilan du jour', 'Relire et envoyer tes observations')}${ligne('lieux', 'Mes lieux', 'La carte de tes observations')}</section><button class="btn l" id="c-n">Ajouter une observation à la main</button></div>`; billets($('#c-b'), l, OUT).catch(e => console.error(e));
  $('#c-n').onclick = () => nouvelle({}, false);
}
const rafraichitLieu = o => { const z = $('#ou'); if (!z) return; z.textContent = o.meteo ? `${String(o.meteo.t).replace('.', ',')} °C, vent ${Math.round(o.meteo.v)} km/h, nuages ${o.meteo.n} %` : ''; if ($('#o-l')) blocLieu($('#o-l'), o.lieu, async v => { const avant = o.lieu; o.lieu = v; await B.mets('obs', o); if (v && (loin(v) || loin(avant))) relance?.(); }, OUT); };
let relance = null; // changer de région change les réponses : on remet l'analyse à zéro
// Première fois dans l'album ou l'herbier : on le dit, sans plus.
const nouveau = async r => { if (!(await rencontres()).has(r[0])) mot(livreDe(r, OUT) === 'herbier' ? 'Elle prend ses couleurs dans ton herbier.' : 'Il prend ses couleurs dans ton album.'); };
let ouverte = null; // l'observation affichée, pour que le lieu qui arrive après ne soit pas écrasé
async function observation(id) {
  const o = ouverte = await B.lis('obs', +id); if (!o) return carnet(); const sauve = () => B.mets('obs', o);
  vue.innerHTML = `<div class="w tete"><a class="retour pl" href="#/carnet" aria-label="Retour au carnet">${RET}</a><h1>${o.e ? esc(maj(o.e.f || o.e.l)) : 'Qui est-ce ?'}</h1>${o.e ? `<p><a class="latin" href="#/e/${o.e.i}">${esc(o.e.l)}</a>${o.sur ? '' : ', à confirmer'}</p>` : ''}
  ${o.photos.map(p => `<img class="apercu" src="${lien(p)}" alt="Ta photo" style="margin-bottom:10px">`).join('')}${(o.videos || []).map(v => `<video class="ma" controls playsinline preload="metadata" src="${lien(v.b)}"${v.im?.[0] ? ` poster="${lien(v.im[v.im.length >> 1].b)}"` : ''}></video>`).join('')}${o.serie ? `<p class="petit"><a href="#/o/${o.serie}">Pris dans la même série</a></p>` : ''}${o.sons.map(s => `<audio controls src="${lien(s)}" style="width:100%;margin:8px 0"></audio>`).join('')}
  <p class="petit" id="ou"></p>
  <div class="rang">${o.photos.length ? '' : ''}${o.sons.length ? '<button class="btn p" id="quis">Analyser le son</button>' : ''}<button class="btn" id="ajoute">Ajouter une photo</button><button class="btn" id="ajs">Ajouter un son</button></div><div id="prop"></div>
  <label class="champ">C'est quelle espèce ?<input id="esp" type="search" autocomplete="off" placeholder="Écris un nom" value="${o.e ? esc(o.e.f || o.e.l) : ''}"></label><ul class="liste" id="ls"></ul>
  <h3 style="margin-top:22px">Où ?</h3><div id="o-l"></div><label class="champ">Quand ?<input id="qd" type="datetime-local" value="${versLocal(o.quand)}"></label><div class="puces" style="margin:0"><button id="o-v" aria-pressed="${!o.entendu}">Vu</button><button id="o-e" aria-pressed="${!!o.entendu}">Entendu</button></div><label class="champ">Combien ?<input id="nb" inputmode="numeric" value="${esc(o.nb)}"></label><label class="champ">Tes notes<textarea id="tx" placeholder="Ce qu'il faisait, sa taille, le milieu…">${esc(o.texte)}</textarea></label>
  <div class="rang"><button class="btn p" id="env">Envoyer</button><button class="btn" id="sup">Supprimer</button></div><p class="petit">« Envoyer » ouvre le partage de ton téléphone : un ami, un mail, une association. Rien ne part sans toi. Pour un nid ou une espèce fragile, enlève le lieu avant d'envoyer.</p></div>`;
  rafraichitLieu(o); $('#qd').onchange = e => { const q = new Date(e.target.value); if (!isNaN(q)) { o.quand = q.toISOString(); sauve(); } }; $('#o-v').onclick = $('#o-e').onclick = e => { o.entendu = e.target.id === 'o-e'; sauve(); $('#o-v').setAttribute('aria-pressed', !o.entendu); $('#o-e').setAttribute('aria-pressed', o.entendu); };
  $('#nb').oninput = e => { o.nb = e.target.value; sauve(); }; $('#tx').oninput = e => { o.texte = e.target.value; sauve(); };
  $('#ajoute').onclick = () => photos(o.id); $('#ajs').onclick = () => sons(o.id);
  const ligne = r => `<li><a href="#" data-c="${r[0]}">${img(r, 'small')}<span><b>${esc(nom(r))}</b><span class="latin">${esc(r[1])}</span></span></a></li>`;
  $('#esp').onfocus = () => { if (loin(o.lieu)) chargeMonde(OUT).catch(() => { }); };
  $('#esp').oninput = e => { const q = e.target.value.trim(), l = q.length > 1 ? trouve(q).slice(0, 6) : []; $('#ls').innerHTML = l.map(ligne).join('') + (q.length > 2 ? '<li><button data-w>Chercher dans le monde entier</button></li>' : ''); };
  $('#ls').onclick = async e => { const w = e.target.closest('[data-w]'); if (w) { w.textContent = 'Je cherche…'; const q = $('#esp').value.trim(), l = await chercheMonde(q, OUT); if ($('#ls')) $('#ls').innerHTML = l.map(ligne).join('') || `<li><button>${navigator.onLine ? 'Rien trouvé sous ce nom' : 'Il faut du réseau pour chercher plus loin'}</button></li>`; return; } const a = e.target.closest('[data-c]'); if (!a) return; e.preventDefault(); const r = parId.get(+a.dataset.c); if (duMonde(r)) await portrait(r, OUT); await nouveau(r); o.e = espece(r); o.sur = true; await sauve(); observation(id); };
  const ctx = { ...OUT, parId, C, sorte: k => { o.sorte = k; sauve(); }, sonDe: i => SONS.get(i)?.[0], sonsDe, garde: l => { o.props = l; sauve(); }, ou: () => $('#o-l').scrollIntoView({ behavior: 'smooth', block: 'center' }), lieuDe: async () => o.lieu || await Promise.race([attente.get(o.id) || null, new Promise(r => setTimeout(r, 8000, null))]), choisir: async r => { await nouveau(r); o.e = espece(r); o.sur = false; await sauve(); observation(id); scrollTo(0, 0); } };
  const qs = $('#quis'); if (qs) qs.onclick = async () => { const z = $('#prop'); z.innerHTML = '<p>J’ouvre l’outil d’écoute…</p>'; const { ecoute } = await import('./oreille.js'); await ecoute(o.sons.at(-1), z, OUT, { quand: o.quand, lieu: ctx.lieuDe, garde: ctx.garde, choisir: ctx.choisir }); };
  // Plusieurs photos ou une vidéo : on cherche combien d'êtres vivants il y a. Une seule photo : la question habituelle.
  const images = () => o.photos.length ? o : { ...o, photos: (o.videos || []).flatMap(v => [.2, .5, .8].map(k => v.im?.[Math.floor(k * v.im.length)]?.b)).filter(Boolean) }, une = m => { const p = images(); if (p.photos.length) return import('./reconnaitre.js').then(r => r.demande(p, $('#prop'), ctx, m)); };
  const plusieurs = async () => { $('#prop').innerHTML = `<div id="viv"></div><button class="btn l" id="tra">C’est une trace, une plume ou un nid</button>`; $('#tra').onclick = () => une(true); for (const v of o.videos || []) if (!v.im?.length) { $('#viv').innerHTML = '<p>J’ouvre la vidéo…</p>'; try { Object.assign(v, await extrait(v.b)); await sauve(); } catch { } } const Z = $('#viv'); if (!Z) return; Z.scrollIntoView({ behavior: 'smooth', block: 'start' });
    return vivants(o, Z, OUT, { quand: o.quand, lieu: ctx.lieuDe, refaire: async () => { o.seul = 1; await sauve(); une(true); }, choisir: async (r, u, reste, props) => {
      if (duMonde(r)) await portrait(r, OUT); await nouveau(r); const mes = new Set(u.L.filter(x => x.ph != null).map(x => x.b)), film = [...new Map(u.im.filter(x => x.t != null).map(x => [x.t, x.b])).values()].slice(0, 3), entendu = !!u.seul;
      if (!o.e) { o.e = espece(r); o.sur = false; o.props = props; o.entendu = entendu; if (film.length) o.photos = [...film, ...o.photos]; await sauve(); if (!reste) setTimeout(() => { observation(id); scrollTo(0, 0); }, 900); else $('h1').textContent = maj(nom(r)); return reste ? 0 : o.id; }
      const n = { id: Date.now(), quand: o.quand, photos: [...o.photos.filter(p => mes.has(p)), ...film], sons: [], texte: '', nb: '', entendu, lieu: o.lieu, meteo: o.meteo, e: espece(r), sur: false, props, serie: o.id }; o.photos = o.photos.filter(p => !mes.has(p)); await B.mets('obs', n); await sauve(); if (!reste) setTimeout(() => ouverte?.id === o.id && observation(id), 1600); return n.id; } }); };
  const plus = aAnalyser(o) && !o.seul; relance = () => { if (!$('#prop')) return; $('#prop').innerHTML = ''; plus ? plusieurs() : une(false); };
  if (plus && (!o.e || lance === 'photo')) { lance = null; plusieurs(); } else if (plus) { $('#prop').innerHTML = '<button class="btn l" id="enc">Analyser de nouveau</button>'; $('#enc').onclick = plusieurs; } else if (images().photos.length) une(lance === 'photo').then(() => lance = lance === 'photo' ? null : lance);
  if (lance === 'son') { lance = null; qs?.click(); }
  $('#sup').onclick = async e => { if (!e.target.dataset.ok) { e.target.dataset.ok = 1; e.target.textContent = 'Appuie encore pour supprimer'; return; } await B.ote('obs', o.id); location.hash = '#/carnet'; };
  $('#env').onclick = () => { const L = o.lieu ? `Lieu : ${o.lieu.nom ? o.lieu.nom + ', ' : ''}${o.lieu.lat}, ${o.lieu.lon}${o.lieu.pr ? ` (à ${o.lieu.pr} m près)` : ''}\nCarte : https://www.openstreetmap.org/?mlat=${o.lieu.lat}&mlon=${o.lieu.lon}` : 'Lieu : non noté'; const text = `Observation naturaliste\n\nEspèce : ${o.e ? `${maj(o.e.f || o.e.l)} (${o.e.l})${o.sur ? '' : ', à confirmer'}` : 'à identifier'}\n${o.props?.length ? `Propositions de l’appli : ${o.props.map(p => `${maj(p.f || p.l)} ${Math.round(p.p * 100)} %`).join(', ')}\n` : ''}Date : ${new Date(o.quand).toLocaleString('fr-FR')}\n${L}\nNombre : ${o.nb || 'non noté'}\n${o.meteo ? `Météo : ${o.meteo.t} °C, vent ${Math.round(o.meteo.v)} km/h\n` : ''}Notes : ${o.texte || 'aucune'}\n\nEnvoyé depuis Aëlivenn`; partager({ title: 'Observation naturaliste', text }, [...o.photos.map((p, i) => new File([p], `photo-${i + 1}.jpg`, { type: 'image/jpeg' })), ...(o.videos || []).map((v, i) => new File([v.b], `video-${i + 1}.${/mp4/.test(v.b.type) ? 'mp4' : 'webm'}`, { type: v.b.type.split(';')[0] })), ...o.sons.map((s, i) => new File([s], `son-${i + 1}.${/mp4/.test(s.type) ? 'm4a' : 'webm'}`, { type: s.type }))]); };
}
async function partager(d, files = []) { try { const f = files.length ? { ...d, files } : d; if (navigator.canShare?.(f)) return await navigator.share(f); if (navigator.share) return await navigator.share(d); await navigator.clipboard.writeText([d.text, d.url].filter(Boolean).join('\n')); mot('Copié. Tu peux le coller où tu veux.'); } catch (e) { if (e.name !== 'AbortError') mot('Le partage n’a pas marché.'); } }

/* ---------- Plus, lieux, aider ---------- */
const PLUS = [['Dehors', [['quete', 'Quête du jour', 'Seulement si tu en as envie'], ['croiser', 'Qui croiser maintenant', 'Selon l’endroit et l’heure'], ['balade', 'Balade', 'Ton chemin et ce que tu prends en route'], ['coin', 'Ton coin', 'Le même endroit au fil des saisons'], ['aube', 'Écoute de l’aube', 'Pose le téléphone, il note qui chante']]], ['Autour de toi', [['carte', 'Carte', 'Chercher un endroit, dessiner une zone, voir qui y vit'], ['meteo', 'Météo, ciel et mer', 'Comparateur, 15 jours, Lune et télescope'], ['actus', 'Actualités', 'Recherches, inventaires, appels à observations'], ['aider', 'Aider la nature', 'Qui appeler, à qui servent tes notes']]], ['L’appli', [['hors', 'Emporter sans réseau', 'Avant un bivouac'], ['garder', 'Mettre mon carnet à l’abri', 'Une copie de tout, au cas où'], ['outils', 'Outils et réglages', 'Boussole, lumière'], ['sources', 'Sources et crédits', 'D’où vient chaque information']]]];
async function plus() { vue.innerHTML = `<div class="w tete"><h1>Menu</h1>${PLUS.map(([t, l]) => `<section><h2>${t}</h2>${l.map(([h, a, b]) => `<a class="rl" href="#/${h}"><b>${a}</b><span>${b}</span></a>`).join('')}</section>`).join('')}</div>`; }
async function aider() { vue.innerHTML = `<div class="w tete"><h1>Aider la nature</h1><p>Qui appeler, et à qui tes observations servent vraiment.</p>${contacts()}<div class="rang"><a class="btn p" href="#/bilan">Préparer mon bilan du jour</a></div></div>`; }
async function pageLieux() {
  const T = await mesLieux(), l = (await B.tout('obs')).filter(o => o.lieu);
  vue.innerHTML = `<div class="w tete"><h1>Mes lieux</h1><p>${l.length ? `${l.length} observation${l.length > 1 ? 's' : ''} sur la carte.` : 'Tes observations apparaîtront ici dès qu’elles auront un lieu.'}</p><div id="ca" class="ca"></div><div class="rang"><button class="btn p" id="l-n">Enregistrer un lieu</button></div><div id="l-f"></div><ul class="liste">${T.map((t, i) => `<li class="ligne-l"><span><b>${esc(t.nom)}</b><span class="petit">${t.lat}, ${t.lon}. ${l.filter(o => Math.hypot(o.lieu.lat - t.lat, (o.lieu.lon - t.lon) * .73) < .008).length} observations autour</span></span><button class="btn" data-o="${i}">Oublier</button></li>`).join('')}</ul></div>`;
  $('#l-n').onclick = () => blocLieu($('#l-f'), null, async v => { if (v?.nom && (await mesLieux()).some(t => t.nom === v.nom)) pageLieux(); }, OUT); $$('[data-o]').forEach(b => b.onclick = async () => { await oteLieu(T[+b.dataset.o].nom); pageLieux(); });
  try { const { m, L } = await carte($('#ca'), T[0] || l[0]?.lieu || lieu(), 12), g = []; for (const t of T) { L.marker([t.lat, t.lon], { icon: point(L, 'var(--mousse)', 34), title: t.nom }).bindPopup(esc(t.nom)).addTo(m); g.push([t.lat, t.lon]); } for (const o of l) { L.marker([o.lieu.lat, o.lieu.lon], { icon: point(L) }).bindPopup(`<a href="#/o/${o.id}">${esc(o.e ? maj(o.e.f || o.e.l) : 'À identifier')}</a><br>${date(o.quand)}`).addTo(m); g.push([o.lieu.lat, o.lieu.lon]); } if (g.length > 1) m.fitBounds(g, { padding: [30, 30], maxZoom: 15 }); } catch { $('#ca').innerHTML = '<p style="padding:20px">La carte a besoin de réseau la première fois.</p>'; }
}

/* ---------- Outils ---------- */
async function outils() {
  const L = [['auto', 'Selon l’heure'], ['jour', 'Clair'], ['soir', 'Sombre'], ['affut', 'Affût rouge']], l = lieu();
  vue.innerHTML = `<div class="w tete"><h1>Outils</h1>
  <section><h2>Lumière</h2><div class="puces" id="lum" style="flex-wrap:wrap">${L.map(([k, t]) => `<button data-l="${k}" aria-pressed="${(REG.lum || 'auto') === k}">${t}</button>`).join('')}<button id="calme" aria-pressed="${!!REG.calme}">Mouvement réduit</button></div><p class="petit" style="margin-top:10px">L'affût rouge garde tes yeux habitués à la nuit et dérange moins les animaux. Baisse aussi la luminosité du téléphone.</p></section>
  <section><h2>Couleurs</h2><div class="puces" id="sai" style="flex-wrap:wrap">${[['auto', 'Selon la saison'], ...Object.entries(SAISONS).map(([k, v]) => [k, v.nom])].map(([k, t]) => `<button data-s="${k}" aria-pressed="${(REG.saison || 'auto') === k}">${t}</button>`).join('')}</div></section>
  <section><h2>Sur le terrain</h2>
  <button class="ligne" id="pos">${ic('<path d="M12 21s7-6 7-11.500a7 7 0 0 0-14 0C5 15 12 21 12 21Z"/><circle cx="12" cy="9.500" r="2.500"/>'.replace(/\.500/g, '.5'))}<b>Ma position</b><span class="petit" id="ppos">${l.defaut ? 'Bidart, choisi par défaut. Appuie pour utiliser ta vraie position.' : `${l.lat}, ${l.lon}`}</span></button>
  <button class="ligne" id="bou">${ic('<circle cx="12" cy="12" r="8.5"/><path d="m15 9-2 4-4 2 2-4Z"/>')}<b>Boussole</b><span class="petit">Tiens le téléphone bien à plat</span></button><div id="zb"></div>
  <a class="ligne" href="#/meteo/ciel">${ic('<path d="M19 14.500A7.500 7.500 0 0 1 9.500 5 7.500 7.500 0 1 0 19 14.500Z"/>'.replace(/\.500/g, '.5'))}<b>Ciel et télescope</b><span class="petit">Lune, nuages, planètes, pollution lumineuse</span></a></section>
  <section><h2>Alertes</h2><a class="ligne" href="#/alertes">${ic('<path d="M6 17h12l-1.500-2.500V10a4.500 4.500 0 0 0-9 0v4.500ZM10 20h4"/>'.replace(/\.500/g, '.5'))}<b>Choisir mes alertes</b><span class="petit">Tempête, belle nuit, échouage, saison</span></a></section>
  <section><h2>Tes données</h2><a class="ligne" href="#/hors">${ic('<path d="M12 4v11m-4-4 4 4 4-4M5 19h14"/>')}<b>Emporter sans réseau</b><span class="petit">Fiches et photos à garder dans le téléphone</span></a>
  <a class="ligne" href="#/garder">${ic('<path d="M5 4h11l3 3v13H5zM8 4v5h7V4M8 20v-6h8v6"/>')}<b>Mettre mon carnet à l’abri</b><span class="petit">Une copie de tout, et la remettre</span></a>
  <a class="ligne" href="#/sources">${ic('<path d="M5 4h14v16H5zM8.5 8.5h7M8.5 12h7M8.5 15.5h4"/>')}<b>Sources et crédits</b><span class="petit">D'où vient chaque information</span></a></section></div>`;
  $('#lum').onclick = async e => { const b = e.target.closest('button'); if (!b) return; if (b.id === 'calme') await regle('calme', !REG.calme); else await regle('lum', b.dataset.l); lumiere(); $$('#lum button').forEach(b => b.setAttribute('aria-pressed', b.id === 'calme' ? !!REG.calme : (REG.lum || 'auto') === b.dataset.l)); };
  $('#sai').onclick = async e => { const b = e.target.closest('button'); if (!b) return; await regle('saison', b.dataset.s); saison(REG); $$('#sai button').forEach(x => x.setAttribute('aria-pressed', x === b)); };
  $('#pos').onclick = async () => { $('#ppos').textContent = 'Recherche…'; const p = await positionne(); if (!p) return $('#ppos').textContent = 'Position refusée ou introuvable. Autorise la localisation pour ce site.'; await regle('lieu', { ...p, nom: 'Ta position' }); $('#ppos').textContent = `${p.lat}, ${p.lon}, à ${p.pr} m près`; };
  $('#bou').onclick = () => { const z = $('#zb'); z.innerHTML = '<p style="text-align:center"><svg viewBox="-60 -60 120 120" style="width:220px;height:220px;stroke-width:1.5"><circle r="55"/><g id="ros"><path d="M0-44 9 0H-9Z" fill="var(--vif)" stroke="none"/><path d="M0 44 9 0H-9Z" fill="var(--trait)" stroke="none"/><text y="-46" text-anchor="middle" style="font:700 10px sans-serif;fill:var(--encre);stroke:none">N</text></g></svg><br><b id="cap">En attente du capteur…</b></p>'; let vu = 0; const f = e => { const g = $('#ros'); if (!g) return removeEventListener('deviceorientationabsolute', f); if (e.alpha == null) return; vu = 1; const a = e.alpha; g.setAttribute('transform', `rotate(${a})`); const c = (360 - a) % 360; $('#cap').textContent = `${Math.round(c)}°, ${['nord', 'nord-est', 'est', 'sud-est', 'sud', 'sud-ouest', 'ouest', 'nord-ouest'][Math.round(c / 45) % 8]}`; }; addEventListener('deviceorientationabsolute', f); setTimeout(() => { if (!vu && $('#cap')) $('#cap').textContent = 'Ce téléphone ne donne pas la boussole au navigateur.'; }, 2500); };
}
async function sources() {
  vue.innerHTML = `<div class="w tete"><a class="retour pl" href="#/outils" aria-label="Retour">${RET}</a><h1>D'où viennent les informations</h1><p>Aucune donnée n'est inventée. Quand une base ne sait pas, l'appli écrit « inconnu ».</p><section><h2>Le vivant</h2><p><a href="https://www.inaturalist.org">iNaturalist</a> : noms, photos et sons, avec leur auteur et leur licence. Pour les animaux, seules les photos marquées « vivant » par un observateur sont prises.</p><p><a href="https://www.gbif.org">GBIF</a> : observations par mois et par lieu, statut mondial de la Liste rouge de l'UICN.</p><p><a href="https://fr.wikipedia.org">Wikipédia</a> : textes, sous licence CC BY-SA 4.0.</p></section><section><h2>Les mesures</h2>${Object.values(ME.s).map(s => `<p><a href="${s[1]}">${s[0]}</a></p>`).join('')}<p>Lues grâce à la collection traitdata de RS-eco.</p></section><section><h2>Le reste</h2><p>Reconnaissance des photos : <a href="https://imageomics.org/bioclip-2/">BioCLIP 2</a> et <a href="https://huggingface.co/imageomics/bioclip">BioCLIP</a>, Imageomics Institute, licence MIT, dans ton téléphone. Moteur : ONNX Runtime Web, licence MIT.</p><p>Loin du Pays basque : noms des animaux du monde et nombre d’observations autour du lieu, iNaturalist. Leurs photos sont celles que la communauté d’iNaturalist a choisies pour chaque espèce. Un premier tri est fait par la machine, et les plus douteuses ont été regardées une par une. Les autres noms français viennent d’iNaturalist et de Wikipédia.</p><p>Silhouettes de l’album et de l’herbier : découpées dans les photos des fiches avec ISNet et U²-Net, licence Apache 2.0.</p><p>Comparateur, quinze jours et mer : <a href="https://open-meteo.com/">Open-Meteo</a>, avec les modèles de Météo-France, du Centre européen, du DWD et de la NOAA. Netteté et transparence du ciel : <a href="http://www.7timer.info/">7Timer</a>. Pollution lumineuse : <a href="https://djlorenz.github.io/astronomy/lp/">Light Pollution Atlas</a> de David Lorenz. La fiabilité et la chance de nuit claire sont calculées par l’appli.</p><p>Villes, villages et parcs : <a href="https://geo.api.gouv.fr/">geo.api.gouv.fr</a> et iNaturalist. Dessin des pays : Natural Earth.</p><p>Météo et villes du monde : <a href="https://open-meteo.com/">Open-Meteo</a>, avec les noms de <a href="https://www.geonames.org/">GeoNames</a>. Cartes et recherche de lieux : <a href="https://geoservices.ign.fr/">IGN Géoplateforme</a>, et <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> hors de France. Carte affichée avec Leaflet. Contours des terres : Natural Earth. Étoiles filantes : <a href="https://www.imo.net/">International Meteor Organization</a>.</p><p>Reconnaissance des chants : <a href="https://birdnet.cornell.edu/">BirdNET v2.4</a>, Cornell Lab of Ornithology et TU Chemnitz, licence CC BY-NC-SA 4.0, version ONNX de tphakala, dans ton téléphone. Grenouilles, grillons, cigales et mammifères : ajoutés pour cette appli, à partir de sons libres d'iNaturalist. Tailles des empreintes : <a href="https://ressources.shna-ofab.fr/moxieFiles/ofab/atlas/mam/identification_des_empreintes.pdf">Société d'histoire naturelle d'Autun</a>. Actualités : titres publiés par les sites cités, avec leur lien. Forêts publiques : ONF, par la Géoplateforme. Écriture : Instrument Sans, licence OFL.</p><p>Tes photos, tes sons et tes lieux restent dans ton téléphone.</p></section><section><h2>Les photos de l'accueil</h2><p>Une par jour. Les paysages viennent des Pyrénées-Atlantiques ou de juste de l'autre côté de la frontière.</p><p class="petit" id="cd"></p></section></div>`;
  fetch('donnees/paysages.json').then(r => r.json()).then(l => { $('#cd').innerHTML = l.map(c => `<a href="https://www.inaturalist.org/${c.a ? 'photos/' + parseInt(c.f) : 'observations/' + c.o}">${esc(c.a ? nom(parId.get(c.a)) : c.l)}</a> : ${c.q ? esc(c.q) + ', ' : ''}${LIC[c.k] || c.k}`).join('. ') + '.'; }).catch(() => { });
}
const OUT = { ETOILES, previens: (...a) => previens(OUT, ...a), sansZone: () => { if (F.ou === 3) { F.ou = 0; B.mets('reglages', 0, 'portee'); } }, surZone: () => { F.ou = 3; B.mets('reglages', 3, 'portee'); }, blocsCiel, texteLocal, phrases, court, parCategorie: () => { const o = {}; for (const r of C.e) if (dedans(r)) { const k = groupeDe(r); if (k >= 0) (o[k] ||= []).push(r); } return o; }, get traces() { return TRACES; }, monde: () => tousNoms, synonymes: () => Object.entries(NOMS).map(([i, l]) => [i, l.split('|').filter(n => /^[A-Z][a-zë-]+ [a-zë-]+$/.test(n))]), photos: () => photos(), sons: () => sons(), nomG, ordre, espece, oublie: () => { index = null; }, get C() { return C; }, get GRP() { return GRP; }, dedans, melange, ic, importe, regle, joue, arrete, tampon, sonDe: i => SONS.get(i)?.[0], sonsDe, ailleurs, combien, positionne, reduit, get ME() { return ME; }, get parId() { return parId; }, get REG() { return REG; }, vue, esc, maj, nom, nomG, img, vignette, ici, etiq, ordre, lignePuce, MOIS, LIC, mot, lieu, lien, partager, nouvelle, spectre };
brancheSos({ feuille, mot, partager }); reprend(); setTimeout(() => arme(OUT), 9000); setTimeout(enFond, 4000); addEventListener('online', () => setTimeout(enFond, 3000));
depart().catch(e => { console.error(e); vue.innerHTML = '<p class="attente">Le carnet ne s’ouvre pas. Vérifie le réseau pour la première ouverture, puis recharge.</p>'; });
