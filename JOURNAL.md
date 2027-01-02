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

## 30 décembre 2026, soir : retour sur le prototype
Fait :
- **Fiches** : tout ce qui est local s'affiche d'abord (`texteLocal`, `local` dans app.js). Textes Wikipédia dans `donnees/textes/` (128 lots par espèce, 32 lots g* par genre ou famille). Environ 8 900 espèces ont leur propre texte, 15 900 celui de leur genre ou famille, affiché comme tel. Outils : `wiki.py`, `textes2.py`, `nettoie_textes.py`.
- **Sous l'eau** : poissons, coraux, algues retirés. `MER=True` dans `outils/emballer.py` pour les remettre.
- **Décor des saisons** : `app/saison.js`, images retirées le 31/12 (jugées kitsch). Mouvement lent, rien ne clignote.
- **Lieux** : `app/lieux.js` (position, carte IGN, lieux gardés). « Je l'ai vu / entendu » dans chaque fiche. Carte IGN non testable depuis l'atelier (réseau fermé), OpenStreetMap prend le relais si elle échoue.
- **Jeux** : remplacés le 31/12 par `app/apprendre.js`.
- **Bilan du jour et contacts** : `app/bilan.js`.
- **Reconnaissance photo** : BioCLIP 2 dans le téléphone, testée de bout en bout dans un navigateur, environ 3 s par vue sur un seul fil.

RÈGLE ABSOLUE : aucun animal mort, aucune chasse. iNaturalist classe des oiseaux morts sous « plume ». Donc les photos d'indices d'animaux ne s'affichent que si leur numéro est dans `donnees/indices-ok.json`, vu à l'œil. Une fiche récoltée n'entre dans `donnees/fiches/liste.json` qu'après contrôle visuel de ses photos.

Reste : finir la récolte des vertébrés (`node outils/recolte.mjs outils/vertebres64.txt`, reprend où elle s'est arrêtée), contrôler, puis BirdNET pour les chants, premiers secours, espèces domestiques et disparues, clés xeno-canto et Pl@ntNet.

Suite, même soir : 160 fiches complètes et contrôlées à l'œil (1 542 photos regardées, 303 écartées). Portraits contrôlés dans `outils/portraits-verifies.json`. Pour un animal, `emballer.py` ne prend une photo de remplacement que si l'espèce est dans `outils/photos-libres-vues.json`.

Textes filtrés par `outils/filtre_textes.py` : pas de légendes, pas de cuisine, pas de chasse racontée.

## 30 décembre 2026, nuit : refonte demandée, en attente d'accord sur le style
Portée : **Pyrénées-Atlantiques seulement** pour commencer, toute la France ensuite si le résultat plaît. **Pas d'abeilles.** Plus de découpages ni de flocons. Quatre maquettes d'accueil envoyées (`outils/maquettes/`) : un vrai paysage d'iNaturalist par saison, une seule police (Instrument Sans), lumière restante, balade préférée, actualité, leçon du jour, analyse photo et son.
Ordre : 1. son des jeux, SOS à deux gestes, tri des photos, accueil et décor. 2. Explorer par groupes simples, Apprendre par chapitres, jeux par groupe avec explication de l'erreur. 3. carte public/privé, Ahetze, actualités, espèces protégées. 4. analyse des sons, ciel.
Wikimedia Commons limite fortement nos demandes : ne pas insister.

## 31 décembre 2026, nuit : refonte complète (validée sur maquette)
Règles ajoutées : pas de chevaux ni d'animaux domestiques, nulle part. Photo d'accueil : toujours un paysage (forêt, montagne, lac, mer), différent chaque jour. Pour l'instant seulement les Pyrénées-Atlantiques ; la France sert à la reconnaissance. 12 photos au plus par espèce. Rien sur la vie des abeilles.
- **Style** : `app/style.css`, une palette par saison (hiver vert sapin), version nuit de chacune, police Instrument Sans dans `police/`.
- **Accueil** : `app/accueil.js`. Paysages : liste choisie à l'œil dans `outils/paysages-choix.json` (id photo, saisons, cadrage), fabriqués par `outils/paysages.py`, données `donnees/paysages.json`. Tri préparé par CLIP (atelier `travail/clip`, planches `pl.py`).
- **SOS** : `app/sos.js`, appui long puis confirmation. Bouton en haut de chaque page.
- **Explorer** : `donnees/groupes.json` (outils/groupes.py), route `#/section/<cle>`.
- **Apprendre** : `app/apprendre.js`, contenu dans `outils/lecons.py` (17 chapitres, 123 espèces, confusions), révisions à 1, 3, 7, 16, 35, 90 jours.
- **Sons** : `app/audio.js` charge le fichier entier avant de lire (la lecture par morceaux coupait au bout d'une seconde).
- **Analyse** : `app/resultat.js` (un résultat à la fois), `app/oreille.js` + `app/ia-son.js` (BirdNET v2.4, 32 Mo, modèle gardé sous `/modele-son`). 214 essais : 72 % juste du premier coup, 83 % dans les trois premiers.
- **Espèces protégées** : `outils/proteges.py`, listes officielles lues le 31/12/2026, `app/proteges.js`. Nouvelle liste régionale de flore en préparation (CSRPN, mars 2026) : à refaire quand l'arrêté paraît.
- **Carte de terrain** : `app/terrain.js`. Couches IGN FORETS.PUBLIQUES, CADASTRALPARCELS.PARCELLAIRE_EXPRESS, PROTECTEDAREAS.PRSF (noms vérifiés dans la configuration officielle de l'IGN, affichage non testable depuis l'atelier).
- **Actualités** : `donnees/actualites.json`, relues à la main ; champ `fin` pour les retirer toutes seules.
- **Photos** : 4 700 portraits vus un par un, 689 écartés, 640 remplacés. Pour les vertébrés, une galerie n'apparaît que si la fiche est dans `liste.json` : iNaturalist montre des rapaces avec leur proie.
Contrôle obligatoire : après `paysages.py`, regarder une planche des images telles qu’affichées (un cheval s’y était glissé).
Reste : galeries des vertébrés restants, robot d’actualités gratuit, premiers secours.

Galeries : `node outils/recolte.mjs outils/vertebres64.txt` (reprend tout seul), puis `outils/lot.py` (planches) et `outils/garde.py "numéros refusés"`, puis `emballer.py`, `groupes.py`, `lecons.py`, `proteges.py`.

## 31 décembre 2026, fin de nuit : deuxième vague de demandes
Demandes : analyses sans téléchargement à lancer, réseau mobile accepté ; pas d'empreintes à l'accueil ; barre du bas sans grossissement, contraste net ; Faune / Flore / Empreintes ; chapitre des traces ; plusieurs sons par fiche d'apprentissage ; photos et sons à la suite jusqu'à « Fin » ; meilleur rangement (arbres d'abord) ; beaucoup plus d'espèces ; actualités automatiques ; forêts en vert et mer en bleu léger ; onglet Jeux ; oiseaux et mammifères à l'accueil ; écoute de l'aube, mode balade (à part, mais versable au carnet et au bilan), qui croiser maintenant. Refusé : « mes premières fois ». Proie dans la gueule : accepté si besoin, sans en ajouter.
- **Outils d'analyse chez nous** : `ia/` en morceaux de 8 Mo (outils/couper.py), car son téléphone n'atteignait pas Hugging Face et Chrome refusait de ranger 307 Mo d'un bloc. `app/outils-ia.js` les range en silence. Rapide (BioCLIP, 87 Mo) et sons (32 Mo) sur tout réseau, précis (BioCLIP 2, 307 Mo) en Wi-Fi ou sur demande. Mesure sur 387 photos d'espèces du 64 : 65 % et 80 % du premier coup.
- **Prises à la suite** : `app/capture.js`, une seule observation reçoit tout, rangée à chaque prise.
- **Accueil** : un jour un paysage, le lendemain un oiseau ou un mammifère (`outils/accueil-betes.json`, choisis à l'œil).
- **Rangement** : `outils/groupes.py`, chapitres et ordre dans `ORDRE`. `outils/voisins.py` ajoute les espèces confirmées à moins de 30 km (`groupes.json`, clé `v`).
- **Traces** : `app/traces.js`, photos choisies à l'œil dans `outils/traces-choix.json`, fabriquées par `outils/traces.py`. Tailles d'empreintes : Société d'histoire naturelle d'Autun. Pas d'os, pas d'oiseau plumé.
- **Leçons** : `outils/lecons.py` + `outils/lecons2.txt`, 37 chapitres, 336 espèces.
- **Carte** : `teinte` dans `app/lieux.js` repeint les carreaux (forêts vertes, eau bleu léger). Couche IGNF_MASQUE-FORET.2021-2023. Vérifiée avec de faux carreaux seulement.
- **Robot des actualités** : `.github/workflows/actualites.yml` lance `outils/actus.mjs` chaque nuit, écrit `donnees/actualites-auto.json`. Filtre NON : chasse, animaux morts, domestiques.
- **Balade** (`app/balade.js`), **écoute de l'aube** (`app/aube.js`, `app/capte.js`), **qui croiser maintenant** (`app/croiser.js`).
- **Deuxième oreille** : `ia/voix.bin`, apprise sur les empreintes de BirdNET (atelier travail/voix.py, fond.py, appr.py ; `outils/voix.py` l'écrit). Changer `?v=` dans `app/ia-son.js` à chaque nouvelle version. Le sanglier n'est pas annoncé : trop peu fiable.
- **Galeries** : 325 environ contrôlées. Reprise : `node outils/recolte.mjs liste` (ne touche plus aux fiches de liste.json), puis lot.py, garde.py.

## 31 décembre 2026, midi : le monde entier
Demande : un oiseau vu à Madrid, impossible d'y noter le lieu. Et il manque un côté ludique (idées proposées, rien de construit avant son choix).
- **Lieux** : `app/lieux.js`. Recherche IGN et Open-Meteo (villes du monde) en même temps, Nominatim seulement sur demande (« Chercher plus loin » ou touche Entrée, leur règle l'exige). Le fond de carte change tout seul : IGN en France et outre-mer, OpenStreetMap ailleurs.
- **Animaux d'ailleurs** : `app/ailleurs.js`. Hors du cadre 42,53 à 43,85 N et 2,1 O à 0,35 E, l'analyse prend les tables `vfaune`, `vflore` (rapide) ou `ffaune`, `fflore` (précis), et trie selon les espèces notées à moins de 50 km, mois voisins compris (iNaturalist, gardé 60 jours). `donnees/monde.json` : 17 177 vertébrés, sans domestiques ni chevaux, rangés à part dans `C.m`, jamais dans les listes du Pays basque.
- **Mesure** (BioCLIP, 90 photos par essai) : Madrid 68 à 72 %, Nairobi 64 à 74 %, Montréal 69 à 84 % du premier coup. L'avis précis et les chants d'ailleurs n'ont pas été mesurés à l'étranger.
- **Chants** : `donnees/oiseaux-monde.json`, 5 486 oiseaux de plus pour BirdNET, seulement loin de chez lui.
- Photos des espèces d'ailleurs : prises au moment de l'affichage, marquées « vivant » sur iNaturalist, pas contrôlées à l'œil.
- Une table changée dans `ia/table-*.bin` demande un nouveau `?v=` dans `app/ia.js`.
- Essai : `outils/essai-madrid.py`.

## 31 décembre 2026, après-midi : album, herbier, quête, monde
Demandes : album en silhouettes grises qui prennent leurs couleurs avec sa photo, la date et le lieu ; un herbier pareil pour les plantes ; quête du jour qu'il lance lui-même (surtout pas de culpabilité) ; recherche par mots-clés (« chouette » doit donner aussi la chevêche et l'effraie) ; beaucoup plus d'espèces, faune et flore. Refusés : mystère du soir, bingo, carte qui se révèle.
- **Album et herbier** : `app/album.js`, `donnees/silhouettes/<groupe>.json` (contours ; un nombre = silhouette d'une proche parente). Fabriqués par `outils/silhouettes.py` à partir de l'atelier `travail/plus/faitsil.py` (ISNet, U²-Net) et `faitsil2.py` (deuxième essai avec d'autres photos). Noms cachés par défaut, bouton « Montrer les noms ».
- **Quête** : `app/quete.js`. Rien n'est affiché ni compté tant qu'il n'appuie pas. Aucune quête manquée n'est montrée.
- **Recherche** : `outils/mots.py` → `donnees/mots.json` (mot de tous les jours → familles), `donnees/noms.json` (autres noms français d'iNaturalist et de Wikipédia).
- **Ici, France, Monde** dans Explorer. Groupes étendus dans `outils/groupes.py` (`f` = groupe de chaque ligne du catalogue, `LOIN` = titres hors du Pays basque).
- **Monde** : `outils/monde.py` (24 395 lignes, dont 20 469 avec photo et texte), textes `outils/textes3.py` → `textes/m*.json`, photos choisies par `travail/plus/risque.py`, planches regardées avec `planche.py` et `ref.py` (environ 2 300 photos vues, 280 refusées dans `outils/monde-refus.json`). Équidés et domestiques exclus.
- Tout l'atelier `travail/plus/` est recopié dans `outils/atelier/`.

## 31 décembre 2026, fin d'après-midi : endroits, météo, traces, décor
- **Recherche** : les noms de famille d'abord, puis à part « Portent aussi ce mot dans leur nom ». Filtre Ici, France, Monde, Ma zone.
- **Endroits** : `app/zone.js` cherche une commune (geo.api.gouv.fr) ou un parc (iNaturalist), ou prend la zone dessinée au doigt (`app/terrain.js`), et demande à GBIF ce qui y vit. GBIF refuse de paginer au-delà de 10 000 : la demande est coupée par grands groupes.
- **Carte des mois** : `app/mois.js`, à plat, fondu lent. Lieux des observations : exacts, sauf espèces fragiles, où iNaturalist donne un point au hasard dans un carré d'environ 20 km : on dessine le carré.
- **Carnet** : rangé par catégories. Copie et remise en place dans `app/garde.js`. « Tes voyages » : un billet par groupe d'observations à plus de 80 km du lieu de base (`app/decor.js`).
- **Météo, ciel, mer** : `app/meteo.js`.
  - Quatre services via Open-Meteo, une demande par service : une panne ne coupe pas les autres. L'écart est toujours montré.
  - Quinze jours : fiabilité = accord des 51 scénarios du Centre européen (température et pluie), moins un peu par jour d'éloignement. C'est notre calcul, c'est écrit.
  - Nuit claire : part des prévisions sous 30 % de nuages quand le Soleil est à plus de 12° sous l'horizon. Planètes : netteté, vent, humidité. Galaxies : transparence, Lune.
  - Pollution lumineuse : tuiles et valeurs 2025 de David Lorenz. Il demande qu'on ne les mélange pas avec l'échelle de Bortle : ne jamais la citer.
  - Mer : marées approchées (modèle), lien vers le Shom. Animaux échoués : seule exception à la règle des photos, demandée par l'utilisateur, uniquement la vraie photo de l'animal signalé, cachée derrière un bouton. Presse : `donnees/echouages.json`, rempli par le robot du matin, titres seulement.
- **Traces** : 1 145 espèces, 4 096 photos regardées une par une (`outils/traces-choix.json`, puis `python3 outils/traces.py`). `outils/traces-hors.json` : noms des espèces absentes du catalogue de France. Empreintes dessinées à l'échelle dans `app/pas.js`, écran réglé avec une pièce de 2 euros.
- **Décor** : `app/decor.js`, derrière la page, très pâle. Traces de pas en fondus de plusieurs secondes, coupées en mode calme et si le téléphone demande moins de mouvement. Aucun clignotement.
- **Fiches** : en mode simple, une ou deux phrases puis « Lire la suite », avec des photos entre les parties.
- Depuis l'atelier, Open-Meteo, 7Timer, l'IGN et OpenStreetMap ne répondent pas : ces pages sont essayées avec de fausses réponses (`outils/atelier/meteo_faux.py`). À vérifier sur un vrai téléphone.

## 31 décembre 2026, soir : une seule liste, balades, vidéo, sons, alertes, contrôle des photos
Demandes : mêmes nombres partout ; supprimer un endroit d'un appui long ; accueil qui défile ; balades (revenir sur ses pas, image à partager) ; plusieurs espèces dans une série ; vidéo ; sons manquants ; vérifier chaque photo ; alertes. Refusé : le mode affût. L'appli Android viendra plus tard, quand il sera sûr de la version.
- **Listes uniques** : leçons, jeux et groupes partent tous de `X.parCategorie()`. Un nombre ne s'écrit jamais à la main.
- **Lieux** : `tousLieux` dans `app/lieux.js` réunit lieux des observations, endroits de la carte et lieu de balade, chacun une fois (`meme` compare sans accents ni majuscules). `supprimeLieu` l'ôte partout.
- **Balades** : `app/retour.js` suit la trace réelle à l'envers, jamais à vol d'oiseau. `app/parcours.js` : chiffres, relief, image, carte gardée.
- **Vidéo** : `app/film.js` (60 s au plus), `app/vivants.js` donne une carte par être vivant, image et son. `app/serie.js` sépare les espèces d'une même série : 94 % de bonnes séparations quand elles sont très différentes, difficile entre cousines.
- **Alertes** : `app/veille.js` sert à la page et à `sw.js` (Periodic Background Sync, appli installée seulement, le téléphone choisit l'heure). Aucun serveur, aucune clé. Au départ : tempête, échouage et nuit en balade allumées. `app/alertes.js` : page et rendez-vous de saison, tirés des mois d'observation.
- **Ton coin** : `app/coin.js`, clés `coin:<date>` dans les réglages, comprises dans la copie du carnet comme les balades.
- **Sons** : 226 extraits pour 81 espèces (`outils/atelier/son1.py`, `son2.py`), oiseaux réécoutés par BirdNET (score au-dessus de 0,35). `donnees/sons-liens.json` : 15 espèces avec un lien vers la page de l'enregistrement, car xeno-canto et Observation.org refusent la lecture depuis ailleurs. Les anciennes adresses de fichiers du musée de Berlin ne répondent plus.
- **Sites proposés** : observatoire-fauna.fr (5 538 espèces animales dans le 64, contre 3 662 dans l'appli) et inpn.mnhn.fr, si l'utilisateur ouvre l'accès.

## 31 décembre 2026, soirée : observations, eau, coraux, textes, belles photos, sons propres, logo
Demandes : voir où et par qui une espèce a été notée ; tri par nombre d'observations ; poissons, insectes de l'eau, anémones et coraux ; textes lisibles ; « que des belles photos » ; sons sans voix ni machine ; types de cris ; carrousel avec de l'eau, des mammifères et des insectes ; logo ; bannière des notifications.
- **Observations** : `app/obs.js`, lieux GBIF par commune, 15 km, 40 km ou département, dix dernières années.
- **Eau** : `app/eau.js`, `donnees/eau.json` (`f` poissons, `i` insectes, `a` anémones et coraux : type, nombre côte basque, nombre France). Coraux : `outils/atelier/cor1.py` à `cor3.py`, 242 photos choisies à l'œil.
- **Textes** : `app/texte.js` range tout texte de Wikipédia (`savant`, `leger`) : titres, lignes à deux colonnes, listes, lignes répétées supprimées. Le glossaire `GLO` n'explique les mots savants qu'en mode simple. Essayé sur les 49 841 morceaux de l'appli.
- **Photos** : deux contrôles différents. 1) la bonne espèce : provenance et BioCLIP. 2) la beauté : empreinte CLIP de chaque photo (`outils/atelier/e.py`), apprentissage sur les planches triées à l'œil (`yeux.json`, `app1.py`), `retire.py` ôte des fiches, `mieux.py` cherche mieux pour les portraits. `donnees/photos-retirees.json` cache aussi ces photos dans les fiches déjà gardées dans le téléphone.
- **Sons** : `donnees/sons.json` ne contient que des enregistrements contrôlés et passe avant tout le reste. `audit2.py` : Silero (voix), YAMNet (machines, vent), BirdNET (animal présent, voix, moteur), bande de fréquences (étouffé). Règles dans `tri.py`, choix dans `fais.py`. Personne ne les a réécoutés à l'oreille.
- **Types de cris** : `app/cris.js` lit seulement ce que l'auteur a écrit. Un classement automatique a été essayé (`crisapp.py`, 2 125 sons) : 55 % de bonnes réponses, donc refusé. Seul le tambourinage des pics est sûr (96 %). Pas de données pour la chasse ni la détresse. Après une analyse, l'appli propose d'écouter un exemple de chaque type pour comparer.
- **Carrousel** : `c` dans `paysages.json` = f forêt et montagne, l lac, r rivière, o océan, b oiseau, m mammifère, i insecte, x corail. Ordre dans `TOUR` (`app/accueil.js`), un x toutes les 24 photos environ.
- **Logo** : `outils/logo/`. Vraies photos libres découpées (`coupe*.py`), composées (`logo.py`), puis un seul passage crayon et aquarelle sur tout (`style.py`). Essais refusés : chouette, dessin plat, image fabriquée par IA. Changer le nom des fichiers d'icône à chaque nouvelle version, sinon Android garde l'ancienne. Licence CC BY-SA 4.0 à cause de la photo de la truite.
- **Notifications** : `renotify` et une clé neuve, sinon Android remplace en silence. La bannière se règle dans ColorOS pour chaque appli, le site ne peut pas l'allumer.
- **Grand test** : `outils/atelier/grand.py` ouvre chaque écran et appuie sur chaque sorte de bouton. Ses « sans effet visible » sont à vérifier à la main.

### Soir du 31 décembre, deuxième partie

- **Chapitres dans les listes triées** : dans Explorer, dès qu'un tri est allumé (Ahetze, Ici, France, Monde), une rangée de chapitres (Oiseaux, Mammifères, Insectes…) avec les nombres, puis une rangée de familles pour le chapitre choisi. `app/app.js`, `F.g` et `F.s`.
- **Sa maison** : case en tête de « Où il vit ». Données `donnees/abris.json`, fabriquées par `outils/abris/fais.py`. Oiseaux : NestTrait v2 (Chia et al., 2023, CC BY 4.0) et Storchová et Hořák 2018. Mammifères, reptiles, amphibiens : `outils/abris/cure.py`, une phrase écrite à la main avec sa source. Insectes et araignées : par famille, `groupes_abri.py`. Rien trouvé = « Inconnu ».
- **Types de cris** : Xeno-canto note le type de chaque enregistrement. Étiquettes lues par GBIF (`outils/atelier/recolte.py`), fichiers pris dans le jeu ouvert BirdSet (Hugging Face), contrôlés comme les autres (`ecoute.py`), extraits de 14 s en `sons/xc*.ogg`. Licences « pas de modification » (ND) exclues. Dans `sons.json`, champ `t`.
- **Tous ses cris sur Xeno-canto** : sous « L'écouter », un bouton par type, déjà réglé sur l'espèce (`donnees/banque.json`).
- **Portraits** : 1 180 photos principales remplacées après comparaison à l'œil, avant et après.
- Merlin (Macaulay) et Picture Bird : leurs sons ne sont pas réutilisables dans une appli sans contrat, donc non utilisés.
- Reconnaître le type de cri automatiquement : toujours pas assez fiable (voir `appr2.py`), donc pas activé.

## Soir du 31 décembre, troisième partie (versions 55 à 64)
- Photo de profil : l'animal entier en haut de chaque fiche. Les vignettes se recentrent sur l'animal (`app/cadre.js`, `donnees/cadre.json`, repérage par ordinateur : `outils/cadre/`).
- Observations : toutes les années par défaut (dix ans seulement au-delà de 1 200). Dans une fiche, un bouton au nom de l'endroit n'existe que si cet endroit est choisi en ce moment dans Explorer (sa demande précise de 23 h 42 ; jamais autrement). Les listes par commune lisent toutes les pages GBIF, jusqu'à 9 000.
- « Où il vit » : une photo du nid, du terrier, de la toile… de l'espèce, sinon d'une espèce proche (dit clairement), et des paysages d'après le texte (`app/milieu.js`, `donnees/lieux.json`, `milieux/`, `outils/lieux/`). Photos choisies à l'œil, aussi présentes dans « Ses indices ».
- « Mes endroits » : appui long pour renommer. Le même nom peut servir plusieurs fois. Ses propres notes sont comptées dans ses zones, sans copie (`zone.js` : relis, sienne, aRanger). Une question quand un lieu de notes est tout près d'une zone.
- Carnet : bouton « Enregistrer » qui relit ce qui est gardé, « Photo de ma galerie » et « Prendre une photo » séparés, « Voir la fiche », billets de voyage plus petits.
- Croix de la recherche à la taille des lettres. Album : silhouettes de la première page réparées.
- **Sons rangés par type** : 221 des 245 oiseaux d'ici ont au moins un cri étiqueté par son auteur, 174 en ont trois ou plus (chant, appel, alarme, vol, jeune…). Chaîne : BirdSet (Hugging Face), `outils/atelier/ecoute.py`, `ajoute.py`, `cris/fais.py`. Aucun son écouté à l'oreille : contrôle par ordinateur.
- **Vie dans l'eau** : suit l'endroit choisi, cachée s'il n'y a rien. Échelles : endroit, Pyrénées-Atlantiques (département GBIF et mer devant sa côte), France, monde. `outils/eau2/`.
- **Carte des observations** : la commune touchée devient violette, la carte reste en vue. Plus d'écran blanc au démarrage la nuit (script dans `index.html`).
- **Mises à jour** : l'appli regarde toutes les deux minutes et s'ouvre dans la nouvelle version au prochain changement de page, sauf en balade ou pendant une note.
- **Bouton Rafraîchir** (Menu, en haut à droite) : prend la dernière version, puis efface seulement l'endroit choisi, les tris et les filtres. Ne touche jamais au carnet, à l'album, à l'herbier, à « Mes endroits » ni aux réglages.
- **Observations depuis 2010 seulement** (fiches, v73) : tous les nombres, listes et cartes de la partie « Observations » partent de 2010. Une phrase dit combien il y en a eu avant, sans les compter. Les observations sans date ou sans commune connue ne sont ni montrées ni comptées dans la liste des communes. GBIF : quatre demandes à la fois au plus, et on réessaie si le site refuse (429). Les nombres de la liste d'Explorer viennent encore de toutes les années.
- **Tri par date dans les observations** (v74) : « Les plus récentes » et « Les plus anciennes » (depuis 2010) dans l'endroit choisi, les Pyrénées-Atlantiques, la France, le monde et « Par toi ». France et monde : les 20 du bout, cherchées par année, mois, puis jour. Une date donnée comme une longue période n'affiche que l'année.
- **Panne réparée** : la fiche des espèces hors de France plantait dès que leurs sons arrivaient (le format « audio/mp4 » pris pour un type de cri). La liste d'observations ouverte ne se referme plus quand la fiche finit de charger.
- **Écran d'analyse refait** (v75) : on choisit seulement Faune, Flore et champignons, ou Empreintes et autres ; l'analyse part, et un bouton discret « Analyser » la relance. Le nom de l'espèce n'est plus demandé (replié sous « Je connais déjà son nom »). Causes des analyses muettes : deux demandes en même temps se marchaient dessus (le travailleur passe maintenant une demande à la fois, numérotée), aucun délai maximum (75 s sans nouvelles : on coupe et on le dit), et une prise rouverte ne relançait rien. Si l'œil précis échoue, le rapide prend le relais.
- **Prise du carnet** : une croix sur chaque photo, vidéo et son ; deux appuis pour enlever.
- **Décor** : le fond de page est porté par `html`, jamais par `body`, sinon il cache `#deco` (empreintes, lignes du carnet, rose des vents).
- **Deux temps** (v76) : `#/a/<id>` est l'écran d'analyse du terrain (photo, trois choix, résultat, « Compléter » ou « Ne pas garder ») ; `#/o/<id>` reste la prise dans le carnet, avec lieu, date et notes. Même fonction `observation(id, _, vite)`. Tout ce qui est analysé est gardé d'office, pour ne rien perdre.
- **Symboles à la place des mots** : Rafraîchir, photo et vidéo, enregistrement, et les trois choix de l'analyse. Plus de lignes de cahier en fond : seulement les pas qui passent en fondu.
- **Fiche toujours en haut** (v77) : plus de `scroll-behavior:smooth` sur `html` (la fiche redessinée pendant le défilement gardait une place au hasard). Retour : la liste reprend sa place.
- **Fiche à onglets** (v78) : Portrait, Où, Sons, Sa vie, Indices ; la barre reste en haut, un seul chapitre affiché. Glisser à gauche ou à droite : espèce voisine dans la liste d'où l'on vient (`SUITE`), même onglet ; le retour ramène à la liste. Explications derrière un « i » (`.info`). Refusé : listes plus serrées, boutons fixes en bas.
- **Accueil** : grande vignette en largeur (les oiseaux ne sont plus coupés) ; « Placer ma forêt » enlevé, l'endroit se choisit dans Mes endroits.
- **Qui l'a vue ?** (v79) : sous chaque observation (endroit choisi, communes, France, monde), un volet donne l'observateur, celui qui a identifié, l'organisme qui a recensé, le jeu de données et le lien vers l'original (GBIF). Un nom caché ou codé (eBird) est dit tel quel.
- **Fiche** (v80) : toute la fiche défile comme avant, sons juste après le portrait ; les onglets ne cachent plus rien, ce sont des raccourcis (le chapitre lu s'allume).
- **Grande vérification du 1er janvier** (v81) : 41 053 photos recomparées au nom que porte aujourd'hui leur observation (iNaturalist) : 22 écarts, tous retirés ou remplacés. Les 4 815 portraits des espèces du département et les 4 464 photos d'indices regardés un par un : 33 portraits changés (larves, animaux trop petits, cachés ou recroquevillés), 38 photos d'indices enlevées, 21 empreintes nettes ajoutées (sanglier, blaireau, loutre, martre, fouine, castor, lièvre, écureuil, chevreuil, belette). Taupe d'Aquitaine : aucune photo libre sûre d'un animal vivant, la taupinière reste. Carte des mois réparée (GBIF répond « couche absente » quand il n'y a rien ce mois-là).
- **Analyse des empreintes et des traces** (v82) : automatique, dans le téléphone. Œil général DINOv2 petit modèle (Meta, Apache 2.0, 24 Mo, `ia/pas-*.bin`) suivi de deux têtes apprises (`ia/pas.json`, `ia/table-pas.bin`) : sorte de trace (16 sortes, juste 88 fois sur 100), puis animal (42 classes). Appris sur 10 720 photos d'empreintes d'iNaturalist sous licence libre. Mesuré sur 1 931 empreintes d'observateurs jamais vus pendant l'apprentissage : forme juste 84 %, bon animal premier 45 %, dans les trois premiers 70 % ; au-dessus de 50 % annoncés, juste 8 fois sur 10. L'endroit compte (animal jamais noté ici : il recule). Quand elle doute, l'appli pose une question que l'œil humain tranche mieux (ergots, doigts, palme) : sur la photo de sanglier de l'utilisateur, seule elle hésite avec le chevreuil, avec « deux petits trous derrière » elle dit sanglier. Plumes, crottes, nids, galles… : BioCLIP limité aux espèces dont on a des photos de cette trace, moins sûr, sans pourcentage affiché. Fabrication : `outils/piste/`.
- **Photos d'élevage** : pour le sanglier, le pigeon, le canard, l'oie, le lapin, etc., on ne prend plus que des photos d'Europe ; les descriptions qui parlent d'os, de crâne, d'animal domestique ou échappé sont refusées. Galeries des mammifères d'ici regardées une par une.
- **Traces et indices** : belles photos en couverture de chaque rubrique (`BELLES`).
- **Ergonomie, ses choix** (v83) : après l'analyse, la photo se réduit (un appui la ragrandit). Fiche : « Pour le reconnaître », trois signes écrits pour l'appli (608 espèces : celles d'ici les plus notées et celles des leçons ; source `outils/reconnaitre.txt`, servi par `donnees/reconnaitre.json`), texte d'encyclopédie replié dessous ; les autres espèces gardent le début de l'article. « Simple / Scientifique » est dans Outils, et la version simple montre tous les sons. Accueil : six cases, un symbole et un nom. Explorer : les tris derrière un seul symbole, avec le nombre de tris actifs. Apprendre : photos petites, deux par rangée (une règle de style des chapitres d'Explorer les avait agrandies par erreur). Empreintes : « rien derrière » n'écarte plus tout à fait le sanglier, ses ergots marquent mal sur sol dur (J.-C. Boisguérin, LPO Lot, 2020). Il n'a pas répondu sur : lecteur de sons unique, accueil plus court, rappel de la pièce, reprendre la leçon, « À compléter », actualités courtes, ordre des outils : ne rien faire sans lui.
- **Grands endroits** (v84) : la recherche échouait sur un grand parc quand GBIF refusait les questions trop rapprochées (429). Une question à la fois, et on ralentit après un refus. Vérifié : Luberon, 8 072 espèces connues, 311 oiseaux ; Cévennes, 10 272 espèces, même après 12 refus. Dans « Rapaces », les aigles et les buses passent avant les vautours.
- **Sons des petits** (v85) : 65 enregistrements étaient la voix d'un jeune sans que l'appli le dise (stade « Juvenile » d'iNaturalist ou mots de l'auteur, `outils/jeunes.py` → `donnees/cris.json`). Ils portent « Voix d'un petit » et passent après les adultes. Ours brun : les deux sons étaient des oursons ; deux sons d'adultes du National Park Service (domaine public) ajoutés en lecture directe (`sons-liens.json`, champ `a`).
- **Photo jamais coupée** (v85) : l'analyse et l'affichage montrent toute la photo ; les bandes noires des captures d'écran sont laissées de côté (`app/rogne.js`). Les empreintes sont lues entières d'abord. Demande de l'utilisateur : ne jamais répondre « je ne sais pas », toujours les propositions et le pourcentage.
- **Mesurer avec une pièce** (v86) : `app/mesure.js`. La pièce est trouvée toute seule (bords qui votent pour un centre, puis tour vérifié sur 72 directions). Sur de vraies photos d'iNaturalist avec une pièce : 30 sur 32 environ au premier coup. 1 € et 2 € reconnus à leurs deux couleurs. La longueur se règle au doigt, avec une loupe. Une trace plus grande que l'adulte écarte fort l'animal ; plus petite, on recule moins (jeune possible).
- **Corrections** (v86) : « C'est ça » garde la sorte de trace (`o.trace`), les propositions de l'outil (`o.avis`), et pour un animal domestique `o.vrai`. « Mettre mon carnet à l'abri » propose un fichier `aelivenn-traces-….json` (photos, nom, avis, sans lieu) à joindre pour le prochain entraînement.
- **Photos contrôlées** (v87) : les 2 003 photos d'observation des fiches préparées ont été comparées aux avis des naturalistes. Retirées quand l'un d'eux y voit une autre espèce (29, dont un cochon domestique chez le sanglier, deux cormorans discutés). Photos prises hors d'Europe retirées quand la fiche garde au moins 9 photos (219). Dans `moteur.js`, les fiches faites en direct prennent l'Europe d'abord et sautent les photos discutées.
- **Ordre de la fiche** (v87, demandé) : observations, sons, portrait, saisons, sa vie, indices.
- **Envois** (v88) : plus de tableau .csv (illisible sur téléphone). Bilan et observation partagent `ligneObs` : un titre, une information par ligne, un trait entre deux observations. L'objet du mail reste vide : c'est Gmail qui ne le reprend pas quand il y a des photos.
- **Sons avec un oiseau devant** (v92) : d'après l'audit BirdNET (`travail/cris/*.jsonl`), 138 sons d'animaux qui ne sont pas des oiseaux sont retirés de `sons.json`, parce qu'un oiseau d'ici y est entendu à 50 % ou plus. On garde toujours au moins un son. Hérisson : les deux « voix d'un petit » sont justes (aucun oiseau reconnu, un des deux enregistré à 1 h 47) ; une phrase l'explique (`VOIX` dans app.js).
- **Fiches déjà ouvertes** (v94) : elles restaient telles quelles pour toujours dans le téléphone. `EDITION` dans app.js les fait refaire quand on l'augmente. À augmenter à chaque changement de photos.
- **Observations répétées** (v95, demandé) : un micro à chauves-souris envoie une ligne par passage (Bidart, 24 juin 2021 : 108 lignes pour une soirée). Même jour, même endroit à 100 m près, même jeu de données = une observation (`unique` dans zone.js). Zones jusqu'à 12 000 lignes relues en entier en fond, sinon les chauves-souris seulement (`trie`). Département : `donnees/uniques.json`, fait par `outils/doublons.py`. France, chauves-souris : on donne le nombre de départements, GBIF ne permet pas de compter sans répétition.
- **Photos des fiches préparées, toutes regardées** (v95) : 3 070 photos sur planches de contact, 184 retirées (cochon rose chez le sanglier, sanglier d'Asie, animaux tenus en main, blessés ou peut-être morts, individus blancs, mauvaise légende, animal invisible, autre espèce devant).
- **Empreintes, 2e entraînement** (v98) : 14 845 photos en plus, surtout sanglier, renard, chien, chevreuil, blaireau, chat, putois. Quatre têtes (a5, b1, b2, b3) votent, moyenne des logarithmes, correction de fréquence 0,1, puissance 1,4 pour des pourcentages justes (`app/ia.js`, `ia/pas.json?v=2`). Examen fixe de 3 031 photos d'observateurs jamais appris (`exam.json`, `e3-i.json` dans travail/piste) : 1er 46 %, trois premiers 72 %, forme 85 %. Ancien modèle sur les mêmes : boue d'Europe 45 et 72 %, nouveau 49 et 77 %. Sanglier 58 → 70 %, blaireau 54 → 66 %, chevreuil 45 → 55 %. Cerf 28 → 18 %, à reprendre avec plus de photos. Photo de l'utilisateur : sanglier premier à 38 % (les quatre têtes le mettent premier). DINOv3 petit modèle compressé essayé : moins bon (31 % contre 41 %), écarté.

## Cap donné le 1er janvier 2027
Au-dessus de tout : fluide et ergonomique (rien n'entre si ça ralentit ou complique), et rien à payer, jamais, communauté comprise. Ordre : 1. reconnaissance excellente (photo, vidéo, son) sans perdre en fluidité ; 2. beaucoup plus d'espèces, de fiches, de sons, avec rigueur ; 3. album et herbier façon Pokédex, pas enfantin : silhouettes grises, points selon la rareté, usage des points à trouver ; 4. communauté (comptes, voir les albums des autres) quand tout le reste est excellent.
Proposé, en attente de sa réponse : points selon rareté réelle, cases par espèce (mâle, femelle, jeune, chant, empreinte, saisons), points dépensés pour préparer une « expédition ». Déjà refusés avant : bingo, mystère du soir, carte qui se révèle, mode affût, « Mes premières fois ».
- **Carnet** (v99, demandé) : plus de « Tout, jour par jour ». Une observation se retrouve par son groupe, par « Par toi » dans la fiche, par « Bilan du jour » ou par « Mes lieux ».
- **Album, validé le 1er janvier 2027** : rareté sur chaque case ; page par espèce avec cases à compléter ; points selon la rareté (photo ou son, rien pour les nids) ; moment lent où la silhouette prend ses couleurs ; points rétroactifs sur tout ce qui est déjà noté ; badges de plus en plus sérieux avec le nombre d'espèces. Usage des points : « expédition » pas convaincante, à chercher encore. Idées proposées ensuite : territoire vivant, paysage sonore, guide imprimable, cabinet de naturaliste.
- **Usage des points, validé le 1er janvier 2027** : un territoire vivant (terrain nu ; les points créent mare, haie, vieux chêne, falaise ; les espèces vraiment croisées s'y installent si le milieu leur convient ; dessiné, calme, suit l'heure et la saison) et son paysage sonore (aube, nuit, pluie, voix des espèces qui y vivent). Montrer un dessin à valider avant de construire. À faire après la reconnaissance.

**v100** (1er janvier 2027, après-midi). « Mes lieux » : un seul point par lieu sur la carte, plus jamais une espèce par point. Toucher un point affiche dessous le nom du lieu, le nombre d'observations et la liste des espèces (une ligne par espèce, « 8 fois »). Une observation va au lieu de même nom, sinon au lieu enregistré à moins de 900 m, sinon au point déjà posé à moins de 250 m. Faute « 1 observations » corrigée. Essai : `t97.py`.

**v101** (1er janvier 2027). La copie du carnet devient une page `.html` qui s'ouvre partout (téléchargements, mail, ordinateur) : jours, espèces, lieux, notes, photos, sons, vidéos, balades. Aucun programme dedans, donc lisible même là où ils sont bloqués. Les données pour l'appli sont à la fin (`<script type="application/json" id="aelivenn">`) et renvoient aux médias par `data-m` : rien n'est en double. « Remettre une copie » lit la page et les anciens `.json` / `.txt` (vérifié octet par octet, `t98.py`). Le poids est annoncé avant l'envoi, avec un avertissement au-dessus de 18 Mo.
Album : la case d'une espèce nouvelle portait la même classe CSS (`neuf`) que le bandeau « nouvelle version », d'où une bande sombre illisible en bas de l'écran. Classe renommée `arrive` : la silhouette prend ses couleurs sur place (`t99.py`).

**v102** (1er janvier 2027, demandé : « range bien tout correctement »). Catégories refaites, rangées par famille et non plus par endroit : plus de « Petits oiseaux des jardins » (la fauvette à tête noire, le rougegorge et le rougequeue y étaient séparés de leurs cousins). 120 catégories d'ici relues espèce par espèce, `outils/groupes.py`. Autres erreurs corrigées : tariers et traquets sortis des fauvettes, guêpier avec la huppe, tenthrèdes séparées des guêpes, zygènes et sésies séparées des papillons de nuit, cochenilles et psylles sorties des punaises, gerris avec les punaises d'eau, scorpions séparés des tiques, houblon sorti des arbres, gouet (arum) sorti des plantes d'eau, callitriches et pesse d'eau dedans, vesses-de-loup et clavaires sorties des champignons à chapeau, rouilles et oïdiums à part. `monde.json` et les silhouettes suivent le même rangement.

**v103** (1er janvier 2027, demandé). Le cadre « Espèce protégée » revient en haut de la fiche, juste sous le statut mondial (UICN), avant « Migrateur » et « Actif la nuit ». « En chiffres » : la colonne de droite ne touche plus le trait. Catégorie renommée « Accenteurs, pies-grièches, cincle et autres ».

**v104** (1er janvier 2027, demandé). « Tes voyages » : billets refaits façon ticket cartonné de guichet. Papier teinté (4 teintes qui alternent), bords perforés, double filet, fond guilloché, loco à vapeur ou avion à hélice (au-delà de 900 km), numéro rouge dans l'ordre des voyages, cachet à l'encre, trou de la pince. 212 × 104 px au lieu de 168 × 58. Polices TeX Gyre Schola et Heros Condensed (GUST Font License), 30 Ko en tout. Essai : `t103.py`.

## 2 janvier 2027 : grand message (liste dans DEMANDES.md)

**v105**. Menu : deuxième appui = retour. Quête du jour : la photo ou le son pris depuis la quête la valide, sans analyse (`quetePour`, `preuve` dans `app/quete.js`), points gardés dans le réglage `points`. Billets plus petits, sans nom de compagnie. Bilan : aujourd'hui et hier. Téléchargements : trait par ligne, flèche qui tourne, arrêt immédiat. « Ici » porte le nom du département et ne contient plus les espèces vues seulement à 30 km. Zones : années 2010 et après, comme les fiches (les zones gardées sont recomptées toutes seules, `an: 2010`). Photos de catégories fixes (`COUV`). Galéopithèques sortis des cétacés. Âge avant sexe sur les photos. Sons de la salamandre tachetée retirés (`MUETS`).
Traces : crottes, plumes et nids ont leurs propres têtes (`ia/indices.json`, `ia/table-indices.bin`, `outils` dans travail/piste : appr6, appr7, final6), mêlées à BioCLIP (`parQui` dans `app/piste.js`). Dans l'appli, sur des observateurs jamais appris : crottes 20 % puis 53 % du premier coup, 42 % puis 78 % dans les trois premiers (40 photos) ; plumes 53 % puis 67 %, 83 % dans les trois premiers sans changement (30 photos). Sorte de trace réapprise.
**Cause des chiffres qui ne collent pas** : listes = iNaturalist, fiches = GBIF. Passage de tout sur GBIF en cours (`travail/compte`).

**v106**. Logo 2 (chouette, sapin, renard, `outils/logo/logo2.py`, icônes `app/logo-*.png`). Zones d'Explorer et des traces : « Pyrénées-Atlantiques » seul, sans « Ici ». Album : case « En voyage » retirée. Nids : résultat mesuré 80/90 %. Mois à deux intensités et galeries locales prêts dans le code, données à venir (`pose.py`, `gal_pose.py`).

**v107**. Copie de secours : elle oubliait les points, les leçons faites, la quête en cours, les écoutes de l'aube (`aube:`), le flou, la zone et l'échelle des traces. Toute nouvelle clé durable de `reglages` doit entrer dans `CLES` ou `AVEC` de `app/garde.js`. Essai aller-retour : `t107.py`.

**v108**. Logo plus petit dans son carré (`compose(.54)` pour l'icône ronde ou arrondie, `.8` ailleurs).

**v109**. Explorer : « Pyrénées- / Atlantiques » sur deux lignes ; la croix du champ de recherche ne prend plus de place quand il est vide. **Largeur réelle de son téléphone : 365 px** (et non 400 ou 412) : tous les essais se font à 365 × 795.

**v110**. Logo entre les deux (`.62` et `.9`).

**v111**, étape 1 « Pyrénées-Atlantiques » (chiffres et mois). Une seule règle de comptage partout (`JUSTES` dans moteur.js) : GBIF, depuis 2010, lieu sans anomalie. Ici, sans répétition (même jour, même lieu à 100 m, même base) pour toutes les espèces. Listes et fiches lisent le même chiffre dans `catalogue.json` (date : `jour`), le réseau ne le remplace plus. Clés GBIF : `cles-gbif.json` (877 noms que GBIF ne reconnaît pas ; avant, la fiche comptait parfois toute la famille) et `cles-reunies.json` (espèces que GBIF compte ensemble, dit sur la fiche). Chaîne : `outils/compte/` (mois, ordres, cles, juste, syn, table, chauves, seuls, pose, gal_pose), puis groupes, silhouettes, `refait-gbif.mjs`, **`controle.py`** (obligatoire avant chaque sortie). Album : espèces notées au moins 3 fois ici. Galeries `donnees/galeries/` : 9 photos libres au plus par espèce, triées. Oiseaux de cage écartés. Comptes du monde en pause.

**v112**, étapes 3, 4 et début de la 5 (Pyrénées-Atlantiques). Sons : les 5 250 enregistrements de l'appli écoutés par l'ordinateur (`outils/compte/voix.py`), 14 retirés pour une voix possible ; cigales ajoutées. Portraits : `app/portrait.js`, même modèle pour tous les vertébrés, « inconnu » écrit, sevrage et domaine vital en mode scientifique seulement, pas de mesure répétée dans la description, confusions plausibles seulement. Mesures retrouvées pour 58 espèces qui ont changé de nom, et `outils/mesures-plus.json` (pages citées). « Je l'ai entendu » seulement pour ceux qu'on entend. « La vie dans l'eau » : rivières, lacs, mer (`EAUX` dans `app/eau.js`). Photo des myxomycètes choisie par l'utilisateur. Essais : `t112`, `t113`, `t114` (pages et fiches au hasard, à 365 px).

**v113**, étapes 2 et 5 (Pyrénées-Atlantiques). **645 espèces** notées ici et absentes de l'appli ajoutées (`outils/compte/manque.py`, `ajoute.py`, `integre.py`). Espèces que GBIF range sous deux numéros additionnées (`autres.json` ; `cleGbif` peut rendre une liste, `requete`). **Outil photo** : il ne connaissait que 5 800 des 9 440 espèces d'ici (ni troglodyte, ni noctule commune). Tables refaites (`outils/tables.py`, empreintes TreeOfLife retrouvées par ancien nom) : 9 380 connues. Mesure sur 574 photos jamais vues, mêmes réglages que l'appli : précis 78 puis **88 %** du premier coup, 89 puis **95 %** dans les trois premières ; rapide inchangé (63 et 78 %). `controle.py` refuse une espèce d'ici inconnue de l'outil, sauf `outils/ia-inconnues.json` (58). À relancer à chaque ajout d'espèce. Photos : 84 000 dans les galeries, triées (animaux morts, tenus en main). Carte des lieux : points précis et approximatifs. Galles expliquées (`galle` dans portrait.js). Étiquette larve, nymphe ou œuf seulement si l'observation n'a qu'une photo. Accueil : la photo laisse toujours voir les deux boutons (`cale`).
