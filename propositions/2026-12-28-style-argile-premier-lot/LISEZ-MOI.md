# Le style argile sur de vrais écrans (28/12)

**Ta demande** : « Pas encore finie. montre le rendu ». Ta relecture continue : **rien n'est appliqué**, ni dans les planches ni sur le canevas. C'est le premier lot en captures annoncé le 26/12, pour le style choisi ce jour-là (« version 8.9 » : claymorphisme, couleurs du prototype).

| Capture | Écrans |
| --- | --- |
| `capture-1-produit-et-verdicts.png` | produit, verdicts 1 et 4, verdict allaitement |
| `capture-2-listes-et-menu.png` | ingrédients, recherche, historique, menu |
| `capture-3-scanner-photos-signalement.png` | scanner, photos, signalement, réglages |
| `capture-4-avant-apres.png` | verdict et historique, aujourd'hui puis en argile |

**Comment** : `argile.js` habille les planches du jour une fois affichées, avec la nouvelle palette et des zones à toucher de 48 px. Les textes et la place des éléments ne changent pas.

**Mes choix, à valider**
- La couleur du verdict reste pleine, sans relief : elle garde sa valeur exacte.
- Résultats de recherche et historique : chaque ligne devient une carte. On en voit un peu moins à la fois.
- Menu et ingrédients : de simples lignes, pour que les longues listes restent rapides à lire.
- Scanner : seuls les deux boutons du haut et la barre du bas prennent le style.

**Limites**
- **Bords peu marqués** : les cartes et les boutons blancs se détachent du fond à 1,1:1, sous le repère de 3:1 (WCAG 1.4.11), comme signalé le 26/12. Les champs à remplir sont les plus concernés. Un contour fin `#9A8C96` y répondrait.
- Pas encore vus : texte agrandi, volets ouverts, accueil, écrans sans verdict, pages longues.
- Non mesuré : le coût de ces ombres sur un téléphone modeste.
