// Garde l'appli utilisable sans réseau. Changer V à chaque mise en ligne.
// no-cache : le téléphone demande si le fichier a changé et ne retélécharge que ceux-là.
importScripts('app/veille.js');
const V = 'v112', APP = 'app-' + V;
const BASE = ['./', 'index.html', 'app/style.css', 'app/portrait.js', 'app/accueil.js', 'app/actus.js', 'app/cris.js', 'app/abri.js', 'app/cadre.js', 'app/milieu.js', 'app/pastille.png', 'app/texte.js', 'donnees/cris.json', 'donnees/abris.json', 'donnees/cadre.json', 'donnees/lieux.json', 'donnees/banque.json', 'donnees/sons.json', 'donnees/cles-gbif.json', 'donnees/cles-reunies.json', 'app/album.js', 'app/garde.js', 'app/mois.js', 'app/meteo.js', 'app/pas.js', 'app/decor.js', 'app/endroits.js', 'app/retour.js', 'app/film.js', 'app/vivants.js', 'app/serie.js', 'ia/animal.json', 'app/parcours.js', 'app/zone.js', 'app/veille.js', 'app/alertes.js', 'app/coin.js', 'app/eau.js', 'app/obs.js', 'donnees/departements.json', 'donnees/eau.json', 'app/quete.js', 'app/ailleurs.js', 'app/app.js', 'app/apprendre.js', 'app/aube.js', 'app/piste.js', 'app/rogne.js', 'app/mesure.js', 'donnees/reconnaitre.json', 'ia/pas.json', 'ia/table-pas.bin', 'ia/indices.json', 'ia/table-indices.bin', 'app/audio.js', 'app/balade.js', 'app/base.js', 'app/bilan.js', 'app/capte.js', 'app/capture.js', 'app/ciel.js', 'app/croiser.js', 'app/globe.js', 'app/ia-son.js', 'app/ia.js', 'app/lieux.js', 'app/missions.js', 'app/moteur.js', 'app/oreille.js', 'app/outils-ia.js', 'app/proteges.js', 'app/reconnaitre.js', 'app/resultat.js', 'app/saison.js', 'app/sos.js', 'app/terrain.js', 'app/traces.js', 'police/texte.woff2', 'police/italique.woff2', 'police/billet-titre.woff', 'police/billet-texte.woff', 'carte/leaflet.css', 'carte/leaflet-src.esm.js', 'app/logo-192.png', 'manifest.webmanifest', 'donnees/catalogue.json', 'donnees/mesures.json', 'donnees/groupes.json', 'donnees/lecons.json', 'donnees/proteges.json', 'donnees/paysages.json', 'donnees/oiseaux-ia.json', 'donnees/oiseaux-monde.json', 'donnees/monde.json', 'donnees/noms.json', 'donnees/mots.json', 'donnees/jeux.json', 'donnees/sons-liens.json', 'donnees/indices-ok.json', 'donnees/pays.json', 'donnees/traces.json', 'donnees/photos-retirees.json', 'donnees/fiches/liste.json'];
self.addEventListener('install', e => e.waitUntil(caches.open(APP).then(c => c.addAll(BASE.map(u => new Request(u, { cache: 'no-cache' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => (n.startsWith('app-') && n !== APP) || n === 'polices').map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url); if (e.request.method !== 'GET') return;
  if (u.origin === location.origin && /\/ia\/[a-z]+-\d+\.bin/.test(u.pathname)) return; // outils de reconnaissance : l'appli les range elle-même
  if (u.origin === location.origin && /moteur-ia\/|ia\/table-|ia\/voix/.test(u.pathname)) return e.respondWith(depuis(e.request, 'ia-fichiers-1')); // gros fichiers, gardés d'une version à l'autre
  if (u.origin === location.origin && /donnees\/(textes\/|silhouettes\/|actualites|echouages)/.test(u.pathname)) return e.respondWith(frais(e.request, 'textes', e)); // textes : montre ce qui est gardé, puis met à jour
  if (u.origin === location.origin && /\/paysages\//.test(u.pathname)) return e.respondWith(depuis(e.request, 'paysages')); // gardés d'une version à l'autre
  if (/data\.geopf\.fr\/wmts|tile\.openstreetmap/.test(u.href)) return e.respondWith(depuis(e.request, 'cartes'));
  if (u.origin === location.origin) return e.respondWith(depuis(e.request, APP));
  if (/inaturalist-open-data/.test(u.host)) return e.respondWith(photo(e.request));
});
async function depuis(r, nom) {
  const c = await caches.open(nom), g = await c.match(r, { ignoreSearch: nom === APP }) || (/\/sons\//.test(r.url) ? await (await caches.open('photos')).match(r.url) : null);
  if (g) { if (r.headers.has('range')) return morceau(r, g); return g; }
  const x = await fetch(r); if (x.ok && x.status === 200) c.put(r, x.clone()).catch(() => { }); return x;
}
async function frais(r, nom, e) { const c = await caches.open(nom), g = await c.match(r), n = fetch(r).then(x => { if (x.ok) c.put(r, x.clone()); return x; }); if (!g) return n; e.waitUntil(n.catch(() => { })); return g; }
async function morceau(r, g) { const b = await g.arrayBuffer(), m = /bytes=(\d+)-(\d*)/.exec(r.headers.get('range')), a = m ? +m[1] : 0, z = m && m[2] ? Math.min(+m[2], b.byteLength - 1) : b.byteLength - 1; return new Response(b.slice(a, z + 1), { status: 206, headers: { 'Content-Type': g.headers.get('Content-Type') || 'audio/mpeg', 'Content-Range': `bytes ${a}-${z}/${b.byteLength}`, 'Content-Length': z - a + 1, 'Accept-Ranges': 'bytes' } }); }
// Photos : d'abord celles que tu as gardées, ensuite les dernières vues, ensuite le réseau.
async function photo(r) {
  const g = await (await caches.open('photos')).match(r.url) || await (await caches.open('vues')).match(r.url); if (g) return g;
  const x = await fetch(r.url, { mode: 'cors' }); if (x.ok) { const c = await caches.open('vues'); c.put(r.url, x.clone()); if (Math.random() < .02) c.keys().then(k => { if (k.length > 3000) k.slice(0, k.length - 2500).forEach(q => c.delete(q)); }); } return x;
}

// Les alertes : le téléphone réveille l'appli une ou deux fois par jour, elle regarde, et ne parle que s'il y a du nouveau.
self.addEventListener('periodicsync', e => { if (e.tag === 'veille') e.waitUntil(self.Veille.veille(self.registration).catch(() => { })); });
self.addEventListener('notificationclick', e => { e.notification.close(); const u = new URL('./' + (e.notification.data?.u || ''), self.registration.scope).href; e.waitUntil(self.clients.matchAll({ type: 'window' }).then(l => l[0] ? l[0].navigate(u).then(c => c?.focus()) : self.clients.openWindow(u))); });
