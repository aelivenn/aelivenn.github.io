// Choisir un lieu : position actuelle, lieu enregistré, point sur la carte, ou aucun.
import * as B from './base.js';
import * as ZO from './zone.js';
import { appuiLong, demande } from './endroits.js';
export const mesLieux = async () => await B.lis('reglages', 'lieux') || [];
export const meme = (a, b) => plat(a).replace(/[^a-z0-9]+/g, ' ') === plat(b).replace(/[^a-z0-9]+/g, ' '); // « forêt d'Ahetze » et « Forêt d’Ahetze » : le même lieu
export const gardeLieu = async l => { const t = (await mesLieux()).filter(x => !meme(x.nom, l.nom)); t.unshift(l); await B.mets('reglages', t, 'lieux'); return t; };
export const oteLieu = async nom => B.mets('reglages', (await mesLieux()).filter(x => !meme(x.nom, nom)), 'lieux');
// Tous les lieux enregistrés, où qu'ils l'aient été : ceux des observations, les endroits de la carte, celui des balades. Chacun une seule fois.
export async function tousLieux(X) { const Z = (await ZO.zones()).map(z => { const x = z.g[0].map(p => p[0]), y = z.g[0].map(p => p[1]), m = l => +((Math.min(...l) + Math.max(...l)) / 2).toFixed(5); return { nom: z.nom, lat: m(y), lon: m(x), pr: Math.round(Math.sqrt(ZO.km2(z.g) / Math.PI) * 1000) || 500 }; }), b = X.REG.balade, O = []; for (const l of [...await mesLieux(), ...b?.nom && !b.approx ? [{ nom: b.nom, lat: b.lat, lon: b.lon }] : [], ...Z]) if (l.nom && !O.some(o => meme(o.nom, l.nom))) O.push(l); return O; }
export async function supprimeLieu(X, nom) { await oteLieu(nom); for (const z of await ZO.zones()) if (meme(z.nom, nom)) await ZO.oublie(z.nom); if (!ZO.Z) X.sansZone(); if (X.REG.balade && meme(X.REG.balade.nom, nom)) await X.regle('balade', null); }
export const position = () => new Promise(ok => navigator.geolocation ? navigator.geolocation.getCurrentPosition(p => ok({ lat: +p.coords.latitude.toFixed(5), lon: +p.coords.longitude.toFixed(5), pr: Math.round(p.coords.accuracy) }), () => ok(null), { enableHighAccuracy: true, timeout: 15000, maximumAge: 60000 }) : ok(null));
let L;
export async function leaflet() { if (L) return L; if (!document.querySelector('#css-l')) { const c = document.createElement('link'); c.id = 'css-l'; c.rel = 'stylesheet'; c.href = 'carte/leaflet.css'; document.head.append(c); } L = await import('../carte/leaflet-src.esm.js'); return L; }
const IGN = (c, f, s = 'normal') => `https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=${c}&STYLE=${s}&FORMAT=image/${f}&TILEMATRIXSET=PM&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}`;
// Repeint chaque carreau de la carte : forêts en vert franc, mers, lacs et rivières en bleu léger. Le reste ne bouge pas.
const PLAN = d => { for (let i = 0; i < d.length; i += 4) { const r = d[i], g = d[i + 1], b = d[i + 2], l = (r + g + b) / 3; if (l < 120) continue; if (b > r + 9 && b >= g) { d[i] = 208; d[i + 1] = 230; d[i + 2] = 244; } else { const v = g - (r + b) / 2; if (v > 5 && g >= r) { const k = Math.min(1, v / 16), f = Math.min(1, l / 205); d[i] += (158 * f - r) * k; d[i + 1] += (201 * f - g) * k; d[i + 2] += (140 * f - b) * k; } } } };
const UNI = (r, g, b, a) => d => { for (let i = 0; i < d.length; i += 4) { const plein = d[i + 3] > 40 && !(d[i] > 246 && d[i + 1] > 246 && d[i + 2] > 246); d[i] = r; d[i + 1] = g; d[i + 2] = b; d[i + 3] = plein ? a : 0; } };
export const VERT = UNI(104, 170, 88, 120), VERT_FONCE = UNI(22, 101, 52, 150);
export const teinte = (L, url, peint, o) => { const C = L.GridLayer.extend({ createTile(p, fini) { const c = document.createElement('canvas'); c.width = c.height = 256; const i = new Image(); i.crossOrigin = 'anonymous'; i.onload = () => { const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(i, 0, 0, 256, 256); try { const m = x.getImageData(0, 0, 256, 256); peint(m.data); x.putImageData(m, 0, 0); } catch { } fini(null, c); }; i.onerror = () => fini(new Error('carreau'), c); i.src = url.replace('{z}', p.z).replace('{x}', p.x).replace('{y}', p.y); return c; } }); return new C(o); };
// La France à gros traits, avec les îles et la Guyane : au-delà, la carte de l'IGN est vide.
const HEXA = [[-5.6, 48.9], [-1.8, 49.9], [1.4, 51.2], [2.7, 51.2], [4.4, 50.2], [6, 49.6], [8.3, 49.1], [7.7, 47.5], [6.9, 47.1], [6, 46.4], [7.1, 46], [7.2, 45.3], [6.8, 44.8], [7.8, 44.1], [7.6, 43.6], [6.3, 42.8], [3.3, 42.3], [1.8, 42.4], [.7, 42.65], [-.6, 42.75], [-1.45, 43], [-1.85, 43.3], [-1.8, 43.6], [-2.2, 46], [-5.6, 47.6]];
const ILES = [[41.3, 43.1, 8.4, 9.7], [14.35, 14.95, -61.3, -60.75], [15.8, 16.55, -61.9, -61], [2.1, 5.9, -54.6, -51.6], [-21.45, -20.8, 55.15, 55.9], [-13.1, -12.5, 44.9, 45.4], [46.7, 47.2, -56.5, -56], [-28, -7, -155, -134], [-23, -19, 163, 168.5]];
export const enFrance = (y, x) => { if (ILES.some(([a, b, c, d]) => y > a && y < b && x > c && x < d)) return true; let k = false; for (let i = 0, j = HEXA.length - 1; i < HEXA.length; j = i++) { const [a, b] = HEXA[i], [c, d] = HEXA[j]; if (b > y !== d > y && x < (c - a) * (y - b) / (d - b) + a) k = !k; } return k; };
export async function carte(el, centre, zoom = 14) {
  const L = await leaflet(), m = L.map(el, { zoomControl: false, attributionControl: true, preferCanvas: true }).setView([centre.lat, centre.lon], zoom); m.attributionControl.setPrefix(false);
  const plan = teinte(L, IGN('GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2', 'png'), PLAN, { maxNativeZoom: 18, maxZoom: 19, attribution: '© IGN Géoplateforme', crossOrigin: true }), photo = L.tileLayer(IGN('ORTHOIMAGERY.ORTHOPHOTOS', 'jpeg'), { maxZoom: 19, attribution: '© IGN Géoplateforme', crossOrigin: true }), monde = teinte(L, 'https://tile.openstreetmap.org/{z}/{x}/{y}.png', PLAN, { maxZoom: 19, attribution: '© OpenStreetMap', crossOrigin: true }), bois = teinte(L, IGN('IGNF_MASQUE-FORET.2021-2023', 'png'), VERT, { minZoom: 6, maxNativeZoom: 16, maxZoom: 19, zIndex: 3 });
  let ratees = 0, seul = false, voulu = false, avecBois = true, panne = false; const suit = () => { if (voulu) return; const c = m.getCenter(), f = enFrance(c.lat, c.lng), b = f && !panne ? plan : monde; seul = true; if (!m.hasLayer(b)) { m.removeLayer(b === plan ? monde : plan); b.addTo(m); } if (!f && m.hasLayer(bois)) { m.removeLayer(bois); avecBois = true; } else if (f && avecBois && !m.hasLayer(bois)) bois.addTo(m); seul = false; };
  suit(); m.on('moveend', suit); m.on('baselayerchange', () => { if (!seul) voulu = true; }); m.on('overlayremove', e => { if (!seul && e.layer === bois) avecBois = false; }); plan.on('tileerror', () => { if (++ratees === 4 && navigator.onLine && m.hasLayer(plan)) { panne = true; suit(); } }); L.control.layers({ 'Plan IGN': plan, 'Vue du ciel': photo, 'Monde': monde }, { 'Forêts en vert': bois }, { position: 'topright' }).addTo(m); L.control.zoom({ position: 'bottomright' }).addTo(m); setTimeout(() => m.invalidateSize(), 60); return { m, L };
}
export const point = (L, coul = 'var(--vif)', t = 26) => L.divIcon({ className: '', iconSize: [t, t], iconAnchor: [t / 2, t], html: `<svg viewBox="0 0 24 24" style="width:${t}px;height:${t}px;fill:${coul};stroke:#fff;stroke-width:1.5"><path d="M12 23s8-7 8-13a8 8 0 0 0-16 0c0 6 8 13 8 13Z"/><circle cx="12" cy="10" r="3" fill="#fff" stroke="none"/></svg>` });
// Chercher un lieu par son nom. La France d'un côté (IGN), les villes du monde de l'autre (Open-Meteo), en même temps.
const plat = s => (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
async function lieuxNommes(q) {
  const m = /^(-?\d+(?:[.,]\d+)?)\s*[;, ]\s*(-?\d+(?:[.,]\d+)?)$/.exec(q); if (m) { const lat = +m[1].replace(',', '.'), lon = +m[2].replace(',', '.'); return Math.abs(lat) <= 85 && Math.abs(lon) <= 180 ? [{ n: `${lat}, ${lon}`, lat, lon }] : []; }
  const lis = u => fetch(u, { signal: AbortSignal.timeout?.(7000) }).then(r => r.json()).catch(() => ({})), [f, w] = await Promise.all([lis('https://data.geopf.fr/geocodage/completion/?' + new URLSearchParams({ text: q, type: 'PositionOfInterest,StreetAddress', maximumResponses: 6 })), lis('https://geocoding-api.open-meteo.com/v1/search?' + new URLSearchParams({ name: q, count: 8, language: 'fr', format: 'json' }))]), k = plat(q);
  const F = (f.results || []).map(x => ({ n: x.fulltext, lat: x.y, lon: x.x, s: plat(x.fulltext.split(',')[0]) === k ? 2 : 0 })), W = (w.results || []).filter(x => !F.length || x.country_code !== 'FR').map(x => ({ n: [x.name, x.admin1 !== x.name && x.admin1, x.country].filter(Boolean).join(', '), lat: x.latitude, lon: x.longitude, z: x.population > 2e5 ? 12 : 13, s: plat(x.name) !== k ? .5 : x.population > 2e5 ? 3 : 1 }));
  return [...F, ...W].sort((a, b) => b.s - a.s).slice(0, 8);
}
// Plus lent, mais connaît tout : pays, parcs, lacs, rues. Seulement quand on le demande.
async function loinDIci(q) { try { const j = await (await fetch('https://nominatim.openstreetmap.org/search?' + new URLSearchParams({ q, format: 'json', limit: 8, 'accept-language': 'fr' }))).json(); return j.map(x => { const [a, b, c, d] = x.boundingbox.map(Number), e = Math.max(b - a, d - c); return { n: x.display_name, lat: +x.lat, lon: +x.lon, z: Math.max(4, Math.min(16, Math.round(Math.log2(360 / Math.max(e, 1e-4))))) }; }); } catch { return []; } }
// Ouvre la carte en plein écran et rend le point choisi, ou null.
export function choisirSurCarte(depart, X) {
  return new Promise(async ok => {
    const d = document.createElement('div'); d.className = 'plein'; d.innerHTML = `<div class="pl-h"><input type="search" id="pl-q" placeholder="Une ville, une forêt, un pays" enterkeyhint="search" autocomplete="off"><button class="btn" id="pl-x">Annuler</button></div><ul class="liste" id="pl-l"></ul><div id="pl-c"></div><div class="mire" aria-hidden="true"></div><div class="pl-b"><p>Déplace la carte pour mettre le lieu sous le repère.</p><button class="btn p l" id="pl-ok">Choisir ici</button></div>`; document.body.append(d);
    const fin = v => { d.remove(); ok(v); }; d.querySelector('#pl-x').onclick = () => fin(null);
    let c, pris; try { c = await carte(d.querySelector('#pl-c'), depart, 14); } catch { X.mot('La carte a besoin de réseau la première fois.'); return fin(null); }
    d.querySelector('#pl-ok').onclick = () => { const p = c.m.getCenter(); fin({ ...(pris && Math.abs(p.lat - pris.lat) < .1 && Math.abs(p.lng - pris.lon) < .13 ? { nom: pris.n.split(',')[0] } : {}), lat: +p.lat.toFixed(5), lon: +p.lng.toFixed(5), pr: null }); };
    const l = d.querySelector('#pl-l'), Q = d.querySelector('#pl-q'); let t, r = [], tour = 0;
    const montre = (q, plus) => { l.innerHTML = r.map((x, i) => `<li><button data-i="${i}">${X.esc(x.n)}</button></li>`).join('') + (plus ? '<li><button data-plus>Chercher plus loin, partout dans le monde</button></li>' : r.length ? '' : `<li><button>${navigator.onLine ? 'Rien trouvé' : 'Il faut du réseau pour chercher un lieu'}</button></li>`); };
    const plus = async () => { const q = Q.value.trim(), k = ++tour; clearTimeout(t); if (q.length < 2) return; l.innerHTML = '<li><button>Je cherche…</button></li>'; const w = await loinDIci(q); if (k !== tour) return; r = w; montre(q, false); };
    Q.oninput = () => { clearTimeout(t); const q = Q.value.trim(), k = ++tour; if (q.length < 3) { l.innerHTML = ''; return; } t = setTimeout(async () => { const w = await lieuxNommes(q); if (k !== tour) return; r = w; montre(q, !/^-?\d/.test(q)); }, 350); };
    Q.onkeydown = e => { if (e.key === 'Enter') { e.preventDefault(); plus(); Q.blur(); } };
    l.onclick = e => { if (e.target.closest('[data-plus]')) return plus(); const b = e.target.closest('[data-i]'); if (!b) return; const x = pris = r[+b.dataset.i]; tour++; c.m.setView([x.lat, x.lon], x.z || 15); l.innerHTML = ''; Q.value = x.n; Q.blur(); };
  });
}
// Petit formulaire de lieu, réutilisé partout. `change` reçoit { lat, lon, pr, nom } ou null.
export async function blocLieu(el, l, change, X) {
  const T = await tousLieux(X), dit = l => l ? `${l.nom ? `<b>${X.esc(l.nom)}</b><br>` : ''}${l.lat}, ${l.lon}${l.pr ? `, à ${l.pr} m près` : ''}` : 'Aucun lieu noté';
  el.innerHTML = `<p class="ou">${dit(l)}</p><div class="rang"><button class="btn" data-a="ici">Où je suis maintenant</button><button class="btn" data-a="carte">Choisir sur la carte</button>${l ? '<button class="btn" data-a="non">Sans lieu</button>' : ''}</div>${T.length ? `<h3 class="mle">Mes lieux enregistrés</h3><div class="puces mll">${T.map((t, i) => `<button data-t="${i}" aria-pressed="${l?.nom === t.nom}">${X.esc(t.nom)}</button>`).join('')}</div><p class="petit">Appuie longtemps sur un lieu pour le supprimer.</p>` : ''}${l && !T.some(t => t.nom === l.nom) ? `<div class="rang nom-l"><input id="nl" placeholder="Nom du lieu : forêt d’Ahetze" aria-label="Nom du lieu" value="${X.esc(l.nom || '')}"><button class="btn" data-a="garde">Garder ce lieu</button></div>` : ''}`;
  const M = el.querySelector('.mll'); if (M) appuiLong(M, '[data-t]', b => demande(X, T[+b.dataset.t].nom, async () => { await supprimeLieu(X, T[+b.dataset.t].nom); blocLieu(el, l, change, X); }));
  const va = async v => { await change(v); blocLieu(el, v, change, X); };
  el.onclick = async e => {
    const b = e.target.closest('button'); if (!b) return; const a = b.dataset.a;
    if (b.dataset.t) return va({ ...T[+b.dataset.t] }); if (a === 'non') return va(null);
    if (a === 'ici') { b.textContent = 'Je cherche…'; const p = await position(); if (!p) { X.mot('Position introuvable. Autorise la localisation, ou choisis sur la carte.'); return blocLieu(el, l, change, X); } return va(p); }
    if (a === 'carte') { const p = await choisirSurCarte(l || X.lieu(), X); if (p) va(p); }
    if (a === 'garde') { const nom = el.querySelector('#nl').value.trim(); if (!nom) return X.mot('Donne-lui un nom.'); await gardeLieu({ ...l, nom }); X.mot('Lieu enregistré : ' + nom); va({ ...l, nom }); }
  };
}
