// Récolte les fiches d'une liste de noms scientifiques. Usage : node outils/recolte.mjs liste.txt [mois]
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'fs';
import { fiche, grille } from '../app/moteur.js';
const noms = readFileSync(process.argv[2], 'utf8').split('\n').map(s => s.trim()).filter(Boolean);
const LISTE = new Set(JSON.parse(readFileSync('donnees/fiches/liste.json')));
mkdirSync('donnees/fiches', { recursive: true });
const dors = ms => new Promise(r => setTimeout(r, ms));
for (const n of noms) {
  try {
    let id = +n;
    if (!id) { const r = await (await fetch('https://api.inaturalist.org/v1/taxa?' + new URLSearchParams({ q: n, per_page: 30 }))).json(); await dors(1000); id = r.results.find(t => t.name === n && t.is_active)?.id; }
    if (!id) { console.log('INTROUVABLE', n); continue; }
    const ch = `donnees/fiches/${id}.json`; const avant = existsSync(ch) ? JSON.parse(readFileSync(ch)) : null;
    if (avant && LISTE.has(id) && !process.env.REFAIRE) continue; // fiche déjà contrôlée à l'œil : on n'y touche pas
    if (avant && !avant.manque.length && avant.mois && !process.env.REFAIRE) continue;
    const f = await fiche(id);
    if (avant) for (const k of f.manque) if (avant[k]) f[k] = avant[k];
    f.manque = f.manque.filter(k => !f[k]);
    if (f.gbif?.k) { f.mois = []; for (let m = 1; m <= 12; m++) { try { const c = await grille(f.gbif.k, m); f.mois.push(Object.entries(c).map(([k, v]) => [+k, v]).flat()); } catch { f.mois = null; f.manque.push('mois'); break; } } }
    writeFileSync(ch, JSON.stringify(f)); console.log(id, n, '|', f.f, '| photos', f.photos?.length, '| sons', f.sons?.liste.length ?? '-', '| manque', f.manque.join(',') || 'rien');
  } catch (e) { console.log('ERREUR', n, e.message); }
}
console.log('FINI');
