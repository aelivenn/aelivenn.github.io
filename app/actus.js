// Actualités : recherches, inventaires, cartographie, appels à observations. Relues à la main, chacune avec sa source.
import * as B from './base.js';
let L; export const actus = async () => L ||= (await (await fetch('donnees/actualites.json')).json()).filter(a => !a.fin || new Date(a.fin) > Date.now());
export async function pageActus(X) {
  const { vue, esc } = X, l = await actus(), T = ['Tout', ...new Set(l.map(a => a.g))]; let f = 'Tout';
  const rend = () => { document.querySelector('#ac').innerHTML = l.filter(a => f === 'Tout' || a.g === f).map(a => `<article class="actu"><p class="petit"><b>${esc(a.g)}</b> · ${esc(a.z)}</p><h2>${esc(a.t)}</h2><p>${esc(a.x)}</p><p class="petit">${esc(a.s)}${a.d ? ', ' + new Date(a.d).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' }) : ''}</p><div class="rang"><a class="btn" href="${a.u}" target="_blank" rel="noopener">Lire à la source</a></div></article>`).join(''); };
  vue.innerHTML = `<div class="w tete"><h1>Actualités</h1><p>Recherches, inventaires et appels à observations, d'abord pour ton territoire.</p><div class="puces" id="af">${T.map(t => `<button aria-pressed="${t === f}">${esc(t)}</button>`).join('')}</div><div id="ac"></div><p class="src">Liste relue à la main le 31 décembre 2026. Elle ne se met pas encore à jour toute seule.</p></div>`; rend();
  document.querySelector('#af').onclick = e => { const b = e.target.closest('button'); if (!b) return; f = b.textContent; document.querySelectorAll('#af button').forEach(x => x.setAttribute('aria-pressed', x === b)); rend(); };
  B.mets('reglages', l[0]?.t, 'actu-vue');
}
