// « Mes endroits » : toutes les zones enregistrées, sur leur propre page. Un appui long, ou la croix, pour en supprimer une.
import * as ZO from './zone.js';
import { choisirSurCarte, tousLieux, supprimeLieu, meme } from './lieux.js';
import { loin } from './ailleurs.js';
// Appui long, qui ne déclenche pas l'appui simple juste après.
export function appuiLong(z, choix, fait) {
  let t, x, y, long = false; const stop = () => clearTimeout(t);
  z.addEventListener('pointerdown', e => { const b = e.target.closest(choix); long = false; if (!b) return; x = e.clientX; y = e.clientY; t = setTimeout(() => { long = true; navigator.vibrate?.(35); fait(b); }, 550); });
  z.addEventListener('pointermove', e => { if (Math.hypot(e.clientX - x, e.clientY - y) > 12) stop(); }); for (const k of ['pointerup', 'pointercancel', 'scroll']) z.addEventListener(k, stop, { passive: true });
  z.addEventListener('click', e => { if (long) { e.preventDefault(); e.stopImmediatePropagation(); long = false; } }, true); z.addEventListener('contextmenu', e => { if (e.target.closest(choix)) e.preventDefault(); });
}
export function demande(X, nom, oui) { // une seule question, en bas de l'écran
  document.querySelector('.ask')?.remove(); const d = document.body.appendChild(Object.assign(document.createElement('div'), { className: 'ask' })); d.setAttribute('role', 'alertdialog');
  d.innerHTML = `<div><b>Supprimer « ${X.esc(nom)} » ?</b><p>Tes observations ne sont pas touchées.</p><div class="rang"><button class="btn p" data-o>Supprimer</button><button class="btn" data-n>Garder</button></div></div>`;
  d.onclick = async e => { if (e.target.closest('[data-o]')) { await oui(); d.remove(); } else if (e.target === d || e.target.closest('[data-n]')) d.remove(); }; d.querySelector('[data-n]').focus(); addEventListener('hashchange', () => d.remove(), { once: true });
}
const vue2 = z => { const P = z.g[0] || [], x = P.map(p => p[0]), y = P.map(p => p[1]), k = Math.cos((y[0] || 45) * Math.PI / 180), a = Math.min(...x), b = Math.max(...x), c = Math.min(...y), d = Math.max(...y), s = 40 / Math.max((b - a) * k, d - c, 1e-6); return `<svg viewBox="-24 -24 48 48" aria-hidden="true"><path d="M${P.map(p => `${((p[0] - (a + b) / 2) * k * s).toFixed(1)} ${(-(p[1] - (c + d) / 2) * s).toFixed(1)}`).join('L')}Z"/></svg>`; };
export async function pageEndroits(X) {
  const { vue, esc } = X, L = await ZO.zones(), A = (await tousLieux(X)).filter(l => !L.some(z => meme(z.nom, l.nom)));
  vue.innerHTML = `<div class="w tete"><div class="fil"><a href="#/explorer">Explorer</a></div><h1>Mes endroits</h1>${L.length ? '<p>Touche un endroit pour voir qui y vit. Appuie longtemps dessus pour le supprimer.</p>' : '<p>Aucun endroit enregistré. Cherche un parc, une ville ou un village, ou dessine ta zone sur la carte.</p>'}<div class="ends">${L.map((z, i) => `<div class="end"><button data-i="${i}">${vue2(z)}<span><b>${esc(z.nom)}</b><small>${z.n.size.toLocaleString('fr-FR')} espèces, ${ZO.km2(z.g).toLocaleString('fr-FR')} km²${ZO.Z?.nom === z.nom ? '. Choisi en ce moment' : ''}</small></span></button><button class="x" data-x="${i}" aria-label="Supprimer ${esc(z.nom)}"><svg viewBox="0 0 24 24"><path d="m7 7 10 10M17 7 7 17"/></svg></button></div>`).join('')}</div><a class="btn p l" href="#/carte">Ajouter un endroit</a>${A.length ? `<h2 style="margin-top:30px">Lieux de tes observations</h2><div class="ends pts">${A.map((l, i) => `<div class="end"><button data-l="${i}"><svg viewBox="-24 -24 48 48" aria-hidden="true"><circle r="7"/></svg><span><b>${esc(l.nom)}</b><small>${l.lat}, ${l.lon}</small></span></button><button class="x" data-y="${i}" aria-label="Supprimer ${esc(l.nom)}"><svg viewBox="0 0 24 24"><path d="m7 7 10 10M17 7 7 17"/></svg></button></div>`).join('')}</div>` : ''}</div>`;
  const Y = vue.querySelector('.pts'), otl = i => demande(X, A[i].nom, async () => { await supprimeLieu(X, A[i].nom); pageEndroits(X); }); if (Y) { appuiLong(Y, '[data-l]', b => otl(+b.dataset.l)); Y.addEventListener('click', e => { const y = e.target.closest('[data-y]'); if (y) otl(+y.dataset.y); else if (e.target.closest('[data-l]')) location.hash = '#/lieux'; }); }
  const E = vue.querySelector('.ends'), ote = i => demande(X, L[i].nom, async () => { await ZO.oublie(L[i].nom); if (!ZO.Z) X.sansZone(); pageEndroits(X); }); appuiLong(E, '[data-i]', b => ote(+b.dataset.i));
  E.addEventListener('click', async e => { const x = e.target.closest('[data-x]'), b = e.target.closest('[data-i]'); if (x) return ote(+x.dataset.x); if (b) { await ZO.choisit(L[+b.dataset.i]); location.hash = '#/explorer/zone'; } });
}
// Première ouverture : on demande où est la personne, au lieu de supposer.
export function ouEsTu(boite, X, fini) {
  boite.innerHTML = '<div class="ouestu"><h2>Tu es où ?</h2><p>Pour la météo, le ciel et les espèces près de toi. Ta réponse reste dans ton téléphone.</p><div class="rang"><button class="btn p" data-a="ici">Me localiser</button><button class="btn" data-a="carte">Choisir une ville</button><button class="btn" data-a="non">Plus tard</button></div><p class="petit" id="o-e"></p></div>';
  boite.onclick = async e => { const b = e.target.closest('[data-a]'); if (!b) return; const dit = t => { const z = boite.querySelector('#o-e'); if (z) z.textContent = t; }; await X.regle('accueilli', 1); if (b.dataset.a === 'non') return fini();
    let p; if (b.dataset.a === 'ici') { dit('Je cherche…'); p = await X.positionne(); if (!p) return dit('Position introuvable. Choisis une ville à la place.'); const { commune } = await import('./album.js'); p = { lat: p.lat, lon: p.lon, nom: await Promise.race([commune(p), new Promise(r => setTimeout(r, 4000, null))]) || 'Chez toi' }; } else { p = await choisirSurCarte(null, X); if (!p) return; p = { lat: p.lat, lon: p.lon, nom: p.nom || 'Chez toi' }; }
    await X.regle('lieu', p); await X.regle('balade', p); await X.regle('meteo', p);
    if (loin(p)) { dit(`Je cherche qui vit autour de ${p.nom}. Ça peut prendre une minute.`); try { const z = await ZO.explore(`Autour de ${p.nom}`, ZO.rond(p.lat, p.lon, 20), X, n => dit(`${n.toLocaleString('fr-FR')} espèces trouvées autour de ${p.nom}…`)); await ZO.choisit(z); X.surZone(); } catch (x) { console.error(x); } }
    fini(); };
}
