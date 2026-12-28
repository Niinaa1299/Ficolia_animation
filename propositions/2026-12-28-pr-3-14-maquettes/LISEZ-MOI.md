# PR-3.14 : cinq points en captures (28/12)

**Ta demande** (28/12) : « montre en capture », sur « Contenance non indiquée », la photo du code-barres, « Retirer cet envoi », le repère des produits sans image et l'écran des palettes. Sur « la juriste » à remplacer : « c'est pas important. oublie. » : abandonné.

**Suite (28/12)** : « Ok pour le reste. » Les cinq points sont dans les planches ; la phrase sur la liste recopiée de la capture 3 est retirée, il reste « Vos photos seront effacées. ». Ces captures restent la trace de ce qui a été montré ; ce qui fait foi est dans `prototype/sources/project/`. Écarts entre les captures et les planches : §3 du relevé.

**C'étaient des brouillons** : seize écrans, copies modifiées des planches. À ce moment, rien n'était changé dans `prototype/sources/` ni sur le canevas. Tous les textes nouveaux sont des **Propositions**.

| Capture | Décision | Mes choix, à valider |
| --- | --- | --- |
| `capture-1-contenance.png` | `TE24-D9` (24/12) ; contenance sous la marque (26/12) | la mention en gris, la contenance connue en gras ; sur l'écran produit aussi, marque et contenance sur deux lignes |
| `capture-2-code-barres.png` | `TE24-D3` (23/12) | une étape de plus, seulement si le code ne se voit pas ; codes différents : encadré bleu d'information, « Reprendre » d'abord, « Envoyer quand même » ensuite |
| `capture-3-retirer-un-envoi.png` | `TE24-D5` (23/12) | étiquette « Photos envoyées » sur la ligne de l'historique, puis volet et confirmation |
| `capture-4-repere-sans-image.png` | `TE24-D7` (24/12) | une boîte neutre au lieu de l'image barrée ; « Pas de photo de ce produit » au lieu de « Photo indisponible » |
| `capture-5-palette.png` | `TE28-D19` (28/12), `TE212-E8` | une ligne par liste, avec son nom imprimé, sa couleur et son niveau en toutes lettres ; toucher une ligne ouvre le verdict de cette liste |

## Règles tenues

- Les couleurs de verdict ne servent qu'à dire un verdict ; le niveau est toujours écrit (`D-115`, `T-219`).
- Aucune figue ajoutée. L'écran produit reste dépouillé : la palette n'y ajoute rien.
- Aucune promesse : « Il n'est pas encore évalué. », sans délai. Pas de date (`D-52`).
- Boutons nouveaux de 56 px, lignes de la palette de 60 px. Les boutons repris (« Reprendre », retour, flash) restent à 44 px jusqu'au lot du style.

## Pas dessiné

- **Code-barres** : l'écran de départ n'annonce pas cette étape, puisqu'elle n'arrive pas toujours.
- **Retirer un envoi** : sans réseau (« En attente de connexion ») ; le retrait d'un signalement ; le lien depuis « Vos données » ; l'avertissement d'« Effacer l'historique », qui rendrait le retrait impossible depuis l'application.
- **Palette** : une liste non lue (`TE212-O12`) ; des teintes qui s'emploient ensemble (`TE212-O13`) ; la ligne allaitement, sur le même modèle. Sur le verdict d'ensemble, les ingrédients se lisent liste par liste.

## Refaire les captures

`python3 -I propositions/2026-12-28-pr-3-14-maquettes/generer.py <dossier-temporaire>`, puis `node outils/rendre.mjs <sortie> <dossier-temporaire>/*.dc.html`. Le script part des planches du commit `a24e374` : sur les planches d'aujourd'hui, il s'arrête au lieu de produire un écran faux.
