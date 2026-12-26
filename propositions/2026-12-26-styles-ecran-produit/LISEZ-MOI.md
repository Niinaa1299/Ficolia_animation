# L'écran produit dans 11 styles (26/12)

Ta demande (26/12) : « choisis un écran du prototype et décline le moi dans chaque style ». Les 11 styles sont les tiens, illustrés par tes images de référence. Écran retenu : l'écran produit (`E1-Produit`). C'est le cœur de l'application, et l'écran le plus contraint.

- `planche-11-styles.png` : les 11 versions côte à côte, avec, pour chacune, ce qu'elle heurte dans les règles du projet.
- `01-…html` à `11-…html` : une maquette par style (HTML et CSS, 390 × 844), ouvrable dans un navigateur.
- `generer.py` : le script qui les produit (`python3 generer.py <dossier>`).

Ce qui est gardé partout : les textes, la disposition, Atkinson pour les libellés, des zones à toucher de 48 px au moins, la barre d'onglets.

## Limites

- Ce sont des maquettes HTML et CSS. Le 3D hyperréaliste, l'argile et les lettres en gomme ne sont que des approximations, faites d'ombres et de dégradés, sans rendu 3D.
- Les décors de la zone photo remplacent la vraie photo du produit : dans l'application, ce serait une photo du catalogue.
- Contrastes calculés sur les couleurs principales seulement, pas pixel par pixel.
- Rien n'est sur le canevas : ce serait une refonte, qui demande ton accord (R6).
- La vidéo jointe (un site au ton « musée », peintures classiques, poire dorée) ne correspond à aucun des 11 numéros : elle n'est pas déclinée.

## Mélange des styles 6, 7 et 9 (26/12)

Ta demande : « dans la 6 j'aime bien : les boutons et leurs contours / dans le 7 j'aime bien : l'effet "enfoncé" / dans la 9 j'aime bien : le coté arrondi, moelleux comme de la pâte à modeler / reprend les couleurs du prototype actuel ».

- `melange-6-7-9.html` : la maquette. Dans un navigateur, une ligne s'enfonce sous le doigt ; ajouter `#appui` à l'adresse la montre enfoncée.
- `planche-melange-6-7-9.png` : l'écran d'aujourd'hui, le mélange au repos, puis le doigt sur « Grossesse ».
- Couleurs du prototype seulement : `#FFFFFF`, `#FAF8F4`, `#E7E1DA`, `#4C2944`, `#321C31`, `#6E5A6B`, `#FFF7F0` ; ombres tirées de `#321C31`.
- Contour des éléments à toucher `#9A8C96` : 3,2:1 sur blanc, 3,0:1 sur `#FAF8F4` (WCAG 1.4.11). Le contour actuel `#E7E1DA` fait 1,3:1.
- Zones à toucher de 52 px au moins.
- Avec « réduire les animations », l'enfoncement reste visible par l'ombre, sans déplacement.
- Limites : l'icône « Menu » est une figue simplifiée, pas celle du prototype ; l'effet enfoncé reste discret et peut être accentué ; rien n'est sur le canevas (refonte, R6).

## Le mélange sur trois écrans (26/12)

Ta demande : « ecran rechercher (avec des résultats) , réglages et verdict ».

- `melange-rechercher.html`, `melange-reglages.html`, `melange-verdict.html`, produits par `generer-melange.py` ; `planche-melange-trois-ecrans.png` : chaque écran d'aujourd'hui, puis son mélange.
- Rechercher : champ creusé dans le bandeau aubergine, bouton d'effacement en relief, résultats en cartes en relief, vignettes creusées.
- Réglages : cartes moelleuses ; interrupteurs à rail creusé (aubergine quand ils sont actifs) et bouton bombé ; rail éteint à 3,0:1.
- Verdict : la carte garde sa couleur de verdict exacte (`#E7B93F`, texte noir à 11,4:1). Seuls changent l'arrondi, le contour (`#8A6A12`, 5,1:1) et la lèvre, dans un ton plus sombre de la même couleur. Photo creusée, jauge aux quatre couleurs de verdict, lignes en relief.
- Limites : les mentions de statut des textes sont omises ; dans les réglages, deux descriptions sont raccourcies pour la maquette, sans valeur de proposition (les textes du prototype font foi) ; l'icône « Menu » est simplifiée ; rien n'est sur le canevas (refonte, R6).
