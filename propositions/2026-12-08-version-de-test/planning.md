# Version de test : le planning de la soirée du 08/12

Ficolia · prototype · tâche 2.8 de `prototype/A-FAIRE.md`. Demande de la porteuse, 08/12, mot pour mot : « programme de cette soirée : finir la version test ! planning minutieux afin de ne rien laisser au hasard. on fonctionne étape par étape, tout est poussé pour ne rien perdre. »

Forme choisie le 02/11 (décision 245) : un lien hors de claude.ai, qui ouvre le prototype comme une application téléchargée ; navigation libre ; un menu des parcours visible des testeurs ; les commentaires par un formulaire Google, remplacé le 08/12 par Tally (décision 311). Plan du test entier : `propositions/2026-12-03-test-hors-cible/plan.md`.

Chaque étape se termine par un enregistrement poussé sur la branche `claude/magical-mendel-cwpmji` ; la case est cochée ici au même moment.

## Les étapes

| # | Étape | Qui | Ce qui prouve qu'elle est finie | État |
| --- | --- | --- | --- | --- |
| 0 | Les mots courants (décision 307) dans le dépôt | Claude | rendus avant et après comparés ; poussé | fait (`17cb076`) |
| 1 | **Le parfum** (décision 308) : ton amorce du niveau 2 sous le verdict du lait corps, en grossesse et en allaitement, avec son étiquette de statut | Claude | rendus avant et après ; seules les images du lait corps au niveau 2 changent ; poussé || fait (21 images du lait corps niveau 2 changent ; 2 écarts d'instabilité du rendu, prouvés par un second rendu) |
| 2 | **Le script de construction** `outils/construire-version-test.py` : il copie les planches de l'application dans `docs/`, les règle pour le test, ajoute la barre « Parcours du test » et « Commenter cet écran », et écrit la page d'accueil du test | Claude | `docs/` construit ; poussé | fait : 180 planches sur 212 (fondations, traces « CADUC », variantes hors parcours laissées de côté ; aucun lien n'y mène) ; 176 à hauteur adaptée au téléphone, 4 à hauteur fixe (ouverture, accueil) ; réglages de test sur 161 planches |
| 3 | **La vérification automatique**, dans un navigateur, gardée dans le dépôt pour chaque reconstruction : chaque écran s'ouvre sans erreur ; chaque lien mène à un écran qui existe ; les étiquettes de statut sont masquées ; la barre est là ; l'écran tient sur un iPhone et sur un petit Android | Claude | rapport sans erreur ; poussé | fait : `outils/verifier-version-test.mjs` ; 180 planches × 2 téléphones (iPhone 390 × 664, Android 360 × 640), 0 erreur ; 68 « à voir », tous des volets, bulles ou alertes ouverts exprès par-dessus l'écran. Deux défauts trouvés et corrigés : « Texte provisoire » restait affiché sous « Aucun résultat » de la recherche, quel que soit le réglage des statuts (10 planches, corrigées dans les sources) ; sur iPhone, l'ouverture coupait le haut de la grande figue de la révélation (corrigé : la page part du haut et descend avec la caméra) |
| 4 | **Les dix parcours joués** de bout en bout, en cliquant comme une testeuse ; captures | Claude | une planche de captures par parcours, envoyée ; poussé | fait : `outils/jouer-parcours-test.mjs` ; les dix parcours joués de bout en bout sur iPhone (390 × 664), 0 incident ; captures dans `propositions/2026-12-08-version-de-test/parcours/`. Deux défauts trouvés et corrigés : « Retour » depuis les conditions relançait toute l'ouverture au lieu de revenir au 2/2 (planche `E1-Ouverture-Arbre`, décision 288) ; la bulle « Touchez ce rond pour lire la fiche » revenait au retour de la fiche (version de test seulement : elle ne revient plus) |
| 5 | **Tes choix sur les captures** (R6) : les parcours, la page d'accueil du test, les textes entre crochets | toi | ta réponse | répondu le 08/12 : Tally (311) ; parcours 11 « Les quatre niveaux » et parcours 9 depuis l'alerte (312) ; CT-1.4 dans ce test (313, fait) ; crochets visibles, sans avertissement (314, fait) |
| 6 | **Le formulaire Tally** (décision 311) : je te donne les questions ; tu le crées, puis tu m'envoies son lien de partage (champ caché « ecran ») | Claude, puis toi | le lien reçu | **fait le 08/12** : questions et réglages dans `formulaire.md` (réécrit pour Tally) ; lien reçu, `https://tally.so/r/4a8E9o`. Le nom du champ caché (« ecran ») se confirme par ton essai `?ecran=essai` (`formulaire.md`, §4) |
| 7 | **Le formulaire relié**, version reconstruite et revérifiée | Claude | vérification de l'étape 3 sans erreur ; poussé | **fait le 08/12**, avec la décision 316 : lien vérifié dans un navigateur sur cinq écrans ; vérification complète 0 erreur (68 « à voir », les mêmes) ; onze parcours rejoués, 0 incident |
| 8 | **GitHub Pages** : réglages du dépôt › Pages › « Deploy from a branch » › branche `claude/magical-mendel-cwpmji`, dossier `/docs` › Save | toi | l'adresse donnée par GitHub | **fait le 08/12** : `https://niinaa1299.github.io/Ficolia_animation/`. Le dépôt reste public pendant les tests et passe en privé après (décision 315). Contrôlé en ligne : construit depuis `9186269` ; les 233 fichiers servis identiques, à l'octet près, à ceux de `docs/` ; vérification complète en ligne, 0 erreur (les mêmes 68 « à voir ») ; onze parcours en ligne, 0 incident, 51 captures sur 54 identiques au contrôle local (les trois autres : l'animation de l'ouverture, prise à un autre instant) |
| 9 | **L'essai sur ton téléphone** : ouvrir l'adresse, jouer un parcours, envoyer un commentaire d'essai | toi | le commentaire d'essai reçu dans les réponses du formulaire | **à toi**. Avant : compléter la description du formulaire (la phrase sur la santé y manque ; `formulaire.md`, §4). **Premier essai sur iPhone 13, le 08/12** : écran incomplet sous les barres de Safari, d'où le plein écran (317, poussé en `39b7d74`, site contrôlé en ligne : 235 fichiers identiques à `docs/`) ; l'animation bloquée par le mode économie d'énergie (318). À refaire : ajouter le site à l'écran d'accueil, l'ouvrir depuis l'icône « Ficolia test », jouer un parcours, envoyer un commentaire d'essai |
| 10 | **Le canevas** (R2) : publier les décisions 307 et 308, les corrections des étapes 3 et 4, et la décision 313 (17 planches), après le contrôle R3 | Claude | empreintes en ligne identiques au dépôt | **fait le 08/12, version 153** (`1796765720-4931`) : 101 planches (dont 30 par leur copie préparée, à ressources) ; avant : canevas toujours en 152, ses 250 fichiers identiques au dépôt d'avant la soirée (aucune retouche) ; après : les 250 empreintes en ligne sont celles du dépôt, moteur inchangé. **Puis version 154** (`1796769212-9363`) : les 17 planches de la décision 316, mêmes contrôles avant et après |
| 11 | **Les traces** : journal, `A-FAIRE.md`, note de reprise (décisions), plan du 03/12 | Claude | poussé | |

Les étapes 1 à 4 ne demandent rien à la porteuse ; elle peut répondre aux questions ci-dessous pendant ce temps. L'étape 10 peut se faire pendant les étapes 6, 8 et 9.

## Après la version de test : CT-1 et CT-2, avant les tests si possible

Sa consigne, 08/12, mot pour mot : « idéalement ct 1 et ct 2 (cf. taches du planning) doivent être faites mais toujours priorité à la version test hors cible ». La version de test se reconstruit d'une commande depuis les planches : ce qui entre ensuite dans les planches (dépôt, puis canevas) y passe en quelques minutes, vérification comprise.

| Tâche du planning | Ce qu'il reste | Qui | Quand (proposé) |
| --- | --- | --- | --- |
| CT-1.3, le parfum | fait le 08/12 (décision 308), étape 1 ci-dessus | Claude | 08/12 |
| CT-1.4, « ce que ça change » (`T-528`) | fait le 08/12 (décision 313) : dans ce test, sur les deux lignes ; spécification et points ouverts : `propositions/2026-12-08-ct-1-4-ce-que-ca-change/specification.md` | Claude | 08/12 |
| CT-1.5, relire et figer | relire les phrases des deux lignes, sur la version de test | toi (2 h) | 09/12 |
| CT-1.7, reporter | reporter ce que le figement change ; reconstruire la version de test | Claude | 09-10/12 |
| CT-2.1 et CT-2.2, le bloc G | rédiger, en « Proposition », les fiches « Toilette des seins » et « Crevasses » (que les parcours 4 et 5 ouvrent), la condition parfum, le « signal poitrine » ; vérifier chaque source (Afssaps 2011, EMA, ANAES 2002, Cochrane 2014) | Claude (4 h) | 09-10/12 |
| CT-2.4, relire et valider | relire les textes du bloc G | toi | 10/12 |
| CT-2.3, resourcer les faits allaitement (`T-581`) | rien ne s'en voit à l'écran : après les tests | Claude (3 h) | après le 13/12 |

Limite : les textes du bloc G sont des textes de santé ; la planche les attribue à la toxicologue et à toi. Ceux que Claude rédigera pour le test resteront marqués « Proposition », avec leurs sources, jusqu'à la toxicologue.

## Ce qu'il te faut trancher ce soir

1. **Les parcours du menu.** Les dix provisoires du 02/11 (`propositions/2026-11-02-version-de-test/proposition.md`) :
   1. Le premier lancement : ouverture, accueil, conditions, demande de caméra.
   2. Scanner un produit évalué (le lait corps) : écran produit, verdict grossesse, ingrédients.
   3. La ligne allaitement du même produit : verdict, cases « À savoir », explications.
   4. Un soin des mamelons : le renvoi « Crevasses ».
   5. Un gel douche : le lien vers « Toilette des seins ».
   6. Une recherche par nom, puis une recherche sans résultat.
   7. Un produit inconnu : la figue, puis la contribution photo.
   8. Sans connexion : un verdict gardé, puis un verdict à actualiser.
   9. Un produit réévalué, depuis l'historique.
   10. Signaler une erreur.

   **Tranché le 08/12** (312) : un parcours 11, « Les quatre niveaux » (un lien par niveau) ; le 9 part de l'alerte d'ouverture. Fait : les onze parcours joués de bout en bout, 0 incident ; le 5 passe désormais par la mention « ce que ça change » (313) ; captures 5, 9 et 11 refaites dans `parcours/`.
2. **Les textes entre crochets** (« [Texte à rédiger…] ») : les laisser visibles et prévenir les testeurs sur la page d'accueil du test (proposé), ou autre chose. **Tranché le 08/12** (314) : visibles, sans avertissement.
3. **« Ce que ça change »** (`CT-1.4`) : hors de ce test (proposé ; le registre, `T-540`, le destine au test avec la cible). **Tranché le 08/12** (313) : dans ce test, sur les deux lignes, avec une nouvelle fin de phrase.

## Ce qu'il faut savoir avant de mettre en ligne

- **Le dépôt est public**, et le reste pendant les tests (décision 315) ; il passe en privé après, et le site s'arrête alors (offre gratuite de GitHub). `docs/` y sera visible comme le reste du prototype, qui l'est déjà. L'adresse GitHub Pages est publique pour qui la connaît, et devinable (`https://<compte>.github.io/Ficolia_animation/`). Les pages demandent aux moteurs de recherche de ne pas les indexer, sans garantie.
- **Les commentaires passent par Tally** (décision 311 ; d'abord prévu sur Google) : à dire aux testeurs, et ne rien leur demander sur leur santé (la page d'accueil du test dit les deux).
- **Ce n'est pas l'application** : chaque écran garde son propre état, comme sur le canevas ; un vrai scan est impossible ; le menu choisit le produit « scanné ».
- **Le réseau** : Babel (si le moteur en a besoin), les polices et les vidéos de l'ouverture se chargent par Internet ; le premier chargement sera plus lent sur un réseau mobile.
- **Le plein écran** (décision 317) : sur téléphone, la version de test s'ajoute à l'écran d'accueil et s'ouvre sans les barres du navigateur ; la page d'accueil du test dit comment. Non essayé sur un vrai téléphone par Claude (émulation seulement). Sans bouton « Précédent » du navigateur dans ce mode : on revient par « Retour » ou « Parcours du test ». Avant chaque séance, mode économie d'énergie désactivé (318).
- **Pages sur une branche de travail** : chaque poussée sur la branche met le site à jour en une à deux minutes. Pendant les tests, ne rien pousser qui touche `docs/` sans ton accord.
