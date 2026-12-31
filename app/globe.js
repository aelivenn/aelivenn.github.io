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
