// Globe et carte à plat. Mouvement lent, luminosité constante, aucun clignotement.
let terres;
const R = Math.PI / 180;
export async function globe(boite, mois, { depart = 0, calme = false, noms }) {
  terres ||= await (await fetch('donnees/terres.json')).json();
  boite.innerHTML = `<canvas aria-label="Carte du monde des observations"></canvas><div class="ctl"><button data-a="joue" aria-label="Faire défiler les mois">Lire</button><b></b><button data-a="plat">À plat</button></div><div class="ctl"><input type="range" min="0" max="11" step="1" value="${depart}" aria-label="Mois"></div>`;
  const c = boite.querySelector('canvas'), x = c.getContext('2d'), cur = boite.querySelector('input'), bm = boite.querySelector('b'), bj = boite.querySelector('[data-a=joue]'), bp = boite.querySelector('[data-a=plat]');
  let m = depart, plat = false, lon = 10, lat = 32, joue = 0, W, H, mel = mois[m], prec = null, t0 = 0;
  const max = Math.max(1, ...mois.flatMap(l => l.filter((_, i) => i % 2)));
  // Centre le globe là où il y a le plus d'observations.
  { let s = 0, a = 0, b = 0, z = 0; for (const l of mois) for (let i = 0; i < l.length; i += 2) { const lo = ((l[i] % 128) + .5) * 2.8125 - 180, la = 90 - (Math.floor(l[i] / 128) + .5) * 2.8125, w = Math.sqrt(l[i + 1]); a += w * Math.cos(lo * R) * Math.cos(la * R); b += w * Math.sin(lo * R) * Math.cos(la * R); z += w * Math.sin(la * R); s += w; } if (s) { lon = Math.atan2(b, a) / R; lat = Math.max(-50, Math.min(50, Math.atan2(z, Math.hypot(a, b)) / R)); } }
  const pr = (lo, la) => { if (plat) return [(lo + 180) / 360 * W, H / 2 - la / 180 * W * .5, 1]; const r = Math.min(W, H) * .46, f = la * R, l = (lo - lon) * R, p = lat * R, cz = Math.sin(p) * Math.sin(f) + Math.cos(p) * Math.cos(f) * Math.cos(l); return [W / 2 + r * Math.cos(f) * Math.sin(l), H / 2 - r * (Math.cos(p) * Math.sin(f) - Math.sin(p) * Math.cos(f) * Math.cos(l)), cz]; };
  function dessine() {
    const d = Math.min(2, devicePixelRatio || 1); W = c.clientWidth; H = c.clientHeight; if (!W) return; if (c.width !== W * d | 0) { c.width = W * d; c.height = H * d; } x.setTransform(d, 0, 0, d, 0, 0); x.clearRect(0, 0, W, H);
    const r = Math.min(W, H) * .46;
    if (!plat) { const g = x.createRadialGradient(W / 2 - r * .4, H / 2 - r * .4, r * .1, W / 2, H / 2, r); g.addColorStop(0, '#234866'); g.addColorStop(1, '#122840'); x.fillStyle = g; x.beginPath(); x.arc(W / 2, H / 2, r, 0, 7); x.fill(); } else { x.fillStyle = '#17324c'; x.fillRect(0, H / 2 - W / 4, W, W / 2); }
    x.fillStyle = '#7d927c'; x.beginPath();
    for (const l of terres) {
      let nb = 0; const pts = []; for (let i = 0; i < l.length; i += 2) { const p = pr(l[i] / 10, l[i + 1] / 10); if (p[2] > 0) nb++; else if (!plat) { const dx = p[0] - W / 2, dy = p[1] - H / 2, k = r / (Math.hypot(dx, dy) || 1); p[0] = W / 2 + dx * k; p[1] = H / 2 + dy * k; } pts.push(p); }
      if (!nb) continue; pts.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.closePath();
    }
    x.fill();
    const k = Math.min(1, (performance.now() - t0) / 900), couche = (l, al) => { if (!l || al <= 0) return; for (let i = 0; i < l.length; i += 2) { const p = pr(((l[i] % 128) + .5) * 2.8125 - 180, 90 - (Math.floor(l[i] / 128) + .5) * 2.8125); if (p[2] < .05) continue; const v = Math.log1p(l[i + 1]) / Math.log1p(max); x.globalAlpha = al * (.35 + .6 * v); x.fillStyle = v > .66 ? '#ffd9a0' : v > .33 ? '#ff9d5c' : '#e8643a'; x.beginPath(); x.arc(p[0], p[1], (plat ? W / 128 * .55 : r * .026) * (.6 + v), 0, 7); x.fill(); } x.globalAlpha = 1; };
    couche(prec, 1 - k); couche(mel, prec ? k : 1); if (k < 1 && prec) requestAnimationFrame(dessine); else prec = null;
  }
  const va = n => { m = (n + 12) % 12; cur.value = m; bm.textContent = noms[m]; if (!calme) { prec = mel; t0 = performance.now(); } mel = mois[m]; dessine(); };
  cur.oninput = () => va(+cur.value);
  bj.onclick = () => { if (joue) { clearInterval(joue); joue = 0; bj.textContent = 'Lire'; } else { joue = setInterval(() => { if (!c.isConnected) return clearInterval(joue); va(m + 1); }, 2000); bj.textContent = 'Pause'; va(m + 1); } };
  bp.onclick = () => { plat = !plat; bp.textContent = plat ? 'Globe' : 'À plat'; dessine(); };
  let g = null; c.onpointerdown = e => { g = [e.clientX, e.clientY, lon, lat]; c.setPointerCapture(e.pointerId); }; c.onpointermove = e => { if (!g || plat) return; lon = g[2] - (e.clientX - g[0]) * .4; lat = Math.max(-80, Math.min(80, g[3] + (e.clientY - g[1]) * .4)); dessine(); }; c.onpointerup = c.onpointercancel = () => g = null;
  bm.textContent = noms[m]; new ResizeObserver(dessine).observe(c); dessine();
}
// Dessin d'un son : le temps de gauche à droite, le grave en bas, l'aigu en haut.
export async function spectre(cv, tampon, couleur) {
  const ctx = new OfflineAudioContext(1, 1, 44100), a = await ctx.decodeAudioData(tampon.slice(0)), d = a.getChannelData(0), N = 1024, W = 420, B = 90, x = cv.getContext('2d'); cv.width = W; cv.height = B;
  const cos = new Float32Array(N / 2), sin = new Float32Array(N / 2); for (let i = 0; i < N / 2; i++) { cos[i] = Math.cos(2 * Math.PI * i / N); sin[i] = Math.sin(2 * Math.PI * i / N); }
  const M = [], f0 = 150, f1 = Math.min(14000, a.sampleRate / 2); let mx = 0;
  for (let c = 0; c < W; c++) {
    const o = Math.floor(c / W * Math.max(1, d.length - N)), re = new Float32Array(N), im = new Float32Array(N); for (let i = 0; i < N; i++) { let j = 0; for (let b = 0, v = i; b < 10; b++, v >>= 1) j = j << 1 | v & 1; re[j] = (d[o + i] || 0) * (.5 - .5 * Math.cos(2 * Math.PI * i / N)); }
    for (let s = 2; s <= N; s *= 2) for (let i = 0; i < N; i += s) for (let j = 0, k = 0; j < s / 2; j++, k += N / s) { const u = i + j, v = u + s / 2, tr = re[v] * cos[k] + im[v] * sin[k], ti = im[v] * cos[k] - re[v] * sin[k]; re[v] = re[u] - tr; im[v] = im[u] - ti; re[u] += tr; im[u] += ti; }
    const col = []; for (let b = 0; b < B; b++) { const f = f0 * (f1 / f0) ** (b / B), q = Math.min(N / 2 - 1, Math.round(f / a.sampleRate * N)), v = Math.log1p(Math.hypot(re[q], im[q]) * 12); col.push(v); if (v > mx) mx = v; } M.push(col);
    if (c % 60 === 59) await new Promise(r => setTimeout(r));
  }
  // On retire le bruit de fond, hauteur par hauteur, pour ne garder que les voix.
  const fond = Array.from({ length: B }, (_, b) => M.map(l => l[b]).sort((p, q) => p - q)[W * .6 | 0]); mx = 0; for (const l of M) for (let b = 0; b < B; b++) { l[b] = Math.max(0, l[b] - fond[b]); if (l[b] > mx) mx = l[b]; }
  x.fillStyle = couleur; for (let c = 0; c < W; c++) for (let b = 0; b < B; b++) { const v = M[c][b] / mx; if (v > .15) { x.globalAlpha = Math.min(1, v ** 1.5); x.fillRect(c, B - 1 - b, 1, 1); } }
  return a.duration;
}
