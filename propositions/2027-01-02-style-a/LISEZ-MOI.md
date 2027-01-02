# Le style A, appliqué aux écrans (02/01/2027)

« Commencer le style A », puis, sur les captures : « Appliquer le style A » (porteuse, 02/01/2027, session principale). Choix du style : « a » (28/12), rouvert, puis « Style A » (01/01, 23 h 32 UTC, session de relecture). Définition de départ : `../2026-12-28-style-argile-premier-lot/LISEZ-MOI.md`.

## Ce qui est fait

| Élément | Avant | Maintenant |
| --- | --- | --- |
| Fond des écrans, des volets et des panneaux | blanc | crème `#FAF8F4` |
| Cartes, rangées, champs, barre d'onglets, bouton rond | crème | blanc, trait `#E7E1DA` |
| Carte du verdict | filet, arrondi 24 | relief léger, sans filet, arrondi 28 |
| Évaluation incomplète, écrans sans évaluation | crème | blanc, à plat, contour `#9A8C96`, arrondi 28 |
| Carte du produit | photo sur crème, nom sur blanc | une seule surface blanche |
| Champs et boutons bordés | contour `#6E5A6B` | contour `#9A8C96` (3,2:1 sur blanc, 3,0:1 sur crème) |
| Petites images de produit | crème, bordées | `#F5F1EB`, sans bord |
| Zones à toucher | 44 px | 48 px |
| Texte doublé (200 %) | photo minuscule, sept écrans coupés | la photo laisse la place au texte ; plus rien de coupé |

**Étendue** : les 195 écrans actifs, et la planche « Fondations ». « Après le lancement » et « Ecrans caducs » n'ont pas changé (porteuse, 01/01 : « ne sont pas à traiter maintenant »). Ces écrans gardent donc l'ancien style.

**Exceptions**
- Les écrans où la figue s'anime gardent un fond blanc : ses images sont sur du blanc. Dans une planche à plusieurs états, le fond change avec l'état (`fondEcran`).
- L'accueil et l'ouverture : seulement le bouton de retour, et les deux liens des conditions à 48 px. Leur texte remonte de 8 px au plus.
- Le scanner garde son fond sombre.

## Corrigé au passage

- **Le retour mal annoncé** : après un écran sans verdict, le lecteur d'écran disait « Retour au verdict ». Il dit « Retour ».
- **Une copie oubliée** : `E5-Info-Volet-N1` montrait encore l'échelle en barres et le « i » en bas à droite. Oubli du contrôle de cohérence du même jour.
- **Les fondations** : deux phrases de l'étape 0 et deux exemples périmés.

## Outils, dans l'ordre

1. `appliquer.py <sources>` : lit chaque planche comme un arbre (`arbre.py`) et change les styles par type d'élément.
2. `completer.py <sources>` : le retour, la copie oubliée, le bouton des recommandations à 200 %, le défilement.
3. `fondations.py <E0-Fondations.dc.html>`.

`relief.js` et les trois captures : l'essai montré avant l'accord.

## Vérifié

- 195 écrans rendus avant et après : aucune erreur nouvelle (le message du navigateur sur l’arc, au premier instant, existait déjà), aucun texte perdu. Rien ne bouge de plus de 4 px, sauf l'accueil (8 px).
- Contrôle final (`controle-final.mjs`) : contraste bon, rien de coupé à 200 %, zones de 48 px. Trois exceptions : deux boutons d'annotation du prototype (47 px), et une copie décorative du « i » (36 px), cachée aux lecteurs d'écran, posée sur le vrai bouton de 48 px.
- Parcours : envois, retours, onze états sans verdict, cinq états de la recherche, neuf volets.

## Limites

- **Écart à inscrire au registre** : fond et cadres sont inversés par rapport au brief (§5) et à la séance des 27-28/09.
- Le relief éclaircit et fonce légèrement les bords de la carte ; le centre garde la couleur exacte.
- Les cartes se détachent du fond à 1,06:1 : c'est leur trait qui les dessine. Ce qui se touche et n'est pas une carte a un contour à 3:1.
- À 200 %, les mots de la barre d'onglets ne grandissent pas dans les planches qui ont ce réglage. S'ils doublaient, ils se chevaucheraient : à régler au développement.
- Pas essayé sur un vrai téléphone, ni avec un lecteur d'écran. Coût du relief sur un téléphone modeste : non mesuré.
