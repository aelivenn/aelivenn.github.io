// Les bandes noires ou blanches d'une capture d'écran trompent l'œil de l'appli. On les repère et on les laisse de côté. La vraie image n'est jamais coupée.
export function bandes(b) {
  const W = 120, H = Math.max(8, Math.round(W * b.height / b.width)), c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(b, 0, 0, W, H); const d = x.getImageData(0, 0, W, H).data, g = new Float32Array(W * H);
  for (let i = 0; i < g.length; i++) g[i] = d[i * 4] * .3 + d[i * 4 + 1] * .59 + d[i * 4 + 2] * .11;
  const vide = (n, v) => { let s = 0, q = 0; for (let i = 0; i < n; i++) { const a = v(i); s += a; q += a * a; } const m = s / n; return Math.sqrt(Math.max(0, q / n - m * m)) < 7 && (m < 20 || m > 240); }, bord = (n, f) => { let a = 0, z = n; while (a < n && f(a)) a++; while (z > a && f(z - 1)) z--; return [a, z]; };
  let [h, k] = bord(H, y => vide(W, i => g[y * W + i])); if (k - h < H * .2) [h, k] = [0, H]; let [l, r] = bord(W, i => vide(k - h, y => g[(h + y) * W + i])); if (r - l < W * .2) [l, r] = [0, W];
  const fx = b.width / W, fy = b.height / H, u = h ? 1 : 0, v = k < H ? 1 : 0, s = l ? 1 : 0, t = r < W ? 1 : 0, X = Math.round((l + s) * fx), Y = Math.round((h + u) * fy), R = Math.round((r - t) * fx), B = Math.round((k - v) * fy);
  return h + (H - k) < H * .03 && l + (W - r) < W * .03 ? null : { x: X, y: Y, w: R - X, h: B - Y };
}
export async function ouvre(p) { const b = await createImageBitmap(p, { imageOrientation: 'from-image' }); let z = null; try { z = bandes(b); } catch { } if (!z) return b; const n = await createImageBitmap(b, z.x, z.y, z.w, z.h); b.close?.(); return n; }
