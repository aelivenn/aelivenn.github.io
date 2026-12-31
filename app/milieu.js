// Les paysages où vit une espèce, lus dans son texte (Wikipédia) ou dans les bases de traits. Rien d'écrit : on ne montre rien.
// clé : [nom affiché, mots cherchés dans le texte, étiquette des bases]
export const MI = {
  tropicale: ['Forêt tropicale', /for[êe]ts?[^.,;]{0,25} (tropicales?|équatoriales?|pluviales?|ombrophiles?)|jungles?|forêts humides (subtropicales|tropicales)/],
  foret: ['Forêt', /\bfor[êe]ts?\b|\bsous-bois\b|\bboisée?s?\b|\bboisements?\b|\bfutaies?\b|\bhêtraies?\b|\bchênaies?\b|\bpinèdes?\b|\bsapinières?\b|\btaïga\b|\bles bois\b|\bfeuillus\b|\bconifères\b|\bsous les (hêtres|chênes|pins|épicéas|sapins|bouleaux)\b|\bbois (clairs?|humides|de feuillus|de conifères|frais|mixtes)/, 'foret'],
  boismort: ['Bois mort', /\bbois morts?\b|\bbois des feuillus|\bbois[^.]{0,30} ou morts\b|\bbois (pourris?|en décomposition|décomposé|mourant)|\bsouches?\b|\btroncs? (morts?|pourris|en décomposition|couchés)|arbres (morts|dépérissants|mourants)|\bsaproxyliques?|\bsaprophyte sur bois/],
  sousecorce: ['Sous l’écorce', /\b(sous|sur) les? écorces?\b|\b(sous|sur) l['’]écorce/],
  litiere: ['Feuilles mortes, au sol', /\blitière\b|feuilles mortes|\bhumus\b/],
  souspierres: ['Sous les pierres', /sous (les|des) (pierres|cailloux|rochers)/],
  haie: ['Haies et lisières', /\bhaies?\b|\bbocages?\b|\bbosquets?\b|\blisières?\b|\bfourrés?\b|\bbuissons?\b|\btaillis\b|\bbroussailles?\b/, 'bosquet buisson'],
  prairie: ['Prairie', /\bprairies?\b|\bles prés\b|\bdes prés\b|\bprés (humides|secs)|\bpelouses?\b|\bherbages?\b|\bpâturages?\b|\bpâtures?\b|\bmilieux herbacés\b|\bherbes hautes\b/, 'prairie'],
  lande: ['Lande', /\blandes?\b|\bbruyères?\b|\bajoncs\b/],
  garrigue: ['Garrigue et maquis', /\bgarrigues?\b|\bmaquis\b|\bmatorrals?\b/],
  steppe: ['Steppe', /\bsteppes?\b|\bsteppiques?\b/],
  champ: ['Champs', /\bchamps\b|\bcultures\b|\bcultivée?s?\b|\bfriches?\b|\bterres agricoles\b|\bmilieux agricoles\b|\bvignes\b|\bvergers?\b/],
  jardin: ['Jardin', /\bjardins?\b|\bparcs et\b|\bet (les )?parcs\b|\bpotagers?\b|\bparcs urbains\b/],
  ville: ['Villes et villages', /\bvilles?\b|\bvillages\b|\bmilieux? urbains?\b|\bzones? urbaines?\b|\bhabitations\b|\bles maisons\b|\bbâtiments\b/, 'ville'],
  mur: ['Vieux mur', /\bvieux murs?\b|\bmurs?\b|\bmurets?\b|\bmurailles?\b/],
  grotte: ['Grotte', /\bgrottes?\b|\bcavernes?\b|\bcavernicoles?\b/],
  montagne: ['Montagne', /\bmontagnes?\b|\bmontagneux|\balpages?\b|\bétage (alpin|subalpin|montagnard)|\bsubalpin|\balpine?s?\b/, 'montagne'],
  eboulis: ['Éboulis et rochers', /\béboulis\b|\brocailles?\b|\brocailleux|\brochers?\b|\brocheux|\bmilieux rocheux\b|\bzones rocheuses\b/, 'rocher'],
  falaise: ['Falaise', /\bfalaises?\b|\bparois? rocheuses?\b|\bescarpements?\b/],
  mare: ['Mare, étang, lac', /\bmares?\b|\bétangs?\b|\blacs?\b|\beaux? (stagnantes?|dormantes?|calmes?)|\bpoints? d['’]eau\b|\bplans? d['’]eau\b/, 'douce'],
  riviere: ['Rivière', /\brivières?\b|\bcours d['’]eau\b|\bfleuves?\b|\beaux? courantes?\b|\bripisylves?\b|\bberges?\b|\bruisseaux?\b/],
  torrent: ['Torrent', /\btorrents?\b|\bcascades?\b|\bsources? (froides|de montagne)/],
  marais: ['Marais', /\bmarais\b|\bmarécages?\b|\bmarécageu|\bzones? humides?\b/, 'marais'],
  roseliere: ['Roselière', /\broselières?\b|\broseaux\b|\bphragmitaies?\b/, 'roseliere'],
  tourbiere: ['Tourbière', /\btourbières?\b|\bsphaignes\b|\btourbeu/],
  dune: ['Dunes', /\bdunes?\b|\bdunaires?\b/],
  plage: ['Plage', /\bplages?\b|\bgrèves?\b|\bestuaires?\b|\bvasières?\b/],
  estran: ['Rochers à marée basse', /\bestran\b|\bintertidale?\b|\bzones? de balancement\b|\brochers? (littoraux|côtiers|marins)|\bcôtes? rocheuses?\b|\bmarée basse\b|\blittoral rocheux\b/],
  fond: ['Fond marin', /\bposidonies?\b|\bherbiers? marins?\b|\bfonds? (marins?|sableux|rocheux|vaseux)|\bzostères?\b|\bsubstrats? (durs?|meubles?)/],
  recif: ['Récif de corail', /\brécifs?\b|\bcoralliens?\b/],
  ocean: ['Océan', /\bpleine mer\b|\bhaute mer\b|\bau large\b|\bpélagiques?\b|\bmilieu marin\b|\beaux (côtières|marines)|\bocéanique\b/, 'mer'],
  mangrove: ['Mangrove', /\bmangroves?\b/], savane: ['Savane', /\bsavanes?\b/, 'savane'], desert: ['Désert', /\bdéserts?\b|\bdésertiques?\b|\bsemi-arides?\b/, 'desert'], toundra: ['Toundra', /\btoundras?\b/, 'toundra'], glace: ['Banquise', /\bbanquises?\b/]
};
export function milieux(texte, tags = [], n = 4) {
  const t = (texte || '').toLowerCase(), o = [];
  for (const [k, [, re, g]] of Object.entries(MI)) { const l = [...t.matchAll(new RegExp(re.source, 'g'))].filter(m => !/(pas|jamais|évite|absente?|éviter?|sauf|ni|hors d['’]|hors)( \S+){0,3} $/.test(t.slice(Math.max(0, m.index - 40), m.index))); const tg = !!g && g.split(' ').some(x => tags.includes(x)); if (l.length || tg) o.push([k, l.length ? l[0].index / 60 - l.length * 2 : 30, l.length]); }
  if (o.some(x => x[0] === 'tropicale') && o.find(x => x[0] === 'foret')?.[2] <= 1) o.splice(o.findIndex(x => x[0] === 'foret'), 1);
  return o.sort((a, b) => a[1] - b[1]).slice(0, n).map(x => x[0]);
}

// Photos du lieu de vie (donnees/lieux.json, fabriqué par outils/lieux/, photos choisies à l'œil).
// p : espèce → [sorte, photo, ext, auteur, licence] ; e : espèce → [espèce proche, 1 même genre | 2 même famille] ; x : espèce → [exemple, phrase] ; t : exemples ; g : milieux du genre ; m : paysages.
let D; export const charge = async () => D ||= await fetch('donnees/lieux.json').then(r => r.json()).catch(() => null);
const S = { n: 'nid', t: 'terrier', w: 'toile', c: 'cocon', g: 'galle', m: 'galerie dans la feuille', f: 'feuille roulée', u: 'fourreau', h: 'trou d’arbre', b: 'nid de soie des chenilles', o: 'ponte', r: 'fourmilière', s: 'couchette au sol', k: 'hutte', a: 'abri', y: 'chrysalide', z: 'pièges en entonnoir', e: 'galeries dans le bois', v: 'abri de mousse de la larve', i: 'gîte', j: 'taupinière' }, K = ['CC0', 'CC BY', 'CC BY-SA', 'CC BY-NC', 'CC BY-NC-SA'];
const e = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]), maj = t => t[0].toUpperCase() + t.slice(1), de = n => (/^[aeiouyhéèêâî]/i.test(n) ? 'd’' : 'de ') + e(n);
const fig = (p, titre, sous = '') => `<figure class="lv"><a href="https://www.inaturalist.org/photos/${p[1]}" target="_blank" rel="noopener"><img loading="lazy" crossorigin="anonymous" src="https://inaturalist-open-data.s3.amazonaws.com/photos/${p[1]}/medium.${p[2]}" alt="${e(titre)}"></a><figcaption><b>${titre}</b>${sous ? `<span>${sous}</span>` : ''}<small>${e(p[3])}, ${K[p[4]]}</small></figcaption></figure>`;
export function lieu(id, nomDe) {
  if (!D) return ''; const p = D.p[id], r = D.e[id], x = D.x[id], q = r && D.p[r[0]];
  if (p) return fig(p, p[0] === 'p' ? 'En photo : son œuf, dans le nid d’un autre oiseau' : `En photo : ${S[p[0]]} ${de(nomDe(id))}`);
  if (x) return fig(D.t[x[0]], `Exemple : ${e(D.t[x[0]][5])}`, e(x[1] || ''));
  return q ? fig(q, `Exemple : ${S[q[0]]} ${de(nomDe(r[0]))}`, `Une espèce proche, ${r[1] === 1 ? 'du même genre' : 'de la même famille'}. Pas encore de photo libre pour l’espèce de cette fiche.`) : '';
}
export function paysages(id, texte, tags, deGenre) {
  if (!D) return ''; let l = milieux(texte.h, tags), d = deGenre ? 'le texte de son genre ou de sa famille' : 'son texte'; if (!l.length) l = milieux(texte.t); if (!l.length && D.g[id]) { l = D.g[id].split(' '); d = 'le texte de son genre'; } l = l.filter(k => D.m[k]);
  return l.length ? `<h3>Ses milieux</h3><div class="bande mil">${l.map(k => `<figure><img loading="lazy" src="milieux/${k}.webp" alt=""><b>${MI[k][0]}</b><small>${e(D.m[k][0])}, ${K[D.m[k][1]]}</small></figure>`).join('')}</div><p class="petit">Des exemples de paysages, d’après ${d}${tags.length ? ' et les bases de données' : ''}. Pas forcément pris ici.</p>` : '';
}
