// Missions de saison, remplies par le carnet.
import * as B from './base.js';
export async function missions(X) {
  const { C, ici, nomG } = X, m = new Date().getMonth(), vus = new Set((await B.tout('obs')).filter(o => { const d = new Date(o.quand); return o.e && d.getMonth() / 3 >> 0 === m / 3 >> 0 && Date.now() - d < 1e10; }).map(o => o.e.i)), g = (n, l0, t, l = l0.filter(r => X.dedans(r))) => ({ t, n, k: Math.min(n, l.filter(r => vus.has(r[0])).length), l });
  const S = [['hiver', [g(5, ici('Aves', m), 'Cinq oiseaux de l’hiver'), g(1, ici('Aves', m).filter(r => X.etiq(r).includes('migrateur')), 'Un migrateur venu passer l’hiver'), g(3, ici('Fungi', m), 'Trois lichens ou champignons'), g(2, ici('Mammalia', m), 'Deux mammifères, ou leurs traces'), g(3, ici('Plantae', m), 'Trois plantes qui résistent au froid')]],
  ['printemps', [g(8, ici('Plantae', m), 'Huit fleurs du printemps'), g(5, ici('Aves', m), 'Cinq chanteurs'), g(4, ici('Insecta', m), 'Quatre insectes qui se réveillent'), g(2, ici('Amphibia', m), 'Deux amphibiens, sans les toucher'), g(1, ici('Reptilia', m), 'Un reptile au soleil')]],
  ['été', [g(8, ici('Insecta', m), 'Huit insectes d’été'), g(4, C.e.filter(r => X.ordre(r, 'Lepidoptera') && r[7] >> m & 1), 'Quatre papillons'), g(2, C.e.filter(r => X.ordre(r, 'Odonata') && r[7] >> m & 1), 'Deux libellules'), g(5, ici('Plantae', m), 'Cinq plantes de prairie'), g(2, ici('Arachnida', m), 'Deux araignées')]],
  ['automne', [g(6, ici('Fungi', m), 'Six champignons'), g(3, ici('Aves', m).filter(r => X.etiq(r).includes('migrateur')), 'Trois migrateurs de passage'), g(4, ici('Plantae', m), 'Quatre arbres ou plantes en couleurs'), g(2, ici('Mammalia', m), 'Deux mammifères qui font des réserves'), g(3, ici('Insecta', m), 'Les trois derniers insectes')]]];
  return S[m === 11 || m < 2 ? 0 : m < 5 ? 1 : m < 8 ? 2 : 3];
}
