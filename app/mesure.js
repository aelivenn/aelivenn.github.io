// Mesurer une empreinte avec une pièce posée à côté : l'appli cherche la pièce toute seule, on règle les deux bouts de l'empreinte au doigt.
import { ouvre } from './rogne.js';
// Diamètres officiels des pièces en euros, en millimètres.
const PIECES = [['2 €', 25.75], ['1 €', 23.25], ['50 c', 24.25], ['20 c', 22.25], ['10 c', 19.75], ['5 c', 21.25]];
// Cherche le rond le plus net. Chaque bord vote pour les centres possibles, puis on vérifie que le tour est bien fermé.
export function rond(d, W, H) {
  const g = new Float32Array(W * H), f = new Float32Array(W * H); for (let i = 0; i < g.length; i++) g[i] = d[i * 4] * .3 + d[i * 4 + 1] * .59 + d[i * 4 + 2] * .11;
  for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { let s = 0; for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) s += g[(y + j) * W + x + i] * (i || j ? i && j ? 1 : 2 : 4); f[y * W + x] = s / 16; }
  const gx = new Float32Array(W * H), gy = new Float32Array(W * H), m = new Float32Array(W * H), V = [];
  for (let y = 2; y < H - 2; y++) for (let x = 2; x < W - 2; x++) { const i = y * W + x, a = f[i + 1 - W] + 2 * f[i + 1] + f[i + 1 + W] - f[i - 1 - W] - 2 * f[i - 1] - f[i - 1 + W], b = f[i + W - 1] + 2 * f[i + W] + f[i + W + 1] - f[i - W - 1] - 2 * f[i - W] - f[i - W + 1], n = Math.hypot(a, b); m[i] = n; if (n) { gx[i] = a / n; gy[i] = b / n; } V.push(n); }
  V.sort((a, b) => a - b); const s = Math.max(12, V[Math.floor(V.length * .82)]), R0 = Math.round(Math.max(W, H) * .029), R1 = Math.round(Math.min(W, H) * .24), nr = Math.ceil((R1 - R0) / 2) + 1, w = W >> 1, h = H >> 1, A = new Float32Array(w * h * nr);
  for (let y = 2; y < H - 2; y++) for (let x = 2; x < W - 2; x++) { const i = y * W + x; if (m[i] < s) continue; for (let k = 0; k < nr; k++) { const r = R0 + 2 * k; for (const q of [1, -1]) { const X = Math.round((x + q * r * gx[i]) / 2), Y = Math.round((y + q * r * gy[i]) / 2); if (X > 0 && Y > 0 && X < w && Y < h) A[(k * h + Y) * w + X] += 1 / r; } } }
  const C = []; for (let k = 0; k < nr; k++) for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { const o = (k * h + y) * w + x; if (A[o] < .6) continue; C.push([A[o] + .5 * (A[o - 1] + A[o + 1] + A[o - w] + A[o + w]), x * 2, y * 2, R0 + 2 * k]); } C.sort((a, b) => b[0] - a[0]);
  // Le tour : 72 directions, un bord net et bien orienté dans chacune.
  const tour = (cx, cy, r) => { let n = 0, u = 0; for (let t = 0; t < 72; t++) { const a = t * Math.PI / 36, c = Math.cos(a), e = Math.sin(a); let v = 0; for (let q = -1; q < 2; q++) { const x = Math.round(cx + (r + q) * c), y = Math.round(cy + (r + q) * e); if (x < 2 || y < 2 || x >= W - 2 || y >= H - 2) continue; const i = y * W + x, p = gx[i] * c + gy[i] * e; if (m[i] > s * .55 && Math.abs(p) > .86 && Math.abs(p) > Math.abs(v)) v = p; } if (v) { n++; u += Math.sign(v); } } return n / 72 + .15 * Math.abs(u) / 72; };
  let best = null; for (const [, x, y, r] of C.slice(0, 260)) for (let a = -2; a < 3; a++) for (let b = -2; b < 3; b++) for (let c = -2; c < 3; c++) { const t = tour(x + a, y + b, r + c) * (1 + .0016 * Math.min(r, 40)); if (!best || t > best.t) best = { x: x + a, y: y + b, r: r + c, t }; }
  return best;
}
// 1 € : argenté au milieu, doré autour. 2 € : l'inverse. En cas de doute : 2 €, à corriger au doigt.
function laquelle(c, P) {
  const n = 48, a = document.createElement('canvas'); a.width = a.height = n; const x = a.getContext('2d', { willReadFrequently: true }); x.drawImage(c, P.x - P.r, P.y - P.r, 2 * P.r, 2 * P.r, 0, 0, n, n); const d = x.getImageData(0, 0, n, n).data, S = [0, 0], N = [0, 0];
  for (let i = 0; i < n * n; i++) { const q = Math.hypot(i % n - n / 2 + .5, Math.floor(i / n) - n / 2 + .5) * 2 / n, z = q < .58 ? 0 : q > .78 && q < .92 ? 1 : -1; if (z < 0) continue; const R = d[i * 4], B = d[i * 4 + 2]; S[z] += (R - B) / (R + d[i * 4 + 1] + B + 30); N[z]++; }
  const e = S[0] / N[0] - S[1] / N[1]; return e < -.025 ? 1 : 0;
}
export const SEUIL = 1.12;
// Les tailles connues sont celles d'adultes. Une trace trop grande écarte vite un petit animal ; une trace trop petite peut venir d'un jeune : on recule moins.
export const poids = (cm, t) => !t ? 1 : cm > t[1] ? Math.max(.02, Math.exp(-((Math.log(cm / t[1]) / .2) ** 2))) : cm < t[0] ? Math.max(.15, Math.exp(-((Math.log(t[0] / cm) / .5) ** 2))) : 1;
// Plusieurs photos : on prend celle où la pièce se voit le mieux.
export async function mesure(photos) {
  let M = null; for (const photo of photos.slice(-4).reverse()) {
    const b = await ouvre(photo), z = Math.min(1, 1400 / Math.max(b.width, b.height)), c = document.createElement('canvas'), W = c.width = Math.round(b.width * z), H = c.height = Math.round(b.height * z); c.getContext('2d').drawImage(b, 0, 0, W, H); b.close?.();
    const q = 420 / Math.max(W, H), p = document.createElement('canvas'), w = p.width = Math.round(W * q), h = p.height = Math.round(H * q), px = p.getContext('2d', { willReadFrequently: true }); px.imageSmoothingQuality = 'high'; px.drawImage(c, 0, 0, w, h); let R = null; try { R = rond(px.getImageData(0, 0, w, h).data, w, h); } catch (e) { console.error(e); }
    if (!M || (R?.t || 0) > (M.R?.t || 0) + .05) M = { c, W, H, q, R }; }
  const { c, W, H, q, R } = M;
  const vu = R && R.t >= SEUIL, P = vu ? { x: R.x / q, y: R.y / q, r: R.r / q } : { x: W * .2, y: H * .8, r: Math.min(W, H) * .09 }, cx = vu && Math.abs(P.x - W / 2) < P.r + W * .08 ? (P.x > W / 2 ? W * .25 : W * .75) : W / 2, L = [{ x: cx, y: H * .32 }, { x: cx, y: H * .68 }]; let k = vu ? laquelle(c, P) : 0;
  return new Promise(fin => {
    const D = document.createElement('div'); D.className = 'mes'; D.setAttribute('role', 'dialog'); D.setAttribute('aria-label', 'Mesurer l’empreinte');
    D.innerHTML = `<div class="mes-t"><p><b>${vu ? 'J’ai trouvé la pièce, je crois.' : 'Mets le rond sur la pièce.'}</b> Pose les deux bouts du trait sur l’empreinte, sans les griffes ni les ergots.</p></div><div class="mes-i"><svg viewBox="0 0 ${W} ${H}"><image width="${W}" height="${H}"></image><g></g></svg><canvas class="loupe" width="130" height="130" hidden></canvas></div><div class="mes-b"><div class="puces">${PIECES.map((x, i) => `<button data-p="${i}" aria-pressed="${i === k}">${x[0]}</button>`).join('')}</div><div class="rang"><button class="btn" data-non>Annuler</button><button class="btn p" data-oui></button></div></div>`;
    document.body.append(D); D.querySelector('image').setAttribute('href', c.toDataURL('image/jpeg', .85)); const S = D.querySelector('svg'), G = D.querySelector('g'), lo = D.querySelector('.loupe'), lx = lo.getContext('2d'), cm = () => Math.hypot(L[0].x - L[1].x, L[0].y - L[1].y) / (2 * P.r) * PIECES[k][1] / 10;
    const e = () => 1 / (S.getScreenCTM()?.a || 1), trace = () => { const u = e(), B = { x: P.x + P.r * .7071, y: P.y + P.r * .7071 }, t = (a, s, l) => `<path d="${a}" fill="none" stroke="#000" stroke-opacity=".55" stroke-width="${l * u + 3 * u}"/><path d="${a}" fill="none" stroke="${s}" stroke-width="${l * u}"/>`, croix = (o, s) => t(`M${o.x - 11 * u} ${o.y}H${o.x + 11 * u}M${o.x} ${o.y - 11 * u}V${o.y + 11 * u}`, s, 2);
      G.innerHTML = t(`M${P.x - P.r} ${P.y}a${P.r} ${P.r} 0 1 0 ${2 * P.r} 0a${P.r} ${P.r} 0 1 0 ${-2 * P.r} 0`, '#ffd54a', 2.5) + t(`M${L[0].x} ${L[0].y}L${L[1].x} ${L[1].y}`, '#fff', 2) + croix(L[0], '#fff') + croix(L[1], '#fff') + `<circle cx="${B.x}" cy="${B.y}" r="${8 * u}" fill="#ffd54a" stroke="#000" stroke-opacity=".55" stroke-width="${1.5 * u}"/>`; const v = cm(); D.querySelector('[data-oui]').textContent = `Garder ${v.toLocaleString('fr-FR', { maximumFractionDigits: 1, minimumFractionDigits: 1 })} cm`; };
    let T = null; const ou = ev => new DOMPoint(ev.clientX, ev.clientY).matrixTransform(S.getScreenCTM().inverse()), borne = o => { o.x = Math.max(0, Math.min(W, o.x)); o.y = Math.max(0, Math.min(H, o.y)); };
    const loupe = o => { lo.hidden = false; const n = 46 * e(); lx.fillStyle = '#000'; lx.fillRect(0, 0, 130, 130); lx.drawImage(c, o.x - n / 2, o.y - n / 2, n, n, 0, 0, 130, 130); lx.strokeStyle = '#ffd54a'; lx.lineWidth = 2; lx.beginPath(); lx.moveTo(65, 45); lx.lineTo(65, 85); lx.moveTo(45, 65); lx.lineTo(85, 65); lx.stroke(); lo.classList.toggle('dr', o.x < W / 2 && o.y < H / 2); };
    S.onpointerdown = ev => { const o = ou(ev), u = e(), B = { x: P.x + P.r * .7071, y: P.y + P.r * .7071 }, d = a => Math.hypot(a.x - o.x, a.y - o.y) / u, l = [['a', d(L[0])], ['b', d(L[1])], ['r', d(B)], ['p', Math.max(0, d(P) - P.r / u) + 6]].sort((a, b) => a[1] - b[1])[0]; if (l[1] > 44) return; T = { q: l[0], x: o.x, y: o.y }; S.setPointerCapture(ev.pointerId); ev.preventDefault(); };
    S.onpointermove = ev => { if (!T) return; const o = ou(ev), dx = o.x - T.x, dy = o.y - T.y; T.x = o.x; T.y = o.y; if (T.q === 'p') { P.x += dx; P.y += dy; borne(P); } else if (T.q === 'r') P.r = Math.max(6 * e(), P.r + (dx + dy) / 1.4142); else { const a = L[T.q === 'a' ? 0 : 1]; a.x += dx; a.y += dy; borne(a); loupe(a); } trace(); };
    S.onpointerup = S.onpointercancel = () => { T = null; lo.hidden = true; }; const rt = () => trace(); addEventListener('resize', rt); const clos = v => { removeEventListener('resize', rt); removeEventListener('hashchange', non); D.remove(); fin(v); }, non = () => clos(null); addEventListener('hashchange', non);
    D.onclick = ev => { const a = ev.target.closest('[data-p]'); if (a) { k = +a.dataset.p; D.querySelectorAll('[data-p]').forEach(x => x.setAttribute('aria-pressed', x === a)); trace(); } else if (ev.target.closest('[data-non]')) clos(null); else if (ev.target.closest('[data-oui]')) clos(+cm().toFixed(1)); };
    trace(); requestAnimationFrame(trace);
  });
}
