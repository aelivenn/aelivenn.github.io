// Cadrer les photos sur l'animal. donnees/cadre.json : pour chaque photo de profil, où est l'animal (gauche, haut, droite, bas, en %), repéré par ordinateur (outils/cadre/).
// En haut d'une fiche, la photo n'est jamais coupée au milieu de l'animal. Dans les vignettes, l'animal est centré, et rapproché s'il est tout petit.
let K = {}; export const charge = () => fetch('donnees/cadre.json').then(r => r.json()).then(d => { K = d; document.querySelectorAll('img').forEach(i => i.complete && i.naturalWidth && vignette(i)); }).catch(() => { });
const num = s => +(/\/photos\/(\d+)\//.exec(s) || [])[1] || 0, bon = v => Math.max(0, Math.min(1, v));
export function vignette(im) {
  const b = K[num(im.src)]; if (!b || im.closest('.heros,.voir,dialog') || im.dataset.cadre === im.src) return; const w = im.clientWidth, h = im.clientHeight; if (!w || !h || getComputedStyle(im).objectFit !== 'cover') return; im.dataset.cadre = im.src;
  const R = im.naturalWidth / im.naturalHeight, r = w / h, [x1, y1, x2, y2] = b.map(v => v / 100), cx = (x1 + x2) / 2, cy = (y1 + y2) / 2;
  let vh = R > r ? 1 : R / r, vw = R > r ? r / R : 1; // ce qu'on voit de la photo
  const zoom = w < 260 ? Math.min(im.naturalWidth > 300 ? 2.6 : 1.7, Math.max(1, 1 / Math.max((x2 - x1) * 1.35 / vw, (y2 - y1) * 1.35 / vh))) : 1; vw /= zoom; vh /= zoom;
  // Un animal plus grand que le cadre : on garde le haut (la tête), pas le ventre.
  const x = Math.max(0, Math.min(1 - vw, cx - vw / 2)), y = Math.max(0, Math.min(1 - vh, y2 - y1 > vh ? y1 - .02 : cy - vh / 2));
  if (zoom > 1.05 && CSS.supports('object-view-box', 'inset(0)')) im.style.objectViewBox = `inset(${[y, 1 - x - vw, 1 - y - vh, x].map(v => (100 * Math.max(0, v)).toFixed(1) + '%').join(' ')})`;
  else im.style.objectPosition = `${vw < .999 ? (100 * bon((cx - vw * zoom / 2) / (1 - vw * zoom || 1))).toFixed() : 50}% ${vh < .999 ? (100 * bon(((y2 - y1 > vh * zoom ? y1 - .02 : cy - vh * zoom / 2)) / (1 - vh * zoom || 1))).toFixed() : 50}%`;
}
document.addEventListener('load', e => { if (e.target.tagName === 'IMG' && num(e.target.src)) vignette(e.target); }, true);
// La grande photo : entière, ou un peu resserrée quand on sait que l'animal tient dedans.
export function heros(z) {
  const im = z?.querySelector('#grand'); if (!im) return; const va = () => { if (!im.naturalWidth || !im.isConnected) return; const R = im.naturalWidth / im.naturalHeight, b = K[num(im.src)], L = z.clientWidth, max = Math.min(innerHeight * .78, 760); let r = R, px = 50, py = 50;
    if (b) { const [x1, y1, x2, y2] = b.map(v => v / 100); r = Math.min(R, Math.max(.8, R * Math.min(1, x2 - x1 + .14))); const vw = r / R; if (vw < .999) px = 100 * bon(((x1 + x2) / 2 - vw / 2) / (1 - vw)); const vh = Math.min(1, max / (L / r)); if (vh < .999) py = 100 * bon((y2 - y1 > vh ? y1 - .02 : (y1 + y2) / 2 - vh / 2) / (1 - vh)); }
    const h = Math.min(max, L / r); if (L / R > max && !b) py = 35; z.classList.toggle('basse', h < 400); im.parentNode.style.height = Math.round(h) + 'px'; im.style.objectPosition = `${px.toFixed()}% ${py.toFixed()}%`; z.style.setProperty('--h', `url("${im.src.replace('/large.', '/small.')}")`); };
  im.complete ? va() : im.addEventListener('load', va, { once: true }); addEventListener('resize', va);
}
