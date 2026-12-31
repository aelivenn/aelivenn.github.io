// Traces et indices : le chapitre d'Explorer, et le guide « Empreintes et autres » de l'analyse photo.
// Photos vues une par une, choisies dans outils/traces-choix.json. Tailles : fiche « Identification des empreintes », Société d'histoire naturelle d'Autun.
export const CAT = {
  empreinte: ['Empreintes', 'Pose une pièce à côté et prends la photo bien à la verticale. Suis la piste : la bonne empreinte est souvent la troisième ou la quatrième.'],
  crotte: ['Crottes', 'Regarde sans toucher. La forme, l’endroit et ce qu’il y a dedans parlent plus que la couleur.'],
  pelote: ['Pelotes', 'Une boule de poils et de petits os, recrachée par un rapace. Souvent au pied d’un arbre ou dans une grange.'],
  repas: ['Restes de repas', 'Un cône épluché, un tronc taillé en crayon, une écorce creusée : chacun a sa façon de manger.'],
  plume: ['Plumes', 'Laisse-la sur place : pour les oiseaux protégés, la loi interdit de la garder. Photographie les deux faces.'],
  nid: ['Nids', 'Regarde de loin et repars vite. Ne prends en photo que ce qui se voit sans rien écarter.'],
  oeuf: ['Œufs et pontes', 'On ne touche à rien. Une coquille vide au sol est souvent portée là par les parents.'],
  terrier: ['Terriers et abris', 'Reste à côté de l’entrée, jamais devant. Des toiles d’araignée en travers veulent dire que personne n’est passé.'],
  toile: ['Toiles', 'La forme de la toile suffit parfois à nommer la famille. La rosée du matin les fait apparaître.'],
  cocon: ['Cocons et nids de soie', 'Ne touche jamais un nid de processionnaires : leurs poils brûlent la peau et les yeux.'],
  mue: ['Mues', 'La peau vide qu’un animal laisse en grandissant. Sur les roseaux, celles des libellules.'],
  galle: ['Galles', 'La plante les fabrique autour d’une larve. Une forme, une espèce, souvent un seul arbre.'],
};
const TAILLE = { 'Capreolus capreolus': [2.7, 5], 'Cervus elaphus': [6.5, 12], 'Sus scrofa': [6.8, 11], 'Vulpes vulpes': [5, 6.3], 'Felis silvestris': [3.5, 4.8], 'Lutra lutra': [5.2, 8.9], 'Martes foina': [3, 6], 'Martes martes': [3, 6], 'Meles meles': [5.5, 8.5], 'Mustela erminea': [1.8, 3.5], 'Mustela nivalis': [1, 3], 'Mustela putorius': [2.8, 4.5], 'Neogale vison': [3, 4.5], 'Genetta genetta': [3, 4.2], 'Erinaceus europaeus': [3, 4.5], 'Lepus europaeus': [4, 7], 'Oryctolagus cuniculus': [2.7, 4], 'Castor fiber': [5.1, 17], 'Sciurus vulgaris': [2.8, 6], 'Myocastor coypus': [4.5, 10] };
const FORMES = {
  empreinte: [['Deux ongles, un sabot', ['Capreolus capreolus', 'Sus scrofa', 'Cervus elaphus', 'Rupicapra pyrenaica', 'Dama dama', 'Capra pyrenaica']], ['Quatre doigts avec des griffes', ['Vulpes vulpes'], 'Un chien laisse une empreinte très proche, plus ronde, avec les griffes en éventail.'], ['Quatre doigts sans griffes', ['Genetta genetta', 'Felis silvestris'], 'Un chat de maison laisse la même que le chat forestier.'], ['Cinq doigts avec des griffes', ['Meles meles', 'Lutra lutra', 'Martes foina', 'Martes martes', 'Mustela putorius', 'Mustela erminea', 'Mustela nivalis', 'Neogale vison', 'Erinaceus europaeus', 'Ursus arctos']], ['Une petite main aux doigts fins', ['Sciurus vulgaris', 'Myocastor coypus', 'Castor fiber', 'Marmota marmota', 'Rattus norvegicus']], ['Des bonds, sans doigts nets', ['Lepus europaeus', 'Oryctolagus cuniculus', 'Sciurus vulgaris']], ['Trois doigts en étoile, un oiseau', 'Aves'], ['Palmée', ['Anas platyrhynchos', 'Cygnus olor', 'Anser anser', 'Larus michahellis']]],
  crotte: [['Des billes', ['Capreolus capreolus', 'Cervus elaphus', 'Rupicapra pyrenaica', 'Dama dama', 'Capra pyrenaica', 'Lepus europaeus', 'Oryctolagus cuniculus']], ['Un boudin tordu ou pointu', ['Vulpes vulpes', 'Martes foina', 'Martes martes', 'Genetta genetta', 'Felis silvestris', 'Mustela nivalis', 'Neogale vison', 'Erinaceus europaeus', 'Bufo spinosus']], ['Un gros tas', ['Ursus arctos', 'Sus scrofa', 'Meles meles']], ['Au bord de l’eau', ['Lutra lutra', 'Myocastor coypus', 'Castor fiber', 'Neogale vison', 'Anser anser']], ['Celle d’un oiseau', 'Aves'], ['Toute petite', ['Podarcis muralis', 'Osmoderma eremita', 'Mustela nivalis']]],
};
let D; const lis = async () => D ||= await fetch('donnees/traces.json').then(r => r.json());
export const tousIndices = lis;
const url = (p, t) => `https://inaturalist-open-data.s3.amazonaws.com/photos/${p[1]}/${t}.${p[2]}`, cm = x => String(x).replace('.', ',');
const especes = async (X, c) => Object.entries(await lis()).filter(([i, l]) => X.parId.has(+i) && l.some(p => p[0] === c)).map(([i, l]) => [X.parId.get(+i), l.filter(p => p[0] === c)]).sort((a, b) => (X.C.g[b[0][3]] === 'Mammalia') - (X.C.g[a[0][3]] === 'Mammalia') || b[0][6] - a[0][6]);
const taille = (r, c) => c === 'empreinte' && TAILLE[r[1]] ? `${cm(TAILLE[r[1]][0])} à ${cm(TAILLE[r[1]][1])} cm de long` : '';
const carte = (X, [r, l], c) => `<a href="#/traces/${c}.${r[0]}"><img loading="lazy" crossorigin="anonymous" src="${url(l[0], 'medium')}" alt="${CAT[c][0]} : ${X.esc(X.nom(r))}"><b>${X.esc(X.nom(r))}</b>${taille(r, c) ? `<small>${taille(r, c)}</small>` : ''}</a>`;
export async function pageTraces(b, X) {
  const { vue, esc, nom } = X, [c, i] = (b || '').split('.');
  if (!CAT[c]) {
    const T = await Promise.all(Object.keys(CAT).map(async c => [c, await especes(X, c)]));
    vue.innerHTML = `<div class="w tete"><div class="fil"><a href="#/explorer">Explorer</a></div><h1>Traces et indices</h1><p>Ce que les vivants laissent derrière eux. Tu ne les vois pas, mais ils sont passés.</p><div class="secs">${T.filter(x => x[1].length).map(([c, l]) => `<a href="#/traces/${c}"><span class="im3">${l.slice(0, 3).map(x => `<img loading="lazy" crossorigin="anonymous" src="${url(x[1][0], 'medium')}" alt="">`).join('')}</span><b>${CAT[c][0]}</b><small>${l.length} espèce${l.length > 1 ? 's' : ''}</small></a>`).join('')}</div><p class="src">Photos d’iNaturalist sous licence libre, vues une par une. S’il manque une espèce, c’est qu’aucune photo libre et sûre n’a été trouvée.</p></div>`; return;
  }
  const L = await especes(X, c), x = i && L.find(x => x[0][0] === +i);
  if (x) { const [r, l] = x; vue.innerHTML = `<div class="w tete"><div class="fil"><a href="#/traces">Traces</a> › <a href="#/traces/${c}">${CAT[c][0]}</a></div><h1>${esc(nom(r))}</h1>${taille(r, c) ? `<p>Empreinte de ${taille(r, c)}.</p>` : ''}<div class="grandes">${l.map(p => `<figure><img crossorigin="anonymous" src="${url(p, 'large')}" alt="${CAT[c][0]} : ${esc(nom(r))}"><figcaption>${esc(p[3])}, ${X.LIC[X.C.k[p[4]]]}</figcaption></figure>`).join('')}</div><a class="btn p l" href="#/e/${r[0]}">Voir sa fiche</a></div>`; return; }
  vue.innerHTML = `<div class="w tete"><div class="fil"><a href="#/explorer">Explorer</a> › <a href="#/traces">Traces</a></div><h1>${CAT[c][0]}</h1><p>${CAT[c][1]}</p><div class="tr">${L.map(x => carte(X, x, c)).join('')}</div>${c === 'empreinte' ? '<p class="src">Tailles : Société d’histoire naturelle d’Autun, fiche d’identification des empreintes. Sans taille indiquée : inconnue de l’appli.</p>' : ''}</div>`;
}
// Dans l'analyse : on répond à une ou deux questions, puis on compare avec de vraies photos.
export async function traces(z, X) {
  z.innerHTML = `<h2>C’est plutôt</h2><div class="sous">${Object.entries(CAT).map(([c, [t]]) => `<button class="btn" data-c="${c}" aria-pressed="false">${t}</button>`).join('')}</div><div id="tr-q"></div><div id="tr-l"></div>`;
  let c, f = -1, t = -1; const q = z.querySelector('#tr-q'), v = z.querySelector('#tr-l'), T = [['Moins de 3 cm', 0, 3], ['3 à 6 cm', 3, 6], ['Plus de 6 cm', 6, 99]], puces = (l, k, on) => l.map((x, i) => `<button class="btn" data-${k}="${i}" aria-pressed="${on === i}">${x[0]}</button>`).join('');
  const rend = async () => {
    const F = FORMES[c], prêt = !F || f >= 0; q.innerHTML = F ? `<h3>Quelle forme ?</h3><div class="sous">${puces(F, 'f', f)}</div>${c === 'empreinte' && f >= 0 && F[f][1] !== 'Aves' ? `<h3>Quelle longueur, sans les griffes ?</h3><div class="sous">${puces(T, 't', t)}</div>` : ''}` : ''; if (!prêt) { v.innerHTML = ''; return; }
    let l = await especes(X, c); if (F) { const s = F[f][1]; l = l.filter(([r]) => s === 'Aves' ? X.C.g[r[3]] === 'Aves' : s.includes(r[1])); if (t >= 0 && c === 'empreinte') l = l.filter(([r]) => { const m = TAILLE[r[1]]; return !m || m[0] < T[t][2] && m[1] >= T[t][1]; }); }
    v.innerHTML = `<h3>${l.length ? 'Compare avec ta photo' : 'Rien de connu ici avec cette forme et cette taille'}</h3>${F?.[f]?.[2] ? `<p>${F[f][2]}</p>` : ''}<div class="grandes">${l.map(([r, p]) => `<article><div class="defi">${p.map(p => `<img loading="lazy" crossorigin="anonymous" src="${url(p, 'medium')}" alt="${X.esc(X.nom(r))}">`).join('')}</div><h3>${X.esc(X.nom(r))}</h3>${taille(r, c) ? `<p>${taille(r, c)}</p>` : ''}<div class="rang"><button class="btn p" data-s="${r[0]}">C’est ça</button><a class="btn" href="#/e/${r[0]}">Sa fiche</a></div></article>`).join('')}</div><p class="src">Ici l’appli ne devine pas toute seule : aucun outil libre ne lit assez bien les traces. C’est toi qui compares.</p>`;
  };
  z.onclick = e => { const b = e.target.closest('[data-c],[data-f],[data-t],[data-s]'); if (!b) return; if (b.dataset.s) return X.choisir(X.parId.get(+b.dataset.s)); if (b.dataset.c) { c = b.dataset.c; f = t = -1; z.querySelectorAll('[data-c]').forEach(x => x.setAttribute('aria-pressed', x === b)); } else if (b.dataset.f) { f = +b.dataset.f; t = -1; } else t = t === +b.dataset.t ? -1 : +b.dataset.t; rend(); };
}
