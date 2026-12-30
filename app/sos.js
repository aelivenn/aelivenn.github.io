// SOS à double sécurité : appui long, puis confirmation. Rien ne part tout seul.
import { position } from './lieux.js';
const DUREE = 1300;
export function brancheSos({ feuille, mot, partager }) {
  let t, b; const fin = () => { clearTimeout(t); b?.classList.remove('tient'); b = null; };
  addEventListener('pointerdown', e => { const x = e.target.closest('[data-sos]'); if (!x) return; b = x; x.classList.add('tient'); t = setTimeout(() => { fin(); navigator.vibrate?.(60); ouvre(); }, DUREE); });
  addEventListener('pointerup', () => { if (b) { fin(); mot('Garde le doigt appuyé sur SOS.'); } }); addEventListener('pointercancel', fin); addEventListener('contextmenu', e => { if (e.target.closest('[data-sos]')) e.preventDefault(); });
  addEventListener('click', e => { if (e.target.closest('[data-sos]') && e.detail === 0) ouvre(); }); // au clavier ou avec un lecteur d'écran
  async function ouvre() {
    feuille.hidden = false; document.body.style.overflow = 'hidden'; history.pushState({ v: 1 }, '');
    feuille.innerHTML = `<div class="urgence"><h1>Besoin d'aide ?</h1><p>Rien n'est encore envoyé. Choisis.</p><button class="btn p l gd" id="u-1">Appeler le 112</button><a class="btn l" href="sms:114">Écrire au 114, si tu ne peux pas parler</a><h2>Où tu es</h2><p id="u-p">Je cherche ta position…</p><button class="btn l" id="u-e" hidden>Envoyer ma position à un proche</button><button class="btn l" id="u-x">Fermer, tout va bien</button><p class="petit">Le 112 marche partout en Europe, même sans crédit et sur le réseau d'un autre opérateur. Dis où tu es, ce qui se passe, combien vous êtes. Ne raccroche pas en premier.</p></div>`;
    const q = s => feuille.querySelector(s); q('#u-x').onclick = () => history.back();
    q('#u-1').onclick = e => { const a = document.createElement('a'); a.className = 'btn p l gd sur'; a.href = 'tel:112'; a.textContent = 'Oui, appeler maintenant'; e.target.replaceWith(a); a.focus(); };
    const p = await position(); if (!q('#u-p')) return; if (!p) { q('#u-p').textContent = 'Position introuvable. Décris ce que tu vois : sommet, panneau, chemin, rivière.'; return; }
    const h = new Date().toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' }); q('#u-p').innerHTML = `<b class="coord">${p.lat}<br>${p.lon}</b>à ${p.pr} m près, à ${h}`;
    q('#u-e').hidden = false; q('#u-e').onclick = () => partager({ title: 'Ma position', text: `Je suis ici, à ${h} : ${p.lat}, ${p.lon} (à ${p.pr} m près)\nhttps://www.openstreetmap.org/?mlat=${p.lat}&mlon=${p.lon}#map=16/${p.lat}/${p.lon}` });
  }
}
