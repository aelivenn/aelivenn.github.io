// Garde l'appli utilisable sans réseau. Changer V à chaque mise en ligne.
const V = 'v7', APP = 'app-' + V;
const BASE = ['./', 'index.html', 'app/style.css', 'app/app.js', 'app/moteur.js', 'app/base.js', 'app/ciel.js', 'app/globe.js', 'app/reconnaitre.js', 'app/ia.js', 'app/lieux.js', 'app/bilan.js', 'app/jeux.js', 'app/saison.js', 'carte/leaflet.css', 'carte/leaflet-src.esm.js', 'donnees/jeux.json', 'donnees/indices-ok.json', 'deco/hiver-coin.webp', 'deco/hiver-sol.webp', 'deco/printemps-coin.webp', 'deco/printemps-sol.webp', 'deco/printemps-0.webp', 'deco/printemps-1.webp', 'deco/ete-coin.webp', 'deco/ete-sol.webp', 'deco/ete-0.webp', 'deco/ete-1.webp', 'deco/automne-coin.webp', 'deco/automne-sol.webp', 'deco/automne-0.webp', 'deco/automne-1.webp', 'deco/automne-2.webp', 'deco/automne-3.webp', 'app/icone-192.png', 'manifest.webmanifest', 'donnees/catalogue.json', 'donnees/mesures.json', 'donnees/terres.json', 'donnees/photos-retirees.json', 'donnees/fiches/liste.json'];
self.addEventListener('install', e => e.waitUntil(caches.open(APP).then(c => c.addAll(BASE.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('app-') && n !== APP).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url); if (e.request.method !== 'GET') return;
  if (u.origin === location.origin && /moteur-ia\/|empreintes\.bin/.test(u.pathname)) return e.respondWith(depuis(e.request, 'ia-fichiers-1')); // gros fichiers, gardés d'une version à l'autre
  if (u.origin === location.origin && /donnees\/textes\//.test(u.pathname)) return e.respondWith(frais(e.request, 'textes', e)); // textes : montre ce qui est gardé, puis met à jour
  if (/data\.geopf\.fr\/wmts|tile\.openstreetmap/.test(u.href)) return e.respondWith(depuis(e.request, 'cartes'));
  if (u.origin === location.origin) return e.respondWith(depuis(e.request, APP));
  if (/inaturalist-open-data/.test(u.host)) return e.respondWith(photo(e.request));
  if (/fonts\.(googleapis|gstatic)\.com/.test(u.host)) return e.respondWith(depuis(e.request, 'polices'));
});
async function depuis(r, nom) {
  const c = await caches.open(nom), g = await c.match(r, { ignoreSearch: nom === APP }) || (/\/sons\//.test(r.url) ? await (await caches.open('photos')).match(r.url) : null);
  if (g) { if (r.headers.has('range')) return morceau(r, g); return g; }
  const x = await fetch(r); if (x.ok && x.status === 200) c.put(r, x.clone()); return x;
}
async function frais(r, nom, e) { const c = await caches.open(nom), g = await c.match(r), n = fetch(r).then(x => { if (x.ok) c.put(r, x.clone()); return x; }); if (!g) return n; e.waitUntil(n.catch(() => { })); return g; }
async function morceau(r, g) { const b = await g.arrayBuffer(), m = /bytes=(\d+)-(\d*)/.exec(r.headers.get('range')), a = m ? +m[1] : 0, z = m && m[2] ? Math.min(+m[2], b.byteLength - 1) : b.byteLength - 1; return new Response(b.slice(a, z + 1), { status: 206, headers: { 'Content-Type': g.headers.get('Content-Type') || 'audio/mpeg', 'Content-Range': `bytes ${a}-${z}/${b.byteLength}`, 'Content-Length': z - a + 1, 'Accept-Ranges': 'bytes' } }); }
// Photos : d'abord celles que tu as gardées, ensuite les dernières vues, ensuite le réseau.
async function photo(r) {
  const g = await (await caches.open('photos')).match(r.url) || await (await caches.open('vues')).match(r.url); if (g) return g;
  const x = await fetch(r.url, { mode: 'cors' }); if (x.ok) { const c = await caches.open('vues'); c.put(r.url, x.clone()); if (Math.random() < .02) c.keys().then(k => { if (k.length > 3000) k.slice(0, k.length - 2500).forEach(q => c.delete(q)); }); } return x;
}
