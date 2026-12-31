// Les couleurs suivent la saison.
export const SAISONS = { hiver: { nom: 'Hiver', mois: [12, 1, 2] }, printemps: { nom: 'Printemps', mois: [3, 4, 5] }, ete: { nom: 'Été', mois: [6, 7, 8] }, automne: { nom: 'Automne', mois: [9, 10, 11] } };
export const saisonDe = d => { const j = d.getMonth() * 100 + d.getDate(); return j < 220 || j >= 1121 ? 'hiver' : j < 521 ? 'printemps' : j < 822 ? 'ete' : 'automne'; }; // 20 mars, 21 juin, 22 septembre, 21 décembre
export function saison(REG) { const s = SAISONS[REG.saison] ? REG.saison : saisonDe(new Date()); document.documentElement.dataset.saison = s; return s; }
