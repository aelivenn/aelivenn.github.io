// Choisir un lieu : position actuelle, lieu enregistré, point sur la carte, ou aucun.
import * as B from './base.js';
export const mesLieux = async () => await B.lis('reglages', 'lieux') || [];
export const gardeLieu = async l => { const t = (await mesLieux()).filter(x => x.nom !== l.nom); t.unshift(l); await B.mets('reglages', t, 'lieux'); return t; };
export const oteLieu = async nom => B.mets('reglages', (await mesLieux()).filter(x => x.nom !== nom), 'lieux');
export const position = () => new Promise(ok => navigator.geolocation ? navigator.geolocation.getCurrentPosition(p => ok({ lat: +p.coords.latitude.toFixed(5), lon: +p.coords.longitude.toFixed(5), pr: Math.round(p.coords.accuracy) }), () => ok(null), { enableHighAccuracy: true, timeout: 15000, maximumAge: 60000 }) : ok(null));
let L;
async function leaflet() { if (L) return L; if (!document.querySelector('#css-l')) { const c = document.createElement('link'); c.id = 'css-l'; c.rel = 'stylesheet'; c.href = 'carte/leaflet.css'; document.head.append(c); } L = await import('../carte/leaflet-src.esm.js'); return L; }
const IGN = (c, f, s = 'normal') => `https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=${c}&STYLE=${s}&FORMAT=image/${f}&TILEMATRIXSET=PM&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}`;
// Repeint chaque carreau de la carte : forêts en vert franc, mers, lacs et rivières en bleu léger. Le reste ne bouge pas.
const PLAN = d => { for (let i = 0; i < d.length; i += 4) { const r = d[i], g = d[i + 1], b = d[i + 2], l = (r + g + b) / 3; if (l < 120) continue; if (b > r + 9 && b >= g) { d[i] = 208; d[i + 1] = 230; d[i + 2] = 244; } else { const v = g - (r + b) / 2; if (v > 5 && g >= r) { const k = Math.min(1, v / 16), f = Math.min(1, l / 205); d[i] += (158 * f - r) * k; d[i + 1] += (201 * f - g) * k; d[i + 2] += (140 * f - b) * k; } } } };
const UNI = (r, g, b, a) => d => { for (let i = 0; i < d.length; i += 4) { const plein = d[i + 3] > 40 && !(d[i] > 246 && d[i + 1] > 246 && d[i + 2] > 246); d[i] = r; d[i + 1] = g; d[i + 2] = b; d[i + 3] = plein ? a : 0; } };
export const VERT = UNI(104, 170, 88, 120), VERT_FONCE = UNI(22, 101, 52, 150);
export const teinte = (L, url, peint, o) => { const C = L.GridLayer.extend({ createTile(p, fini) { const c = document.createElement('canvas'); c.width = c.height = 256; const i = new Image(); i.crossOrigin = 'anonymous'; i.onload = () => { const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(i, 0, 0, 256, 256); try { const m = x.getImageData(0, 0, 256, 256); peint(m.data); x.putImageData(m, 0, 0); } catch { } fini(null, c); }; i.onerror = () => fini(new Error('carreau'), c); i.src = url.replace('{z}', p.z).replace('{x}', p.x).replace('{y}', p.y); return c; } }); return new C(o); };
export async function carte(el, centre, zoom = 14) {
  const L = await leaflet(), m = L.map(el, { zoomControl: false, attributionControl: true }).setView([centre.lat, centre.lon], zoom); m.attributionControl.setPrefix(false);
  const plan = teinte(L, IGN('GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2', 'png'), PLAN, { maxNativeZoom: 18, maxZoom: 19, attribution: '© IGN Géoplateforme', crossOrigin: true }), photo = L.tileLayer(IGN('ORTHOIMAGERY.ORTHOPHOTOS', 'jpeg'), { maxZoom: 19, attribution: '© IGN Géoplateforme', crossOrigin: true }), monde = teinte(L, 'https://tile.openstreetmap.org/{z}/{x}/{y}.png', PLAN, { maxZoom: 19, attribution: '© OpenStreetMap', crossOrigin: true }), bois = teinte(L, IGN('IGNF_MASQUE-FORET.2021-2023', 'png'), VERT, { minZoom: 6, maxNativeZoom: 16, maxZoom: 19, zIndex: 3 });
  plan.addTo(m); bois.addTo(m); let ratees = 0; plan.on('tileerror', () => { if (++ratees === 4 && navigator.onLine && m.hasLayer(plan)) { m.removeLayer(plan); monde.addTo(m); } }); L.control.layers({ 'Plan IGN': plan, 'Vue du ciel': photo, 'Monde': monde }, { 'Forêts en vert': bois }, { position: 'topright' }).addTo(m); L.control.zoom({ position: 'bottomright' }).addTo(m); setTimeout(() => m.invalidateSize(), 60); return { m, L };
}
export const point = (L, coul = 'var(--vif)', t = 26) => L.divIcon({ className: '', iconSize: [t, t], iconAnchor: [t / 2, t], html: `<svg viewBox="0 0 24 24" style="width:${t}px;height:${t}px;fill:${coul};stroke:#fff;stroke-width:1.5"><path d="M12 23s8-7 8-13a8 8 0 0 0-16 0c0 6 8 13 8 13Z"/><circle cx="12" cy="10" r="3" fill="#fff" stroke="none"/></svg>` });
// Ouvre la carte en plein écran et rend le point choisi, ou null.
export function choisirSurCarte(depart, X) {
  return new Promise(async ok => {
    const d = document.createElement('div'); d.className = 'plein'; d.innerHTML = `<div class="pl-h"><input type="search" id="pl-q" placeholder="Chercher un lieu : Ahetze, bois de…" autocomplete="off"><button class="btn" id="pl-x">Annuler</button></div><ul class="liste" id="pl-l"></ul><div id="pl-c"></div><div class="mire" aria-hidden="true"></div><div class="pl-b"><p>Déplace la carte pour mettre le lieu sous le repère.</p><button class="btn p l" id="pl-ok">Choisir ici</button></div>`; document.body.append(d);
    const fin = v => { d.remove(); ok(v); }; d.querySelector('#pl-x').onclick = () => fin(null);
    let c; try { c = await carte(d.querySelector('#pl-c'), depart, 14); } catch { X.mot('La carte a besoin de réseau la première fois.'); return fin(null); }
    d.querySelector('#pl-ok').onclick = () => { const p = c.m.getCenter(); fin({ lat: +p.lat.toFixed(5), lon: +p.lng.toFixed(5), pr: null }); };
    let t; d.querySelector('#pl-q').oninput = e => { clearTimeout(t); const q = e.target.value.trim(), l = d.querySelector('#pl-l'); if (q.length < 3) { l.innerHTML = ''; return; } t = setTimeout(async () => { let r = []; try { const j = await (await fetch('https://data.geopf.fr/geocodage/completion/?' + new URLSearchParams({ text: q, type: 'PositionOfInterest,StreetAddress', maximumResponses: 6 }))).json(); r = (j.results || []).map(x => ({ n: x.fulltext, lat: x.y, lon: x.x })); } catch { } if (!r.length) try { const j = await (await fetch('https://nominatim.openstreetmap.org/search?' + new URLSearchParams({ q, format: 'json', limit: 6, 'accept-language': 'fr' }))).json(); r = j.map(x => ({ n: x.display_name, lat: +x.lat, lon: +x.lon })); } catch { } l.innerHTML = r.map((x, i) => `<li><button data-i="${i}">${X.esc(x.n)}</button></li>`).join('') || '<li><button>Rien trouvé</button></li>'; l.onclick = e => { const b = e.target.closest('[data-i]'); if (!b) return; const x = r[+b.dataset.i]; c.m.setView([x.lat, x.lon], 15); l.innerHTML = ''; d.querySelector('#pl-q').value = x.n; }; }, 350); };
  });
}
// Petit formulaire de lieu, réutilisé partout. `change` reçoit { lat, lon, pr, nom } ou null.
export async function blocLieu(el, l, change, X) {
  const T = await mesLieux(), dit = l => l ? `${l.nom ? `<b>${X.esc(l.nom)}</b><br>` : ''}${l.lat}, ${l.lon}${l.pr ? `, à ${l.pr} m près` : ''}` : 'Aucun lieu noté';
  el.innerHTML = `<p class="ou">${dit(l)}</p><div class="rang"><button class="btn" data-a="ici">Où je suis maintenant</button><button class="btn" data-a="carte">Choisir sur la carte</button>${l ? '<button class="btn" data-a="non">Sans lieu</button>' : ''}</div>${T.length ? `<p class="petit" style="margin:0">Mes lieux enregistrés</p><div class="puces" style="margin-top:6px">${T.map((t, i) => `<button data-t="${i}" aria-pressed="${l?.nom === t.nom}">${X.esc(t.nom)}</button>`).join('')}</div>` : ''}${l && !T.some(t => t.nom === l.nom) ? `<div class="rang nom-l"><input id="nl" placeholder="Nom du lieu : forêt d’Ahetze" aria-label="Nom du lieu" value="${X.esc(l.nom || '')}"><button class="btn" data-a="garde">Garder ce lieu</button></div>` : ''}`;
  const va = async v => { await change(v); blocLieu(el, v, change, X); };
  el.onclick = async e => {
    const b = e.target.closest('button'); if (!b) return; const a = b.dataset.a;
    if (b.dataset.t) return va({ ...T[+b.dataset.t] }); if (a === 'non') return va(null);
    if (a === 'ici') { b.textContent = 'Je cherche…'; const p = await position(); if (!p) { X.mot('Position introuvable. Autorise la localisation, ou choisis sur la carte.'); return blocLieu(el, l, change, X); } return va(p); }
    if (a === 'carte') { const p = await choisirSurCarte(l || X.lieu(), X); if (p) va(p); }
    if (a === 'garde') { const nom = el.querySelector('#nl').value.trim(); if (!nom) return X.mot('Donne-lui un nom.'); await gardeLieu({ ...l, nom }); X.mot('Lieu enregistré : ' + nom); va({ ...l, nom }); }
  };
}
