// Loin du Pays basque : les animaux du monde, et ce qui est noté autour du lieu choisi (iNaturalist).
import * as B from './base.js';
export const loin = l => !!l && !(l.lat > 42.53 && l.lat < 43.85 && l.lon > -2.1 && l.lon < .35);
const JAMAIS = new Set(['Homo sapiens', 'Equus caballus', 'Equus ferus', 'Equus asinus', 'Equus mulus', 'Felis catus', 'Canis familiaris', 'Bos taurus', 'Bos indicus', 'Ovis aries', 'Capra hircus', 'Sus domesticus', 'Vicugna pacos', 'Lama glama', 'Cavia porcellus', 'Camelus dromedarius', 'Camelus bactrianus', 'Bubalus bubalis', 'Gallus gallus', 'Gallus domesticus', 'Mustela furo', 'Anser cygnoides']);
const API = 'https://api.inaturalist.org/v1/', LICS = 'cc0,cc-by,cc-by-nc,cc-by-sa,cc-by-nc-sa', FLORE = ['Plantae', 'Fungi', 'Protozoa', 'Chromista'];
let file = Promise.resolve(); const tour = f => { const p = file.then(f, f); file = p.then(() => new Promise(r => setTimeout(r, 350)), () => { }); return p; }; // une demande à la fois, pour rester poli
const lis = (u, q) => tour(async () => { const r = await fetch(API + u + '?' + new URLSearchParams(q)); if (!r.ok) throw new Error('iNaturalist ' + r.status); return r.json(); });
// Ajoute une espèce au catalogue de la séance. Elle n'entre jamais dans les listes du Pays basque.
export function ajoute(t, X, n = 0) { const v = X.parId.get(t.id); if (v) return v; if (JAMAIS.has(t.name) || X.GRP.ote.includes(t.id) || t.rank && t.rank !== 'species') return null; const g = X.C.g.indexOf(t.iconic_taxon_name); const r = [t.id, t.name, t.preferred_common_name || 0, g < 0 ? X.C.g.indexOf('Animalia') : g, (t.ancestor_ids || []).slice(1, -1), n || t.observations_count || 0, 0, 0, 0, 0, -1, null, 1]; X.parId.set(r[0], r); (X.C.m ||= []).push(r); X.oublie(); return r; }
let M; export const charge = X => M ||= fetch('donnees/monde.json').then(r => { if (!r.ok) throw 0; return r.json(); }).then(d => { for (const a in d.a) X.C.a[a] ||= d.a[a]; for (const [i, la, fr, g, a, n, k, p, t, mo, nf] of d.e) { const v = X.parId.get(i); if (v) { if (v[12] && v[11] === null) { v[4] = a; v[9] ||= p; v[10] = k; v[11] = t; } continue; } const r = [i, la, fr, g, a, n, 0, 0, mo || 0, p, k, t, 1, nf]; /* mo : mois dans le monde, nf : observations en France */ X.parId.set(i, r); X.C.m.push(r); } X.oublie(); }).catch(e => { M = null; throw e; });
// Ce qui a été noté autour d'un lieu, le mois d'avant, ce mois et le mois d'après. Rend une liste numéro → nombre, ou null sans réseau.
export async function alentour(l, quand, sorte, X, rayon = 50) {
  const m = new Date(quand || Date.now()).getMonth(), k = `alentour:${l.lat.toFixed(1)},${l.lon.toFixed(1)}:${m}:${sorte}:${rayon}`, g = await B.lis('reglages', k);
  if (g && Date.now() - g.le < 60 * 864e5) { for (const t of g.t || []) ajoute(t, X); return new Map(g.l); }
  try {
    const R = [], q = { lat: l.lat.toFixed(2), lng: l.lon.toFixed(2), radius: rayon, month: [m + 11, m, m + 1].map(x => x % 12 + 1).join(','), quality_grade: 'research', captive: 'false', locale: 'fr', per_page: 500, iconic_taxa: sorte === 'flore' ? 'Plantae,Fungi' : 'Aves,Mammalia,Reptilia,Amphibia,Insecta,Arachnida,Mollusca,Animalia' };
    for (let p = 1; p < 3; p++) { const d = await lis('observations/species_counts', { ...q, page: p }); R.push(...d.results); if (p * 500 >= d.total_results) break; }
    const t = []; for (const x of R) if (!X.parId.has(x.taxon.id) && ajoute(x.taxon, X)) t.push((({ id, name, preferred_common_name, iconic_taxon_name, ancestor_ids, rank }) => ({ id, name, preferred_common_name, iconic_taxon_name, ancestor_ids, rank }))(x.taxon));
    const o = R.map(x => [x.taxon.id, x.count]); await B.mets('reglages', { le: Date.now(), l: o, t }, k); return new Map(o);
  } catch { return g ? new Map(g.l) : null; }
}
// Cherche un nom dans tout le vivant, quand l'appli ne le connaît pas.
export async function cherche(q, X) { try { const d = await lis('taxa/autocomplete', { q, locale: 'fr', rank: 'species', is_active: 'true', per_page: 8 }); return d.results.map(t => ajoute(t, X)).filter(Boolean); } catch { return []; } }
// Une photo libre, d'un animal marqué vivant.
export async function portrait(r, X) {
  if (r[9]) return true; const k = 'portrait:' + r[0], g = await B.lis('reglages', k); if (g) { r[9] = g.p; return !!g.p; }
  try { const bete = !FLORE.includes(X.C.g[r[3]]), d = await lis('observations', { taxon_id: r[0], photo_license: LICS, quality_grade: 'research', order_by: 'votes', per_page: 5, ...(bete ? { term_id: 17, term_value_id: 18 } : {}) }); for (const o of d.results) { const p = o.photos[0], c = X.C.k.indexOf(p?.license_code); if (c < 0 || !/open-data/.test(p.url)) continue; r[9] = [p.id, p.url.split('?')[0].split('.').pop(), (p.attribution || '').replace(/^\(c\)\s*/, '').split(/, some rights| \(CC|, no rights|, uploaded/)[0].trim(), c]; break; } await B.mets('reglages', { p: r[9] || 0 }, k); return !!r[9]; } catch { return false; }
}
// Pour les listes : remplit les photos qui manquent, une par une.
export async function portraits(zone, X) { for (const e of zone.querySelectorAll('[data-po]')) { if (!e.isConnected) return; const r = X.parId.get(+e.dataset.po); if (r && await portrait(r, X) && e.isConnected) { const i = document.createElement('img'); i.crossOrigin = 'anonymous'; i.src = X.vignette(r); i.alt = ''; e.replaceWith(i); } } }
// Une voix jamais notée autour du lieu est très probablement une erreur.
export const poids = q => q === null ? .7 : q ? 1 : .3;
// Le poids d'une voix ou d'une photo selon le lieu : `null` si on est au Pays basque.
export async function selon(l, quand, sorte, X) { if (!loin(l)) return null; await charge(X).catch(() => { }); const c = await alentour(l, quand, sorte, X); return { c, n: r => c ? c.get(r[0]) || 0 : null, dit: r => !c ? 'Sans réseau, je ne sais pas s’il vit près de ce lieu' : c.get(r[0]) ? `Noté ${c.get(r[0]).toLocaleString('fr-FR')} fois à moins de 50 km de ce lieu, en cette saison` : 'Jamais noté à moins de 50 km de ce lieu en cette saison' }; }
