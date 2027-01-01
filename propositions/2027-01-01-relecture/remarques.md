# Relecture du prototype : les remarques

Ouvert le 01/01/2027. La porteuse relit tout le prototype, écran par écran. Chaque remarque entre ici tout de suite, dans ses mots. Rien n'est modifié dans les planches ni sur le canevas depuis cette branche (`claude/relecture-prototype`) : les corrections validées partent à la session principale.

**Statuts** : à montrer · montré · validé · transmis · intégré · écarté.

## Version relue

| Vérifié le 01/01 | État |
| --- | --- |
| Canevas | version `1798812098-f787` ; 238 planches, 237 écrans au plan |
| Dernier lot de PR-3.14 | intégré (commit `dc9f4c9`) : **version complète, prête à relire** |
| Comparaison des fichiers du canevas au dépôt | faite par la session principale : 276 fichiers identiques |

**Défauts déjà connus** : une douzaine d'écrans coupés en texte à 200 % (par exemple `E4-Photo-CameraRefusee`, `E3-Scan-Demande`, `E7-Verdict`, `E5-Echelle-*`), prévus avec le lot du style.

## Remarques

| N° | Date | Écran (planche) | Remarque, dans ses mots | Proposition | Statut |
| --- | --- | --- | --- | --- | --- |
| 1 | 01/01 | « Ingrédients et panneau » (`E1-Ingredients`), encadré sous la liste ; le même encadré est sur 18 écrans d'ingrédients. Commentaire du canevas, fil `c5b5cbf3` | « pas ici, en méthode ou dans un renvoi lien discret. je ne veux en aucun cas alourdir l'écran. » | Retirer l'encadré des 18 écrans ; ses deux phrases (CT34-P1, CT34-P2), mot pour mot, dans « À propos et méthode » (`E6-Methode`). À montrer en deux versions : A, rien sous la liste ; B, un lien discret vers la méthode. **Choix : B, le lien discret** (« b », 01/01, même fil) ; le texte et la place du lien restent à montrer en capture. Revient sur CT34-D2 (limites dans l'écran « Ingrédients », lot 4 du 24/12) : à signaler à l'avocat. La troisième limite (CT34-P3) est déjà passée en méthode le 29/12. | à montrer |
| 2 | 01/01 | « Verdict grossesse » (`E1-Verdict`), le libellé du niveau. « Composition à signal modéré » se retrouve dans 88 planches ; les trois autres niveaux restent à compter. Commentaire du canevas, fil `6f06d0ca` | « les 4 libellés à retravailler » | Deux ou trois jeux de quatre libellés, à montrer en captures sur les quatre niveaux. Les mêmes libellés servent aux deux lignes, grossesse et allaitement. Contraintes : ils parlent de la composition, sans verbe d'action ni consigne (`T-402`, `D-24`) ; le niveau 1 ne promet rien ; tenir sur une ligne avec le « i ». Revient sur `D-103` (28/09) : à tracer au registre ; relecture par la toxicologue et la juriste. La porteuse est d’accord pour voir ces jeux en captures après sa lecture (« ok », 01/01, même fil) ; aucun libellé n’est encore choisi. Avant de proposer : relire l'analyse des tests (`PR-2.5`) et la séance des textes. | à montrer |
| 3 | 01/01 | « Verdict grossesse » (`E1-Verdict`), le volet ouvert par le « i » ; même volet sur 74 planches. Commentaire du canevas, fil `5e8cd004` | « à quoi sert le bouton info ? par ce que ce n'est pas clair. » | Constat : le titre du volet répète le libellé du niveau au lieu de dire ce qu'on va y lire. Deux versions à montrer : A, garder le « i », avec un titre qui dit son sujet (« Pourquoi ce niveau dépend du produit », PROPOSITION) ; B, retirer le « i » et mettre ce texte dans la méthode. Conseil : B, à peser avec l'ouverture automatique du volet au premier niveau 3 ou 4 et la bulle « Touchez « i » pour comprendre ce niveau. » (`E1-Aide-Info`), qui tomberaient ou changeraient. **La porteuse veut voir la version A d’abord** (« montre moi la proposition 1 d’abord », 01/01, même fil) : capture `remarque-3-proposition-1.png`. Au niveau 4, ce titre serait faux (un ingrédient noté 4 donne 4 dans tous les produits) : autre titre, « D’où vient ce niveau » (PROPOSITION). Limite : le « i » lui-même ne dit toujours pas, avant qu’on le touche, ce qu’il ouvre. Revient sur le « i » retenu le 17/10 et sur son texte du 29/12 (« parfait »). Se traite avec la remarque 2. | montré (version A) |
| 4 | 01/01 | « Prise en main · deuxième verdict : l'échelle » (`E1-Aide-Echelle`), bouton « Compris ». Commentaire du canevas, fil `4686883d` | « on laisse l'acran sous un filigrane gris ? quel est l'enchainement avec la prise en main du bouton info ? » | Constat : l'écran derrière la bulle de l'échelle reste en couleurs ; seule la bulle du « i » le met en gris (décision 338), et la question des quatre autres bulles était restée sans réponse. Proposition : le même gris derrière les cinq bulles ; pour l'échelle, garder l'échelle en couleurs, puisque la bulle parle d'elle. Enchaînement actuel : bulle du « i » au premier verdict, bulle de l'échelle au deuxième (décisions 193 et 277), depuis `E1-Produit` seulement. Vu au rendu (390 × 844) : la bulle cache presque toute l’échelle qu’elle explique ; à déplacer. **Accord de principe** (« ok », 01/01, même fil) : gris derrière toutes les bulles, échelle en couleurs, bulle déplacée ; à montrer en captures. Le retrait du « i » reste à trancher (remarque 3). Dépend de la remarque 3 : si le « i » est retiré, sa bulle part et celle de l'échelle passe au premier verdict. | à montrer |
| 5 | 01/01 | « Rechercher · aucun résultat » (`E2-Recherche-Aucun`) ; le même état existe dans 8 planches du gabarit. Commentaire du canevas, fil `5f185199` | « je ne trouev pas l'écran joli. utilise les skills de design que t'as afin d'améliorer cet écran » | Constat : la figue sépare deux textes de même poids, le second déborde à droite (largeur forcée à 368 px), le bas est vide. Deux versions, mêmes textes mot pour mot, par `remarque-5-generer.py` : A, le texte d'abord, en titre, puis la figue beige de l'écran de départ, sortie du bord droit ; B, la figue dans un rond, puis une carte qui ouvre le scanner. Conseil : A. Revient sur la place de la figue au milieu (décision 239, 02/11). Pas encore essayés : petit téléphone, texte à 200 %, réglage « sans connexion ». | montré |

## Choix déjà ouverts, à présenter un par un après la lecture

| N° | Sujet | État au 01/01 | Où |
| --- | --- | --- | --- |
| O1 | Place du lien « En savoir plus sur vos données et vos droits » sur le signalement | captures à refaire avec le nouveau bas des formulaires | `propositions/2026-12-29-petites-corrections/` |
| O2 | 15 et 112 en boutons dans « Réaction à un produit » | capture faite le 29/12 ; à accorder au dessin des numéros validé le 01/01 | même dossier |
| O3 | Fin de phrase pour une teinte de palette ; raison pour la coloration, qui se rince | `E3-Verdict-PaletteListe` et `E3-Allaitement-PaletteListe` ; question posée par la session principale le 01/01, lui transmettre la réponse si elle arrive ici ; la raison de la coloration se voit avec la toxicologue | même dossier |
| O4 | Accroche de l'ouverture | pas de texte choisi (séance des textes, dernier état du 29/12) ; celle des planches reste | branche `claude/seance-textes` |
| O5 | « Qui évalue » | `D-83` maintenue ; rien d'écrit : il manque la part des notes relue avant la sortie, pas encore décidée | même branche |
| O6 | Style argile, A ou B | rouvert le 28/12 | `propositions/2026-12-28-style-argile-premier-lot/`, `prototype/A-FAIRE.md` |
