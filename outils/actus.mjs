// Robot des actualités : lit chaque matin les flux publics de sites naturalistes et garde les titres utiles.
// On ne copie que le titre, la date et le lien. Aucune chasse, aucun animal mort.
import { readFileSync, writeFileSync } from 'fs';
const SITES = [
  ['OFB', ['https://ofb.gouv.fr/rss.xml', 'https://www.ofb.gouv.fr/rss.xml', 'https://www.ofb.gouv.fr/actualites/rss.xml']],
  ['Parc national des Pyrénées', ['https://www.pyrenees-parcnational.fr/fr/rss.xml', 'https://www.pyrenees-parcnational.fr/rss.xml', 'https://pyrenees-parcnational.fr/rss.xml']],
  ['LPO', ['https://www.lpo.fr/rss', 'https://www.lpo.fr/rss.xml', 'https://www.lpo.fr/rss/feed/actualites']],
  ['LPO Nouvelle-Aquitaine', ['https://nouvelle-aquitaine.lpo.fr/feed/', 'https://aquitaine.lpo.fr/feed/']],
  ['Conservatoire d’espaces naturels de Nouvelle-Aquitaine', ['https://cen-nouvelle-aquitaine.org/feed/']],
  ['Tela Botanica', ['https://www.tela-botanica.org/feed/']],
  ['Vigie-Nature', ['https://www.vigienature.fr/fr/rss.xml', 'https://www.vigienature.fr/rss.xml']],
  ['Muséum national d’Histoire naturelle', ['https://www.mnhn.fr/fr/rss.xml', 'https://www.mnhn.fr/rss.xml']],
  ['Société française pour l’étude des mammifères', ['https://www.sfepm.org/rss.xml', 'https://www.sfepm.org/feed']],
  ['Pays de l’Ours', ['https://paysdelours.com/fr/feed/', 'https://www.paysdelours.com/feed/', 'https://paysdelours.com/feed/']],
  ['Ferus', ['https://www.ferus.fr/feed']],
  ['Observatoire FAUNA', ['https://observatoire-fauna.fr/feed', 'https://observatoire-fauna.fr/rss']],
  ['CNRS Le journal', ['https://lejournal.cnrs.fr/rss']],
  ['CNRS', ['https://www.cnrs.fr/fr/rss.xml', 'https://www.cnrs.fr/fr/feed']],
  ['Conservatoire botanique Sud-Atlantique', ['https://www.cbnsa.fr/feed/', 'https://cbnsa.fr/feed/']],
  ['Notre-planète.info', ['https://www.notre-planete.info/actualites/rss.php', 'https://www.notre-planete.info/actualites/rss.xml']],
  ['The Conversation', ['https://theconversation.com/fr/environnement/articles.atom']],
];
const NATURE = /oiseau|mammif|ours|loutre|vison|chauve|rapace|vautour|gypa|milan|aigle|chouette|hibou|insecte|papillon|libellule|coléopt|amphibien|grenouille|crapaud|triton|reptile|serpent|lézard|tortue|flore|plante|fleur|orchid|botanique|arbre|forêt|bois mort|champignon|lichen|mousse|biodivers|espèce|faune|naturalist|inventaire|sciences? participative|comptage|observ|migrat|nichée|nidif|zone humide|tourbière|rivière|estuaire|pyrén|adour|nive|basque|béarn|landes|escargot|araign|pollinisat|écosyst|isard|bouquetin|marmotte|tétras|lagopède|desman|cistude|saumon/i;
const NON = /chass|gibier|abatt|abattu|cadavre|carcasse|\bmort(e|s|es)?\b|\btué|tuer|braconn|pi[ée]geage|\btir(s|er|é|és)?\b|prélèvement|régulation|empoisonn|collision|échou|euthanas|viande|recette|abeille|apicult|cheval|chevaux|équid|poney|vache|brebis|mouton|troupeau|éleveu|chien|chat\b|recrut|offre d.emploi|stage\b|stagiaire|marché public|appel d.offres|boutique|don\b|dons\b|adhér|assemblée générale/i;
const PRES = /pyrén|béarn|basque|adour|nive|aspe|ossau|soule|bayonne|biarritz|\bpau\b|nouvelle-aquitaine|aquitaine|landes|gascogne|golfe/i;
const net = s => (s || '').replace(/<!\[CDATA\[|\]\]>/g, '').replace(/<[^>]+>/g, ' ').replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n)).replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16))).replace(/&nbsp;/g, ' ').replace(/&quot;/g, '"').replace(/&apos;|&rsquo;/g, '’').replace(/&eacute;/g, 'é').replace(/&egrave;/g, 'è').replace(/&agrave;/g, 'à').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
const bal = (x, t) => net(new RegExp(`<${t}[^>]*>([\\s\\S]*?)</${t}>`, 'i').exec(x)?.[1]);
const F = 'donnees/actualites-auto.json'; let anciens = []; try { anciens = JSON.parse(readFileSync(F)).l; } catch { }
const vus = new Map(anciens.map(a => [a.u, a])), etat = [];
for (const [s, U] of SITES) {
  let ok = 0;
  for (const u of U) try {
    const r = await fetch(u, { headers: { 'User-Agent': 'Aelivenn/1.0 (carnet nature gratuit; lecture des titres)', Accept: 'application/rss+xml, application/atom+xml, application/xml, text/xml' }, signal: AbortSignal.timeout(25000), redirect: 'follow' }), x = await r.text(); if (!r.ok || !/<(rss|feed|rdf:RDF)/i.test(x.slice(0, 3000))) { etat.push(`${s} ${u} ${r.status} pas un flux`); continue; }
    const L = x.match(/<(item|entry)[\s>][\s\S]*?<\/\1>/gi) || []; let g = 0;
    for (const e of L) { const t = bal(e, 'title'), lien = bal(e, 'link') || /<link[^>]+href="([^"]+)"/i.exec(e)?.[1], d = new Date(bal(e, 'pubDate') || bal(e, 'published') || bal(e, 'updated') || bal(e, 'dc:date')), tout = t + ' ' + bal(e, 'description').slice(0, 600) + ' ' + bal(e, 'summary').slice(0, 600); if (!t || !/^https:/.test(lien || '') || isNaN(d) || d > Date.now() + 864e5 || Date.now() - d > 120 * 864e5) continue; if (!NATURE.test(t) && !(NATURE.test(tout) && PRES.test(tout)) || NON.test(tout)) continue; vus.set(lien, { t: t.slice(0, 160), s, d: d.toISOString().slice(0, 10), u: lien, ...(PRES.test(tout) ? { p: 1 } : {}) }); g++; }
    etat.push(`${s} ${u} ${L.length} articles, ${g} gardés`); ok = 1; break;
  } catch (e) { etat.push(`${s} ${u} ${e.cause?.code || e.message}`); }
}
const l = [...vus.values()].filter(a => Date.now() - new Date(a.d) < 120 * 864e5 && !NON.test(a.t)).sort((a, b) => b.d.localeCompare(a.d)).slice(0, 60);
console.log(etat.join('\n')); console.log(l.map(a => `${a.d} ${a.p ? '*' : ' '} [${a.s}] ${a.t}`).join('\n'));
if (JSON.stringify(l) !== JSON.stringify(anciens)) writeFileSync(F, JSON.stringify({ le: new Date().toISOString().slice(0, 10), l }));
