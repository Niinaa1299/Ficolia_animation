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

---

# Deuxième essai (28/12) : plus calme

**Ton retour** : « mieux, mais j'aime pas, c'est trop bombé, trop d'ombre » ; l'encadré du nom « n'est pas homogène avec le haut de l'encadré où il y a l'image » ; « mettre ce style que sur la carte verdict, la carte du résultat, et diminuer l'ombre sur le reste ? […] Propose. » Le premier essai ci-dessus est donc **écarté** ; ses images restent pour mémoire.

Dossier `deuxieme-essai/` (`relief.js`, quatre captures) :
- **A (conseillée)** : relief sur la carte du verdict seulement. Tout le reste est à plat, avec un trait fin ; l'historique garde ses lignes.
- **B** : relief sur la carte du verdict, ombre très légère sur le reste ; dans l'historique et la recherche, une carte par produit.
- **C** : aucun relief, ombre très légère partout, verdict compris.

**Dans les trois** : la carte du produit est d'une seule surface blanche, photo et nom ensemble, sans trait ni changement de fond ; les champs et les boutons bordés ont un contour `#9A8C96` qui les rend visibles (environ 3:1, à la différence du premier essai) ; zones de 48 px.

**À savoir** : le relief éclaircit et fonce légèrement les bords de la carte du verdict ; le centre, sous le texte, garde la couleur exacte. Le style choisi le 26/12 est donc revu à la baisse : à confirmer par ton choix.

## Ton choix (28/12) : la version A

« a ». **Le style retenu** : relief sur la carte du verdict seulement ; tout le reste à plat, avec un trait fin ; l'historique garde ses lignes. Il remplace le choix du 26/12 (« version 8.9 », argile partout). À appliquer après ta relecture complète, pas encore finie le 28/12.

`deuxieme-essai/capture-5-…` et `capture-6-…` : la version A sur les écrans pas encore vus. Vérifié sur 22 écrans ; ce que cela a appris, à reprendre dans le lot :
- **Les écrans avec la figue gardent un fond blanc** : ses images et ses vidéos sont sur du blanc, un fond crème ferait voir un rectangle.
- **« Évaluation incomplète » reste à plat**, avec un contour : ce n'est pas un résultat.
- **Texte très grand** : la photo du produit devient minuscule ; mieux vaut la masquer à cette taille.
- L'accueil ne change pas, sauf le bouton de retour.

**Le lot, quand tu le diras** : les sources de toutes les planches (224, moins les traces), le passage des zones à toucher à 48 px, le texte agrandi, puis la seconde passe du contrôle (`PR-3.7`).

## La version B, sur les mêmes écrans (28/12)

« fais la version b ». `deuxieme-essai/capture-7-…` et `capture-8-…` : les mêmes écrans que les captures 5 et 6, en B. `capture-9-…` : A et B côte à côte, sur l'historique et la recherche, là où elles diffèrent le plus. **Le choix de la version A (« a ») est rouvert** jusqu'à ta réponse.
