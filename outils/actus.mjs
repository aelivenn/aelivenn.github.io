// Robot des actualités : lit chaque matin les flux publics de sites naturalistes et garde les titres utiles.
// On ne copie que le titre, la date et le lien. Aucune chasse, aucun animal mort.
import { readFileSync, writeFileSync } from 'fs';
const SITES = [
  ['OFB', ['https://ofb.gouv.fr/rss.xml', 'https://www.ofb.gouv.fr/rss.xml', 'https://www.ofb.gouv.fr/actualites/rss.xml']],
  ['Conservatoire d’espaces naturels de Nouvelle-Aquitaine', ['https://cen-nouvelle-aquitaine.org/feed/']],
  ['Tela Botanica', ['https://www.tela-botanica.org/feed/']],
  ['Pays de l’Ours', ['https://paysdelours.com/feed/']],
  ['Ferus', ['https://www.ferus.fr/feed']],
  ['CNRS Le journal', ['https://lejournal.cnrs.fr/rss']],
  ['CNRS', ['https://www.cnrs.fr/fr/rss.xml', 'https://www.cnrs.fr/fr/feed']],
  ['Zoom Nature', ['https://www.zoom-nature.fr/feed/']],
  ['Hegalaldia', ['https://www.hegalaldia.org/feed/']],
  ['CPIE Littoral basque', ['https://www.cpie-littoral-basque.eu/feed/', 'https://cpie-littoral-basque.eu/feed/']],
  ['CPIE Pays basque', ['https://www.cpiepaysbasque.fr/feed/', 'https://cpiepaysbasque.fr/feed/']],
  ['Agence de la biodiversité Nouvelle-Aquitaine', ['https://www.biodiversite-nouvelle-aquitaine.fr/feed/', 'https://biodiversite-nouvelle-aquitaine.fr/feed/']],
  ['UICN France', ['https://uicn.fr/feed/']],
  ['Sepanso', ['https://www.sepanso.org/feed/', 'https://www.sepanso64.org/feed/']],
  ['Office pour les insectes', ['https://www.insectes.org/rss.xml', 'https://www.insectes.org/feed/']],
  ['Plan national Chiroptères', ['https://plan-actions-chiropteres.fr/feed/']],
  ['Société mycologique de France', ['https://www.mycofrance.fr/feed/']],
  ['La Salamandre', ['https://www.salamandre.org/feed/']],
];
const NATURE = /oiseau|mammif|ours|loutre|vison|chauve|rapace|vautour|gypa|milan|aigle|chouette|hibou|insecte|papillon|libellule|coléopt|amphibien|grenouille|crapaud|triton|reptile|serpent|lézard|tortue|flore|plante|fleur|orchid|botanique|arbre|forêt|bois mort|champignon|lichen|mousse|biodivers|espèce|faune|naturalist|inventaire|sciences? participative|comptage|observ|migrat|nichée|nidif|zone humide|tourbière|rivière|estuaire|pyrén|adour|nive|basque|béarn|landes|escargot|araign|pollinisat|écosyst|isard|bouquetin|marmotte|tétras|lagopède|desman|cistude|saumon/i;
const NON = /chass|gibier|abatt|abattu|cadavre|carcasse|\bmort(e|s|es)?\b|\btué|tuer|braconn|pi[ée]geage|\btir(s|er|é|és)?\b|prélèvement|régulation|empoisonn|collision|échou|euthanas|viande|recette|abeille|apicult|cheval|chevaux|équid|poney|vache|brebis|mouton|troupeau|éleveu|chien|chat\b|recrut|offre d.emploi|stage\b|stagiaire|marché public|appel d.offres|boutique|don\b|dons\b|adhér|assemblée générale|ovin|bovin|équin|hommage|télétravail|supercalcul|univers\b|congo|amazoni|antarct|arctique|pergélisol|cora(il|ux)|contentieux|condamn|tribunal|concours|entreprise|formation|appel à projet|\bcop ?\d|magistrat|combattant|cahier thématique|prédation|merci|webinaire|webconférence|assises|trophées/i;
const PRES = /pyrén|béarn|\bbasque|\badour\b|\bnive\b|\baspe\b|\bossau\b|\bsoule\b|bayonne|biarritz|\bpau\b|aquitaine|\blandes\b|gascogne|hegalaldia/i;
const net = s => (s || '').replace(/<!\[CDATA\[|\]\]>/g, '').replace(/<[^>]+>/g, ' ').replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n)).replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16))).replace(/&nbsp;/g, ' ').replace(/&quot;/g, '"').replace(/&apos;|&rsquo;/g, '’').replace(/&eacute;/g, 'é').replace(/&egrave;/g, 'è').replace(/&agrave;/g, 'à').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
const bal = (x, t) => net(new RegExp(`<${t}[^>]*>([\\s\\S]*?)</${t}>`, 'i').exec(x)?.[1]);
const F = 'donnees/actualites-auto.json'; let anciens = []; try { anciens = JSON.parse(readFileSync(F)).l; } catch { }
const vus = new Map(anciens.filter(a => SITES.some(s => s[0] === a.s) && !NON.test(a.t)).map(a => [a.u, a])), etat = [];
for (const [s, U] of SITES) {
  let ok = 0;
  for (const u of U) try {
    const r = await fetch(u, { headers: { 'User-Agent': 'Aelivenn/1.0 (carnet nature gratuit; lecture des titres)', Accept: 'application/rss+xml, application/atom+xml, application/xml, text/xml' }, signal: AbortSignal.timeout(25000), redirect: 'follow' }), x = await r.text(); if (!r.ok || !/<(rss|feed|rdf:RDF)/i.test(x.slice(0, 3000))) { etat.push(`${s} ${u} ${r.status} pas un flux`); continue; }
    const L = x.match(/<(item|entry)[\s>][\s\S]*?<\/\1>/gi) || []; let g = 0;
    for (const e of L) { const t = bal(e, 'title'), lien = bal(e, 'link') || /<link[^>]+href="([^"]+)"/i.exec(e)?.[1], d = new Date(bal(e, 'pubDate') || bal(e, 'published') || bal(e, 'updated') || bal(e, 'dc:date')), tout = t + ' ' + bal(e, 'description').slice(0, 600) + ' ' + bal(e, 'summary').slice(0, 600); if (!t || !/^https:/.test(lien || '') || isNaN(d) || d > Date.now() + 864e5 || Date.now() - d > 75 * 864e5) continue; if (!NATURE.test(t) && !(NATURE.test(tout) && PRES.test(tout)) || NON.test(tout)) continue; vus.set(lien, { t: t.slice(0, 160), s, d: d.toISOString().slice(0, 10), u: lien, ...(PRES.test(tout) ? { p: 1 } : {}) }); g++; }
    etat.push(`${s} ${u} ${L.length} articles, ${g} gardés`); ok = 1; break;
  } catch (e) { etat.push(`${s} ${u} ${e.cause?.code || e.message}`); }
}
const l = [...vus.values()].filter(a => Date.now() - new Date(a.d) < 75 * 864e5 && !NON.test(a.t)).sort((a, b) => b.d.localeCompare(a.d)).slice(0, 40);
console.log(etat.join('\n')); console.log(l.map(a => `${a.d} ${a.p ? '*' : ' '} [${a.s}] ${a.t}`).join('\n'));
if (JSON.stringify(l) !== JSON.stringify(anciens)) writeFileSync(F, JSON.stringify({ le: new Date().toISOString().slice(0, 10), l }));

// Échouages, pour la page « mer » : le titre, la date et le lien, jamais d'image.
const MER = [['Observatoire Pelagis', ['https://www.observatoire-pelagis.cnrs.fr/feed/', 'https://www.observatoire-pelagis.cnrs.fr/rss.xml']], ['Sud Ouest', ['https://www.sudouest.fr/rss.xml', 'https://www.sudouest.fr/essentiel/rss.xml', 'https://www.sudouest.fr/environnement/rss.xml']], ['Ici Pays basque', ['https://www.francebleu.fr/rss/pays-basque/a-la-une.xml', 'https://www.ici.fr/rss/pays-basque/a-la-une.xml']], ['Aquarium de La Rochelle', ['https://www.aquarium-larochelle.com/feed/']], ['Surfrider', ['https://surfrider.eu/feed/']], ['Ouest-France', ['https://www.ouest-france.fr/rss/une', 'https://www.ouest-france.fr/rss-en-continu.xml']], ['Reporterre', ['https://reporterre.net/spip.php?page=backend-simple']], ['Futura', ['https://www.futura-sciences.com/rss/planete/actualites.xml']]];
const ECH = /échou/i, BETE = /baleine|rorqual|cachalot|dauphin|marsouin|phoque|cétacé|globicéphale|ziphius|orque|tortue|requin|poisson-lune|poisson|calmar|méduse|physalie|vélelle|oiseau|macareux|guillemot|poulpe/i, FE = 'donnees/echouages.json'; let av = []; try { av = JSON.parse(readFileSync(FE)); } catch { } const E = new Map(av.map(a => [a.u, a]));
for (const [s, U] of MER) for (const u of U) try {
  const r = await fetch(u, { headers: { 'User-Agent': 'Aelivenn/1.0 (carnet nature gratuit; lecture des titres)' }, signal: AbortSignal.timeout(25000) }), x = await r.text(), L = x.match(/<(item|entry)[\s>][\s\S]*?<\/\1>/gi) || []; if (!r.ok || !L.length) { console.log('MER', s, u, r.status, 'pas un flux'); continue; } let g = 0;
  for (const e of L) { const t = bal(e, 'title'), li = bal(e, 'link') || /<link[^>]+href="([^"]+)"/i.exec(e)?.[1], d = new Date(bal(e, 'pubDate') || bal(e, 'published') || bal(e, 'updated') || bal(e, 'dc:date')); if (!t || !/^https:/.test(li || '') || isNaN(d) || !ECH.test(t) || !BETE.test(t) || /chass/i.test(t)) continue; E.set(li, { t: t.slice(0, 160), s, d: d.toISOString().slice(0, 10), u: li }); g++; } console.log('MER', s, u, L.length, 'articles,', g, 'gardés'); break;
} catch (e) { console.log('MER', s, u, e.cause?.code || e.message); }
// Les flux ne gardent que les derniers articles : un échouage du dimanche a déjà disparu le lundi. GDELT, base ouverte des titres de presse, remonte trois mois en arrière.
for (const q of ['(baleine OR baleineau OR rorqual OR cachalot OR cétacé) (échoué OR échouée OR échoue OR échouage) sourcelang:french', '(dauphin OR phoque OR tortue OR marsouin OR globicéphale) (échoué OR échouée OR échouage OR plage) sourcecountry:france']) try {
  const r = await fetch('https://api.gdeltproject.org/api/v2/doc/doc?' + new URLSearchParams({ query: q, mode: 'artlist', format: 'json', maxrecords: 100, timespan: '3months', sort: 'datedesc' }), { headers: { 'User-Agent': 'Aelivenn/1.0' }, signal: AbortSignal.timeout(40000) }), x = await r.text(); let g = 0, L = []; try { L = JSON.parse(x).articles || []; } catch { console.log('GDELT', r.status, x.slice(0, 120)); }
  for (const a of L) { const t = (a.title || '').replace(/\s+([,.])/g, '$1').replace(/\s+/g, ' ').trim(), d = (a.seendate || '').replace(/^(\d{4})(\d\d)(\d\d).*/, '$1-$2-$3'); if (!ECH.test(t) || !BETE.test(t) || /chass|dynamit|tiktok/i.test(t) || !/\.(fr|bzh)\b|france|ici\.fr|sudouest/.test(a.domain || '') || !/^https?:/.test(a.url)) continue; const cle = [...E.values()].some(v => v.u === a.url || v.t.slice(0, 45) === t.slice(0, 45)); if (cle) continue; E.set(a.url, { t: t.slice(0, 160), s: a.domain.replace(/^www\./, ''), d, u: a.url }); g++; } console.log('GDELT', L.length, 'articles,', g, 'gardés'); await new Promise(r => setTimeout(r, 7000));
} catch (e) { console.log('GDELT', e.cause?.code || e.message); }
const le = [...E.values()].filter(a => Date.now() - new Date(a.d) < 120 * 864e5).sort((a, b) => b.d.localeCompare(a.d)).slice(0, 30); if (JSON.stringify(le) !== JSON.stringify(av)) writeFileSync(FE, JSON.stringify(le));
