// Mode balade : une rubrique à part. Le trajet, la durée, et tout ce qui est pris en route.
// Rien ne va dans le carnet tout seul. À la fin, on coche ce qu'on veut y mettre, et ça part aussi dans le bilan du jour.
import * as B from './base.js';
import { appareil, micro } from './capture.js';
import { carte, point } from './lieux.js';
const cle = id => 'balade:' + id, km = m => m < 1000 ? `${Math.round(m / 10) * 10} m` : `${(m / 1000).toFixed(1).replace('.', ',')} km`;
const duree = ms => { const m = Math.floor(ms / 6e4); return m < 60 ? `${m} min` : `${m / 60 | 0} h ${String(m % 60).padStart(2, '0')}`; };
const dist = (a, b) => { const r = Math.PI / 180, x = (b[1] - a[1]) * r * Math.cos((a[0] + b[0]) / 2 * r), y = (b[0] - a[0]) * r; return Math.hypot(x, y) * 6371e3; };
let W = null, suivi = null, verrou = null, file = Promise.resolve(), dessine = null;
const sauve = () => file = file.then(() => W && B.mets('reglages', W, cle(W.id))).catch(() => { });
export const enBalade = () => W;
async function veille(on) { try { if (on) verrou = await navigator.wakeLock?.request('screen'); else { await verrou?.release(); verrou = null; } } catch { } }
function suis() {
  if (suivi !== null || !navigator.geolocation) return;
  suivi = navigator.geolocation.watchPosition(p => { if (!W) return; const c = p.coords; if (c.accuracy > 45) return; const n = [+c.latitude.toFixed(6), +c.longitude.toFixed(6), Date.now()], d = W.pts.at(-1); if (d) { const x = dist(d, n), s = (n[2] - d[2]) / 1000; if (x < Math.max(6, c.accuracy * .5) || x / Math.max(1, s) > 12) return; W.m += x; } W.pts.push(n); if (W.pts.length % 5 === 1) sauve(); dessine?.(); }, () => { }, { enableHighAccuracy: true, maximumAge: 5000, timeout: 30000 });
}
document.addEventListener('visibilitychange', () => { if (W && document.visibilityState === 'visible') veille(true); else if (W) sauve(); });
// Si le téléphone a fermé l'appli en route, la balade reprend là où elle en était.
export async function reprend() { for (const k of await B.cles('reglages')) if (String(k).startsWith('balade:')) { const w = await B.lis('reglages', k); if (w && !w.fin) { if (Date.now() - (w.pts.at(-1)?.[2] || w.debut) > 10 * 36e5) { w.fin = w.pts.at(-1)?.[2] || w.debut; await B.mets('reglages', w, k); } else { W = w; suis(); } } } }
async function toutes() { const l = []; for (const k of await B.cles('reglages')) if (String(k).startsWith('balade:')) { const w = await B.lis('reglages', k); if (w?.fin) l.push(w); } return l.sort((a, b) => b.id - a.id); }
const jour = d => new Date(d).toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' });
const trace = (L, m, pts) => { const l = pts.map(p => [p[0], p[1]]), a = L.polyline(l, { color: '#fff', weight: 8, opacity: .9 }).addTo(m), b = L.polyline(l, { color: '#c2571a', weight: 4 }).addTo(m); return { ajoute: p => { a.addLatLng([p[0], p[1]]); b.addLatLng([p[0], p[1]]); }, bornes: () => b.getBounds() }; };
export async function pageBalade(b, X) { return b ? fiche(+b, X) : W ? route(X) : debut(X); }
async function debut(X) {
  const { vue, esc, lien } = X, l = await toutes();
  vue.innerHTML = `<div class="w tete"><h1>Balade</h1><p>Le chemin, le temps, la distance, et tout ce que tu prends en route. Ça reste à part de ton carnet. À la fin, tu choisis ce que tu veux y mettre.</p><button class="btn p l" id="b-g">Partir</button><p class="petit" style="margin-top:12px">Garde l’appli ouverte : si l’écran s’éteint, le téléphone coupe le suivi du chemin. Tes photos, elles, ne risquent rien.</p>${l.length ? `<section><h2>Tes balades</h2>${l.map(w => `<a class="ba" href="#/balade/${w.id}">${w.prises.find(p => p.t === 'photos') ? `<img src="${lien(w.prises.find(p => p.t === 'photos').b)}" alt="">` : '<span class="vide"></span>'}<span><b>${esc(w.nom || X.maj(jour(w.debut)))}</b><small>${duree(w.fin - w.debut)}, ${km(w.m)}${w.prises.length ? `, ${w.prises.length} prise${w.prises.length > 1 ? 's' : ''}` : ''}</small></span></a>`).join('')}</section>` : ''}</div>`;
  document.querySelector('#b-g').onclick = async () => { W = { id: Date.now(), debut: Date.now(), fin: null, pts: [], m: 0, prises: [], nom: '' }; await sauve(); veille(true); suis(); route(X); };
}
async function prend(X, t) {
  const f = document.querySelector('#feuille'), range = async b => { const p = { id: Date.now() + Math.random(), t, b: t === 'photos' ? await X.reduit(b) : b, q: Date.now(), l: W.pts.at(-1)?.slice(0, 2) || null }; W.prises.push(p); await sauve(); if (!p.l) X.positionne().then(l => { if (l) { p.l = [l.lat, l.lon]; sauve(); } }); return async () => { W.prises.splice(W.prises.indexOf(p), 1); await sauve(); }; };
  if (t === 'photos') { let tel = false; await appareil({ feuille: f, X, garde: range, telephone: () => { tel = true; } }); if (tel) { const i = document.createElement('input'); i.type = 'file'; i.accept = 'image/*'; i.capture = 'environment'; i.onchange = async () => { for (const x of i.files) await range(x); route(X); }; i.click(); } } else await micro({ feuille: f, X, garde: range });
  veille(true); route(X);
}
async function route(X) {
  const { vue, lien } = X; if (!W) return debut(X); const im = W.prises.filter(p => p.t === 'photos').slice(-8).reverse();
  vue.innerHTML = `<div class="w tete ro"><div class="ro-n"><span><b id="r-t"></b>en route</span><span><b id="r-m"></b>parcourus</span><span><b>${W.prises.length}</b>prise${W.prises.length > 1 ? 's' : ''}</span></div><div class="deux"><button class="btn p" id="r-p">Photo</button><button class="btn" id="r-s">Son</button></div>${im.length ? `<div class="bande">${im.map(p => `<span class="carte"><img src="${lien(p.b)}" alt=""></span>`).join('')}</div>` : ''}<div id="r-c" class="ca" style="height:44vh"></div><p class="petit" id="r-i"></p><button class="btn l" id="r-f">Terminer la balade</button></div>`;
  const $ = s => document.querySelector(s); let tr, m, moi, L; const maj = () => { if (!$('#r-t') || !W) { clearInterval(tic); dessine = null; return; } $('#r-t').textContent = duree(Date.now() - W.debut); $('#r-m').textContent = km(W.m); const d = W.pts.at(-1); $('#r-i').textContent = d ? '' : 'Je cherche ta position…'; if (m && d) { if (!tr) tr = trace(L, m, W.pts); else tr.ajoute(d); moi.setLatLng([d[0], d[1]]); m.panTo([d[0], d[1]]); } }, tic = setInterval(() => { if ($('#r-t') && W) $('#r-t').textContent = duree(Date.now() - W.debut); else clearInterval(tic); }, 5000);
  dessine = maj; maj(); $('#r-p').onclick = () => prend(X, 'photos'); $('#r-s').onclick = () => prend(X, 'sons');
  $('#r-f').onclick = async () => { W.fin = Date.now(); await sauve(); navigator.geolocation?.clearWatch(suivi); suivi = null; veille(false); const id = W.id; W = null; dessine = null; location.hash = '#/balade/' + id; };
  try { const d = W.pts.at(-1), c = d ? { lat: d[0], lon: d[1] } : X.lieu(); ({ m, L } = await carte($('#r-c'), c, 16)); moi = L.circleMarker([c.lat, c.lon], { radius: 8, color: '#fff', weight: 3, fillColor: '#1a66c9', fillOpacity: 1 }).addTo(m); if (d) { tr = trace(L, m, W.pts); } } catch { $('#r-c')?.remove(); }
}
async function fiche(id, X) {
  const { vue, esc, lien, maj } = X, w = await B.lis('reglages', cle(id)); if (!w) return debut(X); const h = d => new Date(d).toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' });
  const P = w.prises, libres = P.filter(p => !p.o), coche = new Set();
  vue.innerHTML = `<div class="w tete"><div class="fil"><a href="#/balade">Balades</a></div><h1>${esc(w.nom || maj(jour(w.debut)))}</h1><div class="ro-n"><span><b>${duree(w.fin - w.debut)}</b>de ${h(w.debut)} à ${h(w.fin)}</span><span><b>${km(w.m)}</b>parcourus</span></div>${w.pts.length > 1 ? '<div id="r-c" class="ca" style="height:40vh"></div>' : ''}
  ${P.length ? `<section><h2>Pris en route</h2><p>${libres.length ? 'Touche ce que tu veux mettre dans ton carnet. Ça ira aussi dans le bilan du jour.' : 'Tout est dans ton carnet.'}</p><div class="choisis">${P.map((p, i) => `<button data-i="${i}" aria-pressed="false" ${p.o ? 'class="fait"' : ''}>${p.t === 'photos' ? `<img src="${lien(p.b)}" alt="Photo prise à ${h(p.q)}">` : `<span class="vide">Son</span>`}<small>${p.o ? 'Dans le carnet' : h(p.q)}</small></button>`).join('')}</div>${libres.length ? '<div class="rang" id="r-a"><button class="btn" id="r-to">Tout choisir</button><button class="btn p" id="r-ca" disabled>Mettre dans le carnet</button></div><label class="case" id="r-me" hidden><input type="checkbox"> C’est le même animal ou la même plante sur toutes</label>' : ''}<div id="r-ec"></div></section>` : '<p>Rien de pris en route. Juste marcher, c’est bien aussi.</p>'}
  <section><label class="champ">Nom de la balade<input id="r-no" value="${esc(w.nom || '')}" placeholder="Le tour du lac"></label><button class="btn" id="r-x">Effacer cette balade</button></section></div>`;
  const $ = s => document.querySelector(s), garde = () => B.mets('reglages', w, cle(id)), rend = () => { vue.querySelectorAll('[data-i]').forEach(b => b.setAttribute('aria-pressed', coche.has(+b.dataset.i))); const c = $('#r-ca'); if (c) { c.disabled = !coche.size; c.textContent = coche.size ? `Mettre dans le carnet (${coche.size})` : 'Mettre dans le carnet'; $('#r-me').hidden = coche.size < 2; } };
  vue.querySelectorAll('[data-i]').forEach(b => b.onclick = () => { const i = +b.dataset.i, p = P[i]; if (p.t === 'sons' && !p.o) $('#r-ec').innerHTML = `<audio controls src="${lien(p.b)}"></audio>`; if (p.o) return location.hash = '#/o/' + p.o; coche.has(i) ? coche.delete(i) : coche.add(i); rend(); });
  if ($('#r-to')) $('#r-to').onclick = () => { P.forEach((p, i) => p.o || coche.add(i)); rend(); };
  if ($('#r-ca')) $('#r-ca').onclick = async () => {
    const l = [...coche].sort((a, b) => a - b).map(i => P[i]), G = $('#r-me input').checked ? [l] : l.map(p => [p]); let n = Date.now();
    for (const g of G) { const a = g[0], o = { id: n++, quand: new Date(a.q).toISOString(), photos: g.filter(p => p.t === 'photos').map(p => p.b), sons: g.filter(p => p.t === 'sons').map(p => p.b), texte: '', nb: '', entendu: g.every(p => p.t === 'sons'), balade: id, ...(a.l ? { lieu: { lat: +a.l[0].toFixed(5), lon: +a.l[1].toFixed(5), pr: 15 } } : {}) }; await B.mets('obs', o); g.forEach(p => p.o = o.id); }
    await garde(); X.mot(`${G.length} observation${G.length > 1 ? 's' : ''} dans ton carnet et dans le bilan.`); fiche(id, X);
  };
  $('#r-no').onchange = async e => { w.nom = e.target.value.trim(); await garde(); $('h1').textContent = w.nom || maj(jour(w.debut)); };
  let sur = false; $('#r-x').onclick = async e => { if (!sur) { sur = true; e.target.textContent = 'Appuie encore pour effacer'; return; } await B.ote('reglages', cle(id)); location.hash = '#/balade'; };
  if (w.pts.length > 1) try { const { m, L } = await carte($('#r-c'), { lat: w.pts[0][0], lon: w.pts[0][1] }, 15), t = trace(L, m, w.pts); m.fitBounds(t.bornes(), { padding: [24, 24] }); for (const p of P) if (p.l) L.marker(p.l, { icon: point(L, 'var(--vif)', 22) }).addTo(m); } catch { $('#r-c')?.remove(); }
}
