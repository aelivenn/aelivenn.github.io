// Reconnaître une photo : cadrage à la main, modèle dans le téléphone, puis comparaison côte à côte.
// Fiabilité mesurée le 30/12/2026 sur 655 photos récentes de France prises au hasard (voir JOURNAL.md).
const PHOTOS = { Aves: 'de profil, avec la tête et l’aile bien visibles', Mammalia: 'de profil, avec la tête et la queue', Reptilia: 'de la tête vue de côté et du dos, sans t’approcher', Amphibia: 'du dos, puis de la tête de côté', Insecta: 'du dessus, bien nette, puis de côté', Arachnida: 'du dessus, avec le dessin de l’abdomen', Mollusca: 'de la coquille de face, puis de l’ouverture', Animalia: 'd’ensemble, puis d’un détail de près', Plantae: 'de la fleur de face, puis d’une feuille entière', Fungi: 'du dessous du chapeau, puis du pied entier', Protozoa: 'de très près' };
let w; const attente = [];
function demande(msg, suivi) { w ||= new Worker(new URL('./ia.js', import.meta.url), { type: 'module' }); return new Promise((ok, ko) => { w.onmessage = ({ data }) => { if ('p' in data) return suivi?.(data.p); data.erreur ? ko(new Error(data.erreur)) : ok(data); }; w.onerror = e => ko(new Error(e.message || 'le moteur ne démarre pas')); w.postMessage(msg); }); }
export const modelePret = async () => 'caches' in self && !!await (await caches.open('ia')).match('/modele');
export async function installe(suivi) { navigator.storage?.persist?.(); return demande({}, suivi); }

export async function reconnaitre(o, z, X) {
  const { C, parId, img, nom, esc, maj, MOIS, choisir, garde } = X;
  if (!await modelePret()) {
    z.innerHTML = `<h2>Une première fois</h2><p>Je dois télécharger l'outil qui reconnaît les photos : 307 Mo, une seule fois. Ensuite il marche sans réseau, et tes photos ne quittent pas ton téléphone. Fais-le plutôt en Wi-Fi.</p><div class="rang"><button class="btn p" id="ia-dl">Télécharger</button><button class="btn" id="ia-non">Comparer à la main</button></div><div id="ia-av"></div>`;
    z.querySelector('#ia-non').onclick = () => guide(o, z, X);
    z.querySelector('#ia-dl').onclick = async e => { e.target.disabled = true; e.target.textContent = 'Téléchargement…'; const a = z.querySelector('#ia-av'); a.innerHTML = '<div class="barre2"></div><p class="petit">0 %</p>'; try { await installe(p => { a.firstChild.style.setProperty('--p', p * 100 + '%'); a.lastChild.textContent = p < 1 ? Math.round(p * 100) + ' %. Laisse l’écran allumé.' : 'Je le prépare…'; }); reconnaitre(o, z, X); } catch (x) { a.innerHTML = `<p>Le téléchargement s'est arrêté (${esc(x.message)}). Vérifie le réseau et réessaie.</p>`; e.target.disabled = false; e.target.textContent = 'Réessayer'; } };
    return;
  }
  // Cadrage
  const b = await createImageBitmap(o.photos[0]); let k = 1, cx = b.width / 2, cy = b.height / 2; const mn = Math.min(b.width, b.height);
  z.innerHTML = `<h2>Place-le dans le cadre</h2><p>Glisse la photo et zoome pour qu'il remplisse le carré. C'est ce qui aide le plus.</p><canvas id="cad" width="672" height="672" style="width:100%;aspect-ratio:1;border-radius:12px;touch-action:none;cursor:grab;background:#000"></canvas><label class="champ" style="margin:10px 0">Zoom<input id="zo" type="range" min="1" max="8" step=".05" value="1" style="padding:0;accent-color:var(--vif);height:44px"></label><button class="btn p l" id="go">Qui est-ce ?</button><div id="rep"></div>`;
  const c = z.querySelector('#cad'), x = c.getContext('2d'), zo = z.querySelector('#zo');
  const trace = () => { const s = mn / k; cx = Math.max(s / 2, Math.min(b.width - s / 2, cx)); cy = Math.max(s / 2, Math.min(b.height - s / 2, cy)); x.drawImage(b, cx - s / 2, cy - s / 2, s, s, 0, 0, 672, 672); }; trace();
  zo.oninput = () => { k = +zo.value; trace(); }; const doigts = new Map(); let d0 = 0, k0 = 1;
  c.onpointerdown = e => { doigts.set(e.pointerId, [e.clientX, e.clientY]); c.setPointerCapture(e.pointerId); if (doigts.size === 2) { const [p, q] = [...doigts.values()]; d0 = Math.hypot(p[0] - q[0], p[1] - q[1]); k0 = k; } };
  c.onpointermove = e => { const p = doigts.get(e.pointerId); if (!p) return; if (doigts.size === 1) { const r = mn / k / c.clientWidth; cx -= (e.clientX - p[0]) * r; cy -= (e.clientY - p[1]) * r; } doigts.set(e.pointerId, [e.clientX, e.clientY]); if (doigts.size === 2 && d0) { const [p, q] = [...doigts.values()]; k = Math.max(1, Math.min(8, k0 * Math.hypot(p[0] - q[0], p[1] - q[1]) / d0)); zo.value = k; } trace(); };
  c.onpointerup = c.onpointercancel = e => { doigts.delete(e.pointerId); d0 = 0; };
  const go = z.querySelector('#go'), rep = z.querySelector('#rep');
  go.onclick = async () => {
    go.disabled = true; go.textContent = 'Je regarde…'; rep.innerHTML = '';
    try {
      const vue = s => { const v = document.createElement('canvas'); v.width = v.height = 224; const y = v.getContext('2d', { willReadFrequently: true }); y.imageSmoothingQuality = 'high'; y.fillStyle = '#7a7468'; y.fillRect(0, 0, 224, 224); y.drawImage(b, cx - s / 2, cy - s / 2, s, s, 0, 0, 224, 224); return y.getImageData(0, 0, 224, 224).data; };
      const vues = [vue(mn / k), vue(mn / k * .6)];
      const r = await demande({ vues }), m = new Date(o.quand).getMonth(), n = r.ids.length, P = new Float64Array(n); let mx = -1e9;
      for (let i = 0; i < n; i++) { const e = parId.get(r.ids[i]); if (!e) { P[i] = -1e9; continue; } // espèces mises de côté
         P[i] = r.scores[i] + .7 * Math.log(e[5] + 1) + 1.5 * ((e[8] || e[7]) >> m & 1); if (P[i] > mx) mx = P[i]; }
      let s = 0; for (let i = 0; i < n; i++) s += P[i] = Math.exp(P[i] - mx); const l = Array.from(P, (p, i) => [p / s, i]).sort((a, b) => b[0] - a[0]).slice(0, 40).map(([p, i]) => [p, parId.get(r.ids[i])]);
      montre(l, r); 
    } catch (e) { console.error(e); rep.innerHTML = `<p>L'outil n'a pas pu travailler (${esc(e.message)}). Ferme les autres applis et réessaie.</p>`; }
    go.disabled = false; go.textContent = 'Recommencer avec ce cadre';
  };
  function montre(l, r) {
    const [p, e] = l[0], g = C.g[e[3]], ge = e[1].split(' ')[0], pg = l.filter(x => x[1][1].startsWith(ge + ' ')).reduce((a, x) => a + x[0], 0), fa = e[4].at(-1), pf = l.filter(x => x[1][4].includes(fa)).reduce((a, x) => a + x[0], 0), pc = q => q < .01 ? 'moins de 1 %' : Math.min(99, Math.round(q * 100)) + ' %';
    const cinq = l.slice(0, 5).filter((x, i) => i < 3 || x[0] > .01); garde(cinq.map(x => ({ i: x[1][0], l: x[1][1], f: x[1][2], p: +x[0].toFixed(3) })));
    const titre = p >= .9 ? 'Très probable' : p >= .5 ? 'Probable, à vérifier' : 'Je ne suis pas sûr';
    const aide = p >= .9 ? '' : pg > .8 && pg > p + .1 ? `<p>Je suis plus sûr du genre <i>${esc(ge)}</i> (${pc(pg)}) que de l'espèce.</p>` : pf > .8 && C.a[fa] ? `<p>Je suis plus sûr de la famille, ${esc(maj(C.a[fa][2] || C.a[fa][1]))} (${pc(pf)}), que de l'espèce.</p>` : '';
    rep.innerHTML = `<section style="margin-top:22px"><h2>${titre}</h2>${aide}${p < .9 ? `<p>Pour m'aider, prends une autre photo ${PHOTOS[g]}.</p>` : ''}<p>Compare avec ta photo avant de choisir.</p><div class="prop">${cinq.map(([q, r]) => `<article>${img(r)}<div><b style="font-size:20px">${esc(nom(r))}</b><br><span class="latin">${esc(r[1])}</span><div class="barre2" style="--p:${q * 100}%;margin:10px 0 4px"></div><span class="petit">${pc(q)}${r[7] ? r[7] >> new Date(o.quand).getMonth() & 1 ? `, déjà vu dans les Pyrénées-Atlantiques en ${MOIS[new Date(o.quand).getMonth()]}` : ', déjà vu dans les Pyrénées-Atlantiques' : ''}</span><div class="rang"><button class="btn p" data-s="${r[0]}">C'est ça</button><a class="btn" href="#/e/${r[0]}">Fiche</a></div></div></article>`).join('')}</div>${g === 'Fungi' || l.slice(0, 5).some(x => C.g[x[1][3]] === 'Fungi') ? '<p><b>Ne mange jamais un champignon sur la foi de cette appli.</b> Montre-le à un pharmacien ou à une société mycologique.</p>' : ''}<button class="btn l" id="main" style="margin-top:14px">Aucun des cinq : comparer à la main</button><p class="src">BioCLIP 2, Imageomics Institute, licence MIT. Il compare avec ${n0(r.ids.filter(i => parId.has(i)).length)} espèces vues en France. Le pourcentage tient compte du mois et de la fréquence de l'espèce en France. Mesure faite sur 655 photos de terrain : au-dessus de 90 %, il a raison environ 9 fois sur 10 ; sous 50 %, moins d'une fois sur trois.</p></section>`;
    rep.onclick = e => { const b = e.target.closest('[data-s]'); if (b) choisir(parId.get(+b.dataset.s)); }; rep.querySelector('#main').onclick = () => guide(o, z, X); rep.scrollIntoView({ behavior: 'smooth' });
  }
}
const n0 = n => n.toLocaleString('fr-FR');

// Comparaison à la main avec ce qui a été noté ici ce mois-ci.
const GROUPES = [['Aves', 'Un oiseau'], ['Mammalia', 'Un mammifère'], ['Insecta', 'Un insecte'], ['Arachnida', 'Une araignée'], ['Reptilia', 'Un reptile'], ['Amphibia', 'Un amphibien'], ['Mollusca', 'Un escargot, une limace'], ['Animalia', 'Un autre animal'], ['Plantae', 'Une plante, un arbre'], ['Fungi', 'Un champignon, un lichen']];
export function guide(o, z, { C, parId, img, nom, esc, MOIS, choisir }) {
  const m = new Date(o.quand).getMonth();
  z.innerHTML = `<h2>Qu'est-ce que tu as vu ?</h2><p>Compare avec ce qui a été noté ici en ${MOIS[m]}.</p><div class="sous">${GROUPES.map(([g, t]) => `<button class="btn" data-g="${g}">${t}</button>`).join('')}</div><div id="cmp"></div>`;
  z.onclick = e => {
    const b = e.target.closest('[data-g],[data-s],[data-plus]'); if (!b) return;
    if (b.dataset.s) return choisir(parId.get(+b.dataset.s));
    if (b.dataset.g) { z.g = b.dataset.g; z.n = 0; z.l = C.e.filter(r => C.g[r[3]] === z.g && r[7] >> m & 1 && r[9]).sort((a, b) => b[6] - a[6]); z.querySelector('#cmp').innerHTML = `<h3>${z.l.length} espèces possibles, les plus vues d'abord</h3><div class="prop"></div><button class="btn l" data-plus style="margin:14px 0">En comparer d'autres</button>`; }
    z.querySelector('.prop').insertAdjacentHTML('beforeend', z.l.slice(z.n, z.n + 6).map(r => `<article>${img(r)}<div><b>${esc(nom(r))}</b><br><span class="latin">${esc(r[1])}</span><div class="rang" style="padding:0"><button class="btn p" data-s="${r[0]}">C'est ça</button><a class="btn" href="#/e/${r[0]}">Fiche</a></div></div></article>`).join('')); z.n += 6;
    z.querySelector('[data-plus]').hidden = z.n >= z.l.length;
  };
}
