// Le même portrait pour tous, dans le même ordre. Chaque classe a ses lignes ; ce que les bases ne disent pas est écrit « inconnu », jamais deviné.
const MODELE = {
  Mammalia: [['Taille', /^(Longueur|Taille|Hauteur)/], ['Poids', /^Poids/], ['Gestation', /^Gestation/], ['Petits', /^(Petits|Taille moyenne de la)/], ['Actif', /^Activité/], ['Vit jusqu’à', /^Longévité/]],
  Aves: [['Taille', /^Longueur/], ['Poids', /^Poids/], ['Œufs', /^(Œufs|Taille moyenne de la)/], ['Couvaison', /^Couvaison/], ['Déplacements', /^Déplacements/], ['Vit jusqu’à', /^Longévité/]],
  Reptilia: [['Taille', /^(Longueur|Taille max)/], ['Poids', /^Poids/], ['Œufs ou petits', /^(Œufs|Taille moyenne de la)/], ['Actif', /^Activité/], ['Vit jusqu’à', /^Longévité/]],
  Amphibia: [['Taille', /^(Longueur|Taille max)/], ['Poids', /^Poids/], ['Œufs', /^(Œufs|Taille moyenne de la)/], ['Actif', /^Activité/], ['Vit jusqu’à', /^Longévité/]]
};
// Réservé au mode scientifique : utile à l'étude, pas à la rencontre.
const SAVANT = /^(Sevrage|Domaine vital|Première reproduction|Envol des jeunes)/;
const court = t => t.replace(' (en captivité)', ', en captivité').replace(' (selon les populations)', '');
// v : [nom, valeur, source]. Rend les lignes [nom, valeur] à montrer.
export function chiffres(v, classe, sci) {
  const M = MODELE[classe], l = v || []; if (!M) return l.filter(x => sci || !SAVANT.test(x[0])).map(x => [x[0], x[1]]);
  const pris = new Set(), out = M.map(([nom, re]) => {
    const t = l.filter(x => re.test(x[0])); t.forEach(x => pris.add(x)); if (!t.length) return [nom, null];
    const m = t.find(x => /mâle/.test(x[0])), f = t.find(x => /femelle/.test(x[0])); if (m && f) return [nom, m[1] === f[1] ? m[1] : `mâle ${m[1]}, femelle ${f[1]}`];
    const x = t[0]; return [nom, court(/moyenne/.test(x[0]) ? 'en moyenne ' + x[1] : /maxim|sans la queue/i.test(x[0]) && !/^Longévité/.test(x[0]) ? `${/sans la queue/.test(x[0]) ? '' : 'au plus '}${x[1]}${/sans la queue/.test(x[0]) ? ' au plus, sans la queue' : ''}` : x[1])];
  });
  // L'envergure s'ajoute à la taille au lieu de faire une ligne de plus
  const e = l.find(x => /^Envergure/.test(x[0])); if (e) { pris.add(e); const t = out.find(x => x[0] === 'Taille'); if (t && !/ailes ouvertes/.test(t[1] || '')) t[1] = t[1] ? `${t[1]}, ${e[1]} ailes ouvertes` : `${e[1]} ailes ouvertes`; }
  return sci ? [...out, ...l.filter(x => !pris.has(x)).map(x => [x[0], court(x[1])])] : out;
}
// La taille et le poids sont déjà écrits dans « En chiffres » : on ne les répète pas dans la description.
const MESURE = /(mesur|pès|pes(?:er|ant)|longueur|envergure|poids|taille|masse|hauteur)[^.]*?\d[\d,. ]*(?:à|-|et|ou)?[\d,. ]*(?:cm|mm|kg|g|m|grammes?|kilos?|centimètres?|millimètres?|mètres?)(?![a-zà-ÿ])/i;
export const sansMesures = t => t.split('\n').map(l => /^==/.test(l) ? l : (l.match(/.+?(?:[.!?](?=\s+[A-ZÀ-Ý«])|$)/g) || [l]).filter(x => !MESURE.test(x)).join('').trim()).filter((l, i, L) => l && !(/^==/.test(l) && (i === L.length - 1 || /^==/.test(L[i + 1] || '') || !L[i + 1]))).join('\n');
// Avec qui on peut vraiment le confondre : même famille, ou même ordre chez les animaux qui s'y prêtent. Ni chien, ni chèvre, ni espèce d'ailleurs.
const ORDRES = ['Carnivora', 'Rodentia', 'Eulipotyphla', 'Chiroptera', 'Cetacea'];
export const plausibles = (l, f, { parId, ote, enFrance, latin }) => l.filter(p => {
  if (p.i === f.i || ote.has(p.i)) return false; const r = parId.get(p.i); if (!r || enFrance && r[12] === 1) return false;
  const a = f.lignee.filter(x => x.r === 'family' || x.r === 'order' && (f.g !== 'Mammalia' || ORDRES.includes(x.l))).map(x => x.i); return f.g === 'Aves' || r[4].some(x => a.includes(x));
});
