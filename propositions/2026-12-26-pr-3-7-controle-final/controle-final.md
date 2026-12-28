# PR-3.7 : contrôle final et relecture des textes déposés

Séance du samedi 26/12/2026, ouverte par la tâche planifiée `trig_01TBUTqwXv28ZhqAqe6W4tmh` (ta demande du 24/12 : « correspondra à PR3 .7 »). Ce document rassemble :
- le contrôle final de la tâche 3.25 (§1) ;
- l'avis des skills de design (§2), en séparant les règles du projet et le goût ;
- la liste des textes déposés pendant PR-3.13 et après (§3) ;
- ce qui reste à trancher (§4) et les limites (§5).

**Aucune planche n'a été modifiée, et rien n'a été mis sur le canevas.** La validation du contrôle (`PR-3.8`, tâche 3.26) et les coches du planning restent à toi.

## 0. Avant tout : R1 et R3

- **R1** : le canevas se lit (version `1798272815-bd1c`, 261 fichiers).
- **R3** : j'ai comparé par empreinte les 259 fichiers du projet au dépôt, ou aux copies de `outils/preparer-publication.py` pour les planches à ressources. Tous sont identiques.
  - La version a changé depuis ma dernière mise à jour (`1798243042-e0a4`) sans qu'aucun fichier ne change : sans doute un réglage d'affichage.
  - Aucun commentaire nouveau : le dernier fil date du 09/12.
  - Rien à rapatrier.

## 1. Le contrôle final (tâche 3.25)

Outil écrit pour la séance : `outils/verification/controle-final.mjs`, passé sur les 221 planches. Résultats bruts : `resultats-controle.json`. Passe complémentaire d'accessibilité : `passe-accessibilite.mjs` → `resultats-accessibilite.json`.

| Critère | Résultat |
| --- | --- |
| Erreurs au rendu | aucune sur 221 planches, ni au rendu normal ni en texte agrandi |
| Mots interdits (`design/textes.md` §2), promesses, neutralité | rien dans les textes affichés. Un point à confirmer : « interdit dans les cosmétiques » (ci-dessous) |
| Contraste du texte (4,5:1) | aucun échec sur le texte visible. Une seule alerte, fausse : « 4 produits », message réservé aux lecteurs d'écran et masqué à l'œil |
| Zones à toucher (48 × 48 px) | 1 877 mesurées, **401 en dessous** (65 cas distincts), presque toutes à 44 px, l'ancienne règle |
| Texte agrandi (200 %) | **la bulle de l'échelle couvre toujours l'arc et le nom (3.6d)** ; la carte du produit coupe sa dernière ligne sur 13 planches ; les écrans de confirmation ne défilent pas |
| Mouvement réduit | respecté : rien ne bouge, sauf l'ouverture, réglée exprès sur « Normal » pour le canevas |
| Liens et boutons | aucun lien vers une planche absente, aucun gestionnaire introuvable ; les boutons sans action sont attendus |
| Cohérence des copies d'un gabarit | **deux écarts réels**, dont un que le lot 8 n'a pas vu |

### 1.1 Mots interdits, promesses, neutralité

La recherche porte sur les sources, tous états compris, et pas seulement sur l'état affiché. Les planches de trace (`E0-Trace-*`) citent la liste du dossier : c'est normal.

- **Des occurrences, mais aucune à corriger** :
  - notes de travail entre crochets (« [… à rédiger avec la toxicologue] ») ;
  - « la liste doit être lue et vérifiée » : ta décision 152 ;
  - « Verdict calculé sur une liste collée, non vérifiée sur l'emballage » : liste collée, cas ouvert (CA2-O6), déjà relevé à la relecture du 09/12.
- **À confirmer** : « Un ingrédient de ce produit est interdit dans les cosmétiques. » (`E1-Verdict-Gel`, `E2-Verdict-Gel`, et l'ancienne phrase dans le code de 24 écrans) et « il est interdit dans les cosmétiques » (`E6-Methode-Lexique`).
  - C'est un fait réglementaire, pas un jugement de l'application.
  - Mais les avocats réservent « interdit » aux situations juridiquement vérifiées (18/12, II.1).
  - Tu as laissé CT32-D13 tel quel le 23/12.
- **Promesses et neutralité** : aucune formule qui suppose une grossesse en cours ou un bébé né. « Il sera analysé dès que le service reviendra » annonce le traitement du scan, pas une évaluation.

### 1.2 Zones à toucher

| Taille | Éléments (nombre de planches) |
| --- | --- |
| 44 × 44 | retours « Retour au produit » (58), « Retour au scan » (32), « Retour au verdict » (24), « Retour au menu » (12), « Retour » ; « i » du verdict (48) ; « Fermer » (11) ; « Retour au choix » (11) ; son et lampe du scanner (10 chacun) ; petit rond « Crevasses » (5) |
| … × 44 | « Signaler une erreur » 156 × 44 (54) ; interrupteurs des réglages 60 × 44 (4) ; « Modifier » (12) ; « Contient du parfum » (11) ; « Compris » (6) ; cases de la zone de tétée ; liens des pages légales, etc. |
| 192 × 46 | « Saisir le code-barres » (10) |
| 17 à 25 × 22 | **« 15 » et « 112 », liens dans la phrase** (`E4-Signalement-Reaction`, `E6-Fiche-DejaUtilise`). Le critère WCAG 2.5.8 excepte les liens dans une phrase, mais ce sont des numéros d'urgence |

- **La planche des règles** (`E0-Fondations`) dit encore « Au moins 44 × 44 px. ».
- **Ampleur d'un passage à 48 px** : les tailles de 44 px se trouvent dans le code d'environ 205 planches (plus de 2 000 réglages, dont certains ne sont pas des zones à toucher). C'est un lot à part : changer seulement ce qui se touche, puis rendre et comparer toutes les planches.

### 1.3 Texte agrandi

- **Comment c'est testé** :
  - 54 planches ont le réglage « Très grand (200 %) », utilisé tel quel ;
  - les 167 autres sont testées en simulation (toutes les polices doublées) ; ce résultat n'est qu'indicatif, car ces planches n'ont jamais été dessinées pour 200 % ;
  - captures : `capture-1-texte-200-bulles-et-cartes.png`, `capture-2-texte-200-confirmations.png`.
- **Défauts vus avec le réglage de la planche** :
  - **3.6d, toujours là** : la bulle de l'échelle (`E1-Aide-Echelle`) et celle du « i » (`E1-Aide-Info`) ne grandissent pas. Elles couvrent le nom du produit et l'arc. Même chose pour la bulle « Touchez ce rond… » (`EA-Verdict-Baume-Jaune`).
  - **La carte du produit coupe sa dernière ligne**, la marque et la contenance (« Marque essai · 15… ») : 8 planches `EA-Verdict-Baume-*`, 4 `E5-Echelle-*`, `E7-Verdict`.
- **En simulation** :
  - les écrans de confirmation ne défilent pas (`E4-Signalement-Envoye`, `E6-Ecrire-Envoye`, `E4-Photo-CourrielOk`, `E4-Photo-Envoyees`…) : le bas passe sous la barre d'onglets ;
  - la bulle d'aide du menu sort de l'écran, et « Compris » est coupé (`E1-Aide-Menu`) ;
  - les libellés de la barre d'onglets se chevauchent.

### 1.4 Mouvement réduit

- **Avec « réduire les animations » demandé par le téléphone** : rien ne bouge sur 220 planches.
- **La seule exception, voulue** : l'ouverture « l'arbre et la figue » (`E1-Ouverture-Arbre`). Son réglage « mouvement » est forcé sur « Normal » pour qu'on la voie sur le canevas. Sa valeur « Réduit » ne bouge plus, et une planche dédiée la montre (`E1-Ouverture-Arbre-Reduit`).
- **Les 63 planches qui ont un réglage réduit** : rien ne bouge avec ce réglage.
- **11 vidéos jouent en boucle au rendu par défaut** : c'est le choix d'affichage du canevas. Dans l'application, elles jouent une fois puis se figent (brief §4, WCAG 2.2.2).
- **Clignotements** : non mesurés. Aucune animation rapide n'est connue.

### 1.5 Liens et boutons (`outils/verifier-liens.py`)

- **Liens** : aucun ne pointe vers une planche absente, et chaque planche a un lien sortant. Seul `E0-Plan`, le point de départ, n'est atteint par aucun lien.
- **Barre d'onglets** : celle des écrans du scanner mène à l'historique de l'état montré. Ce sont des variantes voulues.
- **Boutons sans action, tous attendus** :
  - « Accès à la caméra » et « Adresser une plainte à la CNIL » : réglages du téléphone et site de la CNIL, non simulés ;
  - les exemples de la planche des règles ;
  - « Coller », dans la liste collée, cas encore ouvert.

### 1.6 Cohérence des copies d'un gabarit

- **Méthode** : 27 groupes de copies sont identiques une fois neutralisées les différences voulues :
  - les liens propres à chaque écran ;
  - les noms de fichier ;
  - l'onglet actif selon le parcours ;
  - les clés de mémoire.
- **Écart 1, antérieur au lot 8 et que le lot 8 n'a pas vu (D35)** : « Type de produit à préciser » n'est que dans `E5-Historique-TypeAPreciser` et les trois `E3-Produit-Type*`.
  - Avant le lot 8, `E5-Historique-TypeAPreciser` portait déjà « Type du produit à préciser », et les autres copies « Type à préciser » (décision 156). Le lot 8 a corrigé la forme relevée par CT-3.2 là où elle était (vérifié dans l'historique git).
  - « Type à préciser » reste dans les 8 autres copies de l'historique, dans `E5-Produit`, `E5-Produit-Reevalue` et dans le lexique (`E6-Methode-Lexique`).
- **Écart 2, mineur** : le titre « De quel type de produit s'agit-il ? » a une largeur forcée à 368 px dans `E3-Question-Recherche` et `E2-Liste-Type`.
  - Il y tient sur une ligne, collé au bord droit, sans marge.
  - Dans `E3-Question`, il passe sur deux lignes.
- **Les autres écarts sont voulus** :
  - le drapeau « allaitement » du signalement ;
  - la mention de `E3-Produit-AutreVersion` ;
  - le sélecteur de la liste collée, absent de l'écran du gel douche ;
  - les variantes « pour mémoire » (`E1-Ingredients-Idee*`, `E5-Echelle-*`, `E5-Info-*`).

## 2. L'avis des skills de design

Les skills ont servi à vérifier et à critiquer, pas à redessiner (R6, brief §4).

### 2.1 Accessibilité (`design:accessibility-review`, WCAG 2.1 AA)

**Ce qui tient**, mesuré sur les 221 planches :
- noms accessibles : aucun bouton ni lien sans nom. Les interrupteurs des réglages sont nommés par leur intitulé (`aria-labelledby`) ;
- images : aucune sans texte de remplacement. Les 19 vidéos sont masquées aux lecteurs d'écran, et l'état est dit en texte ;
- langue : `fr` partout ;
- titres : un seul titre principal par écran, aucun saut de niveau. Seules les deux planches de l'ouverture n'en ont pas, pendant l'animation ;
- focus visible : la règle est présente dans les 211 planches d'application. Le contour retiré sur le titre de l'accueil est voulu, car ce titre reçoit le focus pour être lu ;
- contraste du texte : voir §1.

| # | Constat | Critère | Gravité | Relève de |
| --- | --- | --- | --- | --- |
| A1 | 401 zones à toucher sous 48 × 48 px | ta décision du 25/12 (WCAG demande 24 px en 2.5.8 de la version 2.2, et 44 px en 2.5.5, niveau AAA) | 🟡 | règle du projet |
| A2 | Bulles d'aide et carte du produit en texte agrandi (§1.3) | 1.4.4, `T-220`, `T-559` | 🟡 | règle du projet |
| A3 | « 15 » et « 112 » : 17 à 25 × 22 px | 2.5.8 (exception de la phrase), règle des 48 px | 🟢 | règle du projet, et importance des numéros d'urgence |
| A4 | Bords des cartes et des boutons en `#E7E1DA` : 1,3:1 sur blanc | 1.4.11 ne l'exige pas quand le texte désigne le contrôle | 🟢 | goût : on voit moins bien où toucher (c'est la question des styles en cours) |
| A5 | Pas de repère « contenu principal » (`main`) | 1.3.1 | 🟢 | sans objet dans le prototype ; à prévoir dans l'application (`Semantics` en Flutter) |

**Limites** : pas de navigation au clavier ni d'essai avec un vrai lecteur d'écran (VoiceOver, TalkBack). C'est à faire sur l'application Flutter.

### 2.2 Cas limites (`skills-main:break-ui`)

**Méthode** : des données défavorables mais réalistes, posées dans une copie en mémoire. Les sources ne sont pas touchées (`cas-limites.mjs`, capture `capture-3-cas-limites-donnees.png`). Les valeurs testées :
- un nom de 98 caractères : « Lait corps nourrissant réparateur intense au beurre de karité, peaux très sèches à atopiques » ;
- une marque longue : « Laboratoires Dermo-Cosmétiques de Saint-Gervais-les-Bains » ;
- une contenance de lot : « 2 × 400 ml + 100 ml offerts » ;
- une marque d'une lettre ;
- une adresse e-mail de 72 caractères ;
- un nom INCI long et réel : « Polyglyceryl-4 Diisostearate/Polyhydroxystearate/Sebacate ».

| # | Gravité | Ce qui casse | Correction proposée |
| --- | --- | --- | --- |
| B1 | **Cassé** | Dans les listes (résultats de recherche, historique, choix entre deux produits : 21 planches), la contenance ne passe jamais à la ligne. Elle écrase le nom, qui se lit lettre par lettre | style de `{{item.contenance}}` (`flex-shrink: 0; white-space: nowrap`) : poser la contenance sous la marque, ou la laisser passer à la ligne dans une largeur maximale. **À choisir (§4)** |
| B2 | Laid | Écrans de confirmation sans défilement : avec une longue adresse, le bas passe sous la barre d'onglets (`E4-Photo-CourrielOk`). Même défaut qu'en texte agrandi | une zone qui défile, comme les autres écrans |
| B3 | Fragile | Aucune longueur maximale décidée pour les noms de produit | à fixer pour l'application : le nom en entier sur l'écran produit, deux lignes au plus dans les listes ? |

- **Ce qui a tenu** :
  - le nom long sur l'écran produit, le verdict et les ingrédients (retour à la ligne, la jauge reste en place) ;
  - le nom INCI long et l'adresse longue ;
  - les listes vides (recherche sans résultat, historique vide) ;
  - le singulier « 1 produit ».
- **Pas testé** :
  - la largeur de 320 px, car les planches sont fixées à 390 ;
  - le double geste.

### 2.3 Critique d'ensemble (`design:design-critique`)

J'ai regardé 16 écrans : accueil, scanner, produit, deux verdicts, ingrédients, recherche, historique, réglages, menu, deux écrans sans verdict, avis de service, produit suspendu, signalement, photos.

- **Ce qui marche** :
  - le verdict attire l'œil en premier, et la jauge reste un repère secondaire ;
  - les écrans d'onglet (bandeau aubergine) se distinguent bien des écrans de détail (fond blanc) ;
  - la barre d'onglets ne bouge pas ;
  - les titres sont courts ;
  - les écrans sans verdict sont sobres, ni rassurants ni alarmants.
- **Règle du projet, à trancher** : **la figue de l'onglet « Menu » se voit sur les écrans de verdict, des ingrédients et du produit.**
  - D-115 : « Ni figue, ni logo, ni couleur de marque près d'un verdict ».
  - Ta décision 79 (07/10) n'admet que l'onglet actif en aubergine. Je n'ai trouvé aucune décision sur l'icône du Menu (décisions 8, 16, 123).
  - Deux voies : l'admettre et le tracer comme écart, ou donner au Menu une icône neutre.
- **Goût** :
  - les mentions de statut (« Textes provisoires », « Proposition ») encombrent les écrans. Le réglage « statuts » les coupe : penser à les couper pour les tests ;
  - le grand vide sous le texte de « Ficolia installe son catalogue » est sobre ; pas de figue, par règle ;
  - les bords à 1,3:1 (A4).

### 2.4 Textes d'interface (`design:ux-copy`)

Son avis est donné texte par texte au §3, dans la colonne « Avis ». **R** = règle du projet ; **G** = goût ou clarté. Toute formulation nouvelle est une **Proposition**.

## 3. Les textes déposés pendant PR-3.13 et après, par écran

Statut de tous : provisoire, sauf mention contraire. Sources : `prototype/A-FAIRE.md`, mises à jour du 23 au 25/12 ; captures dans `propositions/2026-12-23-pr-3-13-lot-1/`.

### Réglages (`E5-Reglages` et ses 3 copies)

| Texte exact | Source | Avis |
| --- | --- | --- |
| « Copier l'historique dans la sauvegarde » ; « La copie n'est faite que si la sauvegarde du téléphone est chiffrée. Sans copie, l'historique et ses alertes restent sur ce téléphone : ils ne suivent pas un changement de téléphone, même par transfert direct. » | lot 1 ; 8 A (03/12) ; décision 7 du 09/12 | G : « chiffrée » est un mot technique, et on ne sait pas toujours si sa sauvegarde l'est. À observer pendant les tests |
| « Envoyer un rapport en cas d'erreur » ; « Si l'application rencontre une erreur, Ficolia reçoit sa description technique, la version du système et le modèle du téléphone. Jamais le nom d'un produit, ce que vous écrivez ni votre historique. » ; désactivé par défaut | lot 1 ; décision 7 du 09/12 | rien à redire |
| « Envoyer des statistiques d'utilisation » ; « Ficolia reçoit des totaux, comme le nombre de scans et les niveaux affichés. Ils servent à mesurer le bon fonctionnement de l'application et à repérer les difficultés d'usage. Jamais le nom d'un produit, ce que vous écrivez ni votre historique. » ; lien « Le détail des totaux, dans la politique de confidentialité » ; actif par défaut | lot 8 ; ta réponse du 24/12 | G : **Proposition** « Jamais le nom d'un produit, ni ce que vous écrivez, ni votre historique. » (plus net ; même chose pour le rapport d'erreur) |
| « Vos données » : « Politique de confidentialité » (« Ce que Ficolia reçoit, pourquoi et combien de temps. ») ; « [Retirer un envoi (un signalement, des photos) — selon la réponse des avocats (LT-Q4)] » ; « Exercer vos droits » (« Pour obtenir une copie de ce que Ficolia a reçu de vous, le faire corriger ou effacer, écrivez à [adresse dédiée]. ») ; « Adresser une plainte à la CNIL » (« Si vous estimez que vos droits sur vos données ne sont pas respectés. ») | 25/12 ; LT-Q4 ; JU-7.3 | rien à redire ; « Retirer un envoi » attend les avocats |
| Confirmation d'« Effacer l'historique » : « Les avertissements par e-mail en attente seront annulés. » | lot 5 ; décision 13 du 16/12 | G : voir « avertissement », plus bas |

### Saisir le code (`E1-Code`) et choisir le produit (`E3-Code-DeuxProduits`)

| Texte exact | Source | Avis |
| --- | --- | --- |
| « Les 8, 12, 13 ou 14 chiffres imprimés sous le code-barres. » | lot 1 ; RF-2, D6 | clair |
| « Choisir le produit » ; « Le code 04120179 correspond à deux produits. » ; « Choisissez celui que vous avez en main. » ; « Aucun des deux » | lot 1 ; RF2-R11 (01/12) | clair |

### Caméra, Android (`E3-Scan-InfoAndroid`)

| Texte exact | Source | Avis |
| --- | --- | --- |
| « La caméra lit le code-barres » ; « Ficolia utilise la caméra pour lire le code-barres d'un produit, et pour le photographier si vous choisissez de l'ajouter. » ; « L'image est lue sur ce téléphone et n'en sort pas. Si Ficolia ne connaît pas le produit, son code lui est envoyé. » ; « Les photos d'un produit ne partent que si vous les envoyez. » ; « Votre téléphone va ensuite vous demander l'autorisation. » ; « Autoriser la caméra » ; « Pas maintenant » | lot 2 ; PU12-D1, PU12-D6 ; aux avocats (question 1.17) | G : « Autoriser la caméra » précède la fenêtre du téléphone, qui demande elle aussi d'autoriser : deux « autoriser » de suite. **Proposition** « Continuer », qui dit que la vraie autorisation vient ensuite. G : « son code lui est envoyé » : « lui » renvoie mal à Ficolia ; **Proposition** « son code est envoyé à Ficolia ». R : « n'en sort pas » est une affirmation ferme, juste seulement si l'application est construite ainsi : c'est déjà la question posée aux avocats |

### Ajouter un produit, photos (13 copies `E4-Photo*`)

| Texte exact | Source | Avis |
| --- | --- | --- |
| Photo en grand : « Vérifiez qu'on ne voit que le produit. » | lot 1 | clair |
| « Recevoir un e-mail » : « Un seul e-mail. Il vous dira aussi si les photos n'ont pas pu être utilisées. » ; « Votre adresse ne sert qu'à ce message. Elle est effacée dès son envoi, et au plus tard au bout de 6 mois si le produit n'est pas publié. » ; mention « Durée provisoire : 6 mois, à fixer » | lot 7 ; `T-159`, JU-7.4 | R : « si le produit n'est pas publié » respecte `T-81`. La durée reste à fixer |
| « C'est noté » : « Ficolia vous préviendra si ce produit est publié. » ; « Adresse indiquée : » ; « Corriger l'adresse » | lot 1 | rien à redire |
| « Annuler l'avertissement » ; confirmation « Annuler l'avertissement ? » ; « C'est fait : votre adresse est effacée. » | lot 5 ; option B du 03/12 ; décision 13 du 16/12 ; le message de fin vient de l'analyse d'impact (16/12) | G : en français courant, un avertissement est une mise en garde. Ici, c'est l'e-mail promis, et le mot n'apparaît nulle part ailleurs (« Recevoir un e-mail », « Ficolia vous préviendra »). **Proposition** « Annuler l'e-mail », « Annuler l'e-mail prévu ? » |

### Historique (8 copies, `E5-Historique-PhotosAReprendre`, `E5-Historique-Avertissement`)

| Texte exact | Source | Avis |
| --- | --- | --- |
| Étiquette « Photos à reprendre » ; volet : « Les photos envoyées pour ce produit n'ont pas pu être utilisées. Si vous l'avez encore, vous pouvez en prendre de nouvelles. » ; « Reprendre les photos » ; « Retirer ce rappel » | lot 5 ; décisions 6 (09/12), 10 et 11 (16/12) ; textes nouveaux | G : le volet ne dit pas pourquoi les photos n'ont pas servi. Si la raison est connue (floue, liste coupée), la dire aiderait à mieux reprendre. **La forme reste à trancher sur ce dessin** (16/12) |
| « Avertissement par e-mail » ; « Il n'y a plus rien à annuler : nous ne gardons pas votre adresse. » | lot 5 | G : **Proposition** « E-mail prévu » (voir plus haut) |
| « Les produits consultés apparaîtront ici. » | lot 8 ; D35 | rien à redire |
| « Type à préciser » | décision 156 | **R : écart entre copies** (§1.6) ; D35 veut « Type de produit à préciser » |

### Scanner, alerte « Photos à reprendre » (`E5-Scan-PhotosAReprendre` et 10 copies)

| Texte exact | Source | Avis |
| --- | --- | --- |
| « Des photos que vous avez envoyées n'ont pas pu être utilisées. » ; « Voir » | lot 5 | G : « Voir » ne dit pas où il mène. **Proposition** « Voir dans l'historique » |

### Aide de l'historique (`E1-Aide-Historique`, `-Menu`, `-Scan`)

| Texte exact | Source | Avis |
| --- | --- | --- |
| « L'historique et ses alertes ne suivent pas toujours un changement de téléphone. » ; « Retrouvez ici les produits que vous avez consultés. » | lot 6 ; décision 9 du 10/12 ; LT-J5 ; D35 | cohérent avec le texte des réglages (« pas toujours » : selon la copie) |

### Signaler une erreur et Nous écrire (19 copies `E4-Signalement*`, 4 `E6-Ecrire*`)

| Texte exact | Source | Avis |
| --- | --- | --- |
| « Ficolia ne peut pas répondre à une urgence. Si vous ou un proche avez besoin d'aide tout de suite, le 15 et le 112 répondent à toute heure. » | lot 6 ; LT-K6 ; CT33-D11 ; sous réserve des avocats (`T-404`) ; relecture par une sage-femme prévue | clair, neutre, ne suppose rien. R (accessibilité) : « 15 » et « 112 » sont trop petits à toucher (A3) |

### Ingrédients (18 écrans) et volet « i » (54 écrans)

| Texte exact | Source | Avis |
| --- | --- | --- |
| Sous la liste : « La liste des ingrédients ne dit pas en quelle quantité chacun est présent. Le verdict n'en tient donc pas compte. » ; « Une formule peut changer sans que le code-barres change. Le verdict porte sur la liste relevée par Ficolia. » | lot 4 ; CT34-P1, CT34-P2 ; à arrêter (CT-5.2, toxicologue, avocat) | clair. La place sous la liste est mon choix |
| Volet « i » : « Ce que ce verdict ne dit pas » ; « Chaque produit est évalué seul. L'effet de plusieurs produits ensemble n'est pas évalué. » ; « Ce n'est pas un avis médical. » seul | lot 4 (CT34-P3) ; lot 8 (D32) | clair |

### Verdict allaitement

| Texte exact | Source | Avis |
| --- | --- | --- |
| « Zone de tétée évaluée en partie » (49 occurrences dans 32 planches, Proposition ; « 49 planches » écrit d'abord ici était faux, corrigé le 28/12) ; « Inhalation du produit par le bébé non évaluée » ; « Dépôt du produit sur la peau du bébé » | lot 8 ; D35 ; ta réponse du 24/12 | le trio « évaluée », « évaluée en partie », « non évaluée » se lit bien : je te propose de valider « évaluée en partie » |

### Produit suspendu (`E3-Produit-Suspendu`)

| Texte exact | Source | Avis |
| --- | --- | --- |
| « Évaluation suspendue pour vérification » ; « Ficolia vérifie l'évaluation de ce produit. En attendant, aucun niveau n'est affiché, ni pour la grossesse ni pour l'allaitement. » | lot 7 ; TE23-O10, LT-Q17 ; critère, écran et texte à trancher | R : « En attendant » laisse entendre qu'un niveau reviendra, ce qui frôle la promesse (brief §4 : rien ne promet une évaluation future). **Proposition** « Pour l'instant, aucun niveau n'est affiché, ni pour la grossesse ni pour l'allaitement. ». R : « vérifie » et « vérification » sont de la famille de « vérifié », interdit comme gage de sûreté (`textes.md` §2). Ici, c'est une action, pas un gage, comme dans ta décision 152 : à confirmer |

### Avis de service (`E3-AvisService`)

| Texte exact | Source | Avis |
| --- | --- | --- |
| « Information sur un incident de sécurité » ; rubriques « Ce qui s'est passé », « Données concernées », « Conséquences possibles », « Ce que Ficolia a fait », « Ce que vous pouvez faire », « Pour toute question » ; « Ficolia n'a pas de compte et ne demande ni mot de passe ni paiement : un message qui en demande ne vient pas de Ficolia. » ; « Écrivez à [adresse dédiée] depuis votre messagerie. » ; « J'ai lu » | lot 7 ; recommandation 14 du 03/12 ; LT-O9 ; modèles avec les avocats | G : « Ficolia n'a pas de compte » peut se lire comme « Ficolia n'a pas de compte chez nous ». **Proposition** « Il n'y a pas de compte Ficolia, et Ficolia ne demande ni mot de passe ni paiement : un message qui en demande ne vient pas de Ficolia. » |

### Attente du premier catalogue (`E3-SansVerdict-Catalogue`, `-CatalogueAttente`, et le gabarit dans ses 9 autres copies)

| Texte exact | Source | Avis |
| --- | --- | --- |
| « Ficolia installe son catalogue » ; « Votre scan est bien enregistré : le résultat s'affichera ici dès que le catalogue sera installé. » ; délai passé : « Votre scan est bien enregistré. », puis la carte « Scan en attente » (« Le résultat s'affichera dans l'historique. », décision 112) | 25/12 ; TE212-E1 ; TE28-D16 ; texte à écrire en séance | R : « le résultat » n'annonce pas un verdict (ce peut être « produit inconnu ») : conforme. G : « installe » est plus parlant que « télécharge » : à garder |

### Déjà validés ou sans texte nouveau

- **Accueil, Android par défaut** (lot 2) : aucun texte ne change.
- **Produit réévalué au niveau 4** (lot 3) : les textes existants sont validés (G4b). Le volet « i » garde un crochet à rédiger avec la toxicologue.
- **CT-3.2, textes déjà validés en séance** :
  - D20 : « Un geste recommandé », « Pourquoi ce geste est recommandé » ;
  - D33 : « Contient du parfum » ;
  - D34 : « … car ce produit se rince. » ;
  - D35 : « par le bébé », « par le lait maternel », « Bonnes pratiques ».
  - Rien à relire, sauf l'écart « Type » (§1.6).

## 4. Ce que je te propose de trancher

Les numéros suivent l'ordre d'importance.

1. **Zones à toucher à 48 × 48 px**, planche des règles comprise. C'est un lot à part : environ 205 planches, en ne changeant que ce qui se touche, puis toutes les planches rendues et comparées avant et après. Faire maintenant, ou plus tard ?
2. **Les contenances dans les listes** (B1, 21 planches) :
   - (a) sous la marque, sur sa propre ligne ;
   - (b) à droite, avec retour à la ligne dans une largeur maximale.
   - Je recommande (a) : le nom garde toute la largeur et la contenance ne se coupe jamais.
3. **« Type de produit à préciser » partout** : l'écart que le lot 8 n'a pas vu (11 planches, lexique compris).
4. **Texte agrandi** : faire grandir les bulles d'aide (3.6d) et la carte du produit (13 planches), et donner un défilement aux écrans de confirmation.
5. **« 15 » et « 112 »** : une zone de 48 px.
6. **La figue de l'onglet « Menu » près des verdicts** : écart à tracer, ou icône neutre.
7. **« interdit dans les cosmétiques »** : le garder jusqu'à la réponse des avocats (CT32-D13 tel quel) ?
8. **Le titre de la question du type** : la même mise en page dans les trois copies.
9. **Les textes du §3** : pour chacun, valider, corriger ou écarter. Mes propositions :
   - « Continuer » ;
   - « son code est envoyé à Ficolia » ;
   - « Annuler l'e-mail », « Annuler l'e-mail prévu ? », « E-mail prévu », et « Les e-mails prévus seront annulés. » ;
   - « Voir dans l'historique » ;
   - « Pour l'instant, aucun niveau n'est affiché… » ;
   - « Il n'y a pas de compte Ficolia… » ;
   - « ni … ni … » dans les deux textes des réglages ;
   - valider « Zone de tétée évaluée en partie ».

Ensuite, je trace tes choix (`A-FAIRE.md`, journal) et je les applique selon R2 : dépôt, rendu, enregistrement, puis canevas.

## 5. Limites

- **Le contrôle est une reconstitution** du rendu (moteur extrait du canevas), pas le canevas lui-même.
- **Un seul état par planche** est rendu, avec ses réglages par défaut. Les autres états d'un gabarit ne sont lus que dans les sources (mots, liens, copies).
- **Contraste** : mesuré contre le premier fond uni des ancêtres. Un texte posé sur une image, une vidéo ou un dégradé serait compté à part ; il n'y en a aucun dans les rendus par défaut. Le contraste des éléments graphiques (1.4.11) n'a été mesuré que pour les bords (A4) et les interrupteurs.
- **Zones à toucher** : la boîte de l'élément, pas une zone élargie invisible.
- **Texte agrandi** : simulé sur 167 planches (polices doublées), alors qu'un téléphone agrandit autrement ; les chevauchements se voient sur les captures, ils ne se mesurent pas.
- **Mouvement** : seules les animations du navigateur sont analysées. Les clignotements ne sont pas mesurés.
- **Pas d'essai** au clavier ni avec un lecteur d'écran réel, à 320 px de large, ni au double geste.
- **Les avis de goût** (G) sont les miens et ceux des skills : ils n'engagent que toi.

## 6. Tes choix (26/12)

| Point | Ton choix | Suite |
| --- | --- | --- |
| 1. 48 px | avec le style | lot du style |
| 2. Contenance | sous la marque | lot du style (ma lecture du moment) |
| 3. « Type de produit à préciser » | partout | **fait** (11 planches, lexique compris) |
| 4. Texte agrandi | les trois corrections, avec le style | lot du style |
| 5. 15 et 112 | zone de 48 px | lot du style |
| 6. Figue du Menu | gardée, écart à tracer | à inscrire au registre (D-115, à côté de la décision 79) |
| 7. « interdit » | gardé jusqu'aux avocats | avec CT32-D13 |
| 8. Titre de la question du type | comme `E3-Question` | **fait** (2 planches) |
| 9. Textes | validés : « Continuer », « envoyé à Ficolia », « e-mail » au lieu d'« avertissement », « Voir l'historique » (comme les trois autres alertes ; confirmé : « Garder Voir l'historique »), « Pour l'instant… », « Il n'y a pas de compte Ficolia… » ; « vérifie » admis ; autres textes validés tels quels. Non retenus : « ni … ni … » ; « évaluée en partie » non coché, reste en Proposition | **faits** (47 planches au total) |

Le détail et les vérifications sont dans `prototype/A-FAIRE.md`, au bloc du 26/12.
