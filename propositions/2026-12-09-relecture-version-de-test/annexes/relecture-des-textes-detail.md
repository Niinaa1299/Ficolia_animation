# Relecture des textes de la version de test (`docs/`), 09/12/2026

Relecture seule : aucun fichier du dépôt n'a été modifié.

*Note de Claude, à l'enregistrement* : ce rapport est celui de l'agent, tel quel. Les fichiers `sorties/` et `captures/` qu'il cite sont des fichiers de travail de la session, non conservés dans le dépôt, sauf `sorties/crochets-par-planche.md`, copié ici (`annexes/crochets-par-planche.md`). Les constats repris dans `relecture.md` ont été vérifiés dans les fichiers ; les comptes de planches y font foi.

## 0. Ce qui a été lu, comment, et ce qui n'a pas pu être vérifié

**Lu** : les 180 planches `docs/app/*.dc.html`, `docs/index.html` (page d'accueil du test, 11 parcours), `docs/planches.json` (aucun texte affiché hors des noms de parcours, repris de l'index), `docs/app/vt.js` (barre « Parcours du test » / « Commenter cet écran »), `docs/manifest.webmanifest`.

**Méthode**
1. **Rendu** (Playwright, serveur local, réglages par défaut de la version de test, donc `statuts: false`). Pour chaque planche, on relève le texte affiché à l'ouverture et les `aria-label`. Puis on touche chaque bouton ou lien interne, sur deux niveaux (1016 touchers ; 0 erreur de page). Le texte qui apparaît est noté, avec le chemin des touchers. Résultat : 535 lignes uniques vues (`sorties/vus.txt`). Captures de contrôle dans `captures/`.
2. **Code** :
   - chaînes du gabarit `<x-dc>` (bs4, avec la condition `sc-if` qui les entoure) ;
   - chaînes du script (API du compilateur TypeScript) ;
   - comparaison avec ce qui a été vu. 86 chaînes du gabarit et 237 du script ne paraissent jamais. Ce sont surtout les étiquettes de statut masquées, les options de l'éditeur du canevas et des variantes non affichées : elles sont relues à part (§5).
3. **Contrôles** :
   - les mots interdits de `design/textes.md` §2 et les règles du §1, des §3 et §4 du brief ;
   - les restes (Proposition, provisoire, à valider, D-/T-/G-, TODO, lorem, anglais, `{{`) ;
   - la typographie (espaces, guillemets, apostrophes, points de suspension) ;
   - les variantes proches d'un même texte ;
   - l'orthographe au dictionnaire (pyspellchecker fr) ;
   - enfin, une lecture humaine des 535 lignes pour l'accord, la conjugaison, la syntaxe et le sens.
4. **Décisions** : chaque constat a été confronté aux notes du projet (note de reprise et complément, `A-FAIRE.md`, `propositions/2026-12-09-ct-1-5-phrases-figees/`, registre v7.0). Ce qui est déjà décidé ou déjà signalé est marqué **[connu]**.
5. **Accès depuis la page du test** : on suit les liens écrits en toutes lettres (`X.dc.html`), de l'index de planche en planche. 129 planches sont atteintes, 51 non (« hors liens écrits »). Une partie de ces 51 est pourtant visible : par la navigation calculée du script (par exemple l'accueil après l'ouverture), ou comme un état interne d'une planche atteinte (le parcours photo dans `E4-Photo`).

**Pas pu être vérifié**
- Les états qui demandent une saisie au clavier, un défilement, un appui long ou un minuteur, et les touchers au-delà du deuxième niveau.
- La navigation « Retour » qui dépend de la mémoire de session : mes touchers automatiques partagent cette mémoire, leurs enchaînements ne reproduisent donc pas fidèlement un parcours humain.
- Le rendu sur un vrai téléphone, texte agrandi : les retours à la ligne n'ont pas été contrôlés.
- Aucun correcteur grammatical automatique n'était disponible (LanguageTool absent, réseau limité) : la grammaire est relue à la main.
- L'accès réel des 51 planches « hors liens écrits ».

Orthographe : **aucune faute d'orthographe lexicale trouvée**.

---

## 1. Règles (brief §4, `textes.md` §1 à §3)

### 1.1 « vérifié » sur l'écran de collage — nouveau
- **Où** : `E2-Liste-Coller`. Vu à l'écran, à l'ouverture, sous « Analyser cette liste », après un défilement. Atteint depuis le parcours 6 (« Rechercher », onglet « Coller une liste »).
- **Citation** : « Le verdict portera sur la liste telle que vous l'avez collée. Pour un verdict vérifié sur l'emballage, scannez le produit quand vous l'aurez en main. »
- **Problème** :
  - « vérifié » est un mot interdit (`textes.md` §2) ;
  - la phrase promet une certitude (`T-533` (e)) ;
  - elle contredit les conditions d'utilisation (`E6-CGU`) : Ficolia « ne vérifie ces présomptions pour aucun produit », et « rien ne garantit que la version associée à un code-barres corresponde à celle du produit effectivement détenu ».
  - Le texte est une « Proposition » (décision 271).
- **Correction proposée** : « Le verdict portera sur la liste telle que vous l'avez collée. Quand vous aurez le produit en main, vous pourrez aussi le scanner. »

### 1.2 « non vérifiée sur l'emballage » — même famille, doute
- **Où** : vu à l'écran, à l'ouverture :
  - `E2-Liste-Verdict` et `E2-Liste-Allaitement` : « Verdict calculé sur une liste collée, non vérifiée sur l'emballage. »
  - `E2-Liste-Produit` : « Verdicts calculés sur une liste collée, non vérifiée sur l'emballage. »
- **Problème** : ce n'est pas une revendication. Mais l'opposition laisse entendre qu'un verdict obtenu par scan, lui, serait « vérifié sur l'emballage », ce que les conditions démentent. Le modèle a été accepté par la porteuse (271) ; les textes sont des « Propositions ».
- **Correction proposée** : « Verdict calculé sur la liste que vous avez collée. » (et au pluriel : « Verdicts calculés… »).

### 1.3 Photos : « pas de verdict tout de suite » — nouveau
- **Où** :
  - à l'ouverture : `E4-Photo` et `E4-Photo-Liste` ;
  - après un toucher : `E4-Photo-CameraRefusee`, `-Echec`, `-Face`, `-Ingredients`, `-Relecture`.
  - Vu à l'écran. Atteint dans le parcours 7 (« Ajouter ce produit »).
- **Citation** : « Ficolia ne donne pas de verdict tout de suite : la liste doit d'abord être lue et vérifiée. »
- **Problème** :
  - « pas… tout de suite » annonce un verdict à venir (brief §4, « Aucune promesse » ; dossier §5.7) ;
  - le texte va contre `L-7` (« une photo contribuée ne produit jamais de verdict pour celle qui l'a prise », `etats.md` §3) ;
  - « vérifiée » est dans la liste du §2.
  - C'est un texte de Claude, en attente de la juriste (note de reprise, l. 2265).
- **Correction proposée** : « Envoyer ces photos ne donne pas de verdict. »

### 1.4 L'accroche de l'ouverture — [connu]
- **Où** : `E1-Ouverture-Arbre` (parcours 1) et `E1-Ouverture-Arbre-Reduit`. Vu à l'écran.
- **Citation** : « Continuer à prendre soin de soi, » / « sans vérifier ses flacons dix fois. »
- **Problème** : la fin promet qu'il n'y aura plus à vérifier (`T-533` (e) ; aucune revendication, `textes.md` §1.5). Retenue par la porteuse (décision 132), avec la réserve déjà notée. Je le rappelle seulement parce que c'est le premier texte que liront les testeuses.

### 1.5 « pas encore évalué » — [connu]
- **Où** : vu à l'écran, à l'ouverture :
  - `E3-SansVerdict-NonEvalue` : « Ficolia n'a pas encore évalué ce produit. » ;
  - étiquette « Pas encore évalué » : `E5-Historique`, `E5-Historique-Reevalue` (parcours 9), `-Reevalues`, `-Attente`, `-TypeAPreciser` ;
  - le lexique (`E6-Methode-Lexique`).
- **Problème** : « encore » annonce une évaluation à venir (brief §4). C'est le texte de la porteuse (décision 60), avec ce point d'attention déjà noté (`T-81`, `L-7`).

### 1.6 « bébé » sans déterminant — [connu]
- **Où** : `EA-Verdict-Spray`, vu à l'écran (hors des 11 parcours) :
  - cases : « Inhalation du produit par bébé », « Dépôt du produit sur la peau de bébé » ;
  - volet : « Ce verdict ne tient pas compte du produit déposé sur la peau de bébé. »
- **Problème** : se lit comme « votre bébé » (`D-114` C1). Décisions 264 et 265 de la porteuse ; l'écart est déjà tracé.

### 1.7 Le rappel général près du verdict — [connu]
- **Où** :
  - « Ce n'est pas un avis médical. Pour toute question de santé, adressez-vous à un professionnel de santé. » : dans le volet « i » des écrans de verdict (31 planches, après le toucher « Information sur ce niveau ») ;
  - « Pour toute question de santé, adressez-vous à un professionnel de santé. » : à la fin du panneau d'un ingrédient (`EA-Ingredients-Baume` à l'ouverture, les autres listes après un toucher).
- **Problème** : `textes.md` §1.7 dit « jamais sur un écran de verdict ». La question est posée à la juriste (J3, J18, J19 ; note de reprise, l. 950). Le panneau termine par le rappel par construction (note, l. 180).

### 1.8 Dates de sources dans les fiches — doute
- **Où** : vu à l'écran ; les parcours 4 et 5 ouvrent ces fiches.
  - `E6-Fiche-Crevasses` : « Source : ANAES, recommandations sur l'allaitement maternel, 2002 » et « Source : revue Cochrane sur les douleurs des mamelons, 2014 » ;
  - `E6-Fiche-ToiletteSeins` : « Source : ANAES, recommandations sur l'allaitement maternel, 2002 ».
- **Problème** : `textes.md` §1.4 (`D-52`) n'autorise la date d'une source que dans le panneau d'un ingrédient. Ces dates sont de même nature, et la tension `D-52` / `D-158` est déjà relevée (note, l. 1139). À confirmer, pas à corriger d'office.

### 1.9 Le lexique dit comment le niveau s'établit — doute
- **Où** : `E6-Methode-Lexique`, vu à l'écran.
- **Citation** : « Le niveau tient compte du type de produit : un même ingrédient n'expose pas de la même façon dans un produit rincé et dans un produit laissé sur la peau. »
- **Problème** : `textes.md` §1 dit de « ne rien écrire sur la manière dont les verdicts sont établis » (question ouverte, `D-116`, `T-534`, `T-551`). C'est un texte de Claude. Les phrases figées du verdict (« ce type de produit augmente l'exposition… », CT-1.5) vont déjà dans ce sens : la règle a peut-être évolué. Doute, à confirmer.

---

## 2. Fautes (grammaire, ponctuation, typographie)

### 2.1 Déterminant manquant dans les cases « À savoir sur ce verdict » — nouveau, à corriger avant le test
Sur la case, le libellé et l'état en gras se lisent d'une traite. Ensemble, ils forment une phrase sans article. Le titre du volet (après un toucher) et l'`aria-label` répètent la même phrase. Vu à l'écran (captures `E1-Allaitement_Application_du_produit.png`, `EA-Verdict-Spray.png`, `EA-Verdict-Spray_Inhalation.png`).

- « Application du produit sur le mamelon » + « n'est pas prise en compte » :
  - à l'ouverture : `E1-Allaitement` (parcours 3), `E2-Allaitement`, `E2-Liste-Allaitement`, `E5-Allaitement`, `E5-Allaitement-Reevalue`, `EA-Verdict-Lait-Sous`, `EA-Verdict-Spray` ;
  - hors liens écrits : `EA-Verdict-Gel-Source`, `EA-Verdict-Lait-Orange` ;
  - titre du volet : « Application du produit sur le mamelon n'est pas prise en compte ».
- `EA-Verdict-Spray` :
  - « Inhalation du produit par bébé n'est pas prise en compte » ;
  - « Dépôt du produit sur la peau de bébé n'est pas pris en compte ».
- `EA-Verdict-Baume-Jaune` (parcours 4) et `EA-Verdict-Baume-Vert` :
  - « Produit présent à la tétée » + « est pris en compte » ;
  - titre du volet : « Produit présent à la tétée est pris en compte » ;
  - `aria-label` : « Produit présent à la tétée, est pris en compte » (virgule entre le sujet et le verbe).

**Correction**, au choix :
- (a) **Ajouter le déterminant** : « L'application du produit sur le mamelon n'est pas prise en compte », « L'inhalation du produit par bébé n'est pas prise en compte », « Le dépôt du produit sur la peau de bébé n'est pas pris en compte », « Le produit présent à la tétée est pris en compte ».
- (b) **Garder le libellé nominal** et un état sans verbe : « Application du produit sur le mamelon · non prise en compte » ; « Produit présent à la tétée · pris en compte ». C'est la forme « Sujet · état » de la décision 264.
- Dans tous les cas, retirer la virgule de l'`aria-label`.

### 2.2 « Non merci »
- **Où** :
  - à l'ouverture : `E4-Photo-Courriel` ;
  - après « Recevoir un e-mail » : `E4-Photo-Envoyees`, `E4-Photo-Echec`, `E4-Photo-Relecture`.
- **Problème** : il manque la virgule de l'interjection. Ailleurs, la virgule est là : « Oui, c'est un lait corps », « Non, choisir le type ».
- **Correction** : « Non, merci ». Faible.

### 2.3 Mots cités sans guillemets dans le lexique
- **Où** : `E6-Methode-Lexique`.
- **Citations** : « Le rôle de l'ingrédient dans le produit, par exemple solvant. » ; « Le nom de l'ingrédient dans la langue de tous les jours, par exemple eau pour Aqua. »
- **Problème** : ni guillemets ni italique, alors que la même page écrit « Le mot « parfum » figure… ».
- **Correction** : « par exemple « solvant » » ; « par exemple « eau » pour « Aqua » ». Faible.

### 2.4 Espaces sécables devant la ponctuation haute — systématique
- **Constat** : 67 des lignes vues ont une espace ordinaire devant « : ; ? ! » ou à l'intérieur des guillemets. Seule la bulle de l'échelle (`E1-Aide-Echelle`, `E1-Aide-Info`) a des espaces insécables.
- **Problème** : quand le texte est agrandi, une ponctuation peut passer seule en début de ligne. Rien de tel n'a été vu sur les captures, et aucune règle du projet ne l'impose. Faible.

---

## 3. Incohérences d'un écran à l'autre

### 3.1 Les mots du lexique ne sont pas ceux des écrans
Tout est vu à l'écran.
- **Verdict non affiché** :
  - lexique : « Verdict à actualiser » ;
  - écrans : « Verdict non affiché pour l'instant » (`E3-Verdict-ActualiserHorsLigne`, parcours 8 ; `E3-Verdict-Actualiser` ; `E3-Ingredients-Actualiser`).
- **Type à préciser**, trois formes :
  - lexique : « Type à préciser » ;
  - `E3-Produit-TypeAPreciser` : « Type de produit à préciser » ;
  - `E5-Historique-TypeAPreciser` : « Type du produit à préciser ».
  - Correction : « Type de produit à préciser » partout.
- **Les cases du verdict allaitement** :
  - lexique : « Zone de tétée évaluée », « Zone de tétée non évaluée », « Inhalation par le bébé non évaluée », « Contact rapproché non évalué » ;
  - cases du verdict : « Produit présent à la tétée · est pris en compte », « Application du produit sur le mamelon · n'est pas prise en compte », « Inhalation du produit par bébé · … », « Dépôt du produit sur la peau de bébé · … ».
  - Le dernier écart (`D-259`) est déjà « à trancher » dans `A-FAIRE.md` ; les trois autres sont du même ordre.
  - Une testeuse qui cherche au lexique le mot lu sur le verdict ne le trouve pas.

### 3.2 « catégorie » au lieu de « type » — [connu]
- **Où** : `E4-Signalement-Types` (à l'ouverture), `-Type` et `-TypeChoisi` (après un toucher). Probablement atteint dans le parcours 10 (« Le type de produit est faux », puis « Choisir dans la liste »).
- **Citation** : « Choisissez la catégorie qui correspond à votre produit. », sous le titre « Type de produit ».
- **Problème** : partout ailleurs, l'application dit « type ». Déjà noté « à harmoniser » (décision 118).
- **Correction** : « Choisissez le type qui correspond à votre produit. »

### 3.3 Deux phrases de présentation
- **Où** :
  - accueil (`E1-Ouverture-Arbre`, parcours 1 ; `E1-Accueil-Bienvenue`) : « Ficolia informe sur la composition des cosmétiques au regard de la grossesse et de l'allaitement. » ;
  - `E6-Methode` : « Ficolia informe sur la composition d'un produit cosmétique pendant la grossesse et l'allaitement. »
- **Problème** : l'objectif en une phrase reste à écrire (cap §4). Pour le test, une seule formulation serait plus nette. Faible.

### 3.4 Ce que contient l'historique — doute
- **Où** :
  - `E5-Historique-Vide` : « Les produits scannés apparaîtront ici. » (texte acté, `D-114` C3) ;
  - bulle `E1-Aide-Historique` : « Retrouvez ici les produits que vous avez consultés. » ;
  - `E5-Reglages` : « Les produits consultés… ».
- **Problème** : si un produit trouvé par la recherche entre aussi dans l'historique, la phrase actée est inexacte. Signalé seulement, puisqu'elle est actée.

### 3.5 « Marque indiquée » porte plus que la marque
- **Où** : `E2-Liste-Produit`.
- **Citation** : « Marque indiquée : Marque exemple · lait corps · 7 ingrédients ».
- **Problème** : l'étiquette porte aussi le type et le nombre d'ingrédients. Sur `E2-Liste-Verdict`, la même ligne est sans étiquette.
- **Correction** : « Marque indiquée : Marque exemple », et « Lait corps · 7 ingrédients » sur une autre ligne. Faible.

### 3.6 Singulier et pluriel, pour le lecteur d'écran seulement
- **Où** : onglet Historique de `E5-Scan-Alertes` (hors liens écrits).
- **Problème** : le texte masqué dit « , un changement à voir » (singulier), alors que le bandeau dit « Des verdicts de votre historique ont été mis à jour. » (pluriel).
- **Correction** : « , des changements à voir » quand il y en a plusieurs. Faible.

### 3.7 « Ficolia » ou « nous » — observation, pas une faute
- **« Ficolia »** : « Ficolia n'a pas encore évalué ce produit », « Ficolia vous répond par e-mail ».
- **« nous »** : « Nous ne connaissons pas ce produit » (acté), « Ce code-barres ne figure dans aucune de nos bases de données », « s'il nous est toujours inconnu », « Merci de nous le dire. », « Nous sommes désolés que cela vous soit arrivé. », « pas dans notre liste », « la plus récente que nous connaissons ».
- À garder en tête si le test fait réagir.

---

## 4. Restes de travail visibles

### 4.1 « Proposition · » sur l'écran de collage — nouveau, à corriger avant le test
- **Où** : `E2-Liste-Coller`, ligne 60 de la source. Vu à l'écran, à l'ouverture, sous le texte d'aide, après un défilement.
- **Citation** : la pastille en tirets « Proposition · [Prototype : liste d'exemple déjà collée ; le nom et la marque sont envoyés : à soumettre à la juriste] ».
- **Problème** :
  - la pastille est affichée sans condition, hors de `{{showStatus}}` ;
  - c'est la seule étiquette de statut visible dans la version de test : les autres (« Texte provisoire », « Phrase validée (CT-… ) »…) sont masquées par `statuts: false` ;
  - le contrôle `outils/verifier-version-test.mjs` ne la voit pas, parce que sa liste `STATUTS` (l. 64) ne contient pas « Proposition ».
- **Correction** :
  - mettre la pastille sous `{{showStatus}}`, ou au moins retirer « Proposition · » (le crochet seul suit la décision 314) ;
  - ajouter « Proposition » à `STATUTS`.

### 4.2 Des références du registre dans des crochets — pour information
Ce ne sont pas des défauts (crochets). Mais le brief dit que les références « ne s'affichent jamais à l'écran » :
- « [Ce qui est en cause pour le parfum (noté 1, D-306, D-307) — texte à rédiger avec la toxicologue (D-68)] » : panneau de « Contient du parfum », dans 10 listes d'ingrédients, après un toucher (parcours 2) ;
- « [Raison propre à la zone de tétée — à rédiger (G5.1)] » : `EA-Verdict-Baume-Incomplet`, à l'ouverture, hors parcours.

La décision 314 garde les crochets visibles : retirer les seules références est à ton choix.

### 4.3 Ce qui n'a pas été trouvé
- Aucun « TODO », « lorem », « undefined », « {{ », « Texte provisoire » ni « à valider » visible.
- Aucun anglais, hors les noms INCI et la boîte de dialogue Android imitée (« Lorsque vous utilisez l'appli », « Uniquement cette fois-ci »), qui recopie le système.

---

## 5. Dans le code seulement (jamais vu dans la version de test)

- **`E3-SansVerdict-*`**, variante « Cause inconnue » du service indisponible :
  - titre « Ficolia est indisponible », et « Le service ne répond pas pour le moment… » ;
  - `etats.md` §8 : c'est le service qui est indisponible, pas l'application.
  - La variante affichée est « Ficolia fait une pause. » (décision 55). Si cette variante sert un jour : « Le service est indisponible ».
- **`E7-Verdict`** (îlot hors liens écrits) :
  - anciennes phrases de niveau : « Aucun ingrédient évalué n'appelle d'attention particulière durant la grossesse, dans ce type de produit. », etc. Elles sont antérieures aux phrases figées (« durant » contre « pendant » ailleurs).
  - `E7-Fiche` (vu) : « Ce n'est pas un avis médical. », sans la seconde phrase du rappel.
- **`E1/E2-Verdict-Gel`, niveau 4** : « Un ingrédient de ce produit est interdit dans les cosmétiques. » C'est « interdit » au sens réglementaire, pas comme jugement de l'application : conforme au §2.
- **Options de l'éditeur du canevas** (« 3 s (proposition, 29/10) », « Phrase validée (CT-1.2, … », « Catalogue embarqué (proposition, 25/11) »…) et commentaires : seulement dans le panneau des réglages, absent de la version de test.

## 6. Vérifié, conforme (pour éviter une seconde relecture)

- « interdit » dans le lexique, niveau 4 (« il est interdit dans les cosmétiques ou officiellement déconseillé ») : c'est un statut réglementaire.
- « Ficolia vous préviendra si ce produit est publié. » et « Si le produit est publié, vous le retrouverez en le scannant. » : avec « si » (`T-81`, décision 103).
- « Ficolia fait une pause. » : décision 55 ; le corps du texte nomme le service.
- « Pour ce type de produit, un ingrédient est signalé par précaution. » (spray) : phrase figée le 09/12 (321).
- « Soin anti-vergetures » en tête de la question du type : voulu (`T-442`).
- « e-mail » (décision 146).
- `docs/index.html`, `planches.json`, la barre du test (`vt.js`) : aucun défaut.

## 7. Textes entre crochets, pour information

Les crochets suivent la décision 314 : visibles, sans avertissement. Ce ne sont pas des défauts.
- Liste exhaustive par planche : `sorties/crochets-par-planche.md` (80 planches).
- Liste regroupée par texte : `sorties/crochets-groupes.md` (60 textes distincts).
