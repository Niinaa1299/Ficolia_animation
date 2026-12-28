# PR-3.7, passe intermédiaire du contrôle (28/12)

Passée après `PR-3.14`, la nouvelle palette et les cinq corrections des tests, avec `outils/verification/controle-final.mjs`, sur les 224 planches. Ce n'est pas la seconde passe prévue au planning : celle-ci vient après le lot du style.

| Critère | Résultat | Le 26/12 |
| --- | --- | --- |
| Erreurs au rendu | aucune, taille normale et 200 % | aucune |
| Contraste du texte (4,5:1) | aucun échec visible, nouvelle palette comprise ; une fausse alerte connue (« 4 produits ») | pareil |
| Zones à toucher sous 48 px | 389 sur 1 920 | 401 sur 1 877 |
| Mouvement réduit | respecté ; seule l'ouverture bouge, réglée exprès sur « Normal » | pareil |
| Liens et boutons | aucun lien vers une planche absente, aucun bouton cassé | pareil |

**Trouvé et corrigé** (17 planches, rien ne change à la taille normale) : en texte très grand, l'écran de départ des photos ne défilait pas, et « Commencer » sortait de l'écran ; la carte de la palette coupait sa dernière ligne ; « Compris » dépassait de la bulle du menu.

**Reste, déjà connu, pour le lot du style** : texte coupé à 200 % sur une trentaine de planches (`E4-Photo-CameraRefusee`, les écrans de confirmation, les cartes `EA-Verdict-Baume-*` et `E5-Echelle-*`…) ; zones à 44 px.

**Limites** : un seul état par planche ; à 200 %, la plupart des planches sont testées en simulation ; pas d'essai sur un téléphone ni avec un lecteur d'écran.
