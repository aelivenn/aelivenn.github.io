// Une zone : un lieu cherché par son nom, ou dessiné au doigt. On demande à GBIF tout ce qui y a été noté.
import * as B from './base.js';
const lis = (u, t = 9000) => fetch(u, { signal: AbortSignal.timeout?.(t) }).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
export let Z = null; // la zone choisie : { nom, g: [[[lon, lat]…]…], n: Map(espèce → nombre), total, mois: { numéro: Map } }
const vers = z => z && { ...z, base: undefined, moi: undefined, moisMoi: undefined, n: [...(z.base || z.n)], mois: Object.fromEntries(Object.entries(z.mois).map(([k, v]) => [k, [...v]])) }, de = z => z && { ...z, n: new Map(z.n), mois: Object.fromEntries(Object.entries(z.mois || {}).map(([k, v]) => [k, new Map(v)])) };
export const rouvre = async () => Z = de(await B.lis('reglages', 'zone')) || null;
export const zones = async () => (await B.lis('reglages', 'zones') || []).map(de).map(mele);
/* ---------- Ses propres observations ---------- */
// Elles ne sont jamais recopiées dans la zone : on les compte à chaque ouverture. Donc pas de doublon, et une observation corrigée ou supprimée se corrige partout.
let OBS = [], LIENS = {}; const cle = t => plat(t).replace(/[^a-z0-9]+/g, ' ').trim(), idZ = z => z.le || cle(z.nom), cleO = o => o.lieu?.nom ? cle(o.lieu.nom) : 'o' + o.id;
export async function relis() { OBS = (await B.tout('obs')).filter(o => o.e?.i && o.lieu); LIENS = await B.lis('reglages', 'liens') || {}; if (Z) mele(Z); }
export const parMoi = i => OBS.filter(o => o.e.i === i).length;
export const notesDans = (i, z) => OBS.filter(o => o.e.i === i && sienne(o, z));
export const mesNotes = nom => OBS.filter(o => o.lieu.nom && cle(o.lieu.nom) === cle(nom));
const dedans = (y, x, g) => g.some(r => { let k = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) { const [a, b] = r[i], [c, d] = r[j]; if (b > y !== d > y && x < (c - a) * (y - b) / (d - b) + a) k = !k; } return k; });
// Distance au bord de la zone, en km. 0 : dedans.
export function ecart(l, z) { const { lat: y, lon: x } = l; if (y == null || x == null) return Infinity; if (dedans(y, x, z.g)) return 0; const k = Math.cos(y * Math.PI / 180) * 111.32; let m = Infinity; for (const r of z.g) for (let i = 1; i < r.length; i++) { const a = [(r[i - 1][0] - x) * k, (r[i - 1][1] - y) * 111.32], b = [(r[i][0] - x) * k, (r[i][1] - y) * 111.32], d = [b[0] - a[0], b[1] - a[1]], t = Math.max(0, Math.min(1, -(a[0] * d[0] + a[1] * d[1]) / (d[0] ** 2 + d[1] ** 2 || 1))); m = Math.min(m, Math.hypot(a[0] + t * d[0], a[1] + t * d[1])); } return m; }
const sienne = (o, z) => { const l = LIENS[cleO(o) + '|' + idZ(z)]; return l === 1 || l !== 0 && (cle(o.lieu.nom) === cle(z.nom) || ecart(o.lieu, z) <= Math.min(.25, (o.lieu.pr || 0) / 1000)); };
function mele(z) { z.base ||= z.n; z.n = new Map(z.base); z.moi = new Map(); z.moisMoi = {}; for (const o of OBS) if (sienne(o, z)) { const i = o.e.i; z.moi.set(i, (z.moi.get(i) || 0) + 1); z.n.set(i, (z.n.get(i) || 0) + 1); (z.moisMoi[new Date(o.quand).getMonth() + 1] ||= new Set()).add(i); } return z; }
export const lie = async (k, z, v) => { const l = await B.lis('reglages', 'liens') || {}; if (v === null) delete l[k + '|' + idZ(z)]; else l[k + '|' + idZ(z)] = v; await B.mets('reglages', l, 'liens'); await relis(); };
export const lien = (nom, z) => { const o = mesNotes(nom)[0]; return o ? sienne(o, z) : LIENS[cle(nom) + '|' + idZ(z)] === 1; }, cleNom = cle;
// Ses notes prises tout près d'un endroit, mais sous un autre nom : on demandera une fois si c'est le même.
export function aRanger(L) {
  const o = [], vus = new Set(); for (const x of OBS) { const k = cleO(x); if (vus.has(k)) continue; vus.add(k); const mots = cle(x.lieu.nom).split(' ').filter(w => w.length > 3 && !/^(foret|bois|parc|lieu|zone|jardin|vers|plage|chemin|etang|autour)$/.test(w));
    const c = L.filter(z => LIENS[k + '|' + idZ(z)] === undefined && !sienne(x, z)).map(z => [ecart(x.lieu, z), z, mots.some(w => cle(z.nom).split(' ').includes(w))]).filter(([d, , m]) => d < (m ? 8 : 1.2)).sort((a, b) => b[2] - a[2] || a[0] - b[0])[0]; if (c) o.push({ k, nom: x.lieu.nom || '', z: c[1], d: c[0], l: OBS.filter(y => cleO(y) === k) }); } return o;
}
// Le même nom peut servir plusieurs fois : c'est son numéro, pas son nom, qui désigne une zone. Les notes comptées sous l'ancien nom le restent.
export async function renomme(z, nouveau) { const l = await B.lis('reglages', 'zones') || [], x = l.find(y => idZ(y) === idZ(z)), li = await B.lis('reglages', 'liens') || {}, avant = idZ(z), k = cle(z.nom); if (!x) return; x.le ||= Date.now(); for (const c in li) if (c.endsWith('|' + avant) && avant !== x.le) { li[c.slice(0, c.lastIndexOf('|') + 1) + x.le] = li[c]; delete li[c]; } if (OBS.some(o => cleO(o) === k) && li[k + '|' + x.le] === undefined) li[k + '|' + x.le] = 1; await B.mets('reglages', li, 'liens'); x.nom = nouveau; await B.mets('reglages', l, 'zones'); if (Z && idZ(Z) === avant) { Z.nom = nouveau; Z.le = x.le; await B.mets('reglages', vers(Z), 'zone'); } await relis(); }
export async function choisit(z) { Z = mele(z); await B.mets('reglages', vers(z), 'zone'); const l = (await B.lis('reglages', 'zones') || []).filter(x => !pareil(x, z)); l.unshift(vers(z)); await B.mets('reglages', l.slice(0, 60), 'zones'); }
const pareil = (a, b) => idZ(a) === idZ(b) || a.nom === b.nom && JSON.stringify(a.g) === JSON.stringify(b.g);
export const choisie = z => !!Z && pareil(Z, z);
export const oublie = async z => { const non = x => typeof z === 'string' ? x.nom === z : pareil(x, z); await B.mets('reglages', (await B.lis('reglages', 'zones') || []).filter(x => !non(x)), 'zones'); if (Z && non(Z)) { Z = null; await B.ote('reglages', 'zone'); } };
/* ---------- Formes ---------- */
const aire = r => { let s = 0; for (let i = 0, j = r.length - 1; i < r.length; j = i++) s += r[j][0] * r[i][1] - r[i][0] * r[j][1]; return s / 2; };
function simple(P, e) { if (P.length < 3) return P; const [a, b] = [P[0], P.at(-1)], dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy); let m = 0, k = 0; for (let i = 1; i < P.length - 1; i++) { const d = L ? Math.abs(dy * (P[i][0] - a[0]) - dx * (P[i][1] - a[1])) / L : Math.hypot(P[i][0] - a[0], P[i][1] - a[1]); if (d > m) { m = d; k = i; } } return m > e ? [...simple(P.slice(0, k + 1), e).slice(0, -1), ...simple(P.slice(k), e)] : [a, b]; }
// Au plus une centaine de points, sinon l'adresse envoyée devient trop longue.
export function allege(R) { R = R.map(r => { r = r.map(p => [+p[0], +p[1]]); const a = r[0], b = r.at(-1); if (a[0] !== b[0] || a[1] !== b[1]) r.push([...a]); return r; }).filter(r => r.length > 3).sort((a, b) => Math.abs(aire(b)) - Math.abs(aire(a))); if (!R.length) return []; const g = Math.abs(aire(R[0])); R = R.filter(r => Math.abs(aire(r)) > g * .01).slice(0, 8); const t = Math.sqrt(g); let e = t * .002, o; do { o = R.map(r => { const m = r.length >> 1; return [...simple(r.slice(0, m + 1), e).slice(0, -1), ...simple(r.slice(m), e)]; }).filter(r => r.length > 3); e *= 1.5; } while (o.reduce((a, r) => a + r.length, 0) > 110 && e < t); return o.map(r => (aire(r) < 0 ? r.reverse() : r).map(p => [+p[0].toFixed(4), +p[1].toFixed(4)])); }
export const anneaux = g => !g ? [] : g.type === 'Polygon' ? [g.coordinates[0]] : g.type === 'MultiPolygon' ? g.coordinates.map(p => p[0]) : g.type === 'GeometryCollection' ? g.geometries.flatMap(anneaux) : [];
export const rond = (lat, lon, km) => [Array.from({ length: 37 }, (_, i) => { const a = i / 36 * 2 * Math.PI; return [lon + Math.cos(a) * km / 111.3 / Math.cos(lat * Math.PI / 180), lat + Math.sin(a) * km / 111.3]; })];
export const hectares = R => Math.round(R.reduce((s, r) => s + Math.abs(aire(r)) * 1239000 * Math.cos(r[0][1] * Math.PI / 180), 0));
export const km2 = R => Math.round(R.reduce((s, r) => s + Math.abs(aire(r)) * 12390 * Math.cos(r[0][1] * Math.PI / 180), 0));
export const wkt = R => { const p = r => `((${r.map(c => c.join(' ')).join(',')}))`; return R.length === 1 ? 'POLYGON' + p(R[0]) : `MULTIPOLYGON(${R.map(p).join(',')})`; };
/* ---------- Qui y vit ---------- */
// GBIF refuse les questions trop rapprochées (réponse 429). Une seule à la fois, un peu espacées ; après un refus, on attend plus longtemps et on ralentit.
let filG = Promise.resolve(), pasG = 350; const doux = f => { const p = filG.then(f); filG = p.catch(() => { }).then(() => new Promise(r => setTimeout(r, pasG))); return p; };
let NOMS_L; function parNom(X) { if (NOMS_L?.n === X.C.m.length) return NOMS_L; const M = new Map(), S = X.synonymes(); for (const r of [...X.C.e, ...X.C.m]) M.set(r[1].toLowerCase(), r[0]); for (const [i, l] of S) for (const n of l) { const k = n.toLowerCase(); if (!M.has(k)) M.set(k, +i); } M.n = X.C.m.length; return NOMS_L = M; }
const GROUPES = [[44], [216], [6], [5], [52, 367, 229, 361, 360, 10713444, 42, 43, 50, 105, 7, 4]]; // vertébrés, insectes, plantes, champignons, le reste
async function especes(R, X, mois, suivi) {
  const P = parNom(X), N = new Map(), MAX = 10000; let total = 0;
  const page = async (d, k) => { for (let e = 0; ; e++) try { const u = new URLSearchParams({ limit: 0, facet: 'scientificName', facetLimit: 1000, facetOffset: d, facetMincount: 1, year: '2010,' + new Date().getFullYear(), geometry: wkt(R), hasGeospatialIssue: 'false', occurrenceStatus: 'PRESENT', ...(mois ? { month: mois } : {}) }); for (const x of k || []) u.append('taxonKey', x); return await doux(() => lis('https://api.gbif.org/v1/occurrence/search?' + u, 45000)); } catch (x) { const trop = x.message === '429'; if (e > (trop ? 7 : 3)) throw x; if (trop) pasG = Math.min(2500, pasG * 1.6); await new Promise(r => setTimeout(r, Math.min(15000, 1500 * 2 ** e))); } };
  const tout = async (k, stop) => { const L = new Map(); for (let d = 0; d <= MAX; d += 1000) { const j = await page(d, k), l = j.facets?.[0]?.counts || []; if (!k) total = j.count; for (const { name, count } of l) { const m = /^([A-Z][a-zë-]+) (?:\([A-Z][a-z]+\) )?([a-zë-]+)/.exec(name); if (!m || name.includes('×')) continue; const i = P.get((m[1] + ' ' + m[2]).toLowerCase()); if (i) L.set(i, (L.get(i) || 0) + count); } for (const [i, n] of L) N.set(i, Math.max(n, N.get(i) || 0)); suivi?.(N.size); if (l.length < 1000) return true; if (stop && d >= stop) return false; } return true; };
  // Une grande zone a trop de noms pour une seule liste : on redemande grand groupe par grand groupe.
  if (!await tout(null, 3000)) { const G = [...GROUPES], un = async () => { for (let k; k = G.shift();) await tout(k); }; await Promise.all([un(), un(), un()]); }
  return { N, total };
}
export async function explore(nom, R, X, suivi) { await X.monde(); const g = allege(R); if (!g.length) throw new Error('forme vide'); const { N, total } = await especes(g, X, 0, suivi); return { nom, g, n: N, total, mois: {}, le: Date.now(), an: 2010 }; }
// Un micro à chauves-souris envoie cent fois la même soirée. Même jour, même endroit (à 100 m), même organisme : une seule observation.
export const memeObs = o => `${(o.eventDate || '').slice(0, 10)}|${(+o.decimalLatitude).toFixed(3)}|${(+o.decimalLongitude).toFixed(3)}|${o.datasetKey}`;
export function unique(L) { const M = new Map(), r = []; for (const o of L) { if (o.moi || o.decimalLatitude === undefined) { r.push(o); continue; } const k = memeObs(o), x = M.get(k); if (!x) { const y = { ...o }; M.set(k, y); r.push(y); } else if (x.eventDate !== o.eventDate) x.eventDate = (x.eventDate || '').slice(0, 10); } return r; }
// En fond, après l'affichage : on relit la zone et on corrige les nombres. Petite zone : tout. Grande zone : les chauves-souris, où presque tout se répète.
let trieur = null; export function trie(X) {
  const z = Z; if (!z || z.net === 2 && z.an === 2010 || trieur === z || !navigator.onLine) return; trieur = z; return (async () => {
    await X.monde();
    const P = parNom(X), page = (p, o) => doux(() => lis('https://api.gbif.org/v1/occurrence/search?' + new URLSearchParams({ geometry: wkt(z.g), hasGeospatialIssue: 'false', occurrenceStatus: 'PRESENT', limit: 300, offset: o, year: '2010,' + new Date().getFullYear(), ...p }), 45000)), sur = async (p, o) => { for (let e = 0; ; e++) try { return await page(p, o); } catch (x) { if (e > 4) throw x; if (x.message === '429') pasG = Math.min(2500, pasG * 1.6); await new Promise(r => setTimeout(r, 2000 * 2 ** e)); } }, S = new Map();
    const lit = async (p, max) => { const L = []; for (let o = 0; o < max; o += 300) { const d = await sur(p, o); L.push(...d.results.map(r => ({ n: r.species, decimalLatitude: r.decimalLatitude, decimalLongitude: r.decimalLongitude, eventDate: r.eventDate, datasetKey: r.datasetKey, y: r.year }))); if (d.endOfRecords) return L; } return null; };
    const range = L => { for (const o of L) { const i = o.n && P.get(o.n.toLowerCase()); if (!i) continue; const s = S.get(i) || [new Set(), new Set()]; S.set(i, s); s[o.y >= 2010 ? 0 : 1].add(memeObs(o)); } };
    const pose = async net => { for (const [i, [a, b]] of S) if ((z.base || z.n).has(i)) (z.base || z.n).set(i, a.size); z.net = net; mele(z); X.nette?.(); if (Z === z) await B.mets('reglages', vers(z), 'zone'); const l = await B.lis('reglages', 'zones') || [], x = l.findIndex(y => pareil(y, z)); if (x >= 0) { l[x] = vers(z); await B.mets('reglages', l, 'zones'); } };
    // Zones gardées avant le 2 janvier 2027 : elles comptaient aussi les notes d'avant 2010, que les fiches ne montrent pas. On les recompte.
    if (z.an !== 2010) { const { N, total } = await especes(z.g, X, 0); z.base = N; z.n = new Map(N); z.total = total; z.mois = {}; z.an = 2010; z.net = 0; }
    if (!z.net) { const L = await lit({ taxonKey: 734 }, 15000); if (L) range(L); await pose(1); } // 1 : chauves-souris faites
    if (z.total <= 12000) { S.clear(); const L = await lit({}, 12600); if (L) range(L); } await pose(2);
  })().catch(e => console.error(e)).finally(() => { trieur = null; });
}
// Tant que la zone n'est pas relue, le nombre brut des chauves-souris serait faux : on ne le montre pas.
export const brut = r => !!Z && !Z.net && (r[4] || []).includes(40268) && (Z.n.get(r[0]) || 0) > 3;
export async function ceMois(X) { const m = new Date().getMonth() + 1; if (!Z || Z.mois[m]) return; const { N } = await especes(Z.g, X, m); Z.mois[m] = N; await B.mets('reglages', vers(Z), 'zone'); }
/* ---------- Trouver un lieu et son contour ---------- */
const GENRE = p => p.admin_level === 0 ? 'Pays' : p.admin_level === 10 ? 'Région' : p.admin_level === 20 ? 'Département' : p.place_type === 101 || /natura 2000/i.test(p.name) ? 'Site Natura 2000' : p.place_type === 100 ? 'Parc ou réserve' : p.admin_level ? 'Commune' : 'Lieu';
const plat = s => (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
export async function suggere(q) {
  const [c, p] = await Promise.all([lis('https://geo.api.gouv.fr/communes?' + new URLSearchParams({ nom: q, fields: 'nom,departement,contour', boost: 'population', limit: 4 })).catch(() => []), lis('https://api.inaturalist.org/v1/places/autocomplete?' + new URLSearchParams({ q, per_page: 10 })).then(d => d.results).catch(() => [])]), k = plat(q);
  const C = (Array.isArray(c) ? c : []).filter(x => x.contour).map(x => ({ n: x.nom, d: `Commune, ${x.departement?.nom || ''}`, g: anneaux(x.contour), s: plat(x.nom) === k ? 3 : 1 })), deja = new Set(C.map(x => plat(x.n)));
  const P = p.filter(x => x.geometry_geojson && x.bbox_area > 1e-6 && !/^SE |^BioBlitz|project|TDWG/i.test(x.name)).map(x => ({ n: x.name.replace(/, FR$/, ''), d: GENRE(x) + (/, FR$|^FR$/.test(x.display_name) ? '' : x.display_name.includes(',') ? ', ' + x.display_name.split(', ').slice(1).join(', ') : ''), g: anneaux(x.geometry_geojson), s: /Pays|Région|Département|Parc/.test(GENRE(x)) ? 2 + (plat(x.name) === k ? 1 : plat(x.name).includes(k) ? .5 : 0) + Math.min(.45, Math.log10(1 + x.bbox_area * 100) / 5) + (/^parc na/i.test(x.name) ? .3 : 0) : .5 })).filter(x => !(x.s < 1 && deja.has(plat(x.n)))); return [...C, ...P].sort((a, b) => b.s - a.s).slice(0, 9);
}
export async function partout(q) { const l = await lis('https://nominatim.openstreetmap.org/search?' + new URLSearchParams({ q, format: 'jsonv2', polygon_geojson: 1, polygon_threshold: .001, limit: 8, 'accept-language': 'fr' }), 15000); return l.map(x => { const g = anneaux(x.geojson), nom = x.display_name.split(',')[0]; return { n: nom, d: x.display_name.split(', ').slice(1, 4).join(', '), g: g.length ? g : rond(+x.lat, +x.lon, 3), rond: !g.length }; }); }
