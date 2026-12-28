# Une palette de verdict plus vive : essai sur quatre écrans (28/12)

**Ta demande** (28/12) : remplacer les quatre couleurs de verdict par `#5CF2A5`, `#FFCC00`, `#FF7A1A` et `#C4002F` (texte `#1A1A1A`, et blanc au niveau 4) sur quatre écrans, « afin de voir le réusltat ». À ce moment, rien n'était changé dans les planches ni sur le canevas.

**Ton choix** (28/12) : « Vert éclairci ». **La palette de verdict devient** :

| Niveau | Fond | Texte | Teinte pâle de l'échelle |
| --- | --- | --- | --- |
| 1 | `#96F7C5` | `#1A1A1A` | `#DAFCEB` |
| 2 | `#FFCC00` | `#1A1A1A` | `#FFEDA6` |
| 3 | `#FF7A1A` | `#1A1A1A` | `#FFD0AF` |
| 4 | `#C4002F` | `#FFFFFF` | `#EAA6B6` |

**Appliquée, dépôt et canevas (version `1798490651-67b9`)**, à 71 planches de verdict et d'ingrédients, à `E0-Fondations` et à `E0-Polices` ; `E0-Trace-1` et `E0-Trace-8` portent le changement daté. L'ancienne palette reste au réglage « Palette de verdict » (« Précédente — 28/09 ») là où ce réglage existe (41 planches). Les sept planches « CADUC » gardent leurs couleurs d'époque. Contrôle : en remettant les anciennes valeurs, chaque planche redevient identique à celle d'avant.

**À faire hors des planches, avec ton accord** : corriger `D-107` au registre (étape 8), et la liste des couleurs réservées dans `design/tokens.json` (fichiers du brief), qui interdit encore les anciennes valeurs et pas les nouvelles. La version de test en ligne (`docs/`) garde l'ancienne palette.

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
