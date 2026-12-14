# Test hors cible : le plan pour le passer au plus tard les 12 et 13/12

**14/12 : les séances n'ont pas eu lieu les 12 et 13/12** (porteuse : « Pas encore faites »). Nouvelle date à fixer. Le reste du plan vaut toujours, dont le contrôle « économie d'énergie » avant chaque séance (§5).

Ficolia · prototype · 03/12/2026 (jeudi) · à la demande de la porteuse : « but urgent : lancer la phase de test hors cible ce weeken ou dans la semaine (weekend prochain au plus tard. Travaillons en fonction de cet objectif ». Tâches 2.3 à 2.12 de `prototype/A-FAIRE.md` (planning : `CT-1`, `PR-2`).

## 1. Ce que le test est, et n'est pas

- **Ce qu'on en sait** (planning, `PR-2` ; registre `T-540`, `T-541`, `T-638`) : cinq personnes **hors** de la cible (recrutées le 02/11 : deux hommes, trois femmes) ; aucune donnée de santé ; des tâches et des critères fixés d'avance ; il mesure la **compréhension**, pas l'usage ; il éprouve les phrases sous le verdict (`CT-1`) et le lien vers la fiche « Toilette des seins » (gel douche) ; il n'attend pas la juriste (`T-464`). Épreuves prévues au registre : la reformulation « avec vos mots » (`T-540`), le tri des niveaux (le même ordre chez cinq personnes) et la question « qu'est-ce que vous feriez ? » pour distinguer les niveaux 2 et 3 (`T-541`). Aucun test ne demande d'utiliser un produit (`T-540`).
- **Limite** : le texte du protocole du 20/10 lui-même n'est ni dans le dépôt ni dans la page « Planning Ficolia » (relue le 03/12 : seul son résumé y est). Ce plan le reconstitue à partir du registre et du planning. Si tu as le texte, il prime.
- **Ce qu'il ne peut pas dire** : si les libellés et les phrases passent auprès de la cible. `T-541` demande des testeuses de la cible : ce sera `PR-4`.

## 2. La version de test (décision 245)

Un site web hors de claude.ai : le prototype en plein écran, comme une application téléchargée, navigation libre, un menu « Parcours » des chemins critiques, un bouton « Commenter cet écran » qui ouvre ton formulaire Google, prérempli avec le nom de l'écran ; en ligne par GitHub Pages.

**Essai de faisabilité, 03/12** (brouillon, rien publié) : cinq planches copiées telles quelles, servies comme de simples pages web, avec le moteur du dépôt (`outils/runtime/`). Elles s'affichent, sans erreur ; « Lire les conditions d'utilisation » ouvre bien l'écran des conditions ; l'écran produit porte ses sept liens. Le principe tient.

**Ce que je construis** (un script dans `outils/`, relancé après chaque changement de planche ; le canevas n'est pas touché) :
- copier les planches atteignables depuis l'accueil et le menu, leurs ressources et le moteur dans `docs/` de la branche de travail ;
- régler les réglages pour le test : « Statuts des textes » éteint, l'ouverture lue une fois, les animations selon le téléphone (notes du 02/11) ;
- ajuster l'écran de 390 × 844 à la taille du téléphone ;
- ajouter le menu « Parcours » et le bouton « Commenter cet écran » ;
- vérifier chaque lien et chaque parcours, captures à l'appui (R6 : captures avant toute diffusion).

**Ce que tu fais** : créer le formulaire Google avec mes questions et m'en donner le lien prérempli ; activer GitHub Pages (Paramètres du dépôt › Pages › « Deploy from a branch », branche `claude/magical-mendel-cwpmji`, dossier `/docs`) ; régler le partage. **À savoir** : le dépôt est public, donc la page le sera aussi, pour qui a le lien, sans mot de passe ; les commentaires passent par Google (à dire aux testeurs).

**Mis à jour le 08/12** : le formulaire est sur Tally (décision 311), créé par toi et relié à la version de test (`https://tally.so/r/4a8E9o`, champ caché « ecran »). Le dépôt reste public pendant les tests et passe en privé après (décision 315) : sur l'offre gratuite de GitHub, le site s'arrête alors. Les étapes qui restent : `propositions/2026-12-08-version-de-test/planning.md`.

**Les textes entre crochets** (« [Fonctions cosmétiques — à relever à la source] », « [Texte propre au niveau 2 — à rédiger avec la toxicologue] », les conditions…) restent visibles : on ne peut pas inventer un texte de toxicologue ou de juriste, même pour un test. Je propose de les laisser et de prévenir les testeurs (« entre crochets : un texte pas encore écrit »), et de placer les tâches sur des écrans qui n'en dépendent pas.

## 3. Le calendrier

| Quand | Quoi | Qui | Dépend de |
| --- | --- | --- | --- |
| **jeu. 03/12** | Tes réponses aux questions du §4 | toi | — |
| jeu. 03 → ven. 04/12 | Version de test v0, avec les dix chemins provisoires ; captures | Claude | ton feu vert (§4, Q5) |
| ven. 04/12 | Guide de séance : tâches, critères de réussite, consignes, déroulé d'une heure (2.10) ; questions du formulaire | Claude | — |
| sam. 05 → dim. 06/12 | Figer les phrases pour le test (2.5, environ 2 h) ; relire les captures et le guide ; créer le formulaire ; **essai à blanc sur ton téléphone** (30 min) | toi | v0, guide |
| lun. 07/12 | Reporter dans les planches tes phrases et tes mots (R2 : dépôt, rendu, enregistrement, canevas) ; reconstruire la version de test | Claude | tes choix |
| lun. 07/12 | Activer GitHub Pages ; me donner le lien prérempli du formulaire | toi | — |
| mar. 08 → mer. 09/12 | Valider la version de test (2.8) et la préparation (2.11) | toi | tout ce qui précède |
| jeu. 10 → ven. 11/12 | Marge pour les corrections ; rendez-vous avec les cinq personnes | toi, Claude | — |
| **sam. 12 → dim. 13/12** | **Les cinq tests**, environ 1 h chacun (2.12) | toi | 2.11 |
| ensuite | Analyse (2.13), puis corrections (2.14) | Claude, toi | 2.12 |

Plus tôt ? Les tests peuvent commencer dès le mercredi 09/12 si tout est validé le mardi 08/12. Ce week-end (05-06/12), ce n'est pas tenable : ni les phrases ni la version de test ne sont prêtes. L'essai à blanc en tient lieu.

## 4. Tes décisions, celles qui bloquent

1. **Le parfum** : ton « ok » veut-il dire que tu adoptes mes amorces pour le test, telles quelles ? Si oui, je les pose sur le lait corps (niveau 2) ; les trois points restent ouverts, sans bloquer le test.
2. **Les mots** (`propositions/2026-12-03-mots-courants/tableau-mots.md`) : tes choix ligne par ligne, ou « tes recommandations ».
3. **« Ce que ça change »** (`CT-1.4`, 2.4) : je propose de la laisser hors de ce test. Le registre (`T-540`) la destine au test du texte témoin, avec la cible.
4. **Les chemins** du menu : les dix provisoires (`propositions/2026-11-02-version-de-test/proposition.md`), ou ta liste. Les tâches n'en éprouveront que quelques-uns (§5).
5. **Feu vert pour construire** la version de test dans `docs/`, et pour GitHub Pages (page publique pour qui a le lien).
6. **Les textes entre crochets** : les laisser, et prévenir les testeurs ?

## 5. Les tâches, en première approche (le guide les détaillera le 04/12)

Chaque tâche a un critère fixé d'avance ; la séance ne demande rien sur la santé de la personne.
- **Avant chaque séance, sur le téléphone qui sert au test** (ajouté le 08/12) : la version de test ajoutée à l'écran d'accueil et ouverte depuis son icône, « Ficolia test », pour qu'elle s'affiche sans les barres du navigateur (décision 317 ; la consigne est sur la page d'accueil du test) ; le mode économie d'énergie désactivé, sans quoi l'iPhone ne lance pas l'animation de l'ouverture (décision 318).
- **Comprendre un verdict** : sur le lait corps, ligne grossesse, « Dites avec vos mots ce que vous comprenez. » ; « Qu'est-ce que vous feriez ? ». Critère : la reformulation garde le sens de la phrase (niveau, raison, type de produit), sans y ajouter de danger ni de sécurité.
- **Classer les niveaux** : les quatre libellés sur des cartes, à ranger du moins au plus préoccupant. Critère : le même ordre chez les cinq. À faire **avant** le parcours 11, « Les quatre niveaux » (ajouté le 08/12, décision 312) : sa jauge montre l'ordre. Le parcours 11 sert ensuite à « Qu'est-ce que vous feriez ? » aux niveaux 2 et 3 ; c'est le même produit aux quatre niveaux, à présenter comme « imaginez quatre produits ».
- **La ligne allaitement** : lire une mention et son explication. Critère : reformulation juste.
- **Le gel douche** : trouver d'où vient le lien « Toilette des seins », dire ce qu'on en attend, l'ouvrir. Critère : la personne comprend qu'il mène à des conseils généraux, non au verdict du produit.
- **Ce que ça change** (`CT-1.4`, ajoutée le 08/12, décision 313 ; **Proposition**) : sur le gel douche, ligne grossesse, ouvrir les ingrédients, toucher « [Ingrédient signalé — exemple] », lire le panneau ; « Dites avec vos mots ce que vous comprenez. » Critère : la personne dit que l'ingrédient est signalé mais pèse peu sur le verdict parce que le produit se rince, sans conclure que l'application se trompe ni que l'ingrédient est sans effet. Détail : `propositions/2026-12-08-ct-1-4-ce-que-ca-change/specification.md`, §6.
- **Les mots de l'audit** : « Qu'est-ce que veut dire… ? » sur les mots gardés (tableau des mots, §3).
- **Navigation libre** (10 min) : commentaires au fil de l'eau.

## 6. Limites de ce plan

- Les durées sont des estimations ; le planning comptait 10 à 26 h pour tout le test (20/10).
- La version de test reproduit les planches, pas l'application : chaque écran garde son propre état, un vrai scan est impossible, le menu choisit le produit « scanné ».
- Les vidéos de l'ouverture alourdissent le premier chargement sur un réseau mobile : à vérifier sur ton téléphone pendant l'essai à blanc.
- Le formulaire des commentaires est sur Tally depuis le 08/12 (décision 311). Ses pages n'ont pas pu être lues depuis la session : hébergement des réponses, sous-traitants et cookies non vérifiés (`propositions/2026-12-08-version-de-test/formulaire.md`, §5). L'essai sur ton téléphone (étape 9 du planning du 08/12) dira s'il s'ouvre sans compte.
