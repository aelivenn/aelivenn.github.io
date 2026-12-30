// Mémoire du téléphone : fiches gardées, observations, réglages. Rien ne part ailleurs.
let P;
const ouvre = () => P ||= new Promise((ok, ko) => { const r = indexedDB.open('aelivenn', 1); r.onupgradeneeded = () => { for (const [n, k] of [['fiches', 'i'], ['obs', 'id'], ['reglages', undefined], ['retirees', undefined]]) r.result.createObjectStore(n, k ? { keyPath: k } : undefined); }; r.onsuccess = () => ok(r.result); r.onerror = () => ko(r.error); });
const fais = async (t, mode, f) => { const d = await ouvre(); return new Promise((ok, ko) => { const x = d.transaction(t, mode), r = f(x.objectStore(t)); x.oncomplete = () => ok(r?.result); x.onerror = x.onabort = () => ko(x.error); }); };
export const lis = (t, k) => fais(t, 'readonly', s => s.get(k)).catch(() => undefined);
export const tout = t => fais(t, 'readonly', s => s.getAll()).catch(() => []);
export const cles = t => fais(t, 'readonly', s => s.getAllKeys()).catch(() => []);
export const mets = (t, v, k) => fais(t, 'readwrite', s => k === undefined ? s.put(v) : s.put(v, k));
export const ote = (t, k) => fais(t, 'readwrite', s => s.delete(k));
