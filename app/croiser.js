// « Qui croiser maintenant » : ce qui a été noté autour de toi en cette saison, trié selon l'heure.
import * as B from './base.js';
import { autour } from './accueil.js';
import A from './ciel.js';
import { loin, selon, portraits } from './ailleurs.js';
const NUITG = new Set(['sphinx', 'noctuelles', 'geometres', 'papillons-nuit', 'chauves-souris', 'rapaces-nuit']), MAM = ['Mammalia', 'Aves', 'Reptilia', 'Amphibia'];
function moment(p, t = Date.now()) { const d = new Date(t); d.setHours(0, 0, 0, 0); const s = A.sunTimes(+d, p), H = 36e5; return t > s.up - 1.2 * H && t < s.up + 2 * H ? 'aube' : t > s.dn - 1.5 * H && t < s.dn + 1 * H ? 'soir' : t > s.up && t < s.dn ? 'jour' : 'nuit'; }
const PHRASE = { aube: ['C’est l’aube', 'Le meilleur moment. Les oiseaux chantent, et ceux de la nuit rentrent.'], jour: ['Il fait jour', 'Marche lentement, arrête-toi souvent.'], soir: ['Le soir tombe', 'Les mammifères sortent des bois. Reste à la lisière, sans bouger.'], nuit: ['Il fait nuit', 'Écoute d’abord. Une lumière rouge les dérange moins.'] };
export async function choix(X, p, n = 9, graine = '') {
  const la = loin(p), A2 = la ? [await selon(p, Date.now(), 'faune', X), await selon(p, Date.now(), 'flore', X)] : null, o = la ? { l: A2.flatMap(a => a.c ? [...a.c] : []) } : await autour(p, X, 5).catch(() => null), m = new Date().getMonth(), q = moment(p), ici = new Map(o?.l || []), C = X.C, L = [];
  if (la) n = 6; for (const r of la ? [...C.e, ...C.m || []] : C.e) { const v = ici.get(r[0]); if (la ? !v : !X.dedans(r) || !X.vignette(r) || !v && !(r[7] >> m & 1 && r[6] >= 2)) continue; const g = C.g[r[3]], t = X.etiq(r), noc = X.ordre(r, 'Strigiformes') || X.ordre(r, 'Chiroptera') || t.includes('nocturne') || g === 'Amphibia' || NUITG.has(X.GRP.g[X.GRP.e[r[0]]]?.[1]), diu = t.includes('diurne') || !noc && ['Insecta', 'Reptilia', 'Plantae', 'Fungi'].includes(g); let k = v ? 3 + Math.log2(1 + v) : Math.log2(1 + r[6]) * .5; if (q === 'nuit') k *= noc ? 1 : ['Plantae', 'Fungi'].includes(g) ? 1 : 0; else if (q === 'jour') k *= noc && !diu ? .1 : 1; else k *= noc ? 1.6 : ['Mammalia', 'Aves'].includes(g) ? 1.5 : .6; if (k) L.push([k, r, v]); }
  const tire = (f, n) => X.melange(L.filter(x => f(C.g[x[1][3]])).sort((a, b) => b[0] - a[0]).slice(0, n * 4).map(x => x[1]), graine + new Date().toDateString() + new Date().getHours()).slice(0, n), vu = new Map(L.map(x => [x[1][0], x[2]]));
  return { q, la, reel: la ? !!o.l.length : !!o, vu, betes: tire(g => MAM.includes(g), n), petits: tire(g => ['Insecta', 'Arachnida', 'Mollusca', 'Animalia'].includes(g), la ? 4 : 6), plantes: tire(g => ['Plantae', 'Fungi'].includes(g), la ? 4 : 6) };
}
export async function pageCroiser(b, X) {
  const { vue, esc, nom, MOIS } = X; vue.innerHTML = '<div class="w tete"><h1>Qui croiser maintenant</h1><p>Je regarde autour de toi…</p></div>';
  const pos = await Promise.race([X.positionne(), new Promise(r => setTimeout(r, 6000, null))]), p = pos || X.REG.balade || X.lieu(); let g = 0; const mo = MOIS[new Date().getMonth()];
  const rend = async () => {
    const c = await choix(X, { lat: +p.lat.toFixed(2), lon: +p.lon.toFixed(2) }, 9, 'g' + g), [t, d] = PHRASE[c.q], bloc = (h, l) => l.length ? `<section><h2>${h}</h2><div class="tr">${l.map(r => `<a href="#/e/${r[0]}">${X.vignette(r) ? `<img loading="lazy" crossorigin="anonymous" src="${X.vignette(r)}" alt="">` : `<span class="vide" data-po="${r[0]}"></span>`}<b>${esc(nom(r))}</b><small>${c.vu.get(r[0]) ? `noté ${c.vu.get(r[0])} fois à moins de ${c.la ? 50 : 5} km` : `déjà noté dans le département en ${mo}`}</small></a>`).join('')}</div></section>` : '';
    if (!location.hash.startsWith('#/croiser')) return;
    vue.innerHTML = `<div class="w tete"><h1>${t}</h1><p>${d}</p>${c.la && !c.reel ? '<p><b>Le réseau ne répond pas.</b> Loin du Pays basque, j’en ai besoin pour savoir qui vit ici. Réessaie dès que tu captes.</p>' : ''}${bloc(c.q === 'nuit' ? 'Dehors la nuit' : 'À guetter et à écouter', c.betes)}${bloc('Tout petit', c.petits)}${bloc('Sans bouger de place', c.plantes)}<button class="btn l" id="c-e" style="margin:20px 0">D’autres idées</button><p class="src">D’après les observations d’iNaturalist ${c.reel || c.la ? 'faites autour de toi en cette saison' : 'du département, car le réseau ne répond pas'}, et l’heure du soleil. ${pos ? '' : 'Ta position n’est pas connue, j’ai pris ton lieu de balade. '}Rien n’est promis : ce sont des vivants.</p></div>`;
    portraits(vue, X); document.querySelector('#c-e').onclick = () => { g++; rend(); scrollTo(0, 0); };
  }; await rend();
}
