# Contrôle de cohérence de tout le prototype (02/01/2027)

**Demande de la porteuse** : « vérifie que tout le prototype est cohérent et que tu n'as introduit aucune erreur ou oubli ». Fait après les lots 5 à 39 de la relecture, les couleurs, les libellés et le panneau d'ingrédient. Les pages « Après le lancement » et « Ecrans caducs » n'ont pas été relues, comme elle l'a demandé ; les liens et la disposition y sont vérifiés.

## Ce qui a été contrôlé

| Contrôle | Étendue | Résultat |
| --- | --- | --- |
| Canevas et dépôt | 284 fichiers, par empreinte | identiques avant les corrections |
| Liens, boutons, planches orphelines | 246 planches | aucun défaut |
| Erreurs, contraste, texte à 200 % | 210 écrans le 01/01 à 23 h 25 UTC, puis chaque lot (17, 76, 76 et 39 planches) | aucune erreur ; contraste bon ; sept écrans coupés à 200 % (ci-dessous) |
| Anciens mots et anciennes couleurs | 195 écrans, code compris | huit mots périmés dans le lexique (corrigés) ; aucune ancienne couleur |
| Mots interdits par le brief | les 605 textes affichés par les 195 écrans | aucun en cause (« interdit » et « déconseillé » rapportent une source) |
| Phrases presque identiques | les mêmes 605 textes | une case d'allaitement dite de deux façons (corrigée) |
| Copies d'un même écran | 13 familles | identiques, hors réglages et variantes voulues |
| Parcours | produit, verdict, « i », ingrédients, source, retour ; palette ; menu ; signalement | rejoués, bons |
| Disposition du canevas | 246 planches | aucun recouvrement |
| Données personnelles dans le dépôt | ce qui a été ajouté depuis le 01/01 | aucune adresse, aucun identifiant |

## Ce qui n'allait pas, corrigé (`coherence.py`, 39 planches)

1. **Le lexique disait des mots que les écrans n'emploient plus.** « Ce qui est en cause » et « Source de l'évaluation » : oubli de Claude en étendant le panneau d'ingrédient. « Verdict à actualiser », et les quatre cases de l'allaitement (« non évaluée » au lieu de « n'est pas prise en compte ») : oublis des lots précédents. Les définitions ne changent pas, sauf « après une mise à jour » au lieu de « après une actualisation ».
2. **La case du mamelon** disait « L'application du produit… » sur un écran, retouché par la porteuse, et « Application du produit… » sur les quinze autres planches : ses mots sont partout.
3. **L'ingrédient d'exemple** s'appelait « non reconnu » sous une étiquette « Inconnu de Ficolia » : « inconnu » partout.
4. **Les fondations** annonçaient encore des zones à toucher de 44 px : 48 px (décision du 25/12). Les écrans y passent avec le lot du style.
5. Trois titres de planches, et le mode d'emploi `prototype/LISEZ-MOI.md`, qui datait du 02/11.

## Ce qui reste, connu

- **Lot du style** : zones à toucher sous 48 px sur 179 écrans ; sept écrans coupés à 200 % (`E3-Code-DeuxProduits`, `E3-Scan-Demande`, `E3-Scan-Reglages`, `E4-Photo-Envoyees`, `EA-Verdict-Baume-Incomplet`, `-Vert`, `-ZoneIncomplete`) ; le bouton Retour s'annonce « Retour au verdict » après un écran sans verdict.
- **Pour la toxicologue** : au niveau 1, « signal faible » au-dessus de « sans effet nocif connu » ; la coloration garde « ce type de produit en accentue les effets » alors qu'elle se rince.
- **Lexique** : « Fonction cosmétique » et « Nom courant » expliquent deux lignes du panneau qui n'ont plus de titre. Gardés ; à revoir avec elle.

## Limites

Rendu reconstitué dans un navigateur, à 390 × 844, pas le canevas lui-même. Les textes sont relevés dans l'état de départ de chaque écran ; les états cachés ont été cherchés dans le code, pas tous affichés. Ni téléphone réel, ni lecteur d'écran. Ce n'est pas la seconde passe complète de `PR-3.7`, à faire après le style.
