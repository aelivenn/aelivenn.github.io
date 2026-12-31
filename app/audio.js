// Lecture des sons. Le fichier est chargé en entier avant d'être lu : plus aucune coupure en route.
const G = new Map(); let a, url, qui;
export const tampon = async u => { if (G.has(u)) return G.get(u); const r = await fetch(u); if (!r.ok) throw new Error('son'); const b = await r.arrayBuffer(); G.set(u, b); if (G.size > 12) G.delete(G.keys().next().value); return b; };
export function arrete() { if (a) { a.pause(); a.onended = a.ontimeupdate = null; a.removeAttribute('src'); } if (url) URL.revokeObjectURL(url); url = null; const q = qui; qui = null; q?.(false); }
// etat(true|false) : le bouton ; avance(0..1) : la barre.
export async function joue(u, etat, avance) {
  arrete(); qui = etat; etat(true); try { a ||= new Audio(); a.preload = 'auto'; if (/^blob:/.test(u) || /^https?:/.test(u) && !u.startsWith(location.origin)) a.src = u; else { const b = await tampon(u); if (qui !== etat) return; url = URL.createObjectURL(new Blob([b], { type: /wav/.test(u) ? 'audio/wav' : 'audio/mpeg' })); a.src = url; } a.onended = arrete; a.ontimeupdate = () => avance?.(a.currentTime / (a.duration || 1)); await a.play(); } catch (e) { arrete(); throw e; }
}
