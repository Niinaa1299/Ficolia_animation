# Toutes les animations validées, prêtes pour le prototype

État au 29/10. Aucune vidéo ni aucune image ne porte de texte : les textes restent du HTML dans les écrans du prototype, et se changent sans refaire les animations.

| Écran | Animation | Où | Exportée |
| --- | --- | --- | --- |
| Ouverture et accueil 1/2 | La révélation du logo, puis l'arbre et la figue (gros plan, puis recul ; le vert pâle accroché au pré) | `ouverture/` | 29/10 |
| Accueil 2/2, les conditions | Piste A : la lecture sous le figuier | `ouverture/` | 29/10 |
| Formulaire envoyé, signalement | Le tampon bis | `animations/` | 12/10 |
| Formulaire envoyé, contribution photo | Le photomaton bis | `animations/` | 12/10 |
| Formulaire envoyé, support | La figue s'incline | `animations/` | 12/10 |
| Connexion insuffisante, pas de connexion | Elle lève le bras (en couleurs ; en gris, pour mémoire) | `animations/` | 12/10 |
| Mise à jour obligatoire | La figue sèche, puis redevient fraîche | `animations/` | 12/10 |
| Délai de connexion | Les cent pas | `animations/` | 12/10 |
| Produit inconnu | La cagette vide | `animations/` | 12/10 |
| Service indisponible | Le store de l'étal | `animations/` | 12/10 |

- **`animations/`** : les six états, déjà posés sur le canevas du prototype depuis le 13/10.
  - Leurs maquettes n'ont pas changé depuis l'export.
  - Le 29/10, leur dernière image, refaite depuis les maquettes, est identique au pixel près à celle de l'export.
  - Leurs textes sont ceux des planches du canevas. Mode d'emploi : `animations/LISEZMOI.md`.
- **`ouverture/`** : l'ouverture et l'accueil. Ils sont nouveaux pour le canevas, qui montre encore la révélation seule et l'accueil en trois écrans.
  - Avec eux, une page de référence où tous les textes sont posés par-dessus les vidéos et se modifient au même endroit.
  - Mode d'emploi, intégration au canevas et limites : `ouverture/LISEZMOI.md`.

## Quand chaque animation joue, dans l'application (décision 323, 09/12)

Pour l'étape Flutter. Règle proposée le 08/12 : plus un écran revient souvent, moins il bouge. Quatre propositions, que la porteuse a reçues d'un « ok » le 09/12 ; Claude recommandait oui aux quatre, et lit ce « ok » comme un oui aux quatre (à corriger si ce n'est pas le cas).

1. **Connexion insuffisante ou absente, produit inconnu, service indisponible** : l'animation la première fois de la séance, l'image fixe ensuite. « La séance » : depuis l'ouverture de l'application, ou après 30 minutes sans s'en servir (durée arbitraire, à fixer).
2. **Délai de connexion** : rien pendant la première seconde (le scanner reste à l'écran) ; puis un seul tour des cent pas (4,3 s), puis l'image fixe ; si le produit arrive pendant l'animation, il s'affiche aussitôt. Cela remplace la boucle de la décision 137, qui s'écartait du critère 2.2.2 des WCAG au-delà de 5 s.
3. **Lancements suivants** : un écran de démarrage fixe, sans figue animée (sur iPhone, le fond du scanner ; sur Android, le symbole sur fond uni, que les versions récentes affichent d'elles-mêmes, à vérifier pour la version visée).
4. **Mode économie d'énergie** : l'image fixe, comme avec « réduire les animations » (décision 179). La lecture de ce mode par Flutter reste à vérifier.

Inchangé : les formulaires envoyés (signalement, photo, support) et la mise à jour obligatoire jouent leur animation à chaque fois ; la figue redevenue fraîche joue une seule fois, à la première ouverture après la mise à jour ; les animations sont dans l'application, jamais téléchargées. Limite : les fréquences sont estimées, sans donnée d'usage. Détail et sources : journal du prototype (`propositions/2026-11-02-voie-savon/journal-01-02-11.md`, 09/12).

## Ce qui n'est pas exporté

Ne sont pas exportés, parce qu'ils ne sont pas encore validés :
- l'écran de chargement court des lancements suivants : fixe et sans figue animée (décision 323), sa forme exacte reste à dessiner ;
- l'aide au bon moment ;
- les autres pistes des maquettes, gardées pour mémoire.
