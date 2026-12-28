# Une palette de verdict plus vive : essai sur quatre écrans (28/12)

**Ta demande** (28/12) : remplacer les quatre couleurs de verdict par `#5CF2A5`, `#FFCC00`, `#FF7A1A` et `#C4002F` (texte `#1A1A1A`, et blanc au niveau 4) sur quatre écrans, « afin de voir le réusltat ». Rien n'est changé dans les planches ni sur le canevas.

- `capture-1-aujourdhui-et-ta-palette.png` : les quatre verdicts, avant et après.
- `capture-2-le-vert-eclairci.png` : un ajustement proposé, et une vue simulée.

Les libellés n'ont pas changé. « Faible », « Modéré », « Élevé » et « Critique », dans tes commentaires de code, sont lus comme des repères, pas comme de nouveaux textes.

## Mesures (`mesurer.py`)

| | Actuelle | La tienne | Vert éclairci `#96F7C5` |
| --- | --- | --- | --- |
| Contraste du texte (4,5 au moins) | 14,3 · 11,4 · 7,1 · 6,5 | 12,2 · 11,5 · 6,7 · 6,2 | 13,6 · 11,5 · 6,7 · 6,2 |
| Chaque niveau plus foncé que le précédent | oui | oui, de peu entre 1 et 2 (1,06) | oui (1,18) |
| Le même ordre en deutéranopie | oui | **non** : le niveau 2 est plus clair que le 1 | oui |
| Le même ordre en protanopie et tritanopie | oui | oui | oui |
| Écart de couleur entre voisins (ΔE 2000) | 21 · 26 · 27 | 37 · 29 · 33 | 35 · 29 · 33 |

**`VERROU-4`** (verrou de publication) exige des couleurs de plus en plus foncées, y compris pour les daltonismes. Ta palette ne le respecte pas ; avec le vert éclairci, si. Tes trois autres couleurs ne bougent pas.

## Limites

- La simulation est un calcul (Machado et al., 2009), pas un test avec des personnes.
- Le risque de lecture reste limité, puisque le niveau est toujours écrit (`T-219`).
- Un changement toucherait toutes les planches qui portent une couleur de verdict, `D-107` au registre et les tests déjà faits.
- Le vert vif peut rassurer plus que la phrase « sans signal identifié » : à observer avec la cible (`PR-4`).
