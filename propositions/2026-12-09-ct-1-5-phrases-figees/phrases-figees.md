# Les phrases sous le verdict, figées pour le test hors cible (`CT-1.5`)

09/12/2026. Relevé fait dans la version de test (52 écrans de verdict) ; choix de la porteuse du même jour (« ok » aux points A2, B2 et C2 ; sa phrase pour le verdict à actualiser, fil a5b20715). Décisions 319 à 322. Les phrases sont recopiées mot pour mot des planches.

**Mis à jour le 09/12 au soir** (décisions 328 et 329) : la ligne allaitement du lait corps reprend la phrase A2a-2 au niveau 2 (phrase 2 bis) ; la phrase du niveau 1 du volet « i » est retirée (§3).

## 1. Dans les onze parcours du test

| # | Phrase | Où | Statut |
| --- | --- | --- | --- |
| 1 | « Les ingrédients de ce produit sont sans effet nocif connu pour la grossesse. » | niveau 1, grossesse (parcours 11) | validée le 20/11 (G1a) |
| 2 | « Ce produit contient du parfum, dont la composition exacte n'est pas déclarée. De plus, ce type de produit augmente l'exposition aux ingrédients. » | lait corps, niveau 2, grossesse (parcours 2, 9, 11) | validée le 08/12 (308) ; sur la ligne allaitement jusqu'au 09/12 au soir |
| 2 bis | « Au moins un ingrédient de ce produit est peu étudié pour l'allaitement. De plus, ce type de produit augmente l'exposition aux ingrédients. » | lait corps, niveau 2, allaitement (parcours 3) | validée le 20/11 (A2a-2) ; revenue le 09/12 au soir (328), pour tester une autre phrase du niveau 2 |
| 3 | « Au moins un ingrédient de ce produit est signalé par précaution. De plus, ce type de produit en accentue les effets. » | niveau 3, grossesse et allaitement (parcours 11) | G3a, A3a ; fin réécrite le 09/12 (320) |
| 4 | « Un ingrédient de ce produit est officiellement déconseillé pendant la grossesse. » | niveau 4 (parcours 11) ; le libellé « Composition incompatible » reste provisoire | validée (G4b) |
| 5 | « Au moins un ingrédient de ce produit appelle l'attention. Cependant, ce produit se rince, ce qui en atténue les effets. » | gel douche, niveau 1, grossesse et allaitement (parcours 5) | G1b, A1b ; fin réécrite le 09/12 (320) |
| 6 | « Un ingrédient de ce produit est signalé par précaution si un bébé l'avale en tétant. » | baume, allaitement, niveau 2 (parcours 4) | validée (A2d) |
| 7 | « L'incidence de cet ingrédient sur le verdict reste limitée, car ce produit se rince. » | mention dans la liste des ingrédients du gel douche (parcours 5) | 313 |
| 8 | « Ce verdict n'a pas été mis à jour par le téléphone depuis trop longtemps pour être affiché. La mise à jour demande une connexion internet. » | verdict à actualiser, sans connexion (parcours 8) | phrase de la porteuse, 09/12 (319) |

## 2. Hors des parcours

- Niveau 1, allaitement, le baume vert (A1c, `EA-Verdict-Baume-Vert`) et le lait corps (A1a, `EA-Verdict-Gel-Source`) : « Les ingrédients de ce produit sont sans effet nocif connu pour l'allaitement. » (Le relevé du matin disait « le gel douche » pour le second : c'était une erreur.)
- Spray, allaitement, niveau 2 : « Pour ce type de produit, un ingrédient est signalé par précaution. » (A2c ; ordre des mots changé le 09/12, 321).
- Liste des ingrédients d'un verdict à actualiser : « Ce verdict n'a pas été mis à jour par le téléphone depuis trop longtemps : les ingrédients sont listés sans évaluation. » (Proposition de Claude, 09/12, accordée à la phrase 8 ; l'ancienne disait « jusqu'à leur mise à jour »).
- Restent provisoires : les trois raisons du verdict incomplet ; la raison propre à la zone de tétée (« [… à rédiger (G5.1)] ») ; l'huile essentielle pure. Aucun parcours n'y mène.

## 3. Autour du verdict : le volet « i »

- Niveaux 2 à 4 : le texte propre au niveau reste à écrire avec la toxicologue (crochets, décision 314). **Dans la version de test seulement, la ligne est masquée** (322, `outils/construire-version-test.py`) ; le canevas la garde.
- Niveau 1 : la phrase « Une absence de signal ne prouve pas que les ingrédients sont sans effet. » est **retirée** (porteuse, 09/12 au soir : « supprimer cette phrase elle est trop ambigue », décision 329), dans le canevas comme dans la version de test ; le volet du niveau 1 n'a plus de texte propre au niveau. Contrainte, si un texte revient : ce volet paraît pour tout verdict de niveau 1, y compris le gel douche, dont la phrase dit qu'un ingrédient « appelle l'attention » ; une phrase qui dirait « aucun effet nocif n'est connu » y serait fausse.

## 4. Ce qui reste ouvert

- La phrase du niveau 2 quand un autre ingrédient noté 1 accompagne le parfum (309). Depuis le 09/12 au soir, la ligne allaitement du lait corps montre ce cas (le parfum et l'exemple d'ingrédient déterminant), avec A2a-2 : c'est le choix du test (328), pas une règle ; la règle quand deux causes donnent le même niveau reste ouverte (CT-1.2 v2, §5).
- La relecture de la toxicologue (`D-105`, `T-604`) : toutes ces phrases restent provisoires pour l'application ; elles sont figées pour le test.

## 5. Limites

- Le relevé suit les liens visibles depuis les écrans du test ; il ne suit pas ceux qui n'apparaissent qu'après un toucher. Des écrans hors parcours ont pu lui échapper.
- Les réécritures de 320 et 321 changent les mots de phrases validées le 20/11, sans en changer le sens. Les étiquettes du canevas disent toujours « Phrase validée (CT-1.2, …) ».
