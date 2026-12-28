# Note de passation : le prototype, du 03/12 au 28/12/2026

- **Date** : 28/12/2026, heure de Paris.
- **Rédaction** : Claude, à ta demande du 28/12 à 08 h 44 : « la cnversation est longue. on continue le travail dans une autre conversation : message de passation ? ».
- **Relectures** : deux, l'une après l'autre (complétude, puis exactitude par un relecteur qui n'a pas vu la rédaction). Compte rendu au §11.
- **Ce qui fait foi** : le dépôt (branche `claude/magical-mendel-cwpmji`), les fichiers cités au §1 et le registre. Cette note résume et oriente ; elle ne remplace aucun d'eux.

## Objet

La conversation du prototype ouverte le 03/12 à 00 h 38, sur la passation du 02/12. Elle a couvert :
- **03/12 au 10/12** : la version de test et sa relecture, les décisions 296 à 340 ;
- **10/12 au 14/12** : la mise à jour de `A-FAIRE.md` sur le registre v7.1 ;
- **22/12** : la taille des vignettes ;
- **23/12 et 24/12** : l'inventaire des écrans apparus depuis la v7.1, puis PR-3.13 (huit lots, tous mis sur le canevas) ;
- **25/12, puis la nuit du 25 au 26/12** : le bloc « Vos données » ; les zones à toucher passées à 48 px (ta décision du 25/12, 19 h 42, appliquée à la consigne du contrôle et au brief dans la nuit) ; l'attente du premier catalogue (`TE212-E1`) ;
- **26/12** : les 11 styles graphiques et le choix d'un style ; la séance PR-3.7 (contrôle final, relecture des textes, tes 9 choix appliqués) ;
- **28/12** : cette passation.

L'historique de la conversation a été condensé plusieurs fois. Tes messages ont été relevés par script dans le journal de la session ; le travail du 03/12 au 22/12 n'est connu ici que par les résumés et par les fichiers du dépôt (voir §10).

## 1. Ce qui fait foi, et ce qu'il faut lire avec cette note

| Fichier | Ce qu'il contient |
| --- | --- |
| `CLAUDE.md` | Les instructions du dépôt : règles R1 à R6, brief, cap de l'accueil, passation du 22/10 (récit de la figue). |
| `prototype/A-FAIRE.md` | **Le suivi**. Au §0, les blocs datés, le plus récent en haut (26/12 : PR-3.7, tes choix, le style choisi) ; puis les tableaux des §1 à §8, tâche par tâche (3.25 : contrôle final, fait le 26/12 ; 3.26 : sa validation, à toi). |
| `prototype/Ficolia_Note_Passation_Prototype_02_12_2026.md` | La passation précédente : décisions jusqu'à 295, canevas en version 148. |
| `Ficolia — note de reprise, complément du 31-10.md` | Au §2 bis, les **décisions 218 à 340** (01/11 au 10/12), avec tes mots. Après le 10/12, tes choix sont tenus dans les blocs datés de `A-FAIRE.md`, sans numéro. |
| `propositions/2026-11-02-voie-savon/journal-01-02-11.md` | Le journal de séance de Claude, jusqu'au 28/12. |
| `propositions/2026-12-26-pr-3-7-controle-final/controle-final.md` | La séance PR-3.7 : le contrôle (§1), l'avis des skills de design (§2), les textes déposés par écran (§3), les 9 points (§4), les limites (§5), **tes choix (§6)**. Résultats bruts et captures dans le même dossier. |
| `propositions/2026-12-26-styles-ecran-produit/LISEZ-MOI.md` | Les 11 styles, puis les variantes 6, 7 et 9 ; **ton choix** (« version 8.9 ») ; tes avis sur les 11 styles de référence. Planche de comparaison : `planche-toutes-les-versions.png`. |
| `propositions/2026-12-23-pr-3-13-lot-1/` | Les captures des lots de PR-3.13 : planches A à G et I, captures J et K (pas de H). |
| `propositions/2026-12-23-inventaire-ecrans-v7-1/inventaire.md` | L'inventaire des écrans apparus depuis le registre v7.1 (23/12). |
| `propositions/2026-12-09-relecture-version-de-test/relecture.md` | La relecture des textes de la version de test (09/12). |
| `prototype/LISEZ-MOI.md` | Le mode d'emploi des sources, des outils et du canevas. |
| `outils/verification/controle-final.mjs` | **Outil nouveau** (26/12) : rend chaque planche trois fois (normal, texte à 200 %, mouvement réduit) et mesure contrastes, zones à toucher, texte coupé, mouvement. |
| `FICOLIA_DESIGN.md` | Le brief. Depuis le 26/12, il dit « zones à toucher d'au moins 48 × 48 px (porteuse, 25/12/2026, 19 h 42 ; 44 px auparavant) ». |

Aucun de ces fichiers n'est promis au retrait. **La version de test (`docs/`) est à dépublier** : les tests hors cible ont eu lieu (avant le 21/12), et JU-7.8 a décidé le 22/12 de « dépublier tout de suite la page de test » (`A-FAIRE.md`, bloc du 23/12). Tu as répondu le 23/12 que tu t'en chargeais : « Je le ferai moi. Ne t'en préoccupes pas ».

## 0. Ouvrir la nouvelle conversation

1. Se placer sur la branche et la mettre à jour. Vérifier que le dernier commit est celui de cette note (§6).
2. Lire `CLAUDE.md`, puis cette note en entier, puis `prototype/A-FAIRE.md` : le bloc du 26/12 en tête du §0.
3. **R1 et R3 avant toute autre chose** :
   - le canevas doit se lire, en version `1798282405-5b2f` (celle du 26/12) ;
   - si la version a changé, comparer les fichiers par empreinte au dépôt. Le 26/12, la version avait changé sans qu'aucun fichier change ; ce peut être un réglage d'affichage ;
   - toute différence de fichier est une retouche de ta part : la rapatrier dans le dépôt avant le reste.
4. Rappels : rien sur le canevas qui ne soit d'abord dans le dépôt (R2) ; une refonte se montre d'abord en captures (R6) ; dire « mis à jour » ou « ajouté », jamais « publié ».

**Message d'ouverture, prêt à coller** :

> On reprend le prototype Ficolia. Travaille sur la branche claude/magical-mendel-cwpmji : git fetch origin claude/magical-mendel-cwpmji, puis place-toi dessus et mets-la à jour. Lis CLAUDE.md, puis prototype/Ficolia_Note_Passation_Prototype_28_12_2026.md en entier, puis le bloc du 26/12 en tête de la section « 0. Reprendre ici » de prototype/A-FAIRE.md. Fais R1 et R3 avant toute autre chose, et dis-moi en une ligne si le canevas est lisible et s'il a changé depuis la version 1798282405-5b2f. Ne mets rien sur le canevas avant. Ensuite, récapitule-moi ce qui m'attend.

## 2. Ce que la conversation a fait

| Date | Fait | Où le lire |
| --- | --- | --- |
| 03/12 au 10/12 | Version de test construite (`docs/`, GitHub Pages), parcours joués, relecture des textes, corrections ; décisions 296 à 340 ; le canevas suit | complément §2 bis ; `A-FAIRE.md` ; `relecture.md` |
| 10/12 au 14/12 | `A-FAIRE.md` remis à jour sur le registre v7.1, références revérifiées | `A-FAIRE.md`, bloc du 10/12 |
| 22/12 | La taille des vignettes | `A-FAIRE.md`, bloc du 22/12 ; journal |
| 23/12, puis nuit du 23 au 24/12 | Inventaire des écrans apparus depuis la v7.1 ; PR-3.13 lancée ; lot 1 (réglages, saisie du code, deux produits pour un code, photos, « C'est noté ») ; lot 2 (Android par défaut, écran caméra Android) ; lot 3 (réévalué au niveau 4, 24/12 vers 0 h) | `A-FAIRE.md`, blocs du 23/12 ; `inventaire.md` |
| 24/12 | Lot 4 (trois limites de l'avocat) ; lot 5 (« Photos à reprendre », annuler l'e-mail) ; lot 6 (changement de téléphone, renvoi « détresse ») ; lot 7 (avis de service ; brouillons tranchés : produit suspendu, durée de 6 mois) ; lot 8 (statistiques, reports de CT-3.2) ; tâche planifiée pour PR-3.7 | `A-FAIRE.md`, blocs du 24/12 |
| 25/12, puis nuit du 25 au 26/12 | Bloc « Vos données » (25/12) ; dans la nuit : consigne du contrôle passée à 48 px, brief à 48 px, `TE212-E1` (deux planches nouvelles) | `A-FAIRE.md`, blocs du 25/12 |
| 26/12, nuit et matin | 11 styles sur l'écran produit ; mélange 6-7-9 ; 6, 7 et 9 sur trois écrans, puis aux couleurs du prototype ; neumorphisme prune, avec et sans bords renforcés ; planche de toutes les versions | `styles-ecran-produit/LISEZ-MOI.md` |
| 26/12, 10 h | PR-3.7 : R1, R3, contrôle des 221 planches, avis des quatre skills, liste des textes ; document de séance | `controle-final.md` |
| 26/12, midi | Tes 9 choix ; 47 planches modifiées et mises sur le canevas (version `1798282405-5b2f`) ; « Voir l'historique » confirmé | `controle-final.md` §6 ; `A-FAIRE.md`, bloc du 26/12 |
| 28/12 | Tes avis sur les 11 styles de référence retrouvés et consignés ; cette note | `styles-ecran-produit/LISEZ-MOI.md` |

## 3. Tes décisions

### Du 03/12 au 10/12 : décisions 296 à 340

Elles sont au §2 bis du complément de la note de reprise, chacune avec tes mots. Les tâches correspondantes sont tracées dans `A-FAIRE.md`.

### Du 22/12 au 28/12

Citations relevées par script dans le journal de la session. Le texte complet de chaque point est dans `A-FAIRE.md` (bloc du jour) ou dans le document cité.

| Date | Tes mots | Ce qui en a suivi | Statut |
| --- | --- | --- | --- |
| 23/12 | « Fais d'abord l'inventaire des nouveaux écrans qui sont apparus à modéliser depuis v7.1. » | `inventaire.md` | fait |
| 23/12 | « Je le ferai moi. Ne t'en préoccupes pas » | la dépublication de la version de test : à toi | chez toi |
| 23/12 | « Commencer PR-3.13 », puis « Publier le lot 1 », « Android par défaut », « Mettre l'écran Android » | lots 1 et 2 | faits |
| 24/12 | « pour l'instant on laisse tel quel, car c'est un prototype il se peut qu'on ne rencontre jamais ce cas. ne nous perdons pas. suivons le fil rouge de la séance » | CT32-D13 (« interdit dans les cosmétiques ») laissé tel quel | décidé |
| 24/12 | « Ajouter le niveau 4 » ; « on le fait maintenant » ; « Mettre les lots 4 et 5 » ; « Mettre à jour E0-Plan » ; « Enchaîner » ; « Mettre le lot 6 » | lots 3 à 6, `E0-Plan` | faits |
| 24/12 | « Ajouter l'avis » ; sur la liste collée sans signal, « j'aime pas du tout » ; « ok pour les 3 autres tu peux publier » | avis de service ; brouillon de la liste collée **sans signal** écarté ; produit suspendu et durée de 6 mois posés (le troisième des « 3 autres », la liste collée avec signal, est déjà le comportement du prototype) | faits ; liste collée : reste ouverte |
| 24/12 | « AJOUTE » ; « pour l'instant laisser actif, à modifier sur réponse des avocats » ; « oui vas y » ; « Mettre le lot 8 » | lot 8 | fait |
| 24/12 | « tous le slots que tuas déposé seront relus et valider lors d'une séance dédiée (je penses en fin de semaine) : ajoute le en tant que tache à faire + tache planifiée » ; puis « correspondra à PR3 .7 » | séance PR-3.7 planifiée le 26/12 à 10 h | faite |
| 25/12 | « Je propose un petit bloc « Vos données » dans Réglages : politique de confidentialité, retirer un envoi, demander ses droits, se plaindre à la CNIL. avant la relecture totale du prototype : ajouter cette modification » | bloc « Vos données » | fait |
| 25/12 | Sur les skills de design : « Oui samedi » | utilisés à PR-3.7 | fait |
| 26/12 | « Corrige la consigne du contrôle programmé demain à 10 h (PR-3.7) : au lieu de « cibles de 44 px », il doit vérifier des zones à toucher d'au moins 48 × 48 px, planche des règles comprise […]. C'est ma décision du 25/12, 19 h 42. » ; puis « Passer le brief » | consigne et brief à 48 px | faits |
| 26/12 | « Ajouter au canevas » | `TE212-E1` sur le canevas | fait |
| 26/12 | Les 11 styles, puis « non j'aime pas le mélange : fais 6, 7 9 pour les 3 écrans à part », « non reprend les couleurs du prototype », « fais une version neumorphism avec le prune […] », « fais une version avec renforcer les bords je les comparerais toutes » | maquettes et planches | faites |
| 26/12 | « version 8.9 choisie. à appliquer à tout les écrans une fois la relecture globale faite » | lu comme la rangée 8 de la planche de comparaison, intitulée « 8. 9 · couleurs du prototype » : le **claymorphisme aux couleurs du prototype** (LECTURE de Claude, que tu n'as pas contredite) | décidé ; à appliquer |
| 26/12 | « Passer les 9 points », puis tes réponses aux questions de la séance | voir le tableau suivant | décidé |
| 26/12 | « Garder Voir l'historique » | | décidé |
| 26/12 | « je m'y mets » | LECTURE : en réponse à ce qui te restait (validation du contrôle PR-3.8, coches, « Zone de tétée évaluée en partie ») ; tu as coché PR-3.7, PR-3.6 et JU-2.1 dans les minutes suivantes | chez toi |

**Tes 9 choix du 26/12** (réponses aux questions posées dans la séance ; détail : `controle-final.md` §6) :

| Point | Ton choix | État |
| --- | --- | --- |
| 1. Zones à toucher à 48 px | « Avec le style (Recommandé) » | à faire, dans le lot du style |
| 2. Contenance dans les listes | « Sous la marque (Recommandé) » | à faire ; rangé dans le lot du style par Claude (tu n'as pas fixé le moment : LECTURE) |
| 3. « Type de produit à préciser » | « Partout la forme D35 (Recommandé) » | fait (11 planches, lexique compris) |
| 4. Texte agrandi | « Les trois, avec le style (Recommandé) » | à faire, dans le lot du style |
| 5. « 15 » et « 112 » | « Zone de 48 px (Recommandé) » | à faire, dans le lot du style |
| 6. Figue de l'onglet « Menu » près des verdicts | « Garder, écart à tracer » | à inscrire au registre (écart à D-115, à côté de la décision 79) |
| 7. « interdit dans les cosmétiques » | « Garder, avocats (Recommandé) » | gardé |
| 8. Titre de la question du type | « Comme E3-Question (Recommandé) » | fait (2 planches) |
| 9. Textes | validés : « Continuer », « envoyé à Ficolia », « e-mail » au lieu d'« avertissement », « Voir dans l'historique » (posé « Voir l'historique », confirmé), « Pour l'instant… », « Pas de compte Ficolia » ; « vérifie » : « Admis, une action » ; autres textes : « Validés tels quels » | faits (47 planches au total). Non retenus : « ni … ni … » ; « Zone de tétée évaluée en partie » non coché. « Photos à reprendre » : textes validés tels quels ; seule sa forme reste à trancher |

## 4. Ce qui reste ouvert

- **« Zone de tétée évaluée en partie »** : tu ne l'as pas validé le 26/12. Le texte reste à l'écran (49 occurrences dans 32 planches ; j'avais écrit « 49 planches » dans la question du 26/12 : c'était faux), marqué « Proposition ». Question posée le 26/12, sans réponse.
- **Le lot du style** : appliquer le claymorphisme aux couleurs du prototype à tous les écrans, avec dans le même lot les 48 px, la contenance sous la marque, le texte agrandi (bulles 3.6d, carte du produit, défilement des confirmations) et les numéros 15 et 112.
  - Ta condition : « une fois la relecture globale faite ». **LECTURE de Claude** : PR-3.7 est faite et cochée par toi le 26/12 ; reste ta validation du contrôle (PR-3.8). À te demander avant de commencer : la relecture globale est-elle faite ?
  - Méthode proposée : un premier lot montré en captures (R6), puis l'application selon R2 ; rendre et comparer toutes les planches avant et après. La planche des règles (`E0-Fondations`) décrira le nouveau style.
  - À garder en tête : les bords des cartes à 1,1:1 (elles se détachent par leur ombre) ; l'onglet actif aubergine près d'un verdict reste l'écart de la décision 79.
- **PROPOSITION de Claude, non posée** : les mentions de statut « Proposition » des textes que tu as validés le 26/12 pourraient devenir « Texte validé le 26/12 · à relire par … » (avocats, toxicologue, sage-femme), pour que le canevas dise l'état réel.
- **Pistes non exploitées**, d'après tes avis sur les styles de référence : le code-barres en 3D hyperréaliste (« aimé ») et les lettres en 3D (« aimé, pas en ouverture »). Ces avis étaient dans un premier envoi de ton message (26/12, 02 h 05), que tu as remplacé par une version sans avis ; Claude n'y avait pas répondu.
- **La version de test (`docs/`) date du 10/12** : elle ne contient ni PR-3.13 ni les choix de PR-3.7. Elle est à dépublier (JU-7.8, 22/12), ce que tu fais toi-même. On ne la touche pas sans ton accord.
- **La séance des textes** (décisions 327 et 335) : une séance dédiée à tous les textes de l'application, ta demande du 09/12 (« Les phrases sont trop génériques. le chantier me semble plus gros qu'une simple relecture. »). Elle remplace la relecture des fiches (`CT-2.4`). Décision 335 : elle vient après la relecture complète de la version de test. Ton calendrier du 10/12 : « cette fin de semaine si j'ai encore des tokens claude sinon reporté à la semaine prochaine. » ; il n'a pas été tenu, **la date reste à fixer**. PR-3.7 ne l'a pas remplacée : elle n'a relu que les textes déposés pendant PR-3.13.
- **Ton test de navigation complet**, en partant du plan (tâche 3.21a) : son état est à vérifier dans `A-FAIRE.md`, cette note ne l'a pas suivi.
- **Les restes de décisions relevés le 10/12** : la phrase du parfum quand un autre ingrédient noté 1 l'accompagne (309), le motif `D-306` et `D-307`, l'envoi à la toxicologue (2.3). Détail dans `A-FAIRE.md`, bloc du 10/12.
- **Un fil de commentaire à fermer sur le canevas** : `47b39099` (25/11, sur `E5-Historique`, « relier à l'écran directement du produit non évalué »). Il a été **traité le 25/11** (version 142, commit `6cca1eb`, journal ligne 137 ; réponse donnée dans le fil), mais il n'est pas résolu sur le canevas. Fermer un fil se fait de ton côté, ou par Claude avec ton accord (R6).
- **Ouverts avant cette séance, toujours ouverts** (détail dans `A-FAIRE.md`) :
  - la liste collée sans signal (CA2-O6), sans forme retenue ;
  - CT32-D13 et « interdit » (avocats) ;
  - les textes de `T-404` (phase 2 de l'avocat) ;
  - « Retirer un envoi » (LT-Q4) ;
  - l'état par défaut des statistiques (avocats) ;
  - la durée de 6 mois (`T-159`, JU-7.4) ;
  - le délai avant « en attente » du catalogue (`TE212-O3`, `T-130`) ;
  - les états `TE212-E2` à `TE212-E7`, non dessinés ;
  - la forme de « Photos à reprendre », que tu voulais trancher sur le dessin (16/12).

## 5. Ce qui attend qui

**Toi**
- Valider le contrôle (PR-3.8) et cocher le planning : tu as écrit « je m'y mets » le 26/12.
- Répondre sur « Zone de tétée évaluée en partie ».
- Dire si la relecture globale est faite, pour lancer le lot du style.
- Dépublier la version de test : décidé « tout de suite » par JU-7.8 (22/12), les tests étant faits ; tu t'en charges (23/12).
- Fixer la date de la séance des textes (327, 335).
- Dire où en est ton test de navigation complet (3.21a).

**Claude, à la prochaine séance**
- R1 et R3.
- Le lot du style, une fois ton feu vert : premier lot en captures.
- Inscrire au registre, en fin de prototype, les choix tenus sans numéro depuis le 10/12, dont l'écart de la figue du Menu (D-115).

**Chez des tiers**
- Les avocats : CT32-D13, statistiques, « Retirer un envoi », `T-404`, textes de l'écran caméra Android (question 1.17).
- La toxicologue : textes entre crochets (niveaux, parfum) ; limites CT34-P1 à P3.
- Une sage-femme : le renvoi « détresse » (CT33-D10).

## 6. État des objets du projet

**Dépôt**
- Branche `claude/magical-mendel-cwpmji`, à jour avec l'origine. Dernier commit : celui de cette note (voir la réponse qui accompagne la note).
- `main` porte le registre v7.1, déposé par toi le 10/12 (« Add files via upload »).
- 221 planches dans `prototype/sources/project/`.

**Canevas** « ficolia - prototype_vTravail » (`72c8d58f-8aa6-4090-b17c-fc9e3f77fcf6`)
- Version `1798282405-5b2f` (26/12, 11 h 53).
- 259 fichiers propres : 221 planches, `canvas.json` et 37 ressources. Vérifié le 26/12 par empreinte : identiques au dépôt.

**Planning** « Planning Ficolia » (`2b40b834-0ea5-4d30-85b8-37dbff9755ac`)
- Lecture seule pour Claude. Version `1798321397-8b26`, lue le 28/12.
- 255 tâches cochées : 210 par toi, 45 par Claude à ta demande.
- Dernières coches, toutes de toi le 26/12 au soir : CA-3.3, PR-2.4, PR-3.7, PR-3.6, JU-2.1. PR-3.8 n'est pas cochée.

**Version de test** : `docs/`, https://niinaa1299.github.io/Ficolia_animation/, dernier changement le 10/12.

## 7. Conversations parallèles et tâches programmées

- **Conversations parallèles** : elles ne sont pas consultables d'ici (pas d'outil de recherche dans les autres conversations). Les tâches programmées ci-dessous montrent au moins deux fils actifs ailleurs : la régularisation des tests hors de l'application (PR-2) et le suivi juridique.
- **Tâches programmées du compte**, lues le 28/12 (heure de Paris) :
  - PR-2, geste 4 sur 7 (message aux cinq personnes) : 28/12, 9 h ;
  - PR-2, geste 5 sur 7 (suppression dans Tally avant le 31/12) : 29/12, 9 h ;
  - PR-2, geste 6 sur 7 (préparer l'export pour l'analyse) : 04/01, 9 h ;
  - PR-2, geste 7 sur 7 (supprimer la copie avant le 31/01) : 29/01, 9 h ;
  - rappel sur deux demandes en attente, l'une à une agence réglementaire, l'autre à l'avocat : 07/01, 9 h ;
  - rappel hebdomadaire de sauvegarde du code : chaque dimanche à 18 h 36.
  - La tâche de PR-3.7 (26/12, 10 h) a été exécutée ; elle ne revient pas.
  - Aucune ne touche au prototype.

## 8. Place

Le dépôt pèse environ 268 Mo (historique compris). Aucune limite de place ne contraint la suite connue ici.

## 9. Règles et contraintes

- **`CLAUDE.md`** : R1 à R6. Rien sur le canevas qui ne soit d'abord dans le dépôt ; ne jamais écraser une retouche de ta part ; une seule session à la fois ; ton accord pour toute planche nouvelle, refonte, suppression, fusion, PR, modification de `FICOLIA_DESIGN.md` ou réponse à un commentaire.
- **Brief §4** :
  - couleurs de verdict réservées aux verdicts ;
  - ni figue, ni logo, ni couleur de marque près d'un verdict, sauf les écarts admis : onglet actif (79), figue du Menu (26/12) ;
  - aucune promesse ; neutralité ;
  - accessibilité : 4,5:1 pour le texte, 48 × 48 px pour les zones à toucher, mouvement réduit respecté ;
  - tout texte nouveau marqué « Proposition ».
- **Conventions de la conversation** :
  - le planning se lit et ne se coche pas par Claude sans ta demande expresse (règle de la compétence de passation ; les coches sont à toi) ;
  - on ne touche pas à `docs/` sans ton accord ;
  - pour le canevas, dire « mis à jour » ou « ajouté », jamais « publié » (consigne de l'outil du canevas, pas la tienne : toi, tu écris « Publier le lot 1 ») ;
  - commits avec les deux lignes de signature fournies par l'environnement ;
  - `python3 -I` pour les scripts (consigne de l'environnement).
- **Constat de méthode** (pas une règle) : le 26/12, deux erreurs d'application ont été rattrapées par la comparaison avant/après. Garder ce contrôle pour tout remplacement de texte en masse.

## 10. Limites de cette note

- **Historique condensé** : le travail du 03/12 au 22/12 n'est connu ici que par les résumés de la conversation et par les fichiers du dépôt, qui en gardent le détail. Les citations du §3 viennent du journal de la session, relevées par script.
- **Tes 9 choix du 26/12** sont des réponses aux questions posées dans la séance, relevées dans le résultat de ces questions, et non des messages tapés.
- **Non consultables d'ici** : les autres conversations et les documents du projet claude.ai. Leur état a pu changer.
- **La lecture « version 8.9 » = rangée 8** est la mienne ; tu ne l'as pas contredite, mais tu ne l'as pas confirmée mot pour mot.

## 11. Compte rendu des deux relectures

**Relecture 1, complétude (Claude, 28/12)** : les entrées de la conversation venues de ton côté ont été relevées par script : 154, dont une part d'images, de vues du canevas et de messages automatiques. Elles ont été rapprochées de la note et de `A-FAIRE.md`. Quatre oublis ont été ajoutés :
- la séance des textes (327, 335) ;
- ton test de navigation complet (3.21a) ;
- les restes de décisions du 10/12 ;
- le fil de commentaire `47b39099`.

Un autre oubli, plus ancien, a été consigné avant la note : tes avis sur les 11 styles de référence (26/12, 02 h 05), mis dans `styles-ecran-produit/LISEZ-MOI.md` et le journal.

**Relecture 2, exactitude (relecteur indépendant, 28/12)** : il a vérifié par script les citations dans le journal de la session, les chiffres, les chemins, les renvois et les dates. Ses constats ont tous été vérifiés sur leur source avant correction ; **tous retenus** :
1. **Fil `47b39099`** : il n'était pas « cité nulle part » ; il a été traité le 25/11 (commit `6cca1eb`, journal ligne 137). Il reste seulement à le fermer. Corrigé au §4.
2. **Version de test** : les tests ont eu lieu, et sa dépublication est décidée « tout de suite » (JU-7.8, 22/12) ; « quand les tests seront finis » et « la reconstruire avant de nouveaux tests » étaient faux. Corrigé aux §1, §4 et §5.
3. **« Zone de tétée évaluée en partie »** : 49 occurrences dans 32 planches, et non 49 planches. L'erreur venait du document de séance et de la question du 26/12. Corrigé ici et dans `controle-final.md`.
4. **« je m'y mets »** : la réponse portait sur tout ce qui te restait, pas seulement sur PR-3.8. Corrigé au §3, marqué LECTURE.
5. **« sans nom de modèle »** : contredit par les lignes de signature des commits, et ce n'est pas ta consigne. Retiré. L'origine des autres conventions est maintenant dite (outil du canevas, compétence, environnement).
6. **Dates** : la consigne et le brief à 48 px et `TE212-E1` sont de la nuit du 25 au 26/12 ; le lot 3 de la nuit du 23 au 24/12. Corrigé à l'Objet et au §2.
7. **Petits écarts**, tous corrigés :
   - les planches A à G et I, captures J et K ;
   - l'intitulé de la rangée 8 ;
   - la liste collée « sans signal » ;
   - ton calendrier du 10/12 et « remplace » (et non « reprend ») pour `CT-2.4` ;
   - tes avis sur les styles, venus d'un envoi que tu as remplacé ;
   - « Photos à reprendre » : seule la forme reste à trancher ;
   - le rappel du 07/01, qui porte sur une agence réglementaire et l'avocat.

**Points que le relecteur n'a pas pu vérifier**, et ce qu'il en est :
- **« ta décision du 25/12, 19 h 42 »** : l'heure vient de ton propre message du 26/12 à 00 h 13 (« C'est ma décision du 25/12, 19 h 42 ») ; la décision elle-même a été prise ailleurs.
- **Le 16/12 et JU-7.7, JU-7.8** : ils ne sont connus que par `A-FAIRE.md`.
- **L'état du canevas, du site de test et du fil** : à relire à la prochaine séance (R1, R3).
