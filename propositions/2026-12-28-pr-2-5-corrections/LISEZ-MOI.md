# PR-2.5 : les sept corrections, en captures (28/12)

**Tes choix** (28/12) : « 1. phrase à réecrire / 2. ok / 3. ok / 4. toute la phrase à changer / 5. ok / 6. ok / 7. ok ». **Les points 2, 3, 5, 6 et 7 sont dans les planches** (74 planches), dépôt et canevas (version `1798490651-67b9`).

- **2** : `E1-Aide-Historique` et `E1-Aide-Menu` sont désormais l'historique et le menu, grisés sous leur bulle. « Compris », ou un toucher à côté, ferme la bulle et laisse la personne sur l'écran demandé. Révise la décision 279.
- **3** : `E1-Aide-Scan` reste accessible par le premier lancement, plus par le menu.
- **5** : 19 planches. **6** : 41 planches. **7** : 12 planches du scanner ; le bandeau d'alerte descend de 4 px.
- **Contrôles** : 74 rendus sans erreur, aucun lien ni bouton cassé, 21 vérifications jouées.

## Les phrases 1 et 4 : mises de côté (28/12)

« non toujours pas, on Laisse de côté, on continuera plus tard. » Les phrases actuelles restent donc en place. À ne pas reproposer telles quelles :

- **La raison du verdict.** Écartées : 1A à 1C (« il manque la partie "et donc ?" ») ; 1D « … cela suffit pour un signal modéré » et 1E (« trop jargon ») ; 1F « Ce produit est parfumé, mais sa liste d'ingrédients ne dit pas avec quoi. Comme on en met beaucoup, ça compte davantage. » et 1G. Ce qu'il faut : dire la conséquence, sans jargon.
- **L'accroche.** Écartées : 4A à 4C (« basique », « une vérité générale ») ; 4D « Du temps pour soi, / pas pour les petites lignes. », 4E, 4F, 4G (« pas naturel », « trop fake ») ; 4H « Se faire plaisir, / en faisant quand même attention. », 4I, 4J. Son idée : garder ses habitudes, son moment à soi, ses petits plaisirs de maquillage, tout en faisant attention. Limite : aucun texte ne suppose une grossesse en cours (`D-114`).

## Les premières phrases proposées (écartées)

**1, la raison du verdict.** La phrase d'aujourd'hui sert à neuf types de produits très exposants : lait corps, après-soleil, solaires du corps, anti-vergetures, amincissant, jambes lourdes, sprays (chemin G2a de CT-1.1 v2). « Il reste sur la peau », ma première idée, est vrai mais ne dit pas toute la raison : une crème pour le visage reste aussi sur la peau, sans monter de niveau. Ce qui compte est la **quantité appliquée**.
- **1A** (conseillée) : « Ce produit contient du parfum, dont le détail n'est pas donné. Or il s'applique en grande quantité et reste sur la peau. »
- **1B** : « Ce produit contient du parfum, dont le détail n'est pas donné, et on en applique beaucoup sur le corps. » (fausse pour un spray du visage)
- **1C** : « Le parfum de ce produit n'est pas détaillé, et ce type de produit s'applique largement sur la peau. »

La même idée se trouve dans la ligne allaitement (22 planches) et au niveau 3, « … en accentue les effets » (52 planches) : à aligner ensuite sur la formule choisie. À relire par la toxicologue.

**4, l'accroche** (deux lignes, lues en 2 s ; ni promesse, ni supposition sur la personne)
- **4A** (conseillée) : « Vos cosmétiques, / ingrédient par ingrédient. »
- **4B** : « Scannez un cosmétique, / lisez sa composition. »
- **4C** : « Ce qu'il y a / dans vos cosmétiques. »

---

**Ta réponse précédente** (28/12) : « ok », à « Je te montre en captures ces sept corrections ? ». C'étaient des brouillons : à ce moment, rien n'était changé dans les planches ni sur le canevas. Tous les textes nouveaux sont des **Propositions**. Le constat : `propositions/2026-12-28-pr-2-5-analyse-tests/analyse.md`, §2. Chaque point vient d'une seule personne.

| # | Capture | Proposition | À savoir |
| --- | --- | --- | --- |
| 1 | `capture-1-…` | « De plus, ce produit reste sur la peau. » | vrai pour le lait corps ; à vérifier chemin par chemin avant toute autre planche (`PR-2.11`), et à relire par la toxicologue. Remplace une phrase validée |
| 2 | `capture-2-…` | la bulle s'affiche sur l'historique ou le menu, plus sur le scanner | modifie la décision 279 |
| 3 | `capture-2-…` | « Revoir le tutoriel de prise en main » disparaît | les bulles ne se revoient plus ; `cap-onboarding.md` §4 garde ouverte la question de retrouver l'accueil |
| 4 | `capture-3-…` | « … sans vérifier ses cosmétiques dix fois. » | la durée ne change pas (2 s, décision 236) |
| 5 | `capture-3-…` | toute la ligne se touche, avec « Changer » ; titre « Que voulez-vous signaler ? », déjà employé au choix de l'objet | 19 planches |
| 6 | `capture-1-…` | « Ce n'est pas le bon produit » | la même formule partout |
| 7 | `capture-4-…` | icône redessinée, avec le mot « Lampe », 48 px ; « Son » suit la même forme | en avance sur le lot du style (48 px) |

Non vérifié : texte agrandi, lecteur d'écran, retour des personnes concernées.

Refaire : `python3 -I propositions/2026-12-28-pr-2-5-corrections/generer.py <dossier-temporaire>`.
