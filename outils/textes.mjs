// Complète patiemment les textes de Wikipédia manquants, lentement pour respecter leurs limites.
import { readdirSync, readFileSync, writeFileSync } from 'fs'; import { texte } from '../app/moteur.js';
const dors = ms => new Promise(r => setTimeout(r, ms));
for (let tour = 0; tour < 12; tour++) { let reste = 0; for (const n of readdirSync('donnees/fiches').filter(f => /^\d+\.json$/.test(f))) { const p = 'donnees/fiches/' + n, f = JSON.parse(readFileSync(p)); if (f.texte || f.sansTexte) continue; try { const t = await texte(f.wiki || f.l), g = JSON.parse(readFileSync(p)); if (t) { g.texte = t; g.manque = g.manque.filter(k => k !== 'texte'); console.log('ok', f.l); } else { g.sansTexte = 1; console.log('aucun', f.l); } writeFileSync(p, JSON.stringify(g)); } catch { reste++; } await dors(3000); } if (!reste) break; console.log('reste', reste); await dors(15000); }
console.log('FINI');
