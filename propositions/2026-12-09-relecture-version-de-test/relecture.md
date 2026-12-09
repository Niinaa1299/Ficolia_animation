# Relecture complète de la version de test, avant les séances des 12 et 13/12

Ficolia · prototype · 09/12/2026, nuit. Demandée par toi : « Ensuite on relit tout, puis tu vérifies que la version teste est bien celle du lien » ; la séance des textes viendra après (décision 335). Relecture de Claude, **rien n'est corrigé sans ton accord** dans la version de test ni sur le canevas. Seule exception : mon outil de rejeu, qui n'est pas dans la version de test (§6).

## 1. Ce qui a été relu, et comment

- **Le guide de séance** (`propositions/2026-12-03-test-hors-cible/guide-de-seance.md`), tâche par tâche. Chaque phrase qu'il cite a été comparée à l'écran réel des onze parcours (captures du rejeu du 09/12). Le plan du 03/12 (`plan.md`) et la page d'accueil du test ont été relus aussi.
- **Les textes des 180 écrans** de la version de test (`docs/`), relus par un agent :
  - rendu de chaque planche avec les réglages du test, puis 1016 touchers sur deux niveaux, 0 erreur de page ;
  - chaînes du gabarit et du script, pour les états qu'on n'atteint qu'après un geste ;
  - contrôles : mots interdits (`design/textes.md` §2), règles du brief (§4), fautes, incohérences entre écrans, restes de travail.

  Son rapport détaillé est en annexe (`annexes/relecture-des-textes-detail.md`), avec la liste des textes entre crochets par planche (`annexes/crochets-par-planche.md`). J'ai vérifié moi-même dans les fichiers chaque constat repris ci-dessous.
- **Le lien** : les 237 fichiers en ligne sur https://niinaa1299.github.io/Ficolia_animation/ sont identiques, octet pour octet, à ceux de `docs/` dans le dépôt (contrôle refait à la fin de la relecture, le 09/12 dans la nuit, en contournant le cache). `docs/` n'a pas changé depuis le commit `1d07c62` (décision 334). Le canevas est toujours en version 175 (`1796844928-199e`).

**Ce qui n'a pas pu être vérifié** :
- les états qui demandent une saisie, un défilement long ou plus de deux gestes ;
- les retours à la ligne sur un vrai téléphone, avec le texte agrandi ;
- la grammaire par un outil : aucun correcteur grammatical n'était disponible, elle est relue à la main ;
- le formulaire Tally, dont les pages ne s'ouvrent pas depuis la session.

**Aucune faute d'orthographe** n'a été trouvée.

## 2. À corriger avant les séances : mes propositions

Chacune attend ton accord. Toute phrase nouvelle est une **Proposition**.

### 2.1 Une étiquette « Proposition » visible (écran « Coller une liste »)

- **Où** : `E2-Liste-Coller`, sous le bouton « Analyser cette liste ». On l'atteint par le parcours 6, onglet « Coller une liste ».
- **Ce qu'on voit** : la pastille en tirets « Proposition · [Prototype : liste d'exemple déjà collée ; le nom et la marque sont envoyés : à soumettre à la juriste] ».
- **Pourquoi** : c'est la seule étiquette de statut visible dans la version de test. Elle s'affiche sans condition, et ta retouche du canevas (reprise le 08/12) l'a gardée. Mon outil de vérification ne la voyait pas : sa liste d'étiquettes ne contenait pas « Proposition ».
- **Proposition** : retirer « Proposition · » et garder le crochet, comme les autres textes non écrits (décision 314). J'ajoute aussi « Proposition » à la liste de l'outil de vérification.

### 2.2 « Pour un verdict vérifié sur l'emballage » (même écran)

- **Où** : `E2-Liste-Coller` : « Le verdict portera sur la liste telle que vous l'avez collée. Pour un verdict vérifié sur l'emballage, scannez le produit quand vous l'aurez en main. »
- **Pourquoi** : « vérifié » fait partie des mots à ne pas écrire (`textes.md` §2). La phrase laisse aussi entendre qu'un verdict obtenu par scan serait « vérifié ». Or les conditions d'utilisation disent que Ficolia ne vérifie pas que la liste correspond au produit détenu. Ce texte est de moi (décision 271, Proposition).
- **Proposition** : « Le verdict portera sur la liste telle que vous l'avez collée. Quand vous aurez le produit en main, vous pourrez aussi le scanner. »
- **Même famille, moins net** : « Verdict calculé sur une liste collée, non vérifiée sur l'emballage. » (`E2-Liste-Verdict`, `E2-Liste-Allaitement`, et `E2-Liste-Produit` au pluriel). « non vérifiée » n'est pas le mot interdit, mais le contraste suggère la même chose. Proposition : « Verdict calculé sur la liste que vous avez collée. »

### 2.3 « Ficolia ne donne pas de verdict tout de suite » (contribution photo)

- **Où** : `E4-Photo` (parcours 7, après « Ajouter ce produit »), `E4-Photo-Liste`, et onze autres écrans de la contribution photo (13 planches de la version de test) : « Ficolia ne donne pas de verdict tout de suite : la liste doit d'abord être lue et vérifiée. »
- **Pourquoi** :
  - « pas tout de suite » annonce un verdict à venir (brief §4, « Aucune promesse » ; registre `L-7` : « Une photo contribuée ne produit jamais de verdict à celle qui l'a prise ») ;
  - « vérifiée » est dans la liste du §2.

  Ce texte est de moi, en attente de la juriste.
- **Proposition** : « Envoyer ces photos ne donne pas de verdict. »
- **Lien avec le test** : la tâche 8 bis note si la personne touche « Ajouter ce produit ». Cet écran est alors le premier qu'elle lit.

### 2.4 Des références du registre dans deux crochets

- **Où** :
  - « [Ce qui est en cause pour le parfum (noté 1, D-306, D-307) — texte à rédiger avec la toxicologue (D-68)] », dans le panneau de « Contient du parfum ». Le texte est dans 17 planches de la version de test (22 du dépôt) ; l'agent l'a vu s'afficher dans 10 listes d'ingrédients après un toucher, dont celle du parcours 2 (tâche 3) ;
  - « [Raison propre à la zone de tétée — à rédiger (G5.1)] », sur les verdicts allaitement à zone incomplète (16 planches de la version de test, 22 du dépôt).
- **Pourquoi** : le brief dit que ces références « ne s'affichent jamais à l'écran ».
- **Proposition** : « [Ce qui est en cause pour le parfum — texte à rédiger avec la toxicologue] » et « [Raison propre à la zone de tétée — à rédiger] ».

### 2.5 « validation du toxicologue » / « de la toxicologue »

- **Où** : « [Texte « ce qui est en cause » — à rédiger, validation du toxicologue] », dans le panneau d'un ingrédient de 8 listes de la version de test (12 planches du dépôt), dont le gel douche de la tâche 7. C'est la seule forme au masculin : partout ailleurs, la toxicologue est au féminin (« validation de la toxicologue », « avec la toxicologue », « accord de la toxicologue »…), dans 52 autres planches de la version de test.
- **Proposition** : « validation de la toxicologue » partout.

### 2.6 Les deux fiches de conseils, non validées (tâche 6)

- **Constat** : « Toilette des seins » et « Crevasses » restent des propositions non validées (décision 327 ; la séance des textes vient après la relecture, décision 335). Dans la version de test, publique pour qui a le lien, elles s'affichent comme des conseils définitifs, avec leurs sources : l'étiquette « Proposition » y est éteinte, comme sur tous les écrans du test.
- **Ce que dit le guide** (tâche 6, « Dépend de ») : si la fiche n'est pas validée avant les séances, ne garder que la question « qu'est-ce que vous vous attendez à y trouver ? », sans la faire ouvrir. Mais en navigation libre (tâche 10), la personne peut l'ouvrir quand même.
- **Trois options** :
  - (a) tu valides les deux fiches d'ici vendredi ;
  - (b) la tâche 6 s'arrête avant « Ouvrez-le », et les fiches restent ouvrables en navigation libre ;
  - (c) comme (b), et, dans la version de test seulement, le texte des fiches est remplacé par « [Fiche en cours de rédaction] ».
- **Ma recommandation** : (c). Le critère de la tâche 6 (« des conseils généraux, et non le verdict de ce gel douche ») se juge déjà sur le volet « Ce que disent les recommandations sur la toilette des seins », avant d'ouvrir. Et aucun conseil de santé non relu n'est montré.

## 3. Le guide de séance : quatre retouches proposées

1. **Tâche 5, la ligne allaitement** : le critère ne vaut que pour la case « Application du produit sur le mamelon n'est pas prise en compte ». Or la consigne dit « Touchez une des cases », et l'écran en a deux : la seconde est « Produit parfumé ».
   - Proposition : « Touchez la première case sous le verdict » ; ou ajouter un critère pour « Produit parfumé » (la personne comprend que le parfum peut gêner le bébé pour trouver le sein, sans en conclure que le produit est interdit).
2. **Tâche 9, les mots** : le guide ne dit pas où trouver « Données insuffisantes » et « Non évalué ». Ils sont dans le panneau de « [Ingrédient — exemple B] » et de « [Ingrédient — exemple C] », liste des ingrédients du lait corps (parcours 2).
   - Le critère « proche de la définition du lexique » ne peut pas s'appliquer à ces deux mots : le lexique ne les définit pas. « signalé par précaution » et « augmente l'exposition aux ingrédients » n'y ont pas d'entrée propre non plus ; ils n'apparaissent que dans les définitions des niveaux.
   - Proposition : indiquer où sont les deux mots ; pour les mots sans entrée au lexique, noter la définition donnée, sans critère.
3. **§8, « Les critères sont de Claude… à valider par toi avant la première séance »** : tu as validé le guide le 09/12 (décision 326). Proposition : « validés avec le guide le 09/12 (326) ».
4. **Tâche 6** : à ajuster selon ton choix du §2.6.

Tout le reste du guide correspond aux écrans :
- les phrases des tâches 3, 4, 5, 6, 8 et 8 bis sont à l'écran mot pour mot ;
- le petit rond « i » et le rond du livre sont bien là ;
- la bulle d'aide « Touchez ce rond… » est éteinte sur le gel douche : chercher le lien fait bien partie de la tâche 6 ;
- les numéros de parcours sont ceux de la page d'accueil ;
- les durées font 53 minutes de tâches, 61 avec l'accueil et la fin.

## 4. Déjà décidé par toi : rappelé, sans proposition de changement

1. **Les cases « À savoir sur ce verdict » se lisent comme une phrase sans article** : « Application du produit sur le mamelon n'est pas prise en compte », « Produit présent à la tétée est pris en compte », « Inhalation du produit par bébé n'est pas prise en compte ». C'est la forme « sujet · état » (décision 262) avec l'accord (320).
   - L'agent propose d'ajouter l'article (« L'application… »). Je te le signale sans le recommander : c'est ta forme, et la tâche 5 l'éprouve telle quelle.
   - Seul détail hors de ta forme : le libellé lu par le lecteur d'écran met une virgule entre le sujet et le verbe (« Produit présent à la tétée, est pris en compte »). Relevé par l'agent au rendu, à corriger si tu veux.
2. **« Pas encore évalué »** et « Ficolia n'a pas encore évalué ce produit. » : ton texte (décision 60), avec la réserve déjà notée (« encore » annonce une évaluation à venir).
3. **L'accroche de l'ouverture** (« Continuer à prendre soin de soi, / sans vérifier ses flacons dix fois. ») : décision 132, avec la réserve déjà notée. C'est le premier texte que liront les testeurs.
4. **« bébé » sans article** sur le spray (« par bébé », « la peau de bébé ») : décisions 264 et 265.
5. **Le rappel « Ce n'est pas un avis médical… » dans le volet « i » des verdicts** : la question est posée à la juriste.
6. **« Choisissez la catégorie qui correspond à votre produit. »** sous le titre « Type de produit » (signalement) : décision 118, déjà notée « à harmoniser ».

## 5. Faibles : à faire si tu veux, après les séances ou à la séance des textes

- **Le lexique ne reprend pas les mots des écrans** :
  - « Verdict à actualiser » (« Ce verdict n'est plus à jour. Il s'affichera après une actualisation. ») contre « Verdict non affiché pour l'instant » et ta phrase du 09/12 ;
  - « Type à préciser » contre « Type de produit à préciser » et « Type du produit à préciser » ;
  - « Zone de tétée évaluée / non évaluée » contre les libellés des cases.
- **« Le nouveau-né se guide vers le sein à l'odeur. »** : dans le lexique et dans la source « Schaal et Marlier ». Ailleurs, on lit « un bébé » (décision 291, « on met bébé partout », qui visait « le nourrisson »). « nouveau-né » est exact pour l'étude ; à trancher.
- **« Non merci »** (photo, e-mail) : « Non, merci ».
- **Le lexique** : « par exemple solvant », « par exemple eau pour Aqua », sans guillemets, alors que la même page écrit « Le mot « parfum » ».
- **Espaces avant « : ; ? ! »** : ordinaires, pas insécables. Avec le texte agrandi, un signe peut passer seul à la ligne. Non observé.
- **Doutes de l'agent**, que je laisse à la séance des textes :
  - les dates des sources dans les fiches (`textes.md` §1.4) ;
  - le lexique qui explique comment le niveau tient compte du type de produit (`textes.md` §1) ;
  - l'historique : « Les produits scannés apparaîtront ici. » contre « Retrouvez ici les produits que vous avez consultés. » ;
  - « Marque indiquée : Marque exemple · lait corps · 7 ingrédients » : l'étiquette dit « Marque », la ligne porte plus.
- **Le plan du 03/12** (`plan.md`) parle encore du « formulaire Google » et de « prévenir les testeurs » des crochets. Les décisions 311 et 314 l'ont remplacé ; le guide fait foi. Proposition : une ligne en tête du plan, qui le dit.

## 6. Fait pendant la relecture

- **Mon outil de rejeu** (`outils/jouer-parcours-test.mjs`) : au parcours 9, il ouvrait la ligne grossesse du produit réévalué, qui n'a pas changé. Il ouvre maintenant la ligne « Allaitement · Réévalué ». La version de test n'est pas touchée. Onze parcours rejoués, 0 incident. Commit `dd9eeb6`.
- **Décision 334** (avant la relecture) : l'ingrédient signalé et la mention « produit rincé » sur les listes allaitement du gel ; canevas en version 175.

## 7. Si tu dis « ok » aux §2 et §3

Je corrige dans le dépôt (sources, puis version de test reconstruite), je rends et je regarde chaque écran touché, je vérifie et je rejoue les onze parcours, je pousse, je publie les planches sur le canevas, et je contrôle le lien en ligne. Durée estimée : une à deux heures. C'est faisable avant vendredi soir, la limite que tu as fixée pour ne plus toucher `docs/`.
