# Relecture 1 de la note PR-3.9 (relecteur indépendant)

02/01/2027 · Claude, sans part à la rédaction. Rien n'a été modifié : ni la note, ni la couverture, ni le dépôt. `controler.py` n'a pas été utilisé.

**Avis : la note n'est pas à valider en l'état.** Trois constats sont bloquants (une citation qui répondait à autre chose, deux affirmations fausses) et treize sont importants. Le reste est solide : les citations existent toutes mot pour mot, les 340 décisions sont toutes placées, les textes d'écran cités sont ceux des planches.

## Ce que j'ai lu, et ce que j'ai vérifié

**Lu en entier** : `note-inscription.md` ; `couverture.md` ; note de reprise du 21/10, lignes 715 à 1099 ; complément du 31/10 ; `A-FAIRE.md`, lignes 1 à 640 ; `remarques.md`, `textes-choisis.md`, `libelles-couleurs.md`, `a-integrer.md` ; la note de PR-3.14 (`drive/PR3-14.md`) ; `ecarts.md` du 28/12 ; les LISEZ-MOI du 28/12 au 02/01 (palette, style, style A, corrections de PR-2.5, textes restants, avant-envoi, maquettes, pause, intégration, petites corrections, textes choisis, cohérence).

**Lu en partie** : journal des 01 et 02/11 (sections du 23/12 au 01/01, quelques lignes de novembre, le reste par recherche) ; note du 25/11 (début et annotations) ; relevé du 31/10 ; annexe A contre la v7.0 (début) ; contrôle final du 26/12 (§6) ; passation du 28/12 ; spécification de CT-1.4 ; `drive/` JU-7.9, TE-2.12, TE-2.13, PI-11.6, JU-11.8 (tables et recherches) ; `sans-numero.tsv` (début, puis sa copie dans la couverture).

**Pas lu** : le registre en entier ; le canevas ; les captures ; la version de test.

| Vérifié un par un | Nombre | Comment |
| --- | --- | --- |
| Sujets | 38 sur 38 | texte, annotations et « À savoir », contre les sources |
| Décisions numérotées | 340 sur 340 | présence et sort, contre le tableau source ; aucune ne manque ; la 337 est dans deux sujets, comme dit |
| Annotations | 128, sur 114 entrées | entrée lue en v7.2, et en v7.1 si réduite ; **les plus longues par leur début et leur fin seulement** |
| Citations | toutes les expressions entre guillemets, 412 | recherche automatique mot pour mot ; contexte lu pour celles qui fondent une entrée |
| Textes d'écran | ceux que la note cite | recherche dans le code des planches ; affichage non rejoué dans un navigateur |
| Remarques de la relecture | 61 sur 61, et O1 à O9 | statut comparé à la source |
| Décisions sans numéro | P01 à P55 | contre `A-FAIRE.md`, la passation et les remarques |

L'empreinte de la v7.2 annoncée par la note est exacte.

## Constats

### Bloquants

| N° | Sujet | Ce que dit la note | Ce que dit la source | Correction proposée |
| --- | --- | --- | --- | --- |
| 1 | 9, ligne 227 | « le signal poitrine n'y est plus » (à l'accueil) serait décidé par : 04/11, « non pas ici, seulement en méthode », « non aussi en CGU » | **Ces mots portaient sur autre chose.** « ici » est la fiche « Crevasses », où une section venait d'être posée ; la seconde réponse confirme les conditions d'utilisation (complément, décision 257, ligne 185 ; journal, ligne 94, fil `9d5fb425`). Pour l'accueil : « ok » à la piste B, le 04/11 (journal, « décision 257 »), et « 2. validé », le 25/11, 10 h 37 (journal, section du 25/11 ; décision 287) | Citer « ok » (04/11) et « 2. validé » (25/11) pour l'accueil. Garder les deux autres citations seulement pour la place du texte : ni dans « Crevasses », oui dans les conditions |
| 2 | 33, annotation de `D-780`, ligne 766 | « l'application ne dit plus que les alertes ne suivent pas toujours un changement de téléphone » | **Elle le dit encore.** La bulle de prise en main de l'historique affiche : « L'historique et ses alertes ne suivent pas toujours un changement de téléphone. » (`E1-Aide-Historique`, ligne 524, et `E1-Aide-Scan`). C'est la place choisie le 24/12 (`A-FAIRE.md`, lot 6). La porteuse a fait retirer le message de l'historique vide (remarque 33), pas celui-ci | Réécrire : le message quitte l'historique vide ; il reste dans la bulle, vue une seule fois. Lui demander si la bulle doit suivre. P07, dans la couverture (« retiré le 01/01 »), est à corriger aussi |
| 3 | 25, ligne 610 | « Fonction absente du registre jusqu'ici. Reste à décider : ce qui déclenche l'obligation » | **Le registre la porte depuis le 18/11** : `D-437`, condition 5, « mise à jour obligatoire pour une application dépassée » (v7.1 ; réduite en v7.2, où l'annotation du 24/12 parle de « l'écran de mise à jour » et d'une exception à cette condition). Le « à inscrire » de la décision 56 date du 07/10 | Dire : principe déjà à `D-437` (condition 5) ; la note inscrit la forme de l'écran. Annoter `D-437`. Ce qui reste ouvert : la règle qui dit qu'une version est « dépassée » |

### Importants

| N° | Sujet | Ce que dit la note | Ce que dit la source | Correction proposée |
| --- | --- | --- | --- | --- |
| 4 | §1 ; 28, 29, 31, 32, 33 | « Quand une décision y est, je renvoie à son repère » (note de PR-3.14, en attente pour la v7.3) | **Plusieurs de ces décisions ont été changées le 01/01, et la note ne le dit pas.** Inscrites telles quelles, elles contrediraient les écrans : `EA-D16` (ligne de la copie gardée sous l'historique : retirée, remarque 34) ; `EA-D18` (« Elle va sur votre compte Google. » reste : retirée, 35) ; `EA-D13`, `EA-D15` (phrase d'autorisation : réécrite, 26) ; `EA-D20`, `EA-D23` (texte d'avant les photos, 25) ; `EA-D22` et `JU79-D17`, `JU79-D22` (« En savoir plus sur vos données et vos droits » : devenu « Vos données et vos droits », 24) ; `EA-D24` (texte du signalement : retiré, 27) ; `EA-D25` point 3 et `EA-D28` (« Ne désinstallez pas l'application avant. » : retirée, 40 ; « Besoin d'aide maintenant ? » : « Numéros d'urgence », 32) | Ajouter une table « Décisions des notes en attente, changées depuis », avec le repère, ce qui change et le sujet |
| 5 | 35, ligne 810 | Dans le texte à inscrire, sous le nom de la porteuse : « « Ficolia » plutôt qu'un pronom ». L'« À savoir » le dit « lecture de Claude », tirée de « l'usage constant des écrans » | Aucune décision trouvée. **L'usage n'est pas constant** : « Nos verdicts portent sur la plus récente que nous connaissons » (le texte même de l'annotation de `D-367`, sujet 26), « Nous ne connaissons pas ce produit » (acté), « notre verdict » (sujet 19), « Nous sommes désolés » (sujet 30) | Retirer la règle du texte à inscrire, et la question 5 du §6 |
| 6 | 14, lignes 326 et 330 | « jamais un type suggéré moins exposant que ce que dit le nom », attribué à la porteuse (16 et 22/10) et donné comme « application » dans `D-49` | Journal du 22/10, ligne 56 : elle a dit « oui » à la piste (a) ; la règle est notée « règle **à écrire** », par Claude. Rien ne montre qu'elle lui a été posée | Marquer « Proposition de Claude », dans l'entrée et dans `D-49` (« précision », non « application ») |
| 7 | 16 et 18 ; couverture, lignes 333, 340 et 353 | 321 (le spray), 328 et 340 (le parfum dans le lait corps) : « Remplacées » | **Encore en vigueur.** 321 : « Pour ce type de produit, un ingrédient est signalé par précaution. » est au tableau du sujet 16 et sur les planches ; la note écrit elle-même « phrase du spray : reste ». 328 et 340 décrivent toujours le lait corps d'exemple | 321 : inscrite. 328 et 340 : sans effet au registre (exemple du prototype). Même remarque, plus légère, pour la 2, dont « la règle tient » |
| 8 | 19, `D-265`, ligne 476 | Le plafond de deux éléments est levé par une annotation de `D-265` seule | En v7.1, l'annotation du 02/11 de `D-265` demande de la reprendre « avec `D-165` » ; **`D-165` (« plafond de deux mentions par verdict ») porte la même règle** et reste sans annotation de clôture. Le relevé du 31/10 (§1) ajoute `D-214`, dont la procédure reprend le plafond | Annoter aussi `D-165`, et le plafond dans `D-214` |
| 9 | 9 | La décision 132 est « inscrite » | La moitié qui compte n'est nulle part : « **la palette de la marque prime sur les couleurs du fichier** » de l'ouverture (note de reprise, décision 132). `PASSATION.md` (§3, point 6) la dit « reste à l'inscrire » | L'ajouter au sujet 9 (ou 6), avec l'écart aux teintes de l'ouverture validée |
| 10 | 13 et 14 | La question du type sort du lancement : annotations de `D-47`, `D-49`, `T-442`, `T-444` | `A-FAIRE.md`, bloc « la question du type de produit sort du lancement » : à répercuter sur `D-47`, **`D-113` (B1)**, etc. `D-113` (B5) décrit aussi cet écran. La note annote `D-113` deux fois, mais pas sur ce point | Ajouter une annotation de `D-113` (B1, B5) |
| 11 | 1, `D-223`, ligne 82 | « reste à l'étape 8 : le fichier du bloc G » | Il reste aussi **l'annexe A** (177 lignes) : confrontée à la v7.0, à valider par la porteuse et à repasser sur le registre en vigueur (`A-FAIRE.md`, tâches 4.2 et 4.5). La note du 25/11 la citait parmi les restes. Cette note n'en parle nulle part, pas même au §7 | L'ajouter à l'annotation de `D-223` et au §7 |
| 12 | 29, ligne 688 | « Clos sans autre retour : […] celle du lien » (la place de « Vos données et vos droits ») | **Elle l'a validée** : « OK », 01/01, 22 h 16 à Paris, fil `cebcd38c` (remarque 53 ; `A-FAIRE.md`, lot 20 : « Validé par elle dans ses fils »). Le statut final de la remarque 53 cache cet accord, et la couverture le reprend | Dire : place du lien validée. Retirer la remarque 53 de la liste de la question 3 du §6, ou la nuancer |
| 13 | 11, ligne 273 ; §6, question 4 | Moment des bulles « Historique » et « Menu » : le 29/10, elle les voulait au retour ; le prototype montre la première ouverture « faute de pouvoir simuler » | Il manque deux de ses réponses : **« oui première fois »**, 09/11 (décision 279, écart alors limité au prototype), et « 2. ok », 28/12 (la bulle s'affiche sur l'écran demandé) | Les citer dans le sujet et dans la question, pour qu'elle réponde en connaissant ses trois réponses |
| 14 | Couverture, §3 | Remarques 9, 10, 11, 12, 28 et 44 : « choix, accord ou report **dit dans le sujet** » | Les sujets 13, 14, 28 et 31 n'en disent rien. Ce sont pourtant des « ok » de la porteuse : seconde phrase retirée, « Nom indiqué » séparé du nom tapé, type sur sa ligne (9 à 11) ; titre sur une ligne (12) ; dessin « caméra refusée » validé (28) ; phrase sur l'objet de l'e-mail retirée (44) | Une ligne par remarque dans le sujet, ou corriger le statut dans la couverture |
| 15 | 16, `D-1053`, ligne 390 | Seules CT-1.3, CT-1.4 et CT-1.5 ont une trace | `D-1053` cite aussi PR-2.3, PR-2.8 et PR-3.11, et demande de confirmer la « limite B ». **Ces traces existent** : guide de séance validé (décision 326) ; version de test, avec ses dates (`A-FAIRE.md`, 10/12) ; « limite B » et « version A » (décision 268, 04/11) | Compléter l'annotation. Dire que PR-2.1, PR-2.7, PR-3.12, CT-1.6 et CT-1.7 n'ont pas été cherchées, si c'est le cas |
| 16 | 37, `D-552`, ligne 844 | Nouvelle précision : le test hors cible s'est fait sur une page publique, avec Tally | **Déjà au registre** : `D-958` (« Support de PR-2 : GitHub Pages et Tally »), et `D-552` y renvoie elle-même. La note dit « Rien n'est inscrit deux fois » | Retirer l'annotation, ou n'y garder que ses mots et le renvoi à `D-958` |

### Mineurs

| N° | Sujet | Ce que dit la note | Ce que dit la source | Correction proposée |
| --- | --- | --- | --- | --- |
| 17 | 13, ligne 313 | « Une heure plus tôt le même jour, tu avais dit « ok » […] puis « en fait non » » | La remarque 8 donne douze secondes entre les deux, et aucune heure pour la décision qui suit | « Plus tôt le même jour » |
| 18 | 13, ligne 315 ; K2 | `T-640` pour `CA-6.2` : « fausse référence » | `T-517` (v7.2) relie les deux : à trancher à CA-6.2 « après deux mesures (`T-640`) ». Ce n'est pas l'entrée à citer pour la décision, mais un préalable, clos depuis | « Référence mal choisie » ; ajouter `T-517` aux liens justes ; revoir K2 |
| 19 | 14, « À savoir » | « D'où vient le type suggéré : aucune source ne le dit » | La décision 272 dit d'où il ne vient pas, au moins pour la liste collée : suggestion d'après le nom abandonnée (« rare qu'un nom de produit donne sa catégorie ») | L'ajouter ici et dans l'annotation de `D-344` |
| 20 | 7, ligne 186 | « Revient sur `ECARTEE-40` » | Ce repère ne figure ni en v7.1 ni en v7.2 ; il vient de la note de reprise | Dire d'où il vient |
| 21 | 23, tableau | Textes du 02/01 | Manquent « liste absente » (« L'évaluation n'a pas pu se faire. » et la suite), « Pas de connexion », « Connexion insuffisante », « Recherche du produit… » | Compléter, ou dire que le tableau est partiel |
| 22 | 32, ligne 740 | Quatre étiquettes | L'historique montre aussi « Photos envoyées » (`E5-Historique-PhotosEnvoyees`, 28/12) et la ligne « Scan en attente » | Ajouter |
| 23 | 35, ligne 810 | « Un lien seul sur sa ligne porte une flèche, sans soulignement » | Exceptions laissées soulignées et validées : « Vos données et vos droits », « Modifier », entre autres (remarques 53 et 58) | « sauf… » |
| 24 | 5 | `D-1189` est citée, sans annotation | En v7.2 elle dit « Pas encore appliqué ». C'est fait : consigne corrigée le 25/12 (journal), planche des règles le 02/01 | Annoter `D-1189` : application |
| 25 | 26, `D-410` | Option confirmée le 02/12 | Confirmée de nouveau le 28/12 (`TE28-D34`), et la note de TE-2.12 prévoit déjà cette annotation | Dire que les deux notes annotent `D-410` pour la même confirmation |
| 26 | 21, `O-52` | « précision » | `O-52` est **fermé** depuis le 15/10, à titre provisoire | Le dire |
| 27 | Lignes « Action » | Sujet 20 : annotation de `D-262` ; 28 : de `D-334` | Ces annotations n'existent pas (et `D-262` dit déjà « retiré du verdict » depuis le 30/10). À l'inverse, `D-1071` (28), `T-605` et `T-557` (9) sont annotées sans être nommées ; le sujet 5 annonce deux annotations et en porte trois | Aligner |
| 28 | §1 et 1 | « jusqu'au 02/01/2027, 0 h 41 » | Le §7 dit 0 h 53 ; le contrôle de cohérence (P55) est au suivi à 0 h 50, heure de Paris | Une seule heure |
| 29 | §1 | « 480 caractères au plus » | L'entrée des limites en compte environ 500, celle des points ouverts près de 990 | Le dire, ou scinder |
| 30 | §1 | « Six notes attendent déjà la v7.3 » | Le dossier en contient une de plus, la suite de TE-8 (sans rapport avec le prototype) ; elle cite elle-même celle de MC-4.6 | « Au moins six, pour ce qui touche le prototype » |
| 31 | 16, `D-904` ; P03, P04, P16, P17 | 23/12 ; 25/12 | La passation du 28/12 (§3) donne 24/12 pour P03 et P04, 26/12 pour P16 et P17 (réponses de nuit) | Choisir, et dire que la date suit le bloc du suivi |
| 32 | Couverture, en-tête | « Décisions 1 à 340 : 194 inscrite ; 47 […] ; 100 » | La somme fait 341 : la 337 compte deux fois | Le dire |
| 33 | 18 et 8 | 14, 71 : « inscrites » | La 14 est une règle de construction du prototype, absente du texte du sujet ; la 71, voir les oublis | 14 : sans effet au registre |

## Oublis

**Décisions dites « inscrites », dont le contenu n'est nulle part dans le sujet**
- **9** (« Signaler une erreur » discret, sous la composition) et **105** (« Ce que vous attendiez », avec « plus sévère » et « moins sévère ») : sujet 29.
- **11** (le rappel « Verdict grossesse » retiré du cadre coloré ; le titre est le seul repère de la ligne lue, `L-36`), **28** (carte du produit avec photo, ingrédients et signalement en bas de l'écran de verdict), **71** (« Le rappel d'un produit porte toujours sa photo », notée « à inscrire ») : sujet 8.
- **41** (le code lu est affiché), **42** (un ingrédient signalé sans texte donne le même message que « non évalué » ; `D-68`), **160** (un produit du catalogue garde son verdict sans réseau) : sujet 23.
- **114** (au lancement, pas de retrait d'une seule ligne de l'historique) : sujet 33.
- **129** (1 000 caractères, compteur à partir de 900) : sujet 31. **102** (flash, éteint au départ) : sujet 28.
- **214** et **220** (titre « À savoir sur ce verdict » ; largeur partagée des cases) : sujet 19.
- **234** (« Accepter » mène à la caméra) : listée au sujet 9, dite seulement au sujet 10.
- **294**, points 8 et 9 : le panneau du parfum ne dit plus « On ne peut pas savoir ce que recouvre ce terme. » ; pas d'écran pour l'attente de vérification de version (`D-437`).

**Entrées fermées qui gardent l'ancien état** : `T-394` et `O-53` disent encore le signal poitrine à l'accueil. La note du 25/11, que celle-ci remplace, proposait de les annoter ; elle annotait aussi `O-73` et `O-71`. Dire pourquoi elles sont abandonnées, ou les reprendre.

**Sujet ouvert jamais inscrit** : proposer de reprendre en photo une liste trop ancienne (« ok pour la remarque inci », relevé du 31/10, §6 : « inscrire, comme sujet ouvert »).

**Décisions sans numéro, du 10/12 au 02/01** : hors les remarques du constat 14, je n'en ai pas trouvé d'absente.

## Règles de forme

Aucune adresse e-mail, aucun identifiant de fichier Drive, aucun nom de testeuse, aucune citation d'avocat, aucun ingrédient nommé hors du parfum : rien trouvé dans la note ni dans la couverture.

## Ce que je n'ai pas pu vérifier

- **Les 370 entrées « citées par les sources »** (§7) : chiffre non refait. Celles que la note elle-même cite existent en v7.2, sauf `ECARTEE-40` et `VERROU-4`, qui n'ont pas de ligne propre.
- **Une entrée qui contredirait une décision sans employer ses mots** : même limite que la note.
- **Les entrées très longues** (`T-604`, `T-609`, `T-638`, `T-541`, `O-96`, `D-114`, `D-112`…) : lues par leur début et leur fin.
- **Les conversations** : plusieurs accords ne sont connus que par un compte rendu de Claude (« d'après la session de relecture »).
- **L'affichage réel** des textes : je les ai trouvés dans le code, sans ouvrir chaque écran. Que les planches soient identiques au canevas vient du suivi.
- **Les mesures** (contrastes, écarts de couleur, 179 écrans sous 48 points) : comparées à leur source, pas recalculées.
- **Les énoncés des décisions 190 à 192** : connus seulement par résumé, comme la note le dit.
