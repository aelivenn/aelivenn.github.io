// Le moteur des fiches. Le même code tourne dans le téléphone et dans les robots de récolte.
// Règle : chaque donnée porte sa source. Rien n'est complété de mémoire. Absent = null, affiché « inconnu ».
export const VERSION = 1;
const INAT = 'https://api.inaturalist.org/v1/', GBIF = 'https://api.gbif.org/v1/', WIKI = 'https://fr.wikipedia.org/w/api.php';
const LIBRES = 'cc0,cc-by,cc-by-sa,cc-by-nc,cc-by-nc-sa';
const dors = ms => new Promise(r => setTimeout(r, ms));
let file = Promise.resolve();

// iNaturalist demande au plus une requête par seconde : on fait la queue.
function inat(chemin, p = {}) {
  const u = INAT + chemin + '?' + new URLSearchParams(p);
  const r = file.then(() => json(u));
  file = r.catch(() => {}).then(() => dors(1000));
  return r;
}
async function json(u, essais = 3) {
  if (globalThis.navigator?.onLine === false) throw new Error('hors ligne');
  for (let i = 0; ; i++) {
    try {
      const r = await fetch(u);
      if (r.ok) return await r.json();
      if (r.status === 404 || r.status === 204) return null;
      if (r.status < 500 && r.status !== 429) throw new Error('refus ' + r.status);
      if (i >= essais) throw new Error('indisponible ' + r.status);
    } catch (e) { if (i >= essais || /refus/.test(e.message)) throw e; }
    await dors(2500 * (i + 1));
  }
}

/* ---------- Photos ---------- */
const AN = { sexe: 9, stade: 1, vie: 17, preuve: 22, fleur: 12, feuille: 36 };
// Jamais d'animal mort, de chasse, de pêche ni de spécimen de collection.
const NON = /\b(mort[es]?|dead|death|died|cadavre|carcass|carcasse|roadkill|road kill|road-kill|[ée]cras[ée]e?s?|collision|killed|tu[ée]e?s?|hunt(ed|ing|er)?|chass(e|eur|é)|shot|trophy|troph[ée]e|p[êe]che|p[êe]ch[ée]e?|caught|fishing|angl(er|ing)|gillnet|specimen|sp[ée]cimen|pinned|[ée]pingl[ée]|collected|collection|museum|mus[ée]e|taxiderm|empaill|naturalis[ée]|necropsy|n[ée]cropsie|muerto|muerta|atropellad|tot(er|es|fund)?|victime|prey remains|plum[ée]e|skulls?|cr[âaá]neo?|calavera|restos|bones?|huesos?|ossements?|skeleton|esqueleto|squelette|domesti\w*|feral|escaped|pets?|farm(ed)?|captive|hybrid\w*)\b/i;
// Espèces qui ont des cousins d'élevage, retournés à la nature en Amérique ou en Australie : on ne prend que des photos d'Europe.
const EUROPE = new Set([42134, 3017, 6930, 7018, 7014, 43151, 922459, 7120, 42048, 41812, 44576, 44705, 1428, 6914]);
const annot = o => Object.fromEntries((o.annotations || []).filter(a => (a.vote_score ?? 0) >= 0).map(a => [a.controlled_attribute_id + ':' + a.controlled_value_id, 1]));
const refusee = o => {
  const a = annot(o);
  return a['17:19'] || NON.test([o.description, ...(o.tags || []), ...(o.ofvs || []).map(f => f.name + ' ' + f.value)].join(' ').replace(/not dead|non mort/gi, ''));
};
// Un naturaliste y voit une autre espèce : on ne montre pas la photo, même si la majorité est d'accord.
const discutee = (o, id) => (o.identifications || []).some(i => i.current && i.taxon && i.taxon.is_active !== false && i.taxon.rank_level <= 10 && i.taxon.id !== +id && !(i.taxon.ancestor_ids || []).includes(+id)) || /domesticus|familiaris|f\. domestica/.test(o.taxon?.name || '');
function photo(o, ph, genre) {
  const m = /photos\/(\d+)\/\w+\.(\w+)/.exec(ph.url || ''); if (!m) return null;
  const a = annot(o), d = ph.original_dimensions || {};
  return {
    i: +m[1], e: m[2], u: ph.url.includes('inaturalist-open-data') ? 1 : 0, c: a['1:8'] && /^(mâle|femelle|adulte|portrait)$/.test(genre) ? 'jeune' : genre, /* l'âge passe avant le sexe */
    q: ph.attribution_name || o.user?.name || o.user?.login || 'auteur non précisé', k: ph.license_code, o: o.id,
    s: a['9:11'] ? 'mâle' : a['9:10'] ? 'femelle' : null,
    d: o.observed_on || null, w: d.width || 0, h: d.height || 0, fv: o.faves_count || 0
  };
}
export const url = (p, taille = 'medium') => (p.u ? 'https://inaturalist-open-data.s3.amazonaws.com/photos/' : 'https://static.inaturalist.org/photos/') + p.i + '/' + taille + '.' + p.e;

const RUBRIQUES = {
  animal: [
    ['adulte', { term_id: 1, term_value_id: 2 }, 5], ['mâle', { term_id: 9, term_value_id: 11 }, 3], ['femelle', { term_id: 9, term_value_id: 10 }, 3],
    ['jeune', { term_id: 1, term_value_id: 8 }, 3], ['plume', { term_id: 22, term_value_id: 23 }, 2, 'indice'], ['empreinte', { term_id: 22, term_value_id: 26 }, 2, 'indice'],
    ['crotte', { term_id: 22, term_value_id: 25 }, 2, 'indice'], ['œuf', { term_id: 22, term_value_id: 30 }, 1, 'indice'], ['mue', { term_id: 22, term_value_id: 28 }, 2, 'indice'], ['construction', { term_id: 22, term_value_id: 35 }, 2, 'indice']],
  insecte: [
    ['adulte', { term_id: 1, term_value_id: 2 }, 5], ['mâle', { term_id: 9, term_value_id: 11 }, 2], ['femelle', { term_id: 9, term_value_id: 10 }, 2],
    ['larve', { term_id: 1, term_value_id: 6 }, 3], ['nymphe', { term_id: 1, term_value_id: 4 }, 2], ['œuf', { term_id: 1, term_value_id: 7 }, 1], ['mue', { term_id: 22, term_value_id: 28 }, 1, 'indice']],
  plante: [
    ['fleur', { term_id: 12, term_value_id: 13 }, 4], ['fruit', { term_id: 12, term_value_id: 14 }, 3], ['bourgeon', { term_id: 12, term_value_id: 15 }, 1],
    ['feuillage', { term_id: 36, term_value_id: 38 }, 2], ['automne', { term_id: 36, term_value_id: 39 }, 1]],
  autre: []
};
export const type = g => ({ Plantae: 'plante', Insecta: 'insecte', Arachnida: 'insecte', Fungi: 'autre', Chromista: 'autre', Protozoa: 'autre' }[g] || 'animal');

// Portraits choisis à la main par la communauté des naturalistes : ils passent en premier.
export function choisies(t) {
  const l = [t.default_photo, ...(t.taxon_photos || []).map(x => x.photo)].filter(Boolean), vus = new Set(), out = [];
  for (const p of l) { const m = /photos\/(\d+)\/\w+\.(\w+)/.exec(p.url || ''); if (!m || vus.has(m[1]) || !LIBRES.split(',').includes(p.license_code) || !p.url.includes('inaturalist-open-data')) continue; vus.add(m[1]); const d = p.original_dimensions || {}; out.push({ i: +m[1], e: m[2], u: 1, c: 'portrait', q: p.attribution_name || (/^\(c\)\s*(.+?),\s/.exec(p.attribution || '') || [])[1] || 'auteur non précisé', k: p.license_code, o: null, s: null, d: null, w: d.width || 0, h: d.height || 0, fv: 0 }); }
  return out.slice(0, 6);
}
export async function photos(id, groupe, { complet = true, premiers = [] } = {}) {
  // L'Europe d'abord : un ours du Japon ou un renard d'Amérique ne ressemblent pas aux nôtres.
  const base = { taxon_id: id, quality_grade: 'research', photo_license: LIBRES, order_by: 'votes', per_page: 30, place_id: 97391 };
  const t = type(groupe), vivant = t === 'animal' || t === 'insecte';
  const vus = new Set(premiers.map(p => p.i)), gens = {}, out = [...premiers];
  const garde = (o, genre, max, n) => {
    if (n.v >= max || refusee(o) || discutee(o, id) || vus.has('o' + o.id)) return;
    if (/^(larve|nymphe|œuf)$/.test(genre) && (o.photos || []).length > 1) return; // une série montre souvent aussi l'adulte qui vient d'éclore : l'étiquette ne vaut que pour une photo seule
    const libre = (o.photos || []).filter(p => p.license_code && LIBRES.split(',').includes(p.license_code) && !(p.flags || []).length)[0];
    if (!libre) return;
    const p = photo(o, libre, genre); if (!p || vus.has(p.i) || (gens[p.q] || 0) >= 3) return;
    vus.add(p.i); vus.add('o' + o.id); gens[p.q] = (gens[p.q] || 0) + 1; out.push(p); n.v++;
  };
  // Un seul grand appel, trié par coups de cœur, puis des appels ciblés seulement pour ce qui manque.
  const gros = () => inat('observations', { ...base, per_page: 200, ...(vivant ? { term_id: 17, term_value_id: 18 } : {}) }); let r = await gros(); if ((r?.results?.length || 0) < 15 && !EUROPE.has(+id)) { delete base.place_id; r = await gros(); }
  const n0 = { v: 0 }, L = r?.results || [], bete = o => !Object.keys(annot(o)).some(k => /^22:(23|25|26|27|28|30|35)$/.test(k));
  for (const o of L) { const a = annot(o); if (vivant && (a['1:6'] || a['1:7'] || a['1:4'])) continue; if (bete(o)) garde(o, 'portrait', premiers.length ? 5 : 8, n0); }
  if (complet) for (const [nom, f, max, indice] of RUBRIQUES[t]) {
    const cle = f.term_id + ':' + f.term_value_id, n = { v: 0 };
    if (!indice) for (const o of L) if (annot(o)[cle] && bete(o)) garde(o, nom, max, n);
    if (n.v >= Math.min(2, max) || L.length < 200 && !indice) continue;
    let d; try { d = await inat('observations', { ...base, ...f }); } catch { continue; }
    for (const o of d?.results || []) { const a = annot(o); if (vivant && !indice && !a['17:18']) continue; if (indice && a['22:24']) continue; /* beaucoup cochent « indice » alors que la photo montre l'animal */ garde(o, nom, max, n); }
  }
  return out;
}

/* ---------- Sons ---------- */
const MUETS = new Set([27726]); // salamandre tachetée : les sons proposés par les bases ne sont pas les siens (vérifié le 2/1/2027)
export async function sons(id) {
  if (MUETS.has(+id)) return { liste: [] };
  const d = await inat('observations', { taxon_id: id, sounds: true, quality_grade: 'research', sound_license: LIBRES, order_by: 'votes', per_page: 30 });
  const l = [];
  for (const o of d?.results || []) {
    if (refusee(o)) continue;
    const s = (o.sounds || []).find(s => s.file_url && LIBRES.split(',').includes(s.license_code) && !(s.flags || []).length); if (!s) continue;
    const tx = (o.description || '') + ' ' + (o.tags || []).join(' ');
    l.push({ i: s.id, f: s.file_url, t: s.file_content_type, q: (/^\(c\)\s*(.+?),\s/.exec(s.attribution) || [])[1] || o.user?.name || o.user?.login, k: s.license_code, o: o.id, d: o.observed_on, p: o.place_guess || null, n: tx.trim().slice(0, 200) || null });
    if (l.length >= 12) break;
  }
  return { total: d?.total_results || 0, liste: l };
}

/* ---------- Texte : Wikipédia en français ---------- */
const PARTIES = [
  ['reconnaitre', /descri|morpholog|identific|caract|aspect|sporophore|appareil|d[ée]termination/i], ['confusions', /confusion|similaire|ressembl|proches/i],
  ['voix', /voix|^cri|chant|vocali|communication/i], ['nourriture', /aliment|nourri|r[ée]gime|pr[ée]dat(ion|eur)|proie/i], ['petits', /reprod|nidific|cycle|ponte|d[ée]velopp|parade|floraison|pollini/i],
  ['habitat', /habitat|r[ée]partition|distribution|milieu|biotope|[ée]colog|station/i], ['vie', /comport|mode de vie|biolog|[ée]tholog|mœurs|migrat|vie sociale|activit|long[ée]vit/i],
  ['menaces', /menace|protect|conserv|statut|pr[ée]serv|population/i], ['danger', /toxi|venin|venim|danger|morsure|piq[uû]re|poison|allerg|empoison/i]];
export async function texte(titre) {
  const p = { action: 'query', prop: 'extracts|info', inprop: 'url', explaintext: 1, exsectionformat: 'wiki', redirects: 1, format: 'json', formatversion: 2, titles: titre, origin: '*' };
  const d = await json(WIKI + '?' + new URLSearchParams(p)); const pg = d?.query?.pages?.[0];
  if (!pg || pg.missing || !pg.extract) return null;
  const x = { titre: pg.title, url: pg.fullurl, rev: pg.lastrevid, licence: 'CC BY-SA 4.0', intro: '', p: {} };
  let cle = 'intro', niv = 2;
  for (const bloc of pg.extract.split(/\n(?==+ )/)) {
    const m = /^(=+) (.+?) =+\n?/.exec(bloc); let corps = bloc;
    if (m) {
      corps = bloc.slice(m[0].length); const f = PARTIES.find(q => q[1].test(m[2]));
      if (m[1].length <= 2) { cle = f ? f[0] : null; niv = 2; } else if (f) cle = f[0];
    }
    corps = corps.trim(); if (!corps || !cle) continue;
    if (cle === 'intro') x.intro += corps; else x.p[cle] = (x.p[cle] ? x.p[cle] + '\n\n' : '') + corps;
  }
  return x;
}

/* ---------- GBIF : statut, mois, cartes ---------- */
// Une seule règle pour compter, partout dans l'appli : depuis 2010, lieu sans anomalie, espèce bien présente. Les listes (outils/controle.py) suivent la même.
const JUSTES = () => ({ year: '2010,' + new Date().getFullYear(), hasGeospatialIssue: 'false', occurrenceStatus: 'PRESENT' });
// La clé GBIF d'une espèce. Quand le nom y est ambigu ou inconnu, `donnees/cles-gbif.json` donne la bonne, trouvée par les observations d'iNaturalist elles-mêmes (0 : aucune). Jamais la clé d'une famille à la place.
export const requete = o => { const q = new URLSearchParams(); for (const [k, v] of Object.entries(o)) for (const x of [v].flat()) q.append(k, x); return q; }; // une espèce peut avoir deux numéros dans GBIF
let CLES; export async function cleGbif(id, latin, regne) {
  const s = (await (CLES ||= fetch('donnees/cles-gbif.json').then(r => r.ok ? r.json() : Promise.reject()).catch(() => { CLES = null; return {}; })))[id]; if (s !== undefined) return s;
  const m = await json(GBIF + 'species/match?' + new URLSearchParams({ name: latin, ...(regne ? { kingdom: regne } : {}) }));
  return !m?.usageKey || m.matchType === 'NONE' || m.matchType === 'HIGHERRANK' ? 0 : m.speciesKey || m.acceptedUsageKey || m.usageKey;
}
export async function gbif(latin, regne, id) {
  const k = await cleGbif(id, latin, regne); if (!k) return null;
  const mois = async q => { const d = await json(GBIF + 'occurrence/search?' + requete({ taxonKey: k, limit: 0, facet: 'month', facetLimit: 12, ...JUSTES(), ...q })); const t = Array(12).fill(0); for (const c of d?.facets?.[0]?.counts || []) t[c.name - 1] = c.count; return { n: d?.count || 0, m: t }; };
  const [statut, fr, monde] = await Promise.all([json(GBIF + `species/${[k].flat()[0]}/iucnRedListCategory`).catch(() => null), mois({ country: 'FR' }), mois({})]);
  return { k, uicn: statut?.code || null, uicnId: statut?.iucnTaxonID || null, fr, monde };
}
// Les douze mois en carrés d'environ 1,4 degré : [[lon, lat, nombre]…] par mois. On regarde d'abord quels grands carreaux ont des données.
export async function douze(k, suivi) {
  const q = { taxonKey: k, srs: 'EPSG:4326', bin: 'square', squareSize: 64, hasCoordinate: true, ...JUSTES() }, lit = async (z, x, y, m, f) => { for (let e = 0; ; e++) try { const r = await fetch(`https://api.gbif.org/v2/map/occurrence/adhoc/${z}/${x}/${y}.mvt?` + requete({ ...q, ...(m ? { month: m } : {}) })); if (r.status === 204 || r.status === 404 || r.status === 400 && /layer/.test(await r.text())) return; /* GBIF répond 400 « missing layer » pour un carreau vide */ if (!r.ok) throw new Error('GBIF ' + r.status); return lireTuile(new Uint8Array(await r.arrayBuffer()), f); } catch (x) { if (e > 2) throw x; await dors(1500 * (e + 1)); } };
  const T = new Set(); await Promise.all([0, 1].map(x => lit(0, x, 0, 0, (a, b, n) => T.add([Math.min(3, Math.max(0, Math.floor((x + a / 4096) * 2))), Math.min(1, Math.max(0, Math.floor(b / 2048)))].join()))));
  const M = Array.from({ length: 12 }, () => []), J = [...T].flatMap(t => M.map((_, i) => [...t.split(',').map(Number), i])); let fait = 0; const un = async () => { for (let j; j = J.shift();) { const [x, y, i] = j; await lit(1, x, y, i + 1, (a, b, n) => { if (a >= 0 && a < 4096 && b >= 0 && b < 4096) M[i].push([+(-180 + (x + a / 4096) * 90).toFixed(1), +(90 - (y + b / 4096) * 90).toFixed(1), n]); }); suivi?.(++fait, T.size * 12); } };
  await Promise.all(Array.from({ length: 6 }, un)); return M;
}
// Densité mondiale, mois par mois, en carrés de 2,8 degrés. Lecture directe du format de tuile (protobuf).
export async function grille(k, mois) {
  const cases = {};
  await Promise.all([0, 1].map(async x => {
    const r = await fetch(`https://api.gbif.org/v2/map/occurrence/adhoc/0/${x}/0.mvt?` + requete({ taxonKey: k, ...(mois ? { month: mois } : {}), srs: 'EPSG:4326', bin: 'square', squareSize: 64, hasCoordinate: true, hasGeospatialIssue: false, occurrenceStatus: 'PRESENT' }));
    if (!r.ok || r.status === 204) return; lireTuile(new Uint8Array(await r.arrayBuffer()), (cx, cy, n) => { const i = Math.floor(cx / 64) + x * 64, j = Math.floor(cy / 64); if (i >= 0 && i < 128 && j >= 0 && j < 64) cases[j * 128 + i] = (cases[j * 128 + i] || 0) + n; });
  }));
  return cases;
}
function lireTuile(b, f) {
  const lire = (deb, fin, h) => { let p = deb; const v = () => { let r = 0, s = 1, c; do { c = b[p++]; r += (c & 127) * s; s *= 128; } while (c & 128); return r; }; while (p < fin) { const t = v(), n = Math.floor(t / 8), w = t & 7; if (w === 0) h(n, v()); else if (w === 2) { const l = v(); h(n, p, p + l); p += l; } else if (w === 5) { h(n, p); p += 4; } else if (w === 1) { h(n, p); p += 8; } else return; } };
  const vars = (d, e) => { const o = []; let p = d; while (p < e) { let r = 0, s = 1, c; do { c = b[p++]; r += (c & 127) * s; s *= 128; } while (c & 128); o.push(r); } return o; };
  lire(0, b.length, (n, d, e) => {
    if (n !== 3) return; const cles = [], vals = [], fs = [];
    lire(d, e, (n, d, e) => {
      if (n === 3) cles.push(new TextDecoder().decode(b.subarray(d, e)));
      else if (n === 4) lire(d, e, (n, x, y) => { if (n >= 4 && n <= 6) vals.push(n === 6 ? (x % 2 ? -(x + 1) / 2 : x / 2) : x); else vals.push(null); });
      else if (n === 2) { const o = {}; lire(d, e, (n, x, y) => { if (n === 2) o.t = vars(x, y); if (n === 4) o.g = vars(x, y); }); fs.push(o); }
    });
    const it = cles.indexOf('total'); const z = n => n % 2 ? -(n + 1) / 2 : n / 2;
    for (const o of fs) {
      let tot = 1; for (let i = 0; i < (o.t || []).length; i += 2) if (o.t[i] === it) tot = vals[o.t[i + 1]] ?? 1;
      const g = o.g || []; let x = 0, y = 0, p = 0, sx = 0, sy = 0, c = 0;
      while (p < g.length) { const cmd = g[p] & 7, k = g[p] >> 3; p++; if (cmd === 7) continue; for (let i = 0; i < k; i++) { x += z(g[p++]); y += z(g[p++]); sx += x; sy += y; c++; } }
      if (c) f(sx / c, sy / c, tot);
    }
  });
}

/* ---------- Qui mange qui : GloBI ----------
   Non utilisé pour l'instant : la base mélange parasites et erreurs (elle fait manger la hulotte par le hareng).
   Avant de l'afficher, il faut compter les études par lien et n'en garder que les solides. */
export async function chaine(latin) {
  const q = async verbe => { try { const d = await json(`https://api.globalbioticinteractions.org/taxon/${encodeURIComponent(latin)}/${verbe}?type=json.v2&limit=300`, 1); const n = {}; for (const r of d || []) for (const c of [].concat(r.target_taxon_name || r.target?.name || [])) if (/^[A-Z][a-z]+ [a-z-]+$/.test(c)) n[c] = (n[c] || 0) + 1; return Object.entries(n).sort((a, b) => b[1] - a[1]).slice(0, 25).map(e => e[0]); } catch { return null; } };
  const [mange, mangePar] = await Promise.all([q('eats'), q('eatenBy')]); return { mange, mangePar };
}

/* ---------- Confusions : espèces prises l'une pour l'autre ---------- */
export async function confusions(id) {
  const d = await inat('identifications/similar_species', { taxon_id: id, place_id: 6753, locale: 'fr', preferred_place_id: 6753 });
  return (d?.results || []).filter(r => r.taxon?.rank === 'species' && r.count > 1).slice(0, 12).map(r => ({ i: r.taxon.id, l: r.taxon.name, f: r.taxon.preferred_common_name || null, n: r.count }));
}

/* ---------- Fiche entière ---------- */
export async function taxon(id) {
  const d = await inat('taxa/' + id, { locale: 'fr', preferred_place_id: 6753 }); const t = d?.results?.[0]; if (!t) return null;
  const lignee = (t.ancestors || []).filter(a => ['kingdom', 'phylum', 'class', 'order', 'family', 'genus'].includes(a.rank)).map(a => ({ i: a.id, r: a.rank, l: a.name, f: a.preferred_common_name || null }));
  const wt = t.wikipedia_url && /fr\.wikipedia\.org\/wiki\/(.+)$/.exec(t.wikipedia_url);
  return {
    i: t.id, l: t.name, f: t.preferred_common_name || null, r: t.rank, g: t.iconic_taxon_name || 'Animalia', x: !!t.extinct, n: t.observations_count, lignee,
    choix: choisies(t),
    wiki: wt ? decodeURIComponent(wt[1]).replace(/_/g, ' ') : null,
    statuts: (t.conservation_statuses || []).filter(s => !s.place || /France/.test(s.place.display_name || '')).map(s => ({ s: s.status, a: s.authority, u: s.url || null, p: s.place?.display_name || null }))
  };
}
export async function fiche(id, { suivi = () => {}, complet = true, sansTexte = false } = {}) {
  const t = await taxon(id); if (!t) throw new Error('espèce introuvable');
  const f = { v: VERSION, maj: new Date().toISOString().slice(0, 10), ...t, manque: [] }; suivi(f);
  const pose = (cle, p) => p.then(v => { f[cle] = v; }, () => { f[cle] = null; f.manque.push(cle); }).then(() => suivi(f));
  await Promise.all([
    pose('photos', photos(id, t.g, { complet, premiers: t.choix })), type(t.g) === 'animal' || t.g === 'Insecta' ? pose('sons', sons(id)) : 0,
    sansTexte ? 0 : pose('texte', texte(t.wiki || t.l)), pose('gbif', gbif(t.l, t.lignee[0]?.l, id))]);
  return f;
}
export async function chercher(q) {
  const d = await inat('taxa/autocomplete', { q, locale: 'fr', preferred_place_id: 6753, per_page: 30, is_active: true });
  return (d?.results || []).filter(t => t.rank_level <= 30).map(t => ({ i: t.id, l: t.name, f: t.preferred_common_name || null, g: t.iconic_taxon_name, r: t.rank, n: t.observations_count, p: t.default_photo }));
}
