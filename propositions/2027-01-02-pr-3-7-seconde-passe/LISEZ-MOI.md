# Seconde passe du contrôle final (`PR-3.7`), 02/01/2027

**Validée par la porteuse** (`PR-3.8`) : « Valider le contrôle », 02/01/2027, session principale.

Même grille que la première passe (`../2026-12-26-pr-3-7-controle-final/controle-final.md`), sur les **196 écrans du lancement**, après la relecture, les nouvelles couleurs, les nouveaux libellés et le style A. « Après le lancement » et « Ecrans caducs » ne sont pas contrôlés (porteuse, 01/01).

| Critère | 26/12 | 02/01 |
| --- | --- | --- |
| Erreurs au rendu | aucune | aucune |
| Mots interdits, promesses (964 textes, états cachés compris) | un point à confirmer | le même : « interdit dans les cosmétiques » |
| Contraste du texte (4,5:1) | bon | bon |
| Zones à toucher (48 px) | 401 trop petites | aucune dans l'application (1 556 mesurées) |
| Texte doublé (200 %) | bulles, cartes et confirmations en défaut | plus rien de coupé ; les bulles grandissent |
| Animations réduites | respecté | respecté |
| Liens et boutons | bons | bons |
| Copies d'un même écran | deux écarts | un écart, corrigé |
| Données longues (nom de 98 lettres, lot, adresse) | la contenance écrasait le nom | tout tient |
| Lecteur d'écran (noms, titres, images, langue) | bon | bon ; deux libellés périmés corrigés |

## Corrigé pendant cette passe (54 écrans)

- **Les bulles d'aide grandissent avec le texte** : « i », échelle, recommandations. Au scanner, « Compris » passe à la ligne au lieu de dépasser. À la taille normale, rien ne change (`bulles.py`).
- **« Photographier la liste d'ingrédients »** : mots de la porteuse sur « Liste absente », posés sur les seize autres copies de cet écran (`libelles.py`).
- **Deux libellés lus par les lecteurs d'écran** disaient encore « à actualiser » : « à mettre à jour », comme à l'écran (`libelles.py`).

## Ce qui reste, connu

- **« interdit dans les cosmétiques »** : gardé jusqu'à la réponse des avocats (porteuse, 26/12).
- **La bulle du « i »** dit « Touchez « i » pour comprendre ce niveau. », alors que le volet mène à « Méthode » : pour la séance des textes.
- **Pour le développement** :
  - à 200 %, les mots de la barre d'onglets ne doivent pas doubler, sinon ils se chevauchent ;
  - avec un nom de produit très long, la photo du verdict devient minuscule : mieux vaut la masquer, comme à 200 % ;
  - aucune longueur maximale n'est décidée pour les noms de produit.
- **Textes entre crochets et « Proposition »** : à écrire ou à faire relire (avocat, toxicologue, sage-femme, séance des textes).

Trois exceptions aux 48 px, sans effet dans l'application : deux boutons d'annotation du prototype (47 px), et une copie décorative du « i », cachée aux lecteurs d'écran, posée sur le vrai bouton.

## Limites

- Une reconstitution du rendu dans un navigateur, à 390 × 844, pas le canevas. Un état par écran ; les autres ont été lus dans le code ou rejoués en partie.
- 144 écrans n'ont pas de réglage de texte : le 200 % y est simulé en doublant les lettres.
- Pas essayé sur un vrai téléphone, au clavier, ni avec un lecteur d'écran. Clignotements non mesurés ; aucune animation rapide n'est connue.

Outils : `outils/verification/controle-final.mjs`, `mots.py`, `copies.py`, et ceux de la première passe. Résultats bruts : `resultats-controle.json`, `resultats-accessibilite.json`.
