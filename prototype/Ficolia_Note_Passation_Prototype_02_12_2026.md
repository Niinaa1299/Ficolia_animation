# Ficolia — note de passation du prototype, 02/12/2026

## En-tête

- **Date** : 02/12/2026 (heure de Paris).
- **Rédaction** : Claude, session Claude Code du prototype, à la demande de la porteuse (02/12) : « conversation close car devient trop longue. on continue de travailler dans une autre conversation : marche à suivre pour ne rien perdre ? et continuer le travail sans embûche ? »
- **Relectures** : deux, l'une après l'autre (complétude, puis exactitude) ; compte rendu au dernier paragraphe.
- **Ce que la note est** : un résumé qui oriente. Les fichiers du dépôt, le canevas et le registre font foi.

## Objet

La session Claude Code qui a travaillé sur le prototype du 05/11 au 02/12/2026, sur la branche `claude/magical-mendel-cwpmji` (34 enregistrements jusqu'à la passation, du `5b7e930` du 05/11 au `c7ab6cd` du 02/12, plus celui qui ajoute ce compte rendu). Elle a :
- relié les écrans et fait que tout retour mène là d'où l'on vient ;
- appliqué le registre v7.0 au prototype ;
- posé les phrases validées sous le verdict ;
- préparé l'étape 8 (inscription au registre).

L'historique de la conversation a été condensé deux fois (le 10/11 et le 25/11) ; les messages de la porteuse restent lisibles dans le journal de session (fichier `.jsonl` de la session, hors du dépôt). Ceux des 25/11 et 02/12 en ont été extraits par script et recopiés au journal du dépôt (voir plus bas).

## Ce qui fait foi, et à lire avec cette note

| Document | Ce qu'il contient |
| --- | --- |
| `CLAUDE.md` (lu seul à l'ouverture) | Règles R1 à R6, adresse du canevas, branche de travail, renvois. |
| `FICOLIA_DESIGN.md`, `cap-onboarding.md` | Le brief et le cap de l'accueil. Ne se modifient pas sans l'accord de la porteuse. |
| `mamaCARE_Registre_Projet_20_11_26_v7-0 (1).md` | Le registre v7.0 du 20/11, qui fait foi (SHA-256 `12797ccd…`). |
| `prototype/A-FAIRE.md` | Ce qui reste à faire, par priorité. Commencer par « 0. Reprendre ici » : mises à jour des 25/11 et 02/12. |
| `Ficolia — note de reprise, complément du 31-10.md`, §2 bis | Les décisions de séance numérotées, jusqu'à **295** (273 à 295 pour cette session ; 218 à 272 viennent de la séance des 01 au 05/11), avec leur statut. |
| `propositions/2026-11-02-voie-savon/journal-01-02-11.md` | Le journal. Ses sections du 25/11 et du 02/12 donnent les mots de la porteuse, mot pour mot, et le fonctionnement du retour « là d'où l'on vient » avec ses limites. |
| `prototype/LISEZ-MOI.md` | Mode d'emploi du prototype et de ses outils. |
| `prototype/sources/project/` | Les sources des 211 planches et `canvas.json`. Ce sont elles qui font foi pour le canevas. |
| `CT-1_2-phrases-sous-le-verdict_v2_20_11_2026.md.docx` (sur `main` seulement) | Les 31 phrases validées par la porteuse le 20/11, chemin par chemin. À lire depuis `main` : `git show "origin/main:CT-1_2-phrases-sous-le-verdict_v2_20_11_2026.md.docx"`, puis extraire le texte. |

## §0 Ouvrir la nouvelle conversation

1. **Fermer celle-ci** (R5 : une seule session à la fois, sur le canevas comme sur la branche). Tout est enregistré et poussé.
2. **Ouvrir une nouvelle session Claude Code** sur le dépôt `Niinaa1299/Ficolia_animation`, avec le même environnement.
   - La session peut recevoir une autre branche par défaut. Elle doit travailler sur `claude/magical-mendel-cwpmji` (`CLAUDE.md` le dit).
3. **Coller le message d'ouverture** ci-dessous.
4. **La nouvelle session vérifie** :
   - que le dernier enregistrement de la branche est celui de cette passation (voir « État des objets ») ;
   - que le canevas est à la version 148 (`1796238860-7348`), ou plus récente si la porteuse a retouché la page entre-temps. Dans ce cas, R3 : ramener d'abord ses retouches au dépôt.
5. **Ce qui ne passe pas d'une session à l'autre** :
   - le dossier temporaire (captures de travail, extraction de CT-1.2) ;
   - l'abonnement aux commentaires du canevas ;
   - la conversation elle-même.
   Tout ce qui sert est dans le dépôt. L'outil de test des parcours y a été rangé : `outils/verification/parcours.mjs`, avec des exemples dans `outils/verification/parcours-exemples.json`.

**Message d'ouverture à coller :**

> On reprend le prototype Ficolia. Travaille sur la branche `claude/magical-mendel-cwpmji` : `git fetch origin claude/magical-mendel-cwpmji`, puis place-toi dessus et mets-la à jour. Lis `CLAUDE.md`, puis `prototype/Ficolia_Note_Passation_Prototype_02_12_2026.md` en entier, puis la section « 0. Reprendre ici » de `prototype/A-FAIRE.md`. Fais R1 et R3 avant toute autre chose, et dis-moi en une ligne si le canevas est lisible et s'il a changé depuis la version 148. Ne publie rien avant. Ensuite, récapitule-moi ce qui m'attend.

## Ce que la conversation a fait

| Dates | Fait | Où |
| --- | --- | --- |
| 05-07/11 | Tous les écrans reliés ; retour exact du signalement et de « Ce n'est pas ce produit » (décisions 273 à 276) | complément §2 bis |
| 09-10/11 | Prise en main au premier lancement, identité du produit (277 à 279) ; « Dépôt du produit sur la peau de bébé » gardé (280) | idem |
| 10-21/11 | « Qui évalue », indépendance et financement (281) ; impasses de l'étape 3, faites (282) ; engagement sur les données déplacé (283) ; registre v7.0 lu pour la conception | `propositions/2026-11-21-registre-v7-0/lecture-conception.md` |
| 21-22/11 | Volet de première alerte reconnu prototypé (284) ; interrupteur des compteurs, adresse rappelée, écran du coffret (285) ; version 136 | idem |
| 25/11 | « La juriste » et les références internes visibles laissées telles quelles (286) | complément §2 bis |
| 25/11 | Relevé de l'étape 8 (218 à 286) avec relecture indépendante ; réponses de la porteuse (287) | `propositions/2026-11-25-etape-8/` |
| 25/11 | Saisie guidée du code-barres ; historique relié au produit non évalué ; version 142 | — |
| 25/11 | **Retour « là d'où l'on vient » sur toutes les planches sauf le plan** (288 ; 209 le 25/11, 210 depuis l'écran Android) ; « J'ai déjà utilisé ce produit » en deux sections ; coffret et coloration dans la recherche ; rappel d'un lot sur l'écran du produit (289) ; version 143 | journal, section du 25/11 |
| 25/11 | Note d'inscription 218 à 288 et confrontation de l'annexe A au v7.0, par deux agents | `propositions/2026-11-25-etape-8/note-inscription-218-288.md`, `annexe-A-contre-v7-0.md` |
| 25/11 | Phrase sous le badge gardée (290) ; « bébé » partout (291) ; écran caméra Android intégré (293) ; la France seulement, panneau du parfum en attente (294) ; version 144 | complément §2 bis |
| 25/11 | Construites, non publiées : la recherche sans connexion (refaite avec l'encadré bleu, 292) | `propositions/2026-11-25-hors-ligne-et-camera/` |
| 02/12 | R1 et R3 (canevas identique à la version 144) ; **phrases de CT-1.2 posées sous 52 verdicts** d'après la table produit → chemin (295) ; note CT-1.3 ; version 148 | `propositions/2026-11-25-phrases-par-chemin/table-produit-chemin.md`, `propositions/2026-12-02-ct-1-3-parfum/note-ct-1-3.md` |

## Les décisions de la porteuse (280 à 295)

Leur texte complet est au complément de la note de reprise (§2 bis) ; ses mots exacts des 25/11 et 02/12 sont au journal. Les plus structurantes :

- **288** (25/11) : « quand tu retournes, on doit atterir d'où l'on vient. : valable pour tout ». Fait.
- **289** (25/11) : le rappel d'un lot, « à déplacer seulement ». Fait.
- **290** (25/11) : « non on ne supprime pas », la phrase reste sous le badge.
- **291** (25/11) : « on met bébé partout ». Fait.
- **292** (25/11) : la recherche sans connexion doit suivre la direction artistique (« le message est dans un encadré bleu normalement car c'est une information »). Refaite, en attente de son accord.
- **293** (25/11) : l'écran caméra Android, « ok ». Fait.
- **294** (25/11) : réponses aux questions de l'étape 8. Par exemple : « b et c », la France seulement, dans les conditions et dans « À propos et méthode ».
- **295** (02/12) : la table produit → chemin, « ok » ; la note CT-1.3, « ok » ; les questions 2, 3 et 11 de l'étape 8, « oui ».

## Ce qui reste ouvert

**Questions posées à la porteuse, sans réponse au 02/12 :**
1. **Recherche sans connexion** : valide-t-elle l'encadré bleu ? Le mode remplace-t-il l'écran « sans connexion » actuel, ou s'ajoute-t-il à côté ? Captures : `propositions/2026-11-25-hors-ligne-et-camera/captures-recherche-hors-ligne.png`. Pour l'appliquer : `python3 -I propositions/2026-11-25-hors-ligne-et-camera/appliquer-recherche-hors-ligne.py`.
2. **CT-1.3, le parfum** : option A, B ou la troisième voie ? Voir la note CT-1.3. Puis la soumettre au toxicologue.
3. **Le lexique** (`E6-Methode-Lexique`) garde les anciennes phrases comme définitions des niveaux : faut-il les remplacer ?
4. **Écran caméra Android** : aucun lien n'y mène depuis « Accepter ». Proposition de Claude : un réglage « Téléphone : iPhone / Android » sur l'accueil.

**Toujours ouvertes depuis le récapitulatif du 25/11** (rien de neuf depuis) :
- les écarts du dossier v4 encore à situer (le second paragraphe des conditions, le panneau de l'écran « E3.3 ») : il faut la liste de la porteuse du 11/11, ou son accord pour lire le dossier v4 à l'archive ;
- « Les données » du verdict à actualiser : une formulation parmi A à F (préférence de Claude : D ; `A-FAIRE.md`, 3.6a) ;
- deux actions de l'audit du 18/10 : nommer l'ingrédient qui détermine le niveau, et le langage courant ;
- « Sources » dans « À propos et méthode » : la capture a été montrée le 10/11, rien n'est publié.

**Pour Claude, au début de la prochaine séance :**
- Reporter dans la note d'inscription (`note-inscription-218-288.md`, §9) les réponses du 25/11 (décision 294) et du 02/12 (décision 295), et y ajouter les décisions 289 à 295. Écarts au registre à y porter : `D-113` (B4) contre `D-367` (le rappel), `D-66` (la page « J'ai déjà utilisé ce produit » publiée au lancement), `D-259` et `D-260` (« bébé »), `O-71` et le cap §2 (l'écran Android), `D-410` confirmée.
- Reste de l'étape 8 : la note d'inscription des décisions 1 à 217 (tâche 4.3 de `A-FAIRE.md`).

**Sans décision, à garder en vue :**
- Le verdict de l'huile essentielle pure (`E7-Verdict`) garde les anciennes phrases. Il est hors de la table.
- La porteuse n'a pas encore essayé le retour « là d'où l'on vient » sur le canevas lui-même. Voir les limites au journal.
- Les autres tâches de `A-FAIRE.md` (§2 à §5), dans leur ordre.

## Qui attend quoi

- **La porteuse** : les quatre questions ci-dessus ; la validation de la note d'inscription 218 à 288 et de la confrontation de l'annexe A ; le choix de l'avocat ; le signal pour construire la version de test (A-FAIRE 2.8).
- **Claude** : compléter la note d'inscription, puis la note 1 à 217 ; appliquer ce que la porteuse tranchera.
- **Des tiers** :
  - la toxicologue : le texte « ce qui est en cause » du parfum, les textes du volet ;
  - les avocats : les questions du dossier v4, dont la phrase de refus des produits frontière ;
  - une séance dédiée aux textes juridiques (conditions, confidentialité, mentions légales).

## État des objets du projet

- **Canevas de travail** : https://claude.ai/artifact/FB6cC6xawyir9Y1QwCYosb, **version 148** (`1796238860-7348`), publiée le 02/12.
  - Ses 52 planches modifiées ce jour-là ont été relues en ligne : elles sont identiques octet par octet.
  - Le 02/12, avant cette publication, les 212 fichiers du projet en ligne étaient identiques, octet par octet, à la version 144 (contrôle R3).
  - Le moteur du canevas a changé entre le 25/11 et le 02/12 (ses fichiers `artifact-type/` et `index.html`, pas ceux du projet). Le rendu local (`outils/rendre.mjs`) utilise une copie plus ancienne du moteur (`outils/runtime/`).
- **Dépôt** :
  - 211 planches et `canvas.json`. Le plan `E0-Plan` liste 210 écrans en 19 rubriques.
  - L'audit des liens (`outils/verifier-liens.py`) : aucun lien cassé ; 8 boutons sans action, déjà connus (4 dans les réglages, 3 dans `E0-Fondations`, « Coller » dans `E2-Liste-Coller`).
  - La branche `claude/magical-mendel-cwpmji` est à jour sur GitHub. Son dernier enregistrement est celui qui ajoute cette note.
- **Mémoire de session du prototype** : les clés `ficolia-verdict`, `ficolia-produit`, `ficolia-produit-id`, `ficolia-produit-sel`, `ficolia-ouvrir`, `ficolia-tuto*` et, depuis le 25/11, `ficolia-pile` (le retour). Leur mode d'emploi est au journal.
- **Registre** : v7.0. Rien n'y a été inscrit par cette session : l'étape 8 se fait dans la discussion de méthodologie, sur la validation de la porteuse.
- **Planning** (page « Planning Ficolia ») : non relu pendant cette séance.

## Conversations parallèles et tâches programmées

- **Tâches programmées** : aucune (vérifié le 02/12).
- **Conversations parallèles** : non recherchées. La consigne du projet (`D-431`) exclut tout outil qui cherche ou ouvre les anciennes conversations.

## Place

Sans objet : le travail vit dans un dépôt git, sans limite de place qui compte ici.

## Règles et contraintes à garder

- **R1 à R6 de `CLAUDE.md`**. En particulier :
  - R2 : toute modification passe par le dépôt avant le canevas ;
  - R3 : aucune retouche de la porteuse n'est jamais écrasée ; relire avant de remplacer ;
  - R5 : une seule session ;
  - R6 : une planche nouvelle ou une refonte se montre d'abord en captures.
- **Le français et le tutoiement** avec la porteuse. Des pistes décrites avant d'être construites. Tout texte nouveau est marqué « Proposition ». Jamais d'écart silencieux à une règle du brief.
- **Aucun nom d'ingrédient** au-delà de ceux déjà nommés dans les sources.
- **Le hook du dépôt** (contrôle des faits) demande, avant certaines commandes et avant tout fichier nouveau, d'énoncer la demande, ce que fait la commande, les appelants, l'absence de doublon et la consigne d'origine. Il faut s'y plier, puis réessayer.
- **Méthode** (recommandation de Claude, issue des séances) :
  - une modification d'un gabarit partagé est portée à toutes ses copies, en vérifiant l'image par défaut des autres au pixel près ;
  - une variante écartée est rangée dans `propositions/`, jamais supprimée.

## Limites de la note

- L'historique a été condensé deux fois (10/11 et 25/11) : pour ce qui précède, la note s'appuie sur les résumés, les fichiers du dépôt et le journal de session.
- Le planning n'a pas été relu.
- L'état du canevas peut changer après la rédaction, si la porteuse retouche la page. D'où R3 à l'ouverture.
- Le retour « là d'où l'on vient » a été vérifié dans une reconstitution locale, pas dans le lecteur du canevas.

## Compte rendu des deux relectures

**Relecture 1, complétude (Claude, 02/12)** : chaque décision de 280 à 295, chaque question posée sans réponse et chaque fichier produit pendant la séance a été cherché dans la note. Ajouts faits : les décisions 282, 284 et 286 dans le tableau ; les quatre questions encore ouvertes depuis le récapitulatif du 25/11 (écarts du dossier v4, « Les données », deux actions de l'audit, « Sources »).

**Relecture 2, exactitude (relecteur indépendant, sans accès à la rédaction, 02/12)** : citations retrouvées par script dans les messages de la porteuse (journal de session), chiffres recalculés, chemins vérifiés au dépôt et sur `origin/main`. Toutes les citations attribuées à la porteuse sont exactes, au signe près. Constats retenus, chacun vérifié sur sa source avant correction :
- le nombre d'enregistrements (34 jusqu'à la passation, et non 33) ;
- deux condensations de l'historique (10/11 et 25/11), et non une ;
- 210 planches portent le retour depuis l'écran Android (209 le 25/11) ;
- les décisions de cette session sont les 273 à 295 ;
- l'audit des liens relève 8 boutons sans action déjà connus ;
- la comparaison des 212 fichiers à la version 144 date du 02/12 (contrôle R3) ;
- « par Anthropic » était une déduction : remplacé par ce que montre la liste des fichiers.
Écart signalé et laissé : « la toxicologue » et « le toxicologue » alternent, comme dans les sources. Deux réserves du relecteur portent sur le complément, pas sur la note : la décision 280 cite « … peau de bébé — oui » (la porteuse a répondu « oui » au libellé cité) ; la phrase du 11/11 citée en 284 n'est pas dans ce journal de session. Non vérifiable par le relecteur : l'état actuel du canevas, l'ancienneté de `outils/runtime/`, le planning.
