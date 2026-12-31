// La maison de chaque animal : nid, terrier, gîte, toile… (donnees/abris.json, fabriqué par outils/abris/).
// Oiseaux : base mondiale des nids (Chia et al., 2023). Autres animaux : une phrase, avec sa source. Rien trouvé : on le dit.
let A; export const charge = async () => A ||= await fetch('donnees/abris.json').then(r => r.json()).catch(() => null);
const e = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const IC = {
  nid: '<path d="M3 12c1 5 5 7 9 7s8-2 9-7"/><path d="M3 12c4 2 14 2 18 0M6 15.500c3 1 9 1 12 0"/><ellipse cx="9.500" cy="9.500" rx="1.800" ry="2.400"/><ellipse cx="14.500" cy="9.500" rx="1.800" ry="2.400"/>',
  terrier: '<path d="M2 9h5c1-4 9-4 10 0h5"/><path d="M9 9c0-2 6-2 6 0 0 5-3 4-3 7 0 2 3 2 6 2"/><circle cx="19" cy="18" r="1.500"/>',
  arbre: '<path d="M8 21V9c0-3-3-4-4-6M16 21V9c0-3 3-4 4-6M8 6c2 1 6 1 8 0"/><ellipse cx="12" cy="13" rx="2" ry="2.800"/>',
  roche: '<path d="M2 20 8 7l4 5 3-4 7 12Z"/><path d="M12 12l-1 4 2 4"/>', grotte: '<path d="M2 20C2 9 7 4 12 4s10 5 10 16Z"/><path d="M8 20c0-6 2-8 4-8s4 2 4 8"/>',
  toit: '<path d="M3 12 12 4l9 8M5 10.500V20h14v-9.500"/><path d="M10 20v-5h4v5"/>', eau: '<path d="M2 9c3-3 5 2 8 0s5 2 8 0c2-1 3-1 4 0M2 15c3-3 5 2 8 0s5 2 8 0c2-1 3-1 4 0"/>',
  sol: '<path d="M2 15h4c2 4 10 4 12 0h4"/><path d="M5 11l1-4M10 12V7M15 12l1-5M19 11l1-3"/>', hutte: '<path d="M3 18C6 8 9 6 12 6s6 2 9 12Z"/><path d="M6 18l7-10M10 18l5-8M18 18 9 9"/><path d="M1 21c3-2 5 1 8 0s5 1 8 0 4-1 6 0"/>',
  toile: '<path d="M12 3v18M3 12h18M5.500 5.500l13 13M18.500 5.500l-13 13"/><path d="M12 8 9 9l-1 3 1 3 3 1 3-1 1-3-1-3Z"/>', fourreau: '<path d="M4 14 16 6l4 4-12 8Z"/><path d="M8 11.500l4 4M12 9l4 4"/>', plante: '<path d="M12 21V9M12 13c-5 0-7-3-7-7 5 0 7 3 7 7ZM12 10c0-4 2-6 7-6 0 4-2 6-7 6Z"/>', neige: '<path d="M12 3v18M4 7.500l16 9M20 7.500l-16 9"/>',
  aucun: '<path d="M4 19h16"/><path d="M7 19c0-5 3-8 5-8s5 3 5 8" stroke-dasharray="2 3"/>' };
const ic = k => `<svg viewBox="0 0 24 24" aria-hidden="true">${(IC[k] || IC.sol).replace(/(\d)00\b/g, '$1')}</svg>`;
const ou = (l, m = ' ou ') => l.length < 2 ? l.join('') : l.slice(0, -1).join(', ') + m + l.at(-1);
const LIEU = { t: 'dans un arbre', b: 'dans les buissons ou les roseaux', g: 'au sol', c: 'sur une paroi (falaise, berge)', u: 'dans un terrier', w: 'sur l’eau', m: 'dans une termitière ou une fourmilière' };
const TROU = { t: 'trou d’arbre', b: 'trou dans les plantes', g: 'trou au sol', c: 'trou de paroi (falaise, berge)', u: 'terrier', w: 'trou au bord de l’eau', m: 'trou de termitière' };
const FORME = { c: 'nid en coupe', p: 'nid en plateforme', s: 'simple creux', d: 'nid fermé, en boule', t: 'nid fermé, avec un tunnel d’entrée', 1: 'trou creusé par lui-même', 2: 'trou déjà fait' };
const DIT = { c: 'Un bol, avec un bord.', p: 'Un tas de branches ou de plantes, assez plat.', s: 'Pas de vrai nid : les œufs sont posés dans un creux à peine gratté.', d: 'Il est fermé tout autour : on ne voit pas le parent dedans.', t: 'On y entre par un petit tunnel.' };
const maj = t => t[0].toUpperCase() + t.slice(1);
function oiseau(c) {
  if (c === 'P') return ['aucun', 'Pas de nid', 'Il pond dans le nid d’autres oiseaux, qui élèvent son petit.'];
  const [s, f = '', a = '', b = '', n = ''] = c.split('|'), F = [...f], S = [...s], cave = f && /^[12]+$/.test(f), T = [];
  const t = cave && s ? ou(S.map(k => TROU[k])) : F.length ? ou(F.map(k => FORME[k])) : 'nid';
  if (cave) T.push({ 1: 'Il le creuse lui-même.', 2: 'Il ne le creuse pas. Il prend une fente ou un trou déjà fait.', 12: 'Il le creuse lui-même, ou il en prend un déjà fait.' }[f]);
  else if (S.length) T.push(S.length < 2 ? `${maj(LIEU[s])}.` : `Selon les endroits : ${S.map(k => LIEU[k]).join(', ')}.`);
  if (F.length === 1 && DIT[f]) T.push(DIT[f]); a && T.push(a === 'p' ? 'Il est suspendu.' : 'Il est parfois suspendu.');
  if (!cave && f !== 's') b && T.push({ F: 'C’est la femelle qui le construit.', B: 'Les deux parents le construisent.' }[b]); n === 'c' && T.push('Les couples nichent en colonie.'); n === 'x' && T.push('Les couples nichent parfois en colonie.');
  return [cave ? s.includes('t') ? 'arbre' : 'terrier' : f === 's' ? 'sol' : 'nid', maj(t), T.join(' '), b || n];
}
const NIDS = ['Base mondiale des nids d’oiseaux, Chia et al., 2023, CC BY', 'https://doi.org/10.1038/s41597-023-02837-1'];
export function maison(id, groupe, lignee, ville) {
  if (!A) return ''; const o = A.o[id]; let x, src, titre = 'Sa maison', plus = '';
  if (o) { x = oiseau(o); src = NIDS; titre = 'Son nid'; if (ville) plus = 'Seuls les lieux naturels sont comptés, pas les maisons ni les toits.'; }
  else if (A.a[id]) { const m = A.a[id]; x = m; src = m[3] < 0 ? null : A.s[m[3]]; }
  else { const f = (lignee || []).findLast?.(a => A.f[a]); if (f) { const m = A.f[f]; x = m; src = A.s[m[3]]; plus = 'Ce qu’on sait de sa famille.'; } }
  if (!x) return ['Aves', 'Mammalia', 'Reptilia', 'Amphibia'].includes(groupe) ? `<div class="mais"><span class="mi">${ic('aucun')}</span><div><small>${groupe === 'Aves' ? 'Son nid' : titre}</small><b>Inconnu</b><p>Rien trouvé dans les sources consultées.</p></div></div>` : '';
  return `<div class="mais"><span class="mi">${ic(x[0])}</span><div><small>${titre}</small><b>${e(x[1])}</b>${x[2] ? `<p>${e(x[2])}</p>` : ''}<p class="petit">${plus ? plus + ' ' : ''}${src ? `Source : <a href="${e(src[1])}" target="_blank" rel="noopener">${e(src[0])}</a>${o && x[3] ? ' et <a href="https://doi.org/10.1111/geb.12709" target="_blank" rel="noopener">Storchová et Hořák, 2018</a>' : ''}` : 'Source : Wikipédia, l’article cité en bas de la fiche.'}</p></div></div>`;
}
