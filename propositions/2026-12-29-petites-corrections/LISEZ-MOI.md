# Trois petites corrections, à trancher (29/12/2026)

Rien n'est appliqué. Captures par `generer.py`, sur des copies.

1. **Le lien « En savoir plus sur vos données et vos droits », sur le signalement** (`capture-1-lien-du-signalement.png`). Aujourd'hui il est caché : il faut défiler, et on peut envoyer sans l'avoir vu.
   - **1, conseillée** : le lien juste au-dessus d'« Envoyer », toujours visible. L'encadré garde sa phrase ; avec des photos, il passe entièrement sous le pli.
   - **2** : tout l'encadré en haut, visible à l'ouverture. Le champ du message passe sous le pli, surtout avec des photos.
2. **« Réaction à un produit »** (`capture-2-reaction-et-palette.png`) : le 15 et le 112 en boutons de 48 px sous la phrase, qui ne change pas.
3. **Une teinte de palette** (`E3-Verdict-PaletteListe`, même capture) : la même fin de phrase que sur l'écran de la palette. En l'appliquant, l'étiquette deviendra « Proposition, à relire par la toxicologue ».

À faire si une version est choisie : les 19 planches `E4-Signalement*` pour le point 1 ; texte à 200 % et parcours.

## Mise à jour du 30/12 : la version 3 remplace les versions 1 et 2 du point 1

Le bas des formulaires change (ta demande du 30/12, JU-7.9 : une ligne par cas, avec le 3919 et le 119 ; `aide.py`, session de l'architecture, carnet §11). Il prend environ 100 px de plus. La capture 1 ne vaut donc plus.

**Version 3, conseillée : tout le formulaire défile, « Envoyer » est à la fin** (`capture-3-tout-defile.png`, par `generer-defilement.py`, à passer après `aide.py`). 23 planches : `E4-Signalement*` et `E6-Ecrire*`. Tes textes et l'ordre ne changent pas.

| À l'ouverture, 390 × 844 | Numéros fixes | Tout défile |
| --- | --- | --- |
| Champ du message | coupé sur deux signalements (22 et 25 px visibles sur 68) | entier |
| Lien des données et des droits | caché partout | entier partout |
| « Envoyer » | visible | sous le pli : il faut défiler |

- **Pour** : on ne peut pas envoyer sans être passé devant le lien et les cinq numéros.
- **Contre** : à l'ouverture d'un signalement, les numéros ne se voient qu'en partie, et « Envoyer » demande de défiler (157 à 243 px).
- Essayé : mesures sur quatre écrans, envoi d'un signalement. Reste à faire si elle est choisie : contrôle complet, petit téléphone, clavier ouvert (vrai téléphone).

## 01/01/2027 : le point 1 est en pause

Dans la session de l'architecture, à « Tu valides la phrase de « Message envoyé » ? », tu as répondu : « non c'est trop lourd, je n'aime pas du tout le rendu. » L'autre session le lit comme un refus de tout le rendu du 30/12, numéros d'aide compris. À confirmer par toi : la question ne portait que sur « Message envoyé ». Un dessin plus léger est en cours là-bas : `aide.py` ne s'intègre pas. La capture 3 est bâtie sur ce bas d'écran : elle sera refaite sur le dessin choisi, si le lien ou le champ du message restent cachés. « Réaction à un produit » (point 2) prendra ce même dessin. Seule la phrase de la palette (point 3) n'en dépend pas.

**01/01, plus tard** : le dessin plus léger est choisi et intégré (les cinq numéros dans un volet). Le bas des formulaires prend moins de place qu'avant : la version 3 n'a plus lieu d'être. Restent le point 2, à redessiner dans le même esprit, et le point 3, qui vaut maintenant aussi pour `E3-Allaitement-PaletteListe`.
