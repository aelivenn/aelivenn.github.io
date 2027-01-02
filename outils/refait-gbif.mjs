// Refait les mois et les totaux des fiches prêtes avec la règle commune (depuis 2010, lieux sans anomalie, bonne clé). NODE_USE_ENV_PROXY=1 node outils/refait-gbif.mjs
import fs from 'fs';
const F = globalThis.fetch; globalThis.fetch = (u, o) => String(u).startsWith('donnees/') ? Promise.resolve(new Response(fs.readFileSync(u))) : F(u, o);
fs.copyFileSync('app/moteur.js', '/tmp/moteur.mjs'); const { gbif } = await import('/tmp/moteur.mjs').catch(e => { console.error(e.message); process.exit(1); });
const L = fs.readdirSync('donnees/fiches').filter(f => /^\d/.test(f)); let n = 0, ko = [];
await Promise.all(Array.from({ length: 4 }, async () => { for (let f; f = L.shift();) { const p = 'donnees/fiches/' + f, d = JSON.parse(fs.readFileSync(p)); let g = null; for (let e = 0; e < 5 && !g; e++) g = await gbif(d.l, d.lignee[0]?.l, d.i).catch(() => null); if (!g || !g.monde.n) { ko.push(d.l); continue; } d.gbif = { ...g, uicn: g.uicn || d.gbif?.uicn || null, uicnId: g.uicnId || d.gbif?.uicnId || null }; delete d.mois; fs.writeFileSync(p, JSON.stringify(d)); n++; } }));
console.log('refaites', n, 'ratées', ko);
