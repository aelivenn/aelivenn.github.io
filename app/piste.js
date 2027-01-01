// Lire une trace tout seul. Un œil général (DINOv2, Meta, licence Apache 2.0) suivi de deux têtes apprises pour Aëlivenn sur des photos d'iNaturalist :
// quelle sorte de trace, puis, pour une empreinte, quel animal. Fabrication et mesures : outils/piste/ et JOURNAL.md.
import { complet, prepare } from './outils-ia.js';
import { travaille, parmi } from './reconnaitre.js';
import { ouvre } from './rogne.js';
import { loin } from './ailleurs.js';
// Chaque classe apprise : son titre (s'il y a plusieurs espèces qu'une empreinte ne sépare pas) et ses espèces.
export const CL = {
  chevreuil: [0, ['Capreolus capreolus']], cerf: [0, ['Cervus elaphus']], sanglier: [0, ['Sus scrofa']], isard: [0, ['Rupicapra pyrenaica']], mouton: ['Mouton ou chèvre', [], 1], vache: ['Vache', [], 1], equide: ['Animal de ferme à sabot rond', [], 1],
  renard: [0, ['Vulpes vulpes']], chien: ['Chien', [], 1], loup: [0, ['Canis lupus']], blaireau: [0, ['Meles meles']], loutre: [0, ['Lutra lutra']], ours: [0, ['Ursus arctos']], chat: ['Chat', ['Felis silvestris']], genette: [0, ['Genetta genetta']], martre: ['Fouine ou martre', ['Martes foina', 'Martes martes']], putois: ['Putois ou vison d’Amérique', ['Mustela putorius', 'Neogale vison']], hermine: ['Belette ou hermine', ['Mustela nivalis', 'Mustela erminea']], raton: [0, ['Procyon lotor']],
  ecureuil: [0, ['Sciurus vulgaris']], lievre: [0, ['Lepus europaeus']], lapin: [0, ['Oryctolagus cuniculus']], castor: [0, ['Castor fiber']], ragondin: ['Ragondin ou rat musqué', ['Myocastor coypus', 'Ondatra zibethicus']], rat: ['Rat', ['Rattus norvegicus', 'Rattus rattus']], souris: ['Mulot, souris ou campagnol', ['Apodemus sylvaticus', 'Mus musculus', 'Microtus arvalis']], herisson: [0, ['Erinaceus europaeus']], marmotte: [0, ['Marmota marmota']],
  heron: ['Un héron, une aigrette ou une cigogne', ['Ardea cinerea', 'Egretta garzetta', 'Ciconia ciconia']], canard: ['Un canard, une oie ou un cygne', ['Anas platyrhynchos', 'Cygnus olor', 'Anser anser']], goeland: ['Un goéland ou une mouette', ['Larus michahellis', 'Chroicocephalus ridibundus']], faisan: ['Un faisan ou une perdrix', ['Phasianus colchicus', 'Alectoris rufa']], corbeau: ['Une corneille, une pie ou un geai', ['Corvus corone', 'Pica pica', 'Garrulus glandarius']], pigeon: ['Un pigeon ou une tourterelle', ['Columba palumbus', 'Columba livia', 'Streptopelia decaocto']], merle: ['Un petit oiseau', ['Turdus merula', 'Passer domesticus', 'Motacilla alba']], limicole: ['Un oiseau de rivage ou une bécasse', ['Scolopax rusticola', 'Gallinago gallinago', 'Calidris alba']], 'poule-eau': ['Une poule d’eau ou une foulque', ['Gallinula chloropus', 'Fulica atra']],
  lezard: ['Un lézard', ['Podarcis muralis', 'Lacerta bilineata']], serpent: ['Un serpent', ['Hierophis viridiflavus', 'Natrix helvetica', 'Vipera aspis']], crapaud: ['Un crapaud ou une grenouille', ['Bufo spinosus', 'Rana temporaria']], tortue: ['Une tortue', ['Emys orbicularis']], escargot: ['Un escargot ou une limace', ['Cornu aspersum', 'Arion rufus']], insecte: ['Un insecte', []],
};
// La forme d'ensemble est plus sûre que l'animal précis : on la dit d'abord.
const FORMES = { 'Un sabot': 'chevreuil cerf sanglier isard mouton vache equide', 'Une patte à doigts': 'renard chien blaireau loutre ours chat genette martre putois hermine raton ecureuil lievre lapin castor ragondin rat souris herisson marmotte', 'Une patte d’oiseau': 'heron canard goeland faisan corbeau pigeon merle limicole poule-eau' }, DE = Object.fromEntries(Object.entries(FORMES).flatMap(([t, l]) => l.split(' ').map(k => [k, t])));
export const forme = (L, min = .6) => { const s = {}; for (const x of L) { const t = DE[x.k]; if (t) s[t] = (s[t] || 0) + x.p; } const [t, p] = Object.entries(s).sort((a, b) => b[1] - a[1])[0] || ['', 0]; return p > min ? t : ''; };
// Ce que l'œil humain voit mieux que l'outil : les ergots, le nombre de doigts, la palme. Chaque réponse garde les classes citées et fait reculer les autres.
export const SIGNES = {
  'Un sabot': [['Deux petits trous derrière', 'sanglier'], ['Rien derrière', 'chevreuil cerf isard mouton vache equide', 'sanglier']],
  'Une patte à doigts': [['5 doigts', 'blaireau loutre ours martre putois hermine raton herisson ecureuil rat souris ragondin castor marmotte'], ['4 doigts et des griffes', 'chien renard lievre lapin ecureuil rat souris marmotte ragondin'], ['4 doigts sans griffes', 'chat genette lievre lapin']],
  'Une patte d’oiseau': [['Une palme entre les doigts', 'canard goeland'], ['Pas de palme', 'heron faisan corbeau pigeon merle limicole poule-eau']],
};
// Toute la photo compte : un détail au bord (les ergots du sanglier) peut tout changer. On la lit entière, entière avec un peu de recul, puis au centre de plus près.
const T = 336;
async function regards(o) {
  const V = []; for (const p of o.photos.slice(-4)) {
    const b = await ouvre(p), c = document.createElement('canvas'); c.width = c.height = T; const x = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; const garde = () => V.push(x.getImageData(0, 0, T, T).data);
    x.drawImage(b, 0, 0, b.width, b.height, 0, 0, 1, 1); const [R, G, B] = x.getImageData(0, 0, 1, 1).data;
    for (const k of [1, 1.2]) { const z = T / (Math.max(b.width, b.height) * k), w = b.width * z, h = b.height * z; x.fillStyle = `rgb(${R},${G},${B})`; x.fillRect(0, 0, T, T); x.drawImage(b, (T - w) / 2, (T - h) / 2, w, h); garde(); }
    const s = Math.min(b.width, b.height); x.drawImage(b, (b.width - s) / 2, (b.height - s) / 2, s, s, 0, 0, T, T); garde(); b.close?.();
  } return V;
}
// Rend les sortes de traces et les animaux, du plus probable au moins probable. L'endroit compte : un animal jamais noté près de là recule.
export async function lit(o, X, dit) {
  if (!await complet('pas')) await prepare('pas', p => dit('J’apprête l’œil des traces. Ça n’arrive qu’une fois.', p));
  dit('Je regarde la trace…', .1); const V = await regards(o), r = await travaille({ pas: V }, d => dit('Je regarde la trace…', d.pret ? .3 : .3 + .7 * d.avance)), ail = loin(o.lieu);
  const par = new Map(X.C.e.map(e => [e[1], e])), P = r.P.map(([k, p]) => { const [t, L, dom] = CL[k] || [k, []], S = L.map(l => par.get(l)).filter(Boolean).sort((a, b) => b[6] - a[6] || b[5] - a[5]), n = S.reduce((s, e) => s + (ail ? e[5] : e[6]), 0); return { k, t, S, dom, p: p * (dom || k === 'chat' || k === 'insecte' ? 1 : n > 20 ? 1 : n > 3 ? .85 : n ? .45 : .06) }; }), s = P.reduce((a, x) => a + x.p, 0); for (const x of P) x.p /= s;
  return { K: r.K, P: P.sort((a, b) => b.p - a.p) };
}
export async function parQui(o, X, sorte, D) { const l = await parmi(o, X, e => D.e[e[0]]?.some(p => p[0] === sorte)); return l.filter((x, i) => i < 4 || x[0] > .05).slice(0, 8).map(([p, e]) => ({ k: e[0], t: 0, S: [e], p })); }
