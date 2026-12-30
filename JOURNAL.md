# Carnet de bord d'Aëlivenn

À lire en premier pour reprendre le travail. Tout le code est écrit à la main, sans étape de construction.

## Règles à ne jamais casser
- Rien d'inventé : chaque donnée vient d'une source citée, sinon « inconnu ».
- Aucune photo d'animal mort, de chasse, de pêche ou de spécimen, même en option.
- Aucun flash, clignotement ni son binaural. Mouvement réduit disponible.
- Jamais d'indication de comestibilité. Toujours « à confirmer ».
- Les observations et les lieux de l'utilisateur ne quittent pas son téléphone sans son geste.
- Aucune clé ni donnée personnelle dans ce dépôt, il est public.

## Où est quoi
- `index.html`, `app/style.css`, `app/app.js` : l'appli (accueil, explorer, fiches, carnet, outils).
- `app/moteur.js` : construit une fiche pour n'importe quelle espèce, dans le téléphone comme dans les robots.
- `app/globe.js` : globe des mois et dessin des sons. `app/ciel.js` : astronomie. `app/base.js` : mémoire locale.
- `app/reconnaitre.js` : pour l'instant comparaison guidée ; la reconnaissance automatique s'y branchera.
- `sw.js` : mode sans réseau. **Changer `V` à chaque mise en ligne.**
- `donnees/catalogue.json` : 26 814 espèces de France. `mesures.json` : chiffres sourcés de 934 espèces.
- `donnees/fiches/` : fiches complètes préparées. `sons/` : extraits de 20 s. `photos-retirees.json` : photos écartées après contrôle.
- `outils/` : récolte (catalogue.py, mois_familles.py, mesures.py, emballer.py, recolte.mjs, portraits.mjs, sons.py).

## Fait
- Catalogue, mois, familles, mesures, 45 fiches de contrôle, portraits de vertébrés contrôlés à l'œil.

## À faire, dans l'ordre
1. Reconnaissance photo : BioCLIP dans le navigateur, empreintes textuelles des espèces, mesure de fiabilité sur animaux et champignons.
2. Reconnaissance des chants : BirdNET dans le navigateur (modèles CC BY-NC-SA 4.0).
3. xeno-canto (clé gratuite dans les secrets) : cri, appel et chant classés.
4. Premiers secours nature, sources officielles seulement.
5. Mes territoires : lieux, visites, comptage, comparaison, export science participative.
6. Clé de détermination, traces et pelotes avec mesure à l'écran.
7. Écouter la Terre, entendre comme un animal, récits.
8. Espèces disparues, animaux domestiques.
9. Recherche d'une photo libre pour les 5 800 espèces qui n'en ont pas.

## État au 30 décembre 2026, 21 h 20
- Version 2 rangée dans le dépôt. Testée sur écran de téléphone simulé : recherche, tris, fiches, globe, carnet, photo, micro, sauvegarde, sans réseau. Pas encore essayée sur un vrai téléphone.
- **Mise en ligne bloquée** : GitHub laisse « pages build and deployment » en attente depuis la création du dépôt, les robots (Actions) aussi. À vérifier côté compte : adresse mail confirmée, message sur la page Actions.
- Hôtes à autoriser pour la suite : huggingface.co et ses serveurs de fichiers (BioCLIP), api.globalbioticinteractions.org (chaîne alimentaire).
- Chaque nouvel envoi remet la mise en ligne au bout de la file : grouper les envois.
- Hébergement de secours prévu chez Cloudflare Pages (adresse voulue : aelivenn.pages.dev), relié au dépôt, car la file GitHub ne démarre pas. Garder ensuite une seule adresse : le carnet de l'utilisateur est lié à l'adresse.
- Hugging Face renvoie ses fichiers vers us.aws.cdn.hf.co : à autoriser aussi.
- Chaîne alimentaire GloBI testée puis retirée : trop d'erreurs dans les prédateurs. À reprendre avec un filtre par nombre d'études.
- 21 h 35 : essai de liaison avec Cloudflare.
