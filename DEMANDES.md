# Décisions du 2 janvier, 9 h 25

Le furet reste (changer sa photo). Pas d'améliorateur de photo. Le code reste public. Logo 2 (chouette, sapin, renard), resserré. Tout le reste est validé. Chaque mise en ligne passe d'abord par `outils/controle.py` ; dire ce qui a été vérifié et ce qui ne l'a pas été.

# Demandes du 2 janvier 2027 (grand message), dans l'ordre de travail

Cocher quand c'est en ligne et vérifié.

## 1. Chiffres, mois, photos, erreurs
- [ ] Listes et fiches : même source (GBIF), même règle (depuis 2010), ici, en France, par zone
- [ ] « Ici » devient le nom du département ; les voisins à moins de 30 km à part
- [ ] Photos : galerie rangée dans l'appli pour toutes les espèces, jamais bloquée à une photo ; nouvel essai si une base ne répond pas
- [ ] Fiches du monde : mêmes blocs que celles de France, carte des 12 mois
- [ ] Étiquettes de photos : l'âge avant le sexe (hulotte jeune notée « mâle »)
- [ ] Sons : chercher les voix humaines partout ; salamandre tachetée retirée
- [ ] Galéopithèques hors des baleines ; furet : photo à changer ; photo du cèdre de l'Himalaya
- [ ] Modèle commun de portrait (taille, poids, gestation, confusions) ; sevrage en mode scientifique ; plus de doublon de caractéristiques
- [ ] Espèce absente de France : le dire clairement, avec son aire
- [ ] Photos de catégories fixes ; rivières, lacs, étangs, océans dans la vie aquatique ; galles expliquées
- [ ] Plantes et arbres : points précis et points flous distingués
- [ ] Contrôle avec TAXREF / INPN

## 2. Réparations rapides
- [ ] Menu : deuxième appui ferme et revient ; texte plus petit
- [ ] Quête du jour : la photo valide, sans analyse ; points
- [ ] Billets plus petits, sans « Chemins de traverse »
- [ ] Bilan : aujourd'hui et la veille seulement
- [ ] Téléchargements : trait de progression, flèche qui tourne, Arrêter qui marche
- [ ] La photo de l'utilisateur ne remplace jamais celle de la fiche
- [ ] « Tes derniers endroits » : espaces réguliers

## 3. Identification en 3 étapes
- [ ] Recadrer à la main (photo, vidéo, galerie ou direct)
- [ ] Réponse : petite photo de l'utilisateur à côté d'exemples de l'espèce ; valider
- [ ] Carnet seulement après validation ; sauvage ou en captivité obligatoire
- [ ] Plusieurs êtres : un à la fois, avec son cadre
- [ ] Pas de nouvelle analyse au retour d'une fiche
- [ ] Demander une vue précise (feuille…) seulement avec de gros soupçons
- [ ] Signes visibles de mauvaise santé des plantes et champignons

## 4. Puissance des outils
- [ ] Crottes, plumes, nids, sorte de trace (prêt, à mettre en ligne) ; cerf, loutre, lièvre
- [ ] Photos ; sons ; pluie et vent par force et par surface ; oiseau faible derrière la pluie ; tout sans réseau

## 5. Écran principal
- [ ] Zone choisie, trois espèces par date récente ; symbole de journal ; crédits du carrousel en français
- [ ] Site d'observation : ville, rayon, catégorie, points exacts
- [ ] météo du jour heure par heure ; envoyer sa position ; webcams (liens) ; « Qui croiser »

## 6. Espèces et Explorer
- [ ] Mammifères, oiseaux, reptiles, amphibiens de tout le territoire, puis le reste, puis le monde
- [ ] Moins de catégories d'oiseaux ; filtres chanteurs et migrateurs ; une seule taille de titres
- [ ] Observations en France : carte de points cliquables ; appui long pour choisir la photo n° 1
- [ ] Nomenclature : article et bloc par fiche ; une fiche par trace (essai avec les empreintes)

## 7. Jeu
- [ ] Points, album par territoire, médailles à nous avec dos et détails cachés (dessin validé avant), « Le Médaillier »

## 8. Apprendre
- [ ] Points, rangement, « Comment identifier une espèce », série « Pourquoi ? »

## 9. Servir la nature
- [ ] Envoi vers l'INPN ou GBIF, enquêtes avec preuves, mail journalier, pages pratiques d'associations, articles

## 10. Version jeunes

## Règle du 2 janvier, 09:28 : « vérifie tout »
Quand l'utilisateur le demande, protocole complet sur toutes les espèces : chiffres (liste = fiche, ici, France, zones) ; mois (liste = graphique = carte du monde, 12 mois présents) ; photos (nombre, bonne espèce, cadrage, aucun animal mort, âge et sexe) ; sons (lisibles, pas de voix, pas d'oiseau par-dessus) ; infos (taille, poids, gestation, mode de vie, confusions, manques listés) ; rangement (catégories, comparaison INPN) ; pages et boutons. Puis contrôle à l'œil des cas douteux et des espèces les plus vues. Bilan : bon, corrigé, reste, non vérifiable. Outil : `outils/controle.py` (à construire).

## Ordre revu le 2 janvier, 10:17
Tout faire d'abord pour les **Pyrénées-Atlantiques** (toutes les modifications), il regarde et valide, **puis** la France, **puis** le monde. Comptes du monde en pause (`travail/compte/mondial.py`, reprend où il s'est arrêté).
