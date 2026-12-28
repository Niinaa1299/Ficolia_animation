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

## Les styles 6, 7 et 9, chacun seul, sur trois écrans (26/12)

Ta demande : « non j'aime pas le mélange : fais 6, 7 9 pour les 3 écrans à part ».

- `style-6-skeuomorphisme-…`, `style-7-neumorphisme-…`, `style-9-claymorphisme-…` (`-rechercher`, `-reglages`, `-verdict`), produits par `generer-trois-styles.py` ; `planche-styles-6-7-9-trois-ecrans.png` : une rangée par style.
- Chaque style garde ses couleurs de la planche des 11 ; les textes sont complets, ceux du prototype ; la carte du verdict garde partout sa couleur exacte (`#E7B93F`, texte noir à 11,4:1).
- 6 : contour foncé à `#7E7973` (3,0:1 sur le fond) pour qu'on voie où toucher.
- 7 et 9, fidèles à leur style : bords à 1,4:1 et 1,1:1, sous 3:1 (WCAG 1.4.11).
- Les réglages défilent sous l'en-tête et s'arrêtent au-dessus de la barre d'onglets, comme dans le prototype.

## Correction du 26/12 (planche des 11)

La première version de `planche-11-styles.png` disait « aucune règle heurtée parmi celles testées » pour les styles 6 et 10. Seul le contraste des textes avait été mesuré, pas celui des bords. Mesuré depuis, pour les éléments à toucher (WCAG 1.4.11, 3:1) : seuls les styles 2 (12:1) et 5 (15:1) l'atteignent. Valeurs des autres : 1 : 1,6:1 ; 3 : 1,2:1 ; 4 : 1,5:1 ; 6 : 1,7:1 ; 7 : 1,4:1 ; 8 : 1,3:1 ; 9 : 1,1:1 ; 10 : 1,1:1 ; 11 : 1,3:1. Le prototype actuel non plus n'atteint pas 3:1 (`#E7E1DA` sur blanc : 1,3:1). La planche est refaite avec ces valeurs.

## Les styles 6, 7 et 9, aux couleurs du prototype (26/12)

Ta réponse : « non reprend les couleurs du prototype ».

- `style-6-skeuomorphisme-prototype-…`, `style-7-neumorphisme-prototype-…`, `style-9-claymorphisme-prototype-…` (`-rechercher`, `-reglages`, `-verdict`), produits par `generer-trois-styles-prototype.py` ; `planche-styles-6-7-9-couleurs-prototype.png`.
- Couleurs : `#FFFFFF`, `#FAF8F4`, `#E7E1DA`, aubergine `#4C2944`, textes `#321C31` et `#6E5A6B` ; `#FFF7F0` seulement pour le texte sur aubergine (le brief le réserve au hors-interface en surface). Ombres et dégradés tirés de ces couleurs. Carte du verdict : couleur exacte.
- Bords des éléments à toucher (WCAG 1.4.11, 3:1) : 6, contour `#9A8C96`, 3,0:1 sur `#FAF8F4` et 3,2:1 sur blanc ; 7, 1,3:1 ; 9, 1,1:1.
- Les versions aux couleurs propres à chaque style restent dans le dossier (`style-6-skeuomorphisme-…` sans « prototype »).

## Neumorphisme avec le prune (26/12)

Ta demande : « fais une version neumorphism avec le prune pour la partie haute de l'acran rechercher et la selction de l'onglet en bas de l'écran ».

- `style-7-neumorphisme-prune-…` (`-rechercher`, `-reglages`, `-verdict`), produits par `generer-neumorphisme-prune.py` ; `planche-neumorphisme-prune.png`.
- Prune `#4C2944` : le haut de Rechercher (champ blanc creusé, 12,3:1 contre le bandeau ; liste en feuille arrondie qui remonte sur le bandeau) et l'onglet sélectionné, enfoncé, libellé `#FFF7F0` à 11,6:1.
- Le reste est inchangé : relief et creux doux, bords à 1,3:1 (sous 3:1, WCAG 1.4.11) ; carte du verdict à sa couleur exacte.

## Neumorphisme avec le prune et des bords renforcés, et la planche de toutes les versions (26/12)

Ta demande : « fais une version avec renforcer les bords je les comparerais toutes ».

- `style-7-neumorphisme-prune-bords-…` (`-rechercher`, `-reglages`, `-verdict`), produits par `generer-neumorphisme-prune-bords.py` ; `planche-neumorphisme-prune-bords.png`.
- Contour fin `#9A8C96` (1,5 px) sur chaque élément à toucher : cartes, résultats, lignes, boutons, retour, barre d'onglets, rail des interrupteurs. 3,0:1 sur `#FAF8F4` (WCAG 1.4.11). Relief doux, prune et couleur du verdict inchangés.
- `planche-toutes-les-versions.png` : les trois écrans dans toutes les versions, une rangée par version (aujourd'hui ; mélange ; 6, 7 et 9 en couleurs propres ; 6, 7 et 9 aux couleurs du prototype ; 7 prune ; 7 prune et bords renforcés).

## Choix de la porteuse (26/12)

« version 8.9 choisie. à appliquer à tout les écrans une fois la relecture globale faite »

- **Lu comme** la rangée 8 de `planche-toutes-les-versions.png` : « 9 · Claymorphisme, couleurs du prototype » (`style-9-claymorphisme-prototype-{rechercher,reglages,verdict}.html`, générateur `generer-trois-styles-prototype.py`).
- **À appliquer à tous les écrans après la relecture globale** (`PR-3.7`). Un premier lot sera d'abord montré en captures (R6). Suivi : `prototype/A-FAIRE.md`, bloc du 26/12.

## Tes avis sur les 11 styles de référence (26/12, 02 h 05, retrouvés le 28/12)

Ton premier envoi de la liste portait un avis par style, sur les images de référence. Le message suivant, sans avis, a servi à faire la planche des 11. Ces avis n'avaient pas été consignés ; les voici mot pour mot :

« 1. 3D hyperréaliste (le code-barres) : aimé ; 2. Rétro : non ; 3. Lettres en 3D, gomme ou eau : aimé, pas en ouverture ; 4. Vector art : non ; 5. Imparfait, dessiné à la main : pas d'avis ; 6. Skeuomorphisme (l'objet réel) : non ; 7. Neumorphisme (relief doux) : mitigé, boutons aimés ; 8. Lettres dessinées : non ; 9. Claymorphisme (argile) : mitigé, boutons aimés ; 10. Réalisme doux : mitigé ; 11. Organique : non »

Lecture de Claude : ces avis portent sur les images de référence, avant les maquettes. Ils ne contredisent pas le choix final (le 9, aux couleurs du prototype). Ils disent aussi deux pistes que rien n'a encore exploitées : le code-barres en 3D hyperréaliste, et les lettres en 3D (« pas en ouverture »).
