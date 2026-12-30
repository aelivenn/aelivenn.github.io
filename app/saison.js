// Le décor suit la saison. Rien ne clignote : quelques feuilles, pétales ou flocons passent lentement derrière la page.
export const SAISONS = {
  hiver: { nom: 'Hiver', titre: 'L’hiver, on lit la neige et la boue', mot: 'Les arbres nus laissent voir les oiseaux. C’est la meilleure saison pour les empreintes.' },
  printemps: { nom: 'Printemps', titre: 'Le printemps, tout se réveille', mot: 'Les chants reprennent, les nids se cachent. Garde tes distances et reste sur les sentiers.' },
  ete: { nom: 'Été', titre: 'L’été, la prairie bourdonne', mot: 'Coquelicots, papillons, libellules. Sors tôt le matin ou à la fraîche.' },
  automne: { nom: 'Automne', titre: 'L’automne, la forêt change de peau', mot: 'Érables en feu, champignons, brame et grands passages dans les cols.' } };
export const saisonDe = d => { const j = d.getMonth() * 100 + d.getDate(); return j < 220 || j >= 1121 ? 'hiver' : j < 521 ? 'printemps' : j < 822 ? 'ete' : 'automne'; }; // mois de 0 à 11 : 20 mars, 21 juin, 22 septembre, 21 décembre
const flocon = (n, c) => { let s = ''; for (let i = 0; i < 6; i++) s += `<g transform="rotate(${i * 60})"><path d="M0 0V-44${[14, 24, 33].map((y, k) => { const l = [n % 2 ? 7 : 12, 11, 7][k]; return `M0 ${-y}l${-l} ${-l * .8}M0 ${-y}l${l} ${-l * .8}`; }).join('')}"/>${n === 2 ? '<circle cy="-46" r="2.5"/>' : ''}</g>`; return `<svg viewBox="-52 -52 104 104" style="stroke:${c};stroke-width:3.2;width:100%;height:100%">${s}</svg>`; };
const N = { automne: 4, printemps: 2, ete: 2 }; let pose;
export function saison(REG) {
  const s = SAISONS[REG.saison] ? REG.saison : saisonDe(new Date()), R = document.documentElement; if (pose === s) return s; pose = s; R.dataset.saison = s;
  const u = n => `url("${new URL(`deco/${s}-${n}.webp`, document.baseURI)}")`; R.style.setProperty('--coin', u('coin')); R.style.setProperty('--sol', u('sol'));
  let v = document.querySelector('#vent'); if (!v) { v = document.createElement('div'); v.id = 'vent'; v.setAttribute('aria-hidden', 'true'); document.body.prepend(v); const p = document.createElement('div'); p.id = 'sol'; p.setAttribute('aria-hidden', 'true'); document.querySelector('#vue').after(p); }
  v.innerHTML = Array.from({ length: 7 }, (_, i) => { const t = s === 'hiver' ? 16 + i * 5 % 17 : 24 + i * 7 % 22, d = 30 + i * 7 % 24; return `<span style="left:${(i * 37 + 9) % 94}%;width:${t}px;height:${t}px;animation-duration:${d}s;animation-delay:-${i * 11 % d}s;--dx:${(i % 2 ? -1 : 1) * (30 + i * 9)}px;--r:${s === 'hiver' ? 90 : (i % 2 ? -1 : 1) * 260}deg">${s === 'hiver' ? flocon(i % 3, 'var(--flocon)') : `<img src="deco/${s}-${i % N[s]}.webp" alt="" width="${t}" height="${t}">`}</span>`; }).join('');
  return s;
}
