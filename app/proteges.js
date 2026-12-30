// Espèces protégées, par territoire. Le statut vient des arrêtés officiels ; la présence, d'iNaturalist.
import * as B from './base.js';
import { mesLieux } from './lieux.js';
import { balade } from './accueil.js';
let P; export const listeP = async () => P ||= await (await fetch('donnees/proteges.json')).json();
export async function protection(id) { const p = await listeP(), k = p.e[id]; return k === undefined ? null : p.t[k]; }
let zone = 0, sorte = '';
async function presents(z, ids) { const cle = `prot:${z.lat},${z.lon}`, g = await B.lis('reglages', cle); if (g && Date.now() - g.le < 14 * 864e5) return new Map(g.l); const l = []; for (let i = 0; i < ids.length; i += 200) { const r = await fetch(`https://api.inaturalist.org/v1/observations/species_counts?lat=${z.lat}&lng=${z.lon}&radius=10&per_page=500&taxon_id=${ids.slice(i, i + 200).join(',')}`); if (!r.ok) throw r.status; l.push(...(await r.json()).results.map(x => [x.taxon.id, x.count])); await new Promise(r => setTimeout(r, 1000)); } await B.mets('reglages', { le: Date.now(), l }, cle); return new Map(l); }
export async function proteges(X) {
  const { vue, esc, C, parId } = X, p = await listeP(), Z = [{ nom: 'Tout le département' }, balade(X.REG), ...(await mesLieux()).filter(l => l.nom)], ids = Object.keys(p.e).map(Number).filter(i => parId.has(i)); if (!Z[zone]) zone = 0;
  const S = [['', 'Tout'], ['Aves', 'Oiseaux'], ['Mammalia', 'Mammifères'], ['Reptilia', 'Reptiles'], ['Amphibia', 'Amphibiens'], ['Insecta', 'Insectes'], ['Plantae', 'Plantes']];
  vue.innerHTML = `<div class="w tete"><h1>Espèces protégées</h1><p>Interdit de les capturer, de les cueillir, de les déranger exprès ou d'abîmer leur nid. Une photo de loin, c'est parfait.</p><h3>Territoire</h3><div class="puces" id="pz">${Z.map((z, i) => `<button data-i="${i}" aria-pressed="${i === zone}">${esc(z.nom)}</button>`).join('')}<button data-ici aria-pressed="false">Autour de moi</button></div><div class="puces" id="ps">${S.map(([k, t]) => `<button data-s="${k}" aria-pressed="${k === sorte}">${t}</button>`).join('')}</div><p class="petit" id="pn"></p><ul class="liste" id="pl"></ul><p class="src">${[...new Map(p.t.map(t => [t[2], t])).values()].map(t => `<a href="${t[2]}" target="_blank" rel="noopener">${maj(t[1])}</a>`).join('. ')}. Listes lues le 31 décembre 2026. Quand un arrêté ne protège qu'une sous-espèce, l'espèce n'est pas marquée ici. Les dauphins relèvent d'un autre texte. La liste des plantes de Nouvelle-Aquitaine est en cours de révision.</p></div>`;
  const rend = async () => {
    const n = document.querySelector('#pn'), z = Z[zone]; let ou = null; if (z.lat) { n.textContent = 'Je regarde ce qui a été vu à moins de 10 km…'; try { ou = await presents(z, ids); } catch { n.textContent = 'Il faut du réseau pour ce territoire. Voici tout le département.'; } }
    if (!n.isConnected || Z[zone] !== z) return; const l = ids.map(i => parId.get(i)).filter(r => (!sorte || C.g[r[3]] === sorte) && (!ou || ou.has(r[0]))).sort((a, b) => (ou ? ou.get(b[0]) - ou.get(a[0]) : b[6] - a[6]));
    if (ou || !z.lat) n.textContent = `${l.length} espèces protégées${ou ? ' déjà notées à moins de 10 km' : ' dans les Pyrénées-Atlantiques'}.`;
    document.querySelector('#pl').innerHTML = l.map(r => `<li><a href="#/e/${r[0]}">${X.img(r, 'small')}<span><b>${esc(X.nom(r))}</b><span class="latin">${esc(r[1])}</span><span class="petit">Protection : ${p.t[p.e[r[0]]][0]}. ${ou ? `${ou.get(r[0])} observation${ou.get(r[0]) > 1 ? 's' : ''} autour` : X.combien(r)}</span></span></a></li>`).join('');
  };
  document.querySelector('#pz').onclick = async e => { const b = e.target.closest('button'); if (!b) return; if ('ici' in b.dataset) { b.textContent = 'Je cherche…'; const q = await X.positionne(); b.textContent = 'Autour de moi'; if (!q) return X.mot('Position introuvable.'); Z.push({ nom: 'Autour de moi', lat: +q.lat.toFixed(2), lon: +q.lon.toFixed(2) }); zone = Z.length - 1; } else zone = +b.dataset.i; document.querySelectorAll('#pz button').forEach(x => x.setAttribute('aria-pressed', x === b)); rend(); };
  document.querySelector('#ps').onclick = e => { const b = e.target.closest('button'); if (!b) return; sorte = b.dataset.s; document.querySelectorAll('#ps button').forEach(x => x.setAttribute('aria-pressed', x === b)); rend(); }; rend();
}
const maj = t => t[0].toUpperCase() + t.slice(1);
