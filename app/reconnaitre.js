// Première version : comparaison guidée avec ce qui vit ici ce mois-ci.
// La reconnaissance automatique (BioCLIP) se branchera ici, une fois sa fiabilité mesurée.
const GROUPES = [['Aves', 'Un oiseau'], ['Mammalia', 'Un mammifère'], ['Insecta', 'Un insecte'], ['Arachnida', 'Une araignée'], ['Reptilia', 'Un reptile'], ['Amphibia', 'Un amphibien'], ['Actinopterygii', 'Un poisson'], ['Mollusca', 'Un coquillage, une limace'], ['Animalia', 'Un autre animal'], ['Plantae', 'Une plante, un arbre'], ['Fungi', 'Un champignon, un lichen'], ['Chromista', 'Une algue brune']];
export async function reconnaitre(o, z, { C, parId, img, nom, esc, MOIS, choisir }) {
  const m = new Date(o.quand).getMonth();
  z.innerHTML = `<h2>Qu'est-ce que tu as vu ?</h2><p>La reconnaissance automatique n'est pas encore branchée. En attendant, compare avec ce qui a été noté ici en ${MOIS[m]}.</p><div class="sous">${GROUPES.map(([g, t]) => `<button class="btn" data-g="${g}">${t}</button>`).join('')}</div><div id="cmp"></div>`;
  z.onclick = e => {
    const b = e.target.closest('[data-g],[data-s],[data-plus]'); if (!b) return;
    if (b.dataset.s) return choisir(parId.get(+b.dataset.s));
    if (b.dataset.g) { z.g = b.dataset.g; z.n = 0; z.l = C.e.filter(r => C.g[r[3]] === z.g && r[7] >> m & 1 && r[9]).sort((a, b) => b[6] - a[6]); z.querySelector('#cmp').innerHTML = `<h3>${z.l.length} espèces possibles, les plus vues d'abord</h3><div class="prop"></div><button class="btn l" data-plus style="margin:14px 0">En comparer d'autres</button>`; }
    z.querySelector('.prop').insertAdjacentHTML('beforeend', z.l.slice(z.n, z.n + 6).map(r => `<article>${img(r)}<div><b>${esc(nom(r))}</b><br><span class="latin">${esc(r[1])}</span><div class="rang" style="padding:0"><button class="btn p" data-s="${r[0]}">C'est elle ou lui</button><a class="btn" href="#/e/${r[0]}">Fiche</a></div></div></article>`).join('')); z.n += 6;
    z.querySelector('[data-plus]').hidden = z.n >= z.l.length;
  };
}
