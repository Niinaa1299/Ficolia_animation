# Ce qui reste à faire pour clore le prototype et lancer les tests

Liste de suivi, tenue tâche par tâche. Écrite le 05/11/2026 ; tableaux des §1 à §8 remis à jour le **10/12/2026** (midi, puis après-midi : références du registre revérifiées), blocs datés de « Reprendre ici » jusqu'à cette date. On la met à jour à chaque séance : une tâche faite reçoit sa date et son commit, une tâche tranchée reçoit les mots de la porteuse.

## 0. Reprendre ici (note de passation, fin de la séance du 04-05/11)

**Passation du 28/12 : lire d'abord `prototype/Ficolia_Note_Passation_Prototype_28_12_2026.md`** (la conversation du 03 au 28/12 : ce qui est fait, tes choix, ce qui reste ouvert, qui attend quoi). Avant elle :

**Passation du 02/12 : lire d'abord `prototype/Ficolia_Note_Passation_Prototype_02_12_2026.md`** (ouvrir la nouvelle session, ce qui reste ouvert, qui attend quoi, état du canevas et du dépôt).

**Décisions en attente** (« à inscrire comme déciosn en attente », porteuse, 01/01/2027, 20 h 45 UTC, fil `c59cb217`)
- **Connexion lente** : délai avant la mise en attente du scan (`T-130`, `TE212-O3`).
- **Âge maximum d'un verdict affiché** (`T-242`), avec la toxicologue. Ce seuil pourrait disparaître, et l'écran « Verdict à mettre à jour » avec lui.

**Mise à jour du 02/01/2027, 06 h 47 UTC : seconde passe de `PR-3.7` faite, et validée par toi (`PR-3.8` : « Valider le contrôle », 02/01)** (`propositions/2027-01-02-pr-3-7-seconde-passe/LISEZ-MOI.md`)
- 196 écrans : aucune erreur, contraste bon, 48 px partout, rien de coupé à 200 %, liens bons, copies identiques.
- **Corrigé pendant la passe** (54 écrans) : les bulles d'aide grandissent avec le texte ; « Photographier la liste d'ingrédients » sur toutes les copies ; deux libellés de lecteur d'écran.
- **Reste** : « interdit dans les cosmétiques » (avocats) ; la bulle du « i », « pour comprendre ce niveau » (séance des textes) ; trois points pour le développement.
- **Canevas** : version `1798872449-352d` (06 h 47 UTC), identique au dépôt.
- **Ce qui reste pour clore le prototype, au 02/01** :
  1. ~~les cinq grilles du test hors cible~~ : **on s'en passe** (« non pas les grilles, passe outre », porteuse, 02/01). `PR-2.5` est clos sur les commentaires seuls. Limite : ce test ne dit pas si les phrases sont comprises ; à éprouver avec la cible (`PR-4`) ;
  2. **la séance des textes et celle du design et des animations : en février ou en mars** (« les textes auront leur seance dédiée prévu en février ou en mars / tout comme le design des animations »). Date à fixer. Ce qu'elles reprendront : `propositions/2027-01-02-seances-reportees/LISEZ-MOI.md`, dont **la phrase qui manque au niveau 1** ;
  3. inscrire la note de `PR-3.9` au registre, dans la discussion de méthodologie ;
  4. les relectures : avocat, toxicologue, sage-femme ;
  5. tes coches dans la page « Planning Ficolia » : `PR-2.5`, `PR-3.7`, `PR-3.8`, `PR-3.9`, `PR-3.10`.

**Mise à jour du 02/01/2027, 06 h 38 UTC : décisions prises dans la session `PR-3.9`, appliquées** (`propositions/2027-01-02-decisions-pr-3-9/LISEZ-MOI.md`)
- **La bulle de l'échelle revient** dans la prise en main (« non non on ne retire pas la bulle du tuto de prise en main !! ») : annule le lot 37 de la relecture. 196 écrans actifs.
- **Le volet du « i »** : une phrase, puis « Méthode » ; plus de liste des quatre niveaux. Il s'ouvre toujours seul au premier niveau 3 ou 4 (« oui »). Titre : « À propos de ce niveau » (« Garder ce titre », porteuse, 02/01, session principale).
- **« le plus élevé »** au lieu de « défavorable » : coloration et palette.
- **Changement de téléphone** : la phrase quitte la bulle de l'historique (« on enleve ») ; **la politique de confidentialité devra le dire** (« Oui, dans la politique »), texte à écrire, à relire par l'avocat. Écart à `D-780`, à dire à l'avocat et à vérifier dans l'analyse d'impact.
- **Bulles « Historique » et « Menu »** : « À la première ouverture », dans l'application aussi. C'est déjà le cas ici.
- **Fiche « Crevasses »** : fin validée (« Valider la phrase »). À relire par la toxicologue, la sage-femme et l'avocat (elle invite à consulter : `D-274`).
- **Canevas** : version `1798871912-c089` (06 h 38 UTC).

**Mise à jour du 02/01/2027 : le style A est appliqué à tous les écrans du lancement** (`propositions/2027-01-02-style-a/LISEZ-MOI.md`)
- « Appliquer le style A » (porteuse, session principale). 195 écrans actifs et la planche « Fondations ». « Après le lancement » et « Ecrans caducs » gardent l'ancien style (porteuse, 01/01 : pas maintenant).
- **Faits dans le même lot**, comme décidé le 26/12 : 48 px partout ; texte doublé, plus aucun écran coupé, et la photo laisse la place au texte ; contenance sous la marque dans « Choisir le produit », la dernière liste qui ne l'avait pas ; « Retour » au lieu de « Retour au verdict » après un écran sans verdict.
- **Trouvé et corrigé** : `E5-Info-Volet-N1`, ancienne copie du verdict (échelle en barres), oubliée par le contrôle de cohérence.
- **À tracer au registre** : fond crème et cadres blancs, l'inverse du brief (§5) et de la séance des 27-28/09. La note de `PR-3.9` (sujet 4) dit encore que le style n'est pas appliqué.
- **Limites** : ni vrai téléphone, ni lecteur d'écran ; coût du relief sur un téléphone modeste non mesuré ; à 200 %, les mots de la barre d'onglets ne doivent pas doubler (à régler au développement).
- **Suite** : la seconde passe de `PR-3.7`, faite le même jour (ci-dessus).
- **Canevas** : version `1798871539-e0db` (06 h 32 UTC).

**Mise à jour du 01/01/2027, 23 h 50 UTC : contrôle de cohérence de tout le prototype** (`propositions/2027-01-02-controle-coherence/LISEZ-MOI.md`)
- Demande : « vérifie que tout le prototype est cohérent et que tu n'as introduit aucune erreur ou oubli », puis « fais PR 3.9 en session dédiée avec double relecture avant de livrer » (porteuse, session principale).
- **Corrigé, 39 planches** : huit mots périmés du lexique, dont deux par oubli de Claude ; la case du mamelon dite de deux façons ; l'ingrédient d'exemple « inconnu » ; 48 px dans les fondations ; trois titres ; `prototype/LISEZ-MOI.md`.
- **Style A : appliqué** (« Appliquer le style A », porteuse, 02/01, sur les captures) : voir le bloc du 02/01 ci-dessus.
- **`PR-3.9` : note livrée le 02/01 à 00 h 21 UTC, validée par toi le 02/01 à 06 h 45 UTC** (`PR-3.10`, « Valider la note », commit `34b9b33`, après une troisième relecture). **Reste : l'inscription au registre**, dans la discussion de méthodologie, avec `couverture.md`, `sans-numero.tsv` et les relectures ; lire le §4 bis avant d'inscrire les notes `PR-3.14` et `JU-7.9`. Session « Ficolia · PR-3.9, note d'inscription au registre », branche `claude/registre-pr-3-9` (commit `ce83e94`, **non fusionnée**), dossier `propositions/2027-01-02-pr-3-9-note-inscription/`. 38 sujets, 34 nouvelles entrées, 140 annotations, décisions 1 à 340 et celles sans numéro jusqu'au 02/01. **Rien n'est inscrit.**
  - Deux relectures : un relecteur neuf (33 constats, dont 3 bloquants, tous suivis d'après la session), puis le rédacteur lui-même, qui le dit : la seconde n'est pas indépendante.
  - **Registre v7.2** : reconstituée par cette session depuis l'archive, empreinte identique à celle du journal de génération (confirmée par le relecteur). Elle n'est pas déposée : le dépôt est public, et le contrôle de R1 par la porteuse reste dû.
  - Cinq questions à la porteuse, posées dans cette session, une par une ; la première : la fiche « Crevasses » et `D-274`.
  - **Notes en attente pour la v7.3** : plusieurs décisions de `PR-3.14` (`EA-D13`, `D15`, `D16`, `D18`, `D20`, `D22` à `D25`, `D27`, `D28`) et de `JU-7.9` (`JU79-D17`, `D22`) ont changé pendant la relecture du 01/01. Inscrites telles quelles, elles contrediraient les écrans : table au §4 bis de la note.
  - **Avocat** : sa dispense de relecture (`EA-D22`) reposait sur des écrans qui disaient l'usage des données ; plusieurs ne le disent plus. La relecture redevient nécessaire (lecture de Claude).
  - **Reste** : l'annexe A à repasser sur la v7.2 (4.2 et 4.5).

**Mise à jour du 01/01/2027, 23 h 41 UTC : nouveaux libellés de verdict** (remarque 2 ; `libelles-verdict.py`, branche `claude/libelles-couleurs`, commit `4634a4d` ; 76 planches)
- « jeu 2 » (porteuse, 23 h 34 UTC, session « libellés et couleurs du verdict ») : **1** Composition à signal faible ; **2** Composition à signal modéré (inchangé) ; **3** Composition à signal élevé ; **4** Composition à signal critique. Revient sur `D-103` : à tracer avec son accord. **Toxicologue et juriste** : à relire (`O-22` portait sur « incompatible »).
- **Point à voir avec la toxicologue** : au niveau 1, « signal faible » est écrit au-dessus de « sont sans effet nocif connu ». Quand aucun ingrédient n'est signalé, le libellé annonce un signal que la phrase dément.
- La phrase de la bulle de l'échelle suit (PROPOSITION). Ne changent pas : « Aucun signal identifié », qui parle d'un ingrédient, et les définitions du lexique.
- **Contrôle** : 76 planches, aucune erreur, chaque libellé sur une ligne, rien de nouveau à 200 %, liens bons.

**Mise à jour du 01/01/2027, 23 h 39 UTC : le nouveau panneau d'ingrédient est partout** (remarque 49 ; `propositions/2027-01-02-panneau-ingredient/`, 17 planches : 8 listes de la grossesse, 9 de l'allaitement)
- **Accord** : « panneau ingrédient est déjà tranché dans la conversation de relecture non ? » (porteuse, session principale). Dans le fil `b72bd23c`, la proposition disait « je ferai pareil pour tous les panneaux d'ingrédient » ; sa réponse : « met à jour » (21 h 26 UTC) ; elle a ensuite retouché `EA-Ingredients-Baume` et fermé le fil (21 h 41 UTC).
- **Le panneau** : le nom, le nom courant en petit gris (sauf s'il est identique), la fonction sans titre, « Pourquoi est-il signalé ? » (PROPOSITION) si l'ingrédient est signalé, puis « Source », repliée. Bouton « Fermer » à 48 px. Les phrases des cas particuliers ne changent pas (ingrédient inconnu, type non précisé, verdict à mettre à jour, produit rincé).
- **Contrôle** : 17 planches, aucune erreur, rien de coupé à 200 % ; 117 panneaux ouverts un par un, source dépliée. **Toxicologue** : titre et textes. **À tracer au registre** : la source est à un geste (`D-53`).

**Mise à jour du 01/01/2027, 23 h 35 UTC : nouvelles couleurs de verdict** (remarque 6 ; `couleurs-verdict.py`, branche `claude/libelles-couleurs`, commit `26e6c3f` ; 76 planches)
- **Choix de la porteuse** (session « libellés et couleurs du verdict ») : vert `#5CC46A`, jaune `#FFE100`, orange `#FF8126` (« on change le orange on n'éclarcit très très legerment », 23 h 27 UTC, puis « Appliquer la nuance 1 », 23 h 28 UTC), rouge `#C4002F` inchangé. Teintes pâles de la jauge : `#C6EACB`, `#FFF4A6`, `#FFD3B3`.
- **Exception à `VERROU-4`, acceptée par elle** : le vert est maintenant plus foncé que le jaune. Le même message lui disait que l'accord valait pour cette exception. **À tracer au registre** avec son accord, comme le retour sur `D-107` et sur le choix du 28/12 ; `design/tokens.json` (dans le zip du brief) garde les anciennes valeurs.
- **À tester avant la sortie, avec des personnes daltoniennes** : en deutéranopie et en protanopie simulées, le vert « sans signal identifié » et l'orange « préoccupante » sont les deux couleurs les plus proches. Calcul, pas un test. La couleur ne doit donc jamais s'afficher sans son libellé (`T-219`, `T-220`) : vérifié sur les cartes, les listes, les teintes de palette et le volet du « i ».
- **Contrôle** : 76 planches, aucune erreur, contraste du texte d'au moins 4,5:1, liens bons. Quelques écrans d'« Après le lancement » et d'« Ecrans caducs » sont dans le lot, pour garder une seule palette ; rien d'autre n'y change. Les essais datés d'« Ecrans caducs » gardent les anciennes couleurs.
- **Libellés** (remarque 2) : choisis depuis (ci-dessus).
- **Style : A** (« Style A », porteuse, 23 h 32 UTC, session de relecture, sur les captures du 28/12) : relief sur la carte du verdict seulement ; le reste à plat avec un trait fin ; l'historique et la recherche en lignes. Referme le choix rouvert le 28/12. **À faire ici : le lot du style**, sur tous les écrans, avec les boutons de 48 px et les écrans coupés à 200 %. Les libellés, les couleurs et le panneau d'ingrédient sont en place : c'est la tâche suivante. Puis la seconde passe de `PR-3.7`.

**Mise à jour du 01/01/2027, 23 h 30 UTC : lot 39 de la relecture, la fin de phrase d'une teinte de palette** (`lot-39.py`, commit `8ab611b`, 6 planches `E3-Verdict-PaletteListe*` et `E3-Allaitement-PaletteListe*`)
- « Même fin de phrase » (porteuse, 01/01, 23 h 27 UTC, session de relecture) : « Et comme ce produit ne se rince pas, la peau reste plus longtemps en contact avec ses ingrédients. », comme sur l'écran de la palette. La question ne citait que le niveau 3 ; le niveau 2, qui portait la même ancienne fin, est aligné aussi. **Toxicologue** : à relire.
- **Reste ouvert** : la coloration (`E3-*-Kit`, `-KitListe*`) garde « De plus, ce type de produit en accentue les effets. » Elle se rince : sa raison est à trouver avec la toxicologue.

**Mise à jour du 01/01/2027, 23 h 27 UTC : lot 38 de la relecture, le 15 et le 112 en boutons** (`lot-38.py`, commit `591c781`, 20 planches : 19 `E4-Signalement*` et `E6-Fiche-DejaUtilise`)
- « Mettre les boutons » (porteuse, 23 h 25 UTC, session de relecture, sur capture) : sous la phrase, deux boutons de 48 px, comme dans « Numéros d'urgence ». Mots inchangés ; au signalement, la phrase sur la réaction importante commence un nouveau paragraphe. **Avocat et sage-femme** : à relire avec tout l'écran (`T-457`).

**Mise à jour du 01/01/2027, 23 h 25 UTC : la porteuse a terminé sa relecture du prototype** (« relecture terminée de mon côté. les écrans après le lancement et caducs ne sont pas à traiter maintenant », 23 h 22 UTC, session de relecture)
- **En ligne** : toutes les corrections, lots 5 à 37 (puis le lot 38, ci-dessus). Le suivi remarque par remarque est sur la branche `claude/relecture-prototype` (commit `d1740af`, `propositions/2027-01-01-relecture/remarques.md`), **non fusionnée** : à faire seulement avec son accord (R6). « Clos sans autre retour » n'est pas un accord mot pour mot.
- **Pas maintenant** : les pages « Après le lancement » et « Ecrans caducs ». Ne rien y corriger ni proposer. Leurs fils restent ouverts.
- **Contrôle général après la relecture** (lecture seule, 210 écrans actifs, 390 × 844) : aucune erreur, liens bons, contraste bon. À 200 %, sept écrans coupés : `E3-Code-DeuxProduits`, `E3-Scan-Demande`, `E3-Scan-Reglages`, `E4-Photo-Envoyees`, `EA-Verdict-Baume-Incomplet`, `-Vert`, `-ZoneIncomplete`. Zones à toucher sous 48 px sur 179 écrans : pour le lot du style. Les textes « coupés » relevés sur le scanner, l'ouverture et les résultats sont des libellés réservés aux lecteurs d'écran. Ce n'est pas la seconde passe complète de `PR-3.7` (mots interdits et cohérence des copies non repassés), à faire une fois les libellés et les couleurs choisis.
- **À trancher par elle, un par un** (restent les 4 et 5, dans la « séance des textes ») :
  1. ~~le panneau d'ingrédient (remarque 49)~~ : **fait** partout (ci-dessus) ;
  2. ~~15 et 112 en boutons dans « Réaction à un produit »~~ : **fait** (lot 38, ci-dessus) ;
  3. ~~la fin de phrase pour une teinte de palette~~ : **fait** (lot 39, ci-dessus) ;
  4. l'accroche de l'ouverture : « pas ici, en session dédiée avec le choix du nom "séance des textes" » (porteuse, d'après la session de relecture) ;
  5. « Qui évalue » : même session ;
  6. ~~le style, A ou B~~ : **A**, appliqué le 02/01.
- **Autres sessions** : « libellés et couleurs du verdict » (`claude/libelles-couleurs`), « design et animations ». **Plus tard** : schémas des fiches.
- **À faire relire** : avocat, toxicologue, sage-femme, selon les points notés lot par lot ci-dessous.

**Mise à jour du 01/01/2027, 23 h 22 UTC : lot 37 de la relecture, la bulle d'aide de l'échelle est retirée** (`lot-37.py`, commit `d0e5928`, 5 planches)
- « Retirer la bulle » (porteuse, 23 h 18 UTC, session de relecture) : le volet du « i » montre déjà les quatre niveaux. Le deuxième verdict mène au verdict ordinaire ; la bulle du « i », au premier verdict, et celles de l'historique et du menu ne changent pas. Limite, dite à la porteuse : sans toucher le « i », plus rien n'explique l'échelle.
- `E1-Aide-Echelle`, que plus rien n'atteint, est **rangée dans « Ecrans caducs »**, pas supprimée (`canvas.json`, plan). Le rangement n'a pas été demandé par elle ; il lui a été dit. Dans la tâche 3.6d, il ne reste que `E1-Aide-Info`.
- **Validé par elle** (« ok », 23 h 18 UTC, fil `53f71453`, d'après la session de relecture) : le texte du lot 36.

**Mise à jour du 01/01/2027, 23 h 01 UTC : lots 35 et 36 de la relecture** (`lot-35.py`, `lot-36.py`, commit `18c19a0`, 60 planches)
- **Lot 35, le volet du « i »** : « Partez sur l'option 1 » (porteuse, 22 h 52 UTC, fil `5e8cd004`). Il montre les quatre niveaux dans l'ordre, celui du produit sur sa couleur avec « Ce produit », puis « Méthode ». Textes « Les quatre niveaux » et « Ce produit » : PROPOSITION. **À confirmer par elle** sur l'écran (capture envoyée par la session de relecture).
  - Retirés du volet : l'explication « Le niveau dépend des ingrédients, mais aussi du produit » (avec sa retouche de `E3-Verdict-Kit`) et « La liste des ingrédients indique… ». Le lexique de la méthode dit que le type de produit compte, **sans l'exemple** du gel douche et du lait corps. **Toxicologue** : cela suffit-il ?
  - Retirée aussi, dans `E7-Verdict` : la place réservée « [Pour une huile essentielle pure : phrase à écrire] ». La phrase reste à écrire si la toxicologue la veut, à un autre endroit.
  - Gardées : les phrases du coffret et de la palette. Aux niveaux 3 et 4, le volet s'ouvre toujours seul la première fois.
  - Libellés et couleurs sont lus dans le code de chaque planche : ils suivront les remarques 2 et 6, traitées dans la session « Ficolia · libellés et couleurs du verdict » (branche `claude/libelles-couleurs`).
- **Lot 36** : « "se bloque" pas français » (porteuse, 22 h 54 UTC, fil `53f71453`) : « Si l'application s'arrête ou ne répond plus, Ficolia reçoit une description du problème. Vos produits n'y figurent pas. » (PROPOSITION).
- **Confirmés par elle** (« ok parfait », 22 h 53 UTC, fils `46aea06d` et `a69f12a5`, d'après la session de relecture) : les trois liens ajoutés au lot 33 et la phrase du lot 34.

**Mise à jour du 01/01/2027, 22 h 52 UTC : lots 33 et 34 de la relecture** (`lot-33.py`, `lot-34.py`, 19 planches)
- **Lot 33** : « oui j'aime bien » (porteuse, 22 h 47 UTC, fil `46aea06d`) valide « Méthode » en ligne avec flèche (lot 26) et l'étend à « Voir vos envois » et « J'ai déjà utilisé ce produit ». La session de relecture l'a aussi donnée à « Nous écrire » (Vos envois), « Signaler une réaction » et « Voir l'avis officiel » (rappel de lot), et le lui a dit dans le fil : confirmés depuis (ci-dessus). Textes et destinations inchangés.
- **Lot 34** : « encore flou, avant quoi ? » (porteuse, 22 h 48 UTC, fil `a69f12a5`) : « Pour retirer un envoi, faites-le avant d'effacer l'historique. » (PROPOSITION), dans « Effacer l'historique ? ».
- **Au passage** : sur `E5-Allaitement-Reevalue`, l'encadré « Ce produit a été réévalué. » ne grandissait pas avec le texte du téléphone (`T-559`). Corrigé ; à taille normale, l'écran ne change pas.

**Mise à jour du 01/01/2027, 22 h 48 UTC : lot 32 de la relecture, le lien vers la politique dans « Retirer cet envoi ? »** (`lot-32.py`, commit `385948d`, 3 planches `E5-Envois*`)
- « Ajouter le lien » (porteuse, 22 h 45 UTC, session de relecture) : « Vos données et vos droits », petit et gris, sous « Garder cet envoi ». Aucun texte nouveau. Lève le troisième écart du lot 30. **Avocat** : place du lien à relire.

**Mise à jour du 01/01/2027, 21 h 53 UTC : les deux voies de l'allaitement portent le même nom partout** (`propositions/2027-01-01-relecture/titres-des-voies.py`, 9 planches : 8 listes et `E6-Methode-Lexique`)
- « Mettre partout » (porteuse, 01/01) : « Pendant la tétée, par le lait maternel » et « Pendant la tétée, par la bouche », ses titres de `EA-Ingredients-Baume`. Les explications et les « Ecrans caducs » ne changent pas.
- **R3** : dans `EA-Verdict-Baume-ZoneIncomplete`, la porteuse a complété la case : « Un ingrédient qu'un bébé peut avaler **lors de la tétée** n'est pas évalué ». Même phrase mise dans les 15 autres verdicts d'allaitement, où cet état est caché (`case-lors-de-la-tetee.py`).
- **Validés par la porteuse** (« ok », 21 h 52 et 21 h 53 UTC, fils `e4039d7c` et `a3c693e2`, remarques 42 et 38) : les textes courts d'« Envoi retiré » ; la ligne « Vos envois » dans les réglages. Déjà en ligne.
- **Toxicologue et sage-femme** : « Pendant la tétée, par le lait maternel » ne couvre pas le lait tiré, donné au biberon, alors que l'évaluation porte sur le lait lui-même. Convient-il ?

**Mise à jour du 01/01/2027, 21 h 49 UTC : lot 31 de la relecture, la garantie sur les produits revient dans les réglages** (`lot-31.py`, commit `667a3d7`, 4 planches `E5-Reglages*`)
- « ne la retire pas mais reformule la avec un ton plus doux mais concis » (porteuse, 21 h 47 UTC, fil `9038bc82`) : « Vos produits n'y figurent pas. » (PROPOSITION) à la fin des deux réglages, chiffres d'utilisation et rapport en cas d'erreur. Remplace le retrait du lot 22 : l'ajout dans la politique n'est plus nécessaire pour cette raison.
- **À tenir dans le code, et à relire par l'avocat** : la phrase n'est vraie pour le rapport d'erreur que si le code-barres, le nom du produit et le texte d'une recherche en sont retirés avant l'envoi.

**Mise à jour du 01/01/2027, 21 h 48 UTC : lot 30 de la relecture, deux sections de plus dans la politique de confidentialité** (`lot-30.py`, commit `5af2400`, 6 planches `E6-*`)
- « Quand vous retirez un envoi » et « Quand vous nous écrivez » (titres, PROPOSITION), avec les phrases retirées des écrans, celles du 29/12. Accords de la porteuse : « ok go » (21 h 45 UTC, fil `d17b8b6f`) et « ok » (21 h 45 UTC, fil `e1203e47`). Validés aussi : la version courte de « Retirer cet envoi ? » et la présentation de « Nous écrire ».
- **Avocat**, trois écarts à lever :
  1. l'écran dit « Seule une photo de l'emballage peut être gardée », la politique ajoute la liste d'ingrédients recopiée et la correction déjà faite ;
  2. dans la politique, « Les photos que vous envoyez » dit la photo d'emballage gardée sans condition, « Quand vous retirez un envoi » seulement « si elle sert déjà de preuve » ;
  3. ~~le volet « Retirer cet envoi ? » n'a pas de lien vers la politique~~ : levé (lot 32, ci-dessus).

**Mise à jour du 01/01/2027, 21 h 45 UTC : lot 29 de la relecture, « pour la tétée » disparaît** (`lot-29.py`, commit `46bc6b7`, 25 planches : 16 verdicts et 9 listes de l'allaitement)
- « "pour la tétée" qui est confus » (porteuse, 21 h 40 UTC, fil `4b7e965b` ; redit à 21 h 42, fil `34450b6e`). Case : « Un ingrédient qu'un bébé peut avaler n'est pas évalué » (complétée ensuite par elle, ci-dessus). Sans verdict : « Un ingrédient qu'un bébé peut avaler en tétant n'est pas évalué. Ficolia ne peut donc pas donner de verdict. » Bandeau des listes : « Évaluation incomplète · ingrédient non évalué ». **Toxicologue**, à relire : l'ingrédient peut être évalué pour le lait et pas pour ce qui est avalé.
- **Validé** : les trois phrases (« ok go », 21 h 43 UTC, même fil). Elles remplacent la phrase plus longue acceptée à 21 h 26 (fil `34450b6e`).
- **R3** : dans `EA-Ingredients-Baume`, la porteuse a renommé les deux voies : « Pendant la tétée, par le lait maternel » et « Pendant la tétée, par la bouche ». Gardé tel quel. Étendu partout à sa demande (ci-dessus).

**Mise à jour du 01/01/2027, 21 h 39 UTC : lot 28 de la relecture, les photos dans la politique de confidentialité** (`lot-28.py`, commit `75893a3`, 6 planches `E6-*`)
- « non à inscrire en politique de confidentialité » (porteuse, 21 h 36 UTC, fil `d1b05406`) : nouvelle section « Les photos que vous envoyez » (titre, PROPOSITION), avec la phrase validée le 29/12, mot pour mot, et une place pour le but et la durée. **Avocat** : à rédiger ; avant l'envoi, seul le lien « Vos données et vos droits » mène à cette information.
- **Décidé** : « Nous écrire » garde « Numéros d'urgence » en haut (« non laisse come ca », 21 h 35 UTC, fil `47baa116`) ; les deux écrans diffèrent par choix.
- **Validé, selon la session de relecture** : « En envoyant vos photos, vous acceptez que Ficolia les utilise. » (« ok », 21 h 37 UTC, fil `4bb9d701`).

**Mise à jour du 01/01/2027, 21 h 36 UTC : lot 27 de la relecture, les numéros d'urgence sous le bouton du signalement** (`lot-27.py`, commit `1bbb19c`, 19 planches)
- « pour quoi en haut ? j'aime pas ca coupe le remplissage du formulaire » (porteuse, 21 h 33 UTC, sur `E4-Signalement-ProduitJointes`) : la carte du haut (lot 25) part. « Numéros d'urgence », en gras, passe sous « Envoyer », à côté de « Vos données et vos droits ». « Nous écrire » garde sa carte en haut, qu'elle a validée.
- **Avocat et sage-femme** (`T-404`) : au signalement, les numéros viennent après le bouton. Ils se voient sans défiler sur un téléphone courant (390 × 844), sauf sur « Ce n'est pas le bon produit » ; sur un petit téléphone, il faut défiler partout.

**Mise à jour du 01/01/2027, 21 h 35 UTC : lot 26 de la relecture, « Méthode » dans le volet du « i »** (`lot-26.py`, 56 planches)
- « comme ça ? souligné de ctte manière ? j'aime pas trop » (porteuse, 21 h 31 UTC, sur `E3-Verdict-Kit`) : le lien devient une ligne avec une flèche, sans soulignement, comme « Numéros d'urgence » et « Source ». Même destination. Confirmé depuis (lot 33).

**Mise à jour du 01/01/2027, 21 h 32 UTC : lot 25 de la relecture, « Signaler une erreur » comme « Nous écrire »** (`lot-25.py`, commit `2718b94`, 19 planches)
- « ok applique ce changement aux écrans concernés » (porteuse, fil `3ec0b5ab`, 21 h 28 UTC) : **valide « Nous écrire »** (lot 23) et l'étend au signalement. « Numéros d'urgence » passe en haut, dans une carte à part du produit ; en bas, « Envoyer » puis « Vos données et vos droits ».
- Place des numéros au signalement : remplacée le même soir (lot 27, ci-dessus).
- **R3** : dans le volet du « i » de `E3-Verdict-Kit`, la porteuse a réuni les deux derniers paragraphes. Gardé tel quel. Sans objet depuis le lot 35, qui remplace ce volet.

**Mise à jour du 01/01/2027, 21 h 40 UTC : lot 24 de la relecture, panneau d'un ingrédient** (`lot-24.py`, commit `9ef968e`, 1 planche : `EA-Ingredients-Baume`)
- **Reprise de la remarque 49**, en pause : « met à jour » (porteuse, fil `b72bd23c`, 21 h 26 UTC), lu comme la fin de la pause. Nom, nom courant en petit gris, étiquette, fonction sans titre, « Pourquoi est-il signalé ? » (PROPOSITION) seulement si l'ingrédient l'est, une ligne par voie, source repliée. Chaque voie garde son résultat (`D-278`), « Non évalué » compris.
- **À confirmer par elle** avant de l'étendre aux autres panneaux. **Toxicologue** : titre et textes des voies. **Écart à tracer s'il est retenu** : la source est à un geste (`D-53`).

**Mise à jour du 01/01/2027, 21 h 35 UTC : lot 23 de la relecture, « Nous écrire » reconstruit** (`lot-23.py`, commit `629ea0b`, 4 planches `E6-Ecrire*`)
- **Sa demande** (fil `3ec0b5ab`) : « sa place ic ? numero d'urgende ? j'aime pas trop la construction de l'écran ». Trois temps, mêmes textes : une carte en haut (erreur, santé, « Numéros d'urgence »), le formulaire avec chaque précision sous son champ, l'envoi. Plus de bas fixe. **Mise en page à confirmer par elle.**
- **Écart** à sa décision du 28/12 (`T-404`) : « Numéros d'urgence » n'est plus au-dessus du bouton, il passe en haut, visible sans défiler, même sur un petit téléphone. Le signalement ne change pas. **Avocat et sage-femme**.
- **« e-mail » partout** (fil `ef64eb41`, « mail ou e-mail ? on a mis quoi ailleurs ? ») : « Corriger l'adresse e-mail », comme « Votre adresse e-mail » ; sa retouche sur la page disait « l'adresse mail ».

**Mise à jour du 01/01/2027, 21 h 25 UTC : lot 20 de la relecture, « Face avant du produit »** (« Mettre Face avant », porteuse, en conversation dans la session de relecture ; `lot-20.py`, commit `2668641`, 32 planches)
- Titre de l'écran de photo, étendu à « La face avant du produit » (départ), « Vos photos », « Face avant et liste » (signalement), titre de la planche, `noms.json` et plan.
- **Au passage** : à 200 %, « Reprendre » passait sur les mots de la ligne ; il passe dessous (photos et signalement).
- **Lot 22** (`lot-22.py`, commit `af56be4`, 4 planches `E5-Reglages*`) : « Jamais le nom d'un produit. » retiré des statistiques (« "jamais le nom d'un produit" me gène », porteuse, fil `9038bc82`) et, par extension, des blocages. Remplacé le même soir (lot 31, ci-dessus) : la garantie est de nouveau dite, autrement.
- **Validé par elle dans ses fils** (21 h 16 et 21 h 17 UTC) : « Réaction à un produit » sans intertitres (lot 15, « OK »), « Vos données et vos droits » sous « Envoyer » (lot 17, « OK »), bulle du « i » (lots 18 et 19, « parfait »).
- **Lot 21** (`lot-21.py`, commit `8f7d546`, 17 planches) : « Vos données et vos droits » passe aussi sous « Commencer » (photos) et sous « Envoyer » (« Nous écrire »), d'après son « OK » du fil `cebcd38c`. **Avocat** : place et taille du lien, après le bouton partout.

**À décider plus tard, en session dédiée** (porteuse, 01/01/2027, 21 h 21 UTC, fil `f24103cb`, fiche « Crevasses » : « schéma à ajouter quand c'est pertienent : à décider et travailler en session dédiée avec le contenu des fiches pas maintenant. note le »)
- **Schémas dans les fiches** : quelles fiches, quels schémas, avec leur contenu. Pas de session à ouvrir maintenant.

**Mise à jour du 01/01/2027, 21 h 05 UTC : lots 14 à 17 de la relecture** (commit `b0ce405`, 39 planches)
- **14** (remarque 30, fil `6c1f747e`) : « Photographiez de près toute la liste. Si besoin, prenez plusieurs photos qui se chevauchent. » (début : mots de la porteuse, retouche sur la page ; fin : PROPOSITION d'après son commentaire).
- **15** (remarque 31, fil `e639ab3f`) : « Réaction à un produit » sans intertitres, deux paragraphes (PROPOSITION). **Avocat et sage-femme**.
- **16** (remarque 52, fil `7e256ae1`) : « Les messages envoyés à Ficolia ne sont pas lus dans l'immédiat. » (mots de la porteuse), sous le champ du message et dans « Nous écrire » ; plus dans le volet « Numéros d'urgence ». **Avocat et sage-femme**.
- **17** (remarques 53 et 16, fils `cebcd38c` et `ca7473f0`) : « Vos données et vos droits » passe sous « Envoyer », petit et gris, à confirmer par elle ; si oui, même chose pour les photos et « Nous écrire ». **Avocat** : l'information est maintenant après le bouton. Phrase du bandeau des ingrédients sur une ligne.
- **Canevas** : version `1798847464-79b8`, identique au dépôt, point de comparaison du prochain R3.
- **18** (remarque 54, fil `0e84cada`, commit `0677ee7`) : la bulle du « i » passe dessous et le vise ; le « i » garde sa couleur. Aux niveaux 3 et 4, pas de bulle : le volet s'ouvre tout seul. **Lot 19** (`lot-19.py`, commit `ee0989a`) : toucher à côté ferme la bulle, comme sur les autres.
- **À savoir** : sur « Ce n'est pas le bon produit », formulaire le plus long, il faut défiler pour voir « Envoyer ».

**Mise à jour du 01/01/2027, 20 h 55 UTC : lot 13 de la relecture, « Signaler une erreur » d'un seul tenant**
- **Lot 13** (`lot-13.py`, commit `8511327`, remarque 27, fil `b6d7fe88` : « le badeau fixe en bas d'écran + la ligne d'avertissement = écran pas joli aucun lien d'ensemble ») : plus de bas d'écran fixe, 19 planches `E4-Signalement*`. « Numéros d'urgence » reste visible sans défiler partout où il l'était (mesuré à 390 × 844) ; sur un petit téléphone, il faut défiler, comme avant. Mise en page à confirmer par elle.
- **Au passage** : à 200 %, « Changer » sortait de son cadre ; il passe à la ligne.
- **R3** : « La connexion internet est lente : le verdict se mettra à jour dès que possible. » (porteuse, `E3-Verdict-Actualiser`), mis aussi dans les 8 copies du même écran.
- **R3** : « Photographiez en entier la face avant du produit. » et « Photographiez de près toute la liste. Si besoin, prenez plusieurs photos. » (porteuse, `E4-Photo-Face` et `-Ingredients`), mis aussi dans les 11 autres copies du parcours. Le titre de l'écran dit encore « Devant du produit ».

**Mise à jour du 01/01/2027, 20 h 45 UTC : lots 10, 11 et 12 de la relecture**
- **Lot 10** (`lot-10.py`, commit `29c8f63`, remarques 19 et 51) : en lecture sur le canevas, chaque teinte ouvrait « Teinte 1 ». Un écran par teinte et par produit de la coloration (« ok », porteuse, fil `0ec18c0f`) : huit planches créées (`E3-Verdict-PaletteListe1` et `3`, `-KitListe1` et `3`, mêmes noms en allaitement ; sans chiffre = teinte 2, crème colorante). **À vérifier par elle, en lecture sur le canevas** : défaut jamais reproduit ici.
- **Coloration** : « 3 produits » ; volet du « i » : « Ce niveau est celui de la crème colorante, le produit le plus défavorable des trois. » (PROPOSITION).
- **Lot 11** (`lot-11.py`, commit `82a98a7`, remarque 23, fil `c59cb217`) : « Verdict à mettre à jour » dit pourquoi et quoi faire, sans connexion ou avec une connexion lente (PROPOSITION). `E3-Verdict-Actualiser` devient le cas de la connexion lente. **Ouvert** : Ficolia en pause (pas de phrase) ; délai avant la mise en attente ; âge à partir duquel un verdict est trop ancien ; vérifier au développement que la mise à jour repart bien seule.
- **Lot 12** (`lot-12.py`, commit `d49db21`, remarques 16 et 17, fils `ca7473f0` et `eb9f09cc`) : « Les ingrédients ci-dessous ne sont pas évalués. » (mots de la porteuse), dans le bandeau. À relire par la toxicologue. Limite : sur « Verdict à mettre à jour », ils l'ont été, mais l'évaluation est trop ancienne.
- **R3** : la porteuse écrit « Photographier la liste d'ingrédients » sur le bouton de `E3-SansVerdict-ListeAbsente`. Gardé.
- **Page « Étape 0 »** : les huit planches de traçabilité descendent (y 5320) ; le plan en recouvrait une.
- **Plan** : 245 écrans ; hauteur portée à 5200 (il était coupé de 184 px en bas depuis l'envoi de 20 h 30).

**Décidé le 01/01/2027, 20 h 22 UTC : la question du type de produit sort du lancement** (remarque 14, fil `070299be` : « plus tard = au meme moment que la liste collée : fonctionnalité a integrer la premire mise à jour de l'app »)
- **Huit planches** dans « Après le lancement » : `E3-Question*` (4), `E3-Produit-Type`, `-TypeAutre`, `-TypeAPreciser`, `E5-Historique-TypeAPreciser`. Rien n'est supprimé.
- **Écrans du lancement** : plus aucun lien vers ces huit planches (scanners, recherche, historique, retours des verdicts ; 38 planches, `propositions/2027-01-01-relecture/question-du-type-hors-lancement.py`). Les résultats de scan simulés « question du type » et « type suggéré » ne sont plus proposés.
- **Gardés au lancement** : `E3-Verdict-TypeNonPrecise` et `E3-Ingredients-TypeNonPrecise` (titres : « type de produit inconnu »), `E3-Verdict-TypeNonPrisEnCharge` (« Ficolia ne sait pas évaluer ce type de produit. » reste vrai sans la question). Leur retour mène à `E3-Produit-Incomplet`. **À voir** : aucun parcours n'y mène plus, ils s'ouvrent depuis le plan ; proposer un résultat de scan « type inconnu » ?
- **« Type de produit » au lieu de « type »** : les écrans où l'ancien mot reste sont tous dans « Après le lancement ». À faire quand ils reviendront.
- **À répercuter** : registre (`D-47`, `D-113` B1, décisions 156 et 184, `TE28-D37`).
- **Lot 9** (`lot-9.py`, commit `38c0a34`) : lien « Ce que la liste ne dit pas » retiré des 16 autres listes (« j'ai supprimé la ligne elle n'avait rien à faire la bas », porteuse, en conversation dans la session de relecture). Les deux phrases restent dans « À propos et méthode » et les politiques. **À l'avocat** : plus aucun rappel de ces deux limites (CT34-P1, CT34-P2) près des résultats (CT34-D2).
- **R3** : la porteuse écrit « son code-barres est envoyé à Ficolia » dans `E3-Scan-InfoAndroid`. Gardé.
- **Canevas** : une planche qu'elle a retouchée se modifie à partir de son fichier, sans en changer la forme (`viewBox`, `onClick`) : sinon le serveur refuse l'envoi.
- **Outil du plan** : huit écrans de fin décembre y manquaient ; aligné, le plan se refait entièrement.

**Mise à jour du 01/01/2027, 20 h 35 UTC : lot 8 de la relecture, dépôt et canevas** (même consigne de la porteuse)
- **R3** : la porteuse a retiré à la main le lien « Ce que la liste ne dit pas » de `E1-Ingredients`. Gardé. Étendu aux 16 autres listes (lot 9).
- **R3, suite** : elle écrit « type de produit » au lieu de « type » dans `E3-Produit-TypeAPreciser`, `E3-Produit-TypeAutre` et `E3-QuestionSuggeree`. Gardé.
- **Canevas** : la porteuse retouche la page en direct : envoyer par petits groupes, chaque envoi sur la version du moment.
- **Lot 8** (`lot-8.py`, commit `83e600f`, 39 planches) : caméra refusée (28, dessin validé), « Autoriser la caméra » garde l'ajout en cours ; « Terminer » à 200 % (30) ; voile derrière la bulle « Crevasses » (4).
- **Propositions à lui faire confirmer** : « Ficolia ne connaît pas le type de ce produit. Sans lui, elle ne peut pas donner de verdict. » (17, 23), « La mise à jour se fait toute seule. » (15), et « pris en compte » étendu aux 14 autres verdicts allaitement (47).

**Mise à jour du 01/01/2027, 20 h 25 UTC : reste du lot 5, lot 7 et « Après le lancement », dépôt et canevas** (« avance sur le canevas toutes les réponses aux commentaires qui n'attendent aucun choix traite le », porteuse, dans la session de relecture)
- **Consigne durable** : tout ce qui n'attend pas un choix d'elle se met au dépôt puis sur le canevas sans redemander. R3 avant chaque envoi. Attendent un choix : 2 (libellés des niveaux), 6 (couleurs), 14 (type suggéré), 19 (teintes), 49 (fiche d'un ingrédient, en pause).
- **Canevas** : version `1798834600-0dd7`, identique au dépôt, point de comparaison du prochain R3.
- **Reste du lot 5** : question du type sur une ligne (12), palette et coloration allégées (20, 21), caméra avant Android (22), historique vide (33, dessin à confirmer), objet de l'e-mail retiré (44), bulle « Crevasses » (46, avec `bulle-apres-lot-5.py`), volet « Source » (50). 40 planches.
- **Lot 7** (`lot-7.py`, commit `07a6412`) : liste collée, remarques 9, 10 et 11. 5 planches, dans « Après le lancement ».
- **À l'avocat** : 22 (« Les photos d'un produit ne partent que si vous les envoyez. » n'est plus dit).

**Mise à jour du 01/01/2027, 20 h 20 UTC : remarques 3, 4 et 5 de la relecture, dépôt et canevas** (fils du canevas, lus à la source ; `lot-6.py`, commit `843bd82`, et les règles « info » et « info_allaitement » de `lot-5.py`)
- **3, le « i » est gardé** (« on ne retire pas le i il sera juste mieux utilisé en termes de contenu / allez met à jour », fil `4686883d`) : titre « Pourquoi ce niveau dépend du produit », et « D'où vient ce niveau » au niveau 4. 48 planches. Le contenu du volet reste à améliorer.
- **4, prise en main** (même fil) : le même voile gris derrière toutes les bulles ; l'échelle reste en couleurs, et sa bulle passe dessous au lieu de la cacher. 2 planches.
- **5, recherche sans résultat** (« alors ? », fil `5f185199`, après « et avec une animation minimaliste ? ») : la place vide, animée une fois (2,8 s), fixe avec « réduire les animations ». 7 planches. **Mis en ligne pour qu'elle juge sur l'écran : pas encore un choix.** Ébauche, à reprendre dans la session « design et animations ». Retire la figue de cet écran (décision 239) ; fond `#F5F0F3` nouveau, à inscrire aux fondations s'il est retenu.
- **Nouvelle session** : « Ficolia · design et animations », branche `claude/design-animations` (à sa demande, fil `375548d2`). Elle n'écrit ni sur le canevas ni sur cette branche.

**Mise à jour du 01/01/2027, 20 h 15 UTC : remarque 1 de la relecture, dépôt et canevas** (« allez modifie », fil `c5b5cbf3` du canevas, sur l'encadré sous la liste)
- L'encadré quitte les 17 listes d'ingrédients ; un lien discret, « Ce que la liste ne dit pas », mène à la méthode, qui porte les deux phrases mot pour mot (6 planches). 23 planches. Ce sont les règles « liste » et « methode » de `lot-5.py` : **au moment du lot 5, ne passer que les neuf autres règles** (le script refuserait tout).
- **Canevas** : version `1798834115-bb08`, point de comparaison du prochain R3. Deux fichiers y attendent : `canvas.json` et `E0-Plan` (page « Après le lancement »).
- À l'avocat : il voulait ces limites près des résultats. Limite : le lien ouvre le haut de la page, pas le paragraphe.

**Décidé le 01/01/2027 : la liste collée sort du lancement** (« Liste collée on la sort au lancement, mais fera partie des premières fonctionnalités à ajouter après le lancement », dans la session de relecture) ; tranche ce point de `CA-6.2` (`D-413`, `O-70`, `T-517` ; `T-640`, cité ici d'abord, n'était qu'un préalable)
- **Sept planches** (`E2-Recherche-ListeA`, `-ListeC`, `E2-Liste-*`) rangées au dépôt dans une nouvelle page, « Après le lancement » (nom et page proposés par Claude, à confirmer). Rien n'est supprimé. Plan mis à jour. **Le canevas suivra au prochain envoi.**
- **Écrans du lancement** : rien à changer. Le sélecteur « Par nom | Coller une liste » et le lien sont éteints dans la recherche (réglage « liste » à « Aucune ») ; aucun écran du lancement n'y mène.
- **Premières fonctionnalités après le lancement** : 1. la liste collée. Avant de l'ajouter : trouver quoi afficher sans signal (brouillon écarté le 24/12), (les remarques 9, 10 et 11 sont appliquées, lot 7). Retouches de la porteuse sur `E2-Liste-Coller` et `-Type` à garder.
- **À répercuter** : registre (`D-344`, décisions 271, 272 et 287, `CA-6.2`) ; question 272 à l'avocat (envoi du nom et de la marque), sans objet au lancement.

**Mise à jour du 01/01/2027, 20 h 10 UTC : lot 4 de la relecture, dépôt et canevas** (« ok pour 17 et 15 » ; « publie tout sur le canevas pour que je puisse modifier directement sur l'artefact », dans la session de relecture ; `lot-4.py`, commit `6acff18`)
- **32 planches** : verdict périmé, type de produit inconnu, ingrédient inconnu, type choisi, plusieurs versions, case de la tétée, évaluation incomplète. **Validées : remarques 15 et 17. Les autres (13, 16, 18, 23, 47, 48) sont des propositions, mises en ligne pour qu'elle les retouche elle-même.**
- **Canevas à jour** : version `1798833631-115e`, 276 fichiers relus identiques au dépôt (commit `c641155`). C'est le point de comparaison du prochain R3.
- **Nouvelle façon de travailler** : elle veut voir les prochains lots sur le canevas et les corriger sur place. R3 avant chaque envoi ; ses retouches passent avant les scripts.
- **Restes repérés** : avec une connexion, « Verdict à mettre à jour » garde sa longue phrase ; le verdict dit encore « Le type de ce produit n'a pas été précisé. » et le lexique « n'a pas été reconnu », alors que les listes disent « inconnu » ; « Réseau trop faible. » et « Ficolia fait une pause. » ne sont pas dessinés.
- **Relectures** : toxicologue (47, 48), avocat (18).

**Mise à jour du 01/01/2027, 20 h UTC : lot 3 de la relecture, dépôt et canevas** (« Lot 3 et canevas, oui », dans la session de relecture ; `lot-3.py`, commit `41d3144`)
- **25 planches** : `E5-Reglages*` (4), `E5-Envois*` (3), le gabarit de l'historique (12), celui des politiques (6). Remarques 34 à 42. Textes plus courts ; la ligne « Vos envois » remplace un texte d'attente ; la copie Google n'est plus dite que dans la politique de confidentialité.
- **Canevas à jour** : version `1798833302-f7d7`, 276 fichiers relus identiques au dépôt. C'est le point de comparaison de la prochaine séance. Le lot 3 est parti le premier (`1798833213-90a7`), les lots 1 et 2 ensuite (« Mettre les lots 1 et 2 », sa réponse).
- **À l'avocat** : la copie Google est activée au départ et n'est plus dite dans les réglages ni au moment d'effacer ; la liste d'ingrédients recopiée n'est plus citée au retrait d'un envoi.

**Mise à jour du 01/01/2027, 19 h 40 UTC : lots 1 et 2 de la relecture intégrés au dépôt** (« Lots 1 et 2 validés », puis « Transmets tout », dans la session de relecture ; son script `lots-1-2.py`, commit `88aefe9`, branche `claude/relecture-prototype`)
- **40 planches** : `E4-Photo*` (13), `E4-Signalement*` (19), `E6-Ecrire*` (4), `E5-Reglages*` (4). Remarques 24 à 27, 29 à 32, 43, et 46 en partie. Titre de `E4-Photo-Face` et plan : « devant du produit ».
- **Contrôle** : 40 rendus sans erreur, contraste bon, parcours joués (urgence, « Nous écrire », signalement, réaction, photos, réglages). À 200 %, `E4-Photo-CameraRefusee` et `-Envoyees` restent coupées, comme avant (lot du style) ; « Terminer » couvre en partie le déclencheur de `E4-Photo-Ingredients` (défaut ancien, même lot).
- **Canevas** : mis à jour le même jour (voir ci-dessus).
- **« Vous ne recevrez pas de réponse. »** revient sur l'écran d'après l'envoi d'un signalement, seulement si un message a été écrit (« Après l'envoi », sa réponse ; `reponse-apres-envoi.py`, commit `bc5684a`, 19 planches).
- **Relectures** : avocat (accord court pour les photos ; encadrés de données remplacés par un lien ; une photo d'emballage peut être gardée, ce qui n'est plus dit avant l'envoi) ; avocat et sage-femme (« Réaction à un produit », « Numéros d'urgence »). Politique de confidentialité : version de l'application, modèle du téléphone, effacement après 30 jours, photo d'emballage gardée.

**Mise à jour du 01/01/2027, 16 h 30 UTC : R3, ses rangements et ses retouches rapatriés** (« c'est bon lecture et rangement fini, commentaires en cours à traiter au fur et à mesure », dans la session de relecture)
- Canevas lu en `1798818224-aba3`, puis **mis à jour : version `1798820154-4c58`, 276 fichiers relus identiques au dépôt** (commit `b587331`). C'est le point de comparaison de la prochaine séance. À savoir : l'outil refuse d'écraser ce qui a été changé depuis la page ; après comparaison ligne par ligne, l'envoi se confirme avec un « ! » à la fin de la version de départ.
- **Page « Ecrans caducs »** : 19 planches déplacées. Le dépôt prend leurs nouveaux noms de fichier (suffixe de quatre caractères) ; liens du plan, liens internes, `canvas.json`, `noms.json` et outils suivis. Contenu inchangé.
- **Textes retouchés à la main, repris** : `E2-Liste-Coller` (« (facultatif) » retiré deux fois), `E2-Liste-Type` (« 7 ingrédients lus »), `EA-Verdict-Baume-Jaune` et `-Vert` (« pris en compte » au lieu de « est pris en compte »), `EA-Verdict-Spray` (« L'application du produit sur le mamelon », sans l'espace tapé après l'apostrophe).
- **Non repris, effet de l'éditeur** : dans `E6-Ecrire` et `E4-Signalement-IngredientJointes`, le formulaire est sorti de sa condition d'affichage, sans changement de texte. Sur le canevas, il restait affiché après « Envoyer ». La version du dépôt fonctionne ; elle a été remise sur le canevas.
- **« Réparer et ranger »** (01/01, sa réponse) : `E5-Echelle-Cercles` remise, dans « Ecrans caducs », avec les quatre autres échelles ; `E7-Produit`, `-Verdict`, `-Allaitement` et `-Fiche` rangées au même endroit ; plan mis à jour.
- **Encore à trancher, dans la session de relecture** : étendre « pris en compte » aux 14 autres verdicts allaitement, et l'article (« L'inhalation », « Le dépôt ») aux deux autres cases du spray.
- **`E7-NonEvalue` n'est pas caduque** (« au plancher », 30/10) : douze planches du scanner y mènent.

**Mise à jour du 01/01/2027 : `PR-3.14`, dernier lot intégré** (« Valider et intégrer », à un message qui annonçait l'intégration et la mise à jour du canevas ; session de l'architecture, carnet §11 et §12, commit `b216994`)
- **R3** : canevas en `1798811296-c814`, 272 fichiers identiques au dépôt ; seul son moteur avait changé. Aucun commentaire nouveau.
- **Canevas à jour** : version `1798812098-f787`, 276 fichiers relus identiques au dépôt (commit `dc9f4c9`). C'est le point de comparaison de la prochaine séance.
- **Numéros d'aide** : au-dessus d'« Envoyer », « Besoin d'aide maintenant ? » ouvre un volet avec 15, 112, 3114, 3919 et 119 (23 planches). Ils ne se voient plus sans toucher le lien : à noter dans l'analyse d'impact, à relire par l'avocat et la sage-femme. « Effacer l'historique ? » : « Ne désinstallez pas l'application avant. », si la copie est activée (4).
- **Allaitement d'une palette et d'une coloration** : quatre planches nouvelles, `E3-Allaitement-Palette(+Liste)` et `E3-Allaitement-Kit(+Liste)`. **238 planches, 237 écrans au plan.**
- **La suite, dite dans l'autre session** : ta relecture globale du prototype, puis une séance dédiée aux retouches. **R5 : une seule session à la fois sur le canevas et sur la branche.**
- **Encore ouvert** : l'accroche, « Qui évalue », le style A ou B, la phrase d'une teinte de palette (grossesse et allaitement), une raison pour la coloration, « Réaction à un produit » (15 et 112 en petits liens).

**Mise à jour du 29/12, 21 h 30 : dernier lot de l'architecture intégré** (« Intégrer ce lot » ; session de l'architecture, carnet §9 et §10, commit `4b8d176`). **Dépôt et canevas**, version `1798576194-f135`.
- **Le premier catalogue ne s'installe pas** (`TE212-E3`) : `E3-SansVerdict-CatalogueEchec` et `E3-SansVerdict-CatalogueEchecAttente`, deux raisons, la même dans la recherche ; liens depuis l'accueil et le scanner. **234 planches, 233 écrans au plan.**
- **« En savoir plus sur vos données et vos droits »** : le même lien dans les réglages, avant les photos, « Nous écrire » et le signalement (40 planches) ; texte du signalement en court.
- **Avocat** : avec ce lien, il n'a plus à relire les textes courts des photos et des réglages (porteuse, 29/12, 20 h 37 ; JU-7.9). L'interrupteur de la copie, allumé au départ, se règle avec la base légale, la semaine du 25/01 (JU-7.4).
- **À trancher** (`propositions/2026-12-29-petites-corrections/`, montré le 29/12) : le lien des données et des droits visible sur le signalement (version 3 du 30/12, conseillée : tout le formulaire défile, « Envoyer » à la fin ; elle remplace les versions 1 et 2, périmées par les nouveaux numéros d'aide ; **en pause depuis le 01/01** : tu as refusé le rendu de ces numéros, un dessin plus léger est en cours dans la session de l'architecture, `aide.py` ne s'intègre pas) ; « Réaction à un produit » en boutons d'appel ; la même fin de phrase pour une teinte de palette.
- **À essayer plus tard** : sur un téléphone plein, un scan peut-il encore s'enregistrer (`D-528`, TE-5.4) ?
- **Écart au cap de l'accueil, §2** : comme la pause et l'absence de réseau, l'écran d'échec se place entre « Accepter » et le premier scan.

**Mise à jour du 29/12 au soir : trois lots appliqués** (« Oui », à « J'applique ces trois lots au dépôt, puis je mets à jour le canevas ? »)
- **Copie de l'historique et réglages en court** (16 planches ; session de l'architecture, §6), **écran d'avant les photos en court** (13 ; §8), **quinze textes choisis** (113 ; `propositions/2026-12-29-textes-choisis/`). 129 planches en tout. **Dépôt et canevas**, version `1798573085-f6bc` ; 270 fichiers relus, identiques au dépôt.
- **Relectures à demander.** Toxicologue : raisons du verdict, « i », ingrédient non évalué, fiches « Crevasses » et « Toilette des seins » (et sa source sur le savon). Juriste et avocat : limites et « Ce n'est pas un avis médical. » passés du « i » à « Méthode » (révise CT34-D2/P3 et CT32-D32) ; « plusieurs versions » ; message du signalement.
- **À trancher** : une raison pour la coloration, qui se rince ; la même fin de phrase pour une liste de palette ; le lexique. Restent aussi l'accroche et « Qui évalue ».
- **À écrire** : la politique de confidentialité, où passe tout le détail retiré des écrans (tâches 56 à 59 de `taches-transverses.md`, branche `claude/ecrans-architecture`).
- **Règle de la porteuse** (29/12) : dans l'application, l'essentiel ; le détail sur les données va dans la politique de confidentialité.

**Mise à jour du 29/12, suite : cinq sujets de l'architecture intégrés, trois planches retirées** (« Intégrer et retirer »)
- « Vos envois », numéros d'aide de « Nous écrire » et du signalement, recherche sans catalogue, coloration en kit, première ouverture sans réseau. 9 planches nouvelles, 3 retirées : **232 planches, 231 écrans au plan**. **Dépôt et canevas** (« Boutons puis canevas » ; version `1798557731-a6e1`, 100 fichiers envoyés, 3 planches retirées, écrans de pause compris ; tout relu identique au dépôt). Détail, écarts et limites : `propositions/2026-12-29-integration-architecture/LISEZ-MOI.md`.
- **Numéros d'aide en boutons de 48 px, faits** (« Boutons puis canevas »). Reste l'écran « Réaction à un produit » (15 et 112 en petits liens) : à montrer.
- ~~**Pour le lot du style, en plus** : les écrans encore coupés à 200 % parmi ceux-ci.~~ Fait le 02/01.
- **À tracer au registre** : `D-52` (dates de « Vos envois ») ; le cap de l'accueil §2 (écrans de pause et sans réseau entre « Accepter » et le scanner).

**Mise à jour du 29/12 : trois écrans de pause intégrés, venus de la session de l'architecture** (« Intégrer les trois »)
- `E3-SansVerdict-Service` modifié, `E3-SansVerdict-PauseCatalogue` et `E3-SansVerdict-PauseCatalogueAttente` nouveaux ; 226 planches, 225 écrans au plan. **Dépôt, puis canevas le même jour** (version `1798557731-a6e1`). R3 fait le 29/12 : version `1798546057-a57d`, 262 fichiers identiques au dépôt d'avant l'intégration ; seul le moteur du canevas a changé. Révise les décisions 78 et 54 pour cet écran. Détail : `propositions/2026-12-29-ecrans-de-pause/LISEZ-MOI.md`.
- **Corrigé le 02/01, avec le style** : après un écran « sans verdict », le bouton Retour s'annonce « Retour au verdict » aux lecteurs d'écran (code commun à presque toutes les planches).
- **Choix du style rouvert** : A ou B (28/12, « fais la version b »). **Tranché le 01/01/2027 : A.**

**Mise à jour du 28/12, séance d'ouverture après la passation : R1 et R3, `PR-3.14` relevée, `PR-2.5` commencée** (ta demande : « Commencer PR-3.14 », puis « on fait PR 2.5 en même temps que ma passe et ma relecture sur tout le protoype »)
- **R1 et R3** : canevas lisible, version `1798282405-5b2f` inchangée ; 259 fichiers identiques au dépôt par empreinte ; aucun commentaire nouveau. Le fil `47b39099` reste ouvert, sa demande est traitée.
- **Planning régénéré le 28/12** (version `1798444807-4842`) : tâche `PR-3.14` (reporter ce qui est décidé depuis le 14/12), puis une seconde passe de `PR-3.7`, avant `PR-3.8` ; `PR-6` (nouveau nom) la semaine du 18/01. Le registre est en v7.2 (26/12), absente du dépôt.
- **`PR-3.14`, relevé des écarts** : `propositions/2026-12-28-pr-3-14-ecarts/ecarts.md`. Cinq points décidés, montrés en captures puis **appliqués le 28/12, dans le dépôt et sur le canevas** (« Ok pour le reste. », puis « met à jour le canevas » ; version `1798449210-6d84`) : contenance, code-barres, retrait d'un envoi, repère sans image, palette. 81 planches modifiées, 6 nouvelles : 224 planches, 223 écrans au plan. La confirmation dit seulement « Vos photos seront effacées. » (« on garde que ca »). La contenance sous la marque sort donc du lot du style. Détail, contrôles et limites : §3 du relevé. Le sixième, « la juriste », est abandonné (« c'est pas important. oublie. »).
- **L'e-mail de la contribution, retiré** (ta réponse : « ok », à « On retire l'e-mail de la contribution, comme décidé le 23/12 ? » ; `TE24-D1`). Il remplace le lot 5 du 24/12, ses textes validés le 26/12 et la durée de 6 mois. 26 planches modifiées, 3 retirées (`E4-Photo-Courriel`, `E4-Photo-CourrielOk`, `E5-Historique-Avertissement`) ; 218 planches, 217 écrans au plan. **Sur le canevas** (« Mettre à jour le canevas ») : version `1798447529-8a0a`, 256 fichiers, tous identiques au dépôt par empreinte. Détail et contrôles : §1 du relevé.
- **`PR-2.5`** : `propositions/2026-12-28-pr-2-5-analyse-tests/analyse.md`. 16 commentaires de 3 personnes, anonymisés et reformulés ; l'export n'est pas au dépôt. Sept points à corriger ou trancher, montrés en captures le 28/12 (`propositions/2026-12-28-pr-2-5-corrections/`) : **2, 3, 5, 6 et 7 appliqués, dépôt et canevas** (« ok »), 1 et 4 **mises de côté** (« on continuera plus tard »), puis reprises dans une **session à part, « Ficolia · séance des textes »** (28/12, « ouvre une sous-session texte ») : elle n'écrit que sur `claude/seance-textes`, ni canevas ni planches ; ses textes choisis reviennent ici par `propositions/2026-12-28-seance-textes/textes-choisis.md`. **Style argile montré en captures sur douze écrans** (`propositions/2026-12-28-style-argile-premier-lot/`) : premier essai écarté (« trop bombé, trop d'ombre ») ; **version A retenue** (« a » : relief sur la carte du verdict seulement, le reste à plat) ; à appliquer après ta relecture, pas encore finie. **Session à part « Ficolia · écrans de l'architecture »** (28/12) : elle propose et dessine les écrans au fil de l'architecture, sur `claude/ecrans-architecture` seulement ; à intégrer ici d'après `propositions/2026-12-28-ecrans-architecture/a-integrer.md` (planches, `canvas.json`, plan, liens, canevas). **Contrôle intermédiaire des 224 planches** (`propositions/2026-12-28-pr-3-7-passe-intermediaire/`) : sain, trois défauts en texte agrandi corrigés. **Six textes restants de `PR-3.14` en captures** (`propositions/2026-12-28-textes-restants/`), à choisir. **Nouvelle palette de verdict** (« Vert éclairci », 28/12 : `#96F7C5` · `#FFCC00` · `#FF7A1A` · `#C4002F`), appliquée à 75 planches, dépôt et canevas (version `1798490651-67b9`) ; `D-107` et `design/tokens.json` à corriger avec ton accord (`propositions/2026-12-28-palette-verdict-vive/`). **Il manque les grilles de séance** pour mesurer la compréhension.
- **Pendant ta relecture, rien d'autre n'est mis sur le canevas sans ton accord** (R5). La version `1798446023-61f6` (28/12, 9 h 20) ne change que le moteur du canevas : 259 fichiers toujours identiques au dépôt d'alors.

**Mise à jour du 26/12 : séance `PR-3.7`, contrôle final et relecture des textes déposés, présentés, en attente de tes choix** (tâche planifiée `trig_01TBUTqwXv28ZhqAqe6W4tmh` ; document : `propositions/2026-12-26-pr-3-7-controle-final/controle-final.md`)
- **R1 et R3** : le canevas se lit (version `1798272815-bd1c`). Les 259 fichiers sont identiques au dépôt par empreinte, et aucun commentaire n'est nouveau : rien à rapatrier.
- **Contrôle final (tâche 3.25), fait** sur les 221 planches avec un outil nouveau, `outils/verification/controle-final.mjs` :
  - aucune erreur au rendu ;
  - aucun mot interdit, aucune promesse et aucune supposition dans les textes affichés ; « interdit dans les cosmétiques » reste à confirmer (CT32-D13) ;
  - aucun échec de contraste sur le texte visible ;
  - mouvement réduit respecté ;
  - liens et boutons sains.
- **Défauts trouvés** :
  - **401 zones à toucher sous 48 × 48 px**, presque toutes à 44 px. La planche des règles dit encore 44 ;
  - **texte agrandi** : la bulle de l'échelle (3.6d) et la carte du produit sur 13 planches ; les écrans de confirmation ne défilent pas ;
  - **copies** : « Type à préciser » est resté dans 11 planches, lexique compris, écart antérieur que le lot 8 (D35) n'a pas vu ; le titre de la question du type a une largeur forcée dans 2 copies.
- **Skills de design** (accessibilité, cas limites, critique, textes), pour vérifier et critiquer seulement :
  - dans les listes, une contenance longue écrase le nom (21 planches) ;
  - la figue de l'onglet « Menu » est visible près des verdicts, et aucune décision ne la couvre (la décision 79 ne vise que l'onglet actif) ;
  - des propositions de textes, marquées « Proposition », au §3 du document.
- **À toi** : les 9 points du §4 du document (48 px, contenances, « Type », texte agrandi, 15 et 112, figue du Menu, « interdit », titre, textes). Ensuite : je trace et j'applique selon R2. La validation du contrôle (`PR-3.8`, tâche 3.26) et les coches restent à toi.
- **Rien n'est modifié** dans les planches, et rien n'est mis sur le canevas.
- **Tes choix sur les 9 points** (26/12, réponses aux questions de la séance) :
  1. **48 px** : avec le style, dans le même lot. *Fait le 02/01.*
  2. **Contenance dans les listes : sous la marque.** Je la range dans le lot du style, qui reprendra toutes les lignes de liste (ma lecture : tu n'as pas fixé le moment). *Fait : recherche et historique avant, « Choisir le produit » le 02/01.*
  3. **« Type de produit à préciser » partout** : **fait**, 19 occurrences dans 11 planches, lexique compris.
  4. **Texte agrandi** : les bulles (3.6d), la carte du produit et le défilement des écrans de confirmation, avec le style. *Fait le 02/01.*
  5. **« 15 » et « 112 »** : une zone de 48 px, avec le style. *Fait.*
  6. **La figue de l'onglet « Menu » près des verdicts : gardée.** C'est un écart à D-115, à inscrire au registre à côté de la décision 79.
  7. **« interdit dans les cosmétiques » : gardé** jusqu'à la réponse des avocats (avec CT32-D13).
  8. **Le titre de la question du type** : **fait**, la largeur forcée est retirée dans `E3-Question-Recherche` et `E2-Liste-Type`, comme dans `E3-Question`.
  9. **Textes validés et appliqués** (Proposition de Claude, validée le 26/12) :
     - caméra Android : « Continuer » au lieu de « Autoriser la caméra » ; « son code est envoyé à Ficolia » ;
     - « Annuler l'e-mail », « Annuler l'e-mail prévu ? », « E-mail prévu » (historique), « Les e-mails prévus seront annulés. » (réglages). **Par cohérence, sans validation propre** : « Garder l'e-mail », « E-mail annulé. », « Plus d'e-mail prévu. » ;
     - alerte « Photos à reprendre » : « **Voir l'historique** », la forme déjà présente sur les trois autres cartes d'alerte (tu avais d'abord validé « Voir dans l'historique »). **Confirmé le 26/12 : « Garder Voir l'historique »** ;
     - produit suspendu : « Pour l'instant, aucun niveau n'est affiché… » ; « vérifie » et « vérification » sont admis, comme une action et non un gage (comme la décision 152) ;
     - avis de service : « Il n'y a pas de compte Ficolia, et Ficolia ne demande ni mot de passe ni paiement… ».
     - **Non retenus** : « ni … ni … » (le texte actuel reste). « Zone de tétée évaluée en partie » n'a pas été coché : le texte reste à l'écran, avec la mention « Proposition », à revoir.
     - **Tous les autres textes du §3 : validés tels quels.** La relecture des tiers reste due là où elle est prévue (avocats, toxicologue, sage-femme).
- **Vérifié** :
  - 47 planches modifiées, rendues sans erreur ;
  - au pixel près, 9 écrans changent là où le texte change ;
  - 3 autres ne différaient que par l'instant de l'animation, confirmé par un second rendu identique à l'état d'avant ;
  - les 35 restantes sont identiques (leurs changements sont dans des états qui ne s'affichent pas par défaut).
  - Il ne reste « avertissement » que dans des noms internes : la valeur d'un réglage du canevas et des noms de fichiers.
- **Deux erreurs pendant l'application, corrigées avant l'enregistrement** :
  - le remplacement du bouton Android n'avait pas pris (saut de ligne dans le code) ;
  - en voulant défaire un faux écart, j'ai changé « Voir l'historique » en « Voir » dans `E5-SansVerdict-Recherche` et `E5-SansVerdict-Faible`. Ces deux planches sont revenues à l'identique de l'enregistré (vérifié par `git diff`).
- **Sur le canevas** : version `1798282405-5b2f`. R3 avant : version inchangée depuis ce matin, fichiers alors identiques. 47 planches envoyées, dont 13 préparées pour leurs ressources. Vérifié après, par empreinte : les 47 sont identiques aux fichiers envoyés, et les 259 fichiers du canevas sont identiques au dépôt.
- **Style graphique choisi** (ta réponse du 26/12 : « version 8.9 choisie. à appliquer à tout les écrans une fois la relecture globale faite ») :
  - **lu comme** la rangée 8 de la planche de comparaison, « 9 · Claymorphisme, couleurs du prototype » (`propositions/2026-12-26-styles-ecran-produit/planche-toutes-les-versions.png` ; maquettes `style-9-claymorphisme-prototype-*.html`) ;
  - cartes blanches moelleuses sur `#FAF8F4`, bandeau aubergine arrondi pour Rechercher, onglet actif en pastille aubergine, carte du verdict à sa couleur exacte ;
  - **à faire après la relecture globale** (les choix de `PR-3.7`) : l'appliquer à tous les écrans. C'est une refonte : je montre d'abord un premier lot en captures (R6), puis j'applique selon R2.
- **À régler au moment d'appliquer le style** :
  - le faire **en même temps que le passage à 48 px** (point 1 du §4), puisque les deux touchent toutes les planches ;
  - bords des cartes à 1,1:1 : les cartes se détachent par leur ombre, pas par un contour. WCAG 1.4.11 ne l'exige pas quand le texte désigne le contrôle ; à regarder aux tests ;
  - l'onglet actif aubergine près d'un verdict reste l'écart admis par la décision 79 ;
  - la planche des règles (`E0-Fondations`) devra décrire le nouveau style.

**Mise à jour du 25/12, nuit : l'attente du premier catalogue (`TE212-E1`)** (ton message, d'après le fichier de travail `a_inscrire_registre_TE2-12_25_12_2026.md`, version 2, §3, lu à l'archive ; décision `TE28-D16` : le premier catalogue est téléchargé au premier lancement)
- **Fait, en deux états nouveaux du gabarit « sans verdict »**, ajoutés à l'identique dans ses 9 copies, et **deux planches nouvelles** (page « Étape 3 », à droite de « Scan en attente ») :
  - `E3-SansVerdict-Catalogue` : « Ficolia installe son catalogue » ; « Votre scan est bien enregistré : le résultat s'affichera ici dès que le catalogue sera installé. » ; code lu ;
  - `E3-SansVerdict-CatalogueAttente`, une fois le délai passé : « Votre scan est bien enregistré. », puis la carte « Scan en attente » de « Connexion insuffisante », reprise telle quelle (« Le résultat s'affichera dans l'historique. », décision 112) ;
  - ni couleur, ni verdict, ni « produit inconnu » ; rien n'est demandé ; pas de « Réessayer » ; barre d'onglets gardée ;
  - les liens du prototype : le catalogue installé mène à l'écran produit ; le délai dépassé, à l'écran d'attente. Une note dit la proposition non décidée : sous une seconde environ, l'écran n'apparaît pas ;
  - **pas d'animation de figue** : le récit s'arrête aux six états du brief (§2). Si tu veux la figue ici, c'est un écart à tracer ;
  - textes : Proposition, à écrire en séance (le fichier de TE-2.12 le prévoit).
- **Vérifié** : rendus sans erreur. Six copies sont identiques au pixel près ; les trois autres ne diffèrent que par l'image de la vidéo, vérifié par de nouveaux rendus. `canvas.json` et `E0-Plan` sont à jour (« Après un scan · sans verdict » · 11 ; 220 écrans). Captures : `propositions/2026-12-23-pr-3-13-lot-1/capture-K-attente-catalogue.png`.
- **Sur le canevas** (ta réponse : « Ajouter au canevas ») : version `1798243042-e0a4`, 259 fichiers. R3 avant : version inchangée depuis la mienne. Envoyés : les 11 planches du gabarit, préparées par `outils/preparer-publication.py` (elles utilisent les vidéos de la réserve), `canvas.json` et `E0-Plan`. Relus en ligne : identiques.
- **Ouverts** : le délai avant « en attente » (`TE212-O3`, `T-130`). Les six autres états (`TE212-E2` à `TE212-E7`) sont des propositions de la conversation de TE-2.12 ; E5 et E7 attendent ses points 12 et 11, et E6 l'ouverture d'iOS. Aucun n'est dessiné.

**Mise à jour du 25/12 : bloc « Vos données » dans les réglages** (ta demande : « Je propose un petit bloc « Vos données » dans Réglages : politique de confidentialité, retirer un envoi, demander ses droits, se plaindre à la CNIL » ; « avant la relecture totale du prototype : ajouter cette modification »)
- **Fait** dans `E5-Reglages` et ses trois copies, à la fin de la page, après « Caméra » :
  - « Politique de confidentialité » (« Ce que Ficolia reçoit, pourquoi et combien de temps. »), lien vers `E6-Confidentialite` ;
  - « Retirer un envoi » : place réservée entre crochets, selon la réponse des avocats (LT-Q4 ; JU-7.2 « deux colonnes », point d ; `T-209`) ;
  - « Exercer vos droits » : « Pour obtenir une copie de ce que Ficolia a reçu de vous, le faire corriger ou effacer, écrivez à [adresse dédiée]. » (vérification d'identité à écrire à JU-7.3) ;
  - « Adresser une plainte à la CNIL » (« Si vous estimez que vos droits sur vos données ne sont pas respectés. »), qui ouvre le site de la CNIL, non simulé dans le prototype ;
  - mentions « Proposition » et « Textes provisoires ».
- **Vérifié** : rendus sans erreur ; le haut de l'écran est inchangé au pixel près. Capture : `propositions/2026-12-23-pr-3-13-lot-1/capture-J-vos-donnees.png`.
- **Sur le canevas** : version `1798224199-d18f` (R3 avant : version inchangée depuis la mienne) ; les 4 copies relues en ligne sont identiques au dépôt.
- **À relire samedi** avec les autres textes déposés (`PR-3.7`).

**Mise à jour du 24/12, matin : la séance de relecture des textes, planifiée ; PR-3.13 au complet côté prototype** (tes réponses : « ok » au rappel retiré sur les deux lignes ; « ok » à « peau du bébé » ; « tous le slots que tuas déposé seront relus et valider lors d'une séance dédiée (je penses en fin de semaine) : ajoute le en tant que tache à faire + tache planifiée »)
- **À faire : séance dédiée de relecture et de validation de tous les textes déposés pendant PR-3.13** (lots 1 à 8). **Elle correspond à `PR-3.7`** (24/12 : « correspondra à PR3 .7 ») : le contrôle final du plan (tâche 3.25) s'y ajoute, Claude le fait en début de séance. Prévue en fin de semaine ; **tâche planifiée samedi 26/12 à 10 h (heure de Paris)**, qui rouvre cette conversation (`trig_01TBUTqwXv28ZhqAqe6W4tmh`). Déroulé prévu :
  1. R1 et R3 ;
  2. le contrôle final de `PR-3.7` (tâche 3.25 : mots interdits, contrastes, cibles de 44 px, texte agrandi, mouvement réduit, liens et boutons, cohérence des copies), sur toutes les planches ;
  3. dresser la liste de chaque texte marqué « Proposition », « Textes provisoires » ou « Durée provisoire », avec l'écran, le texte exact et sa source ; dont « Zone de tétée évaluée en partie », le bloc « Vos données », l'attente du premier catalogue (`TE212-E1`), la finalité des statistiques, l'avis de service, le produit suspendu, les 6 mois, le renvoi « détresse », la phrase sur le changement de téléphone, les écrans Android, « Photos à reprendre », « Annuler l'avertissement » ;
  4. te présenter le contrôle et la liste, par écran : tu valides, corriges ou écartes ;
  - **avec les skills de design** (25/12 : « Oui samedi ») : revue d'accessibilité (`design:accessibility-review`), cas limites (`skills-main:break-ui`), critique d'ensemble (`design:design-critique`), textes d'interface (`design:ux-copy`). Pour vérifier et critiquer, pas pour redessiner sans ton accord (R6, brief §4) ; leur avis te sera présenté en séparant les règles du projet et le goût ;
  5. tracer, puis appliquer selon R2. La validation du contrôle (`PR-3.8`) et les coches restent à toi.
- **Rappel retiré du panneau d'un ingrédient sur les deux lignes** : confirmé (« ok »).
- **« Dépôt du produit sur la peau du bébé »** (au lieu de « de bébé ») : fait dans les 16 copies du verdict allaitement, avec son explication (« … du produit déposé sur la peau du bébé. »), pour qu'une seule forme reste à l'écran. Rendu sans erreur ; capture regardée.
- **Sur le canevas** : version `1798100281-2ec7` (R3 avant : version inchangée depuis la mienne) ; les 16 copies relues en ligne sont identiques au dépôt.

**Mise à jour du 24/12, nuit : PR-3.13, lot 8 — statistiques et textes de CT-3.2** (tes réponses : « AJOUTE » ; « pour l'instant laisser actif, à modifier sur réponse des avocats » ; « oui vas y »)
- **Statistiques** (`E5-Reglages` et ses trois copies) :
  - à quoi servent les totaux : « … Ils servent à mesurer le bon fonctionnement de l'application et à repérer les difficultés d'usage. » ;
  - lien « Le détail des totaux, dans la politique de confidentialité » (cible 44 px) ;
  - actif par défaut, avec la mention « actif par défaut pour l'instant, à modifier selon la réponse des avocats » ;
  - dans les six pages légales, la vue « Politique de confidentialité » réserve la place de la liste des 25 compteurs (texte à rédiger).
- **CT-3.2, reportés** :
  - D32 : « Ce n'est pas un avis médical. » seul au volet « i » (54 écrans) ; rappel retiré du panneau d'un ingrédient (18 écrans, **les deux lignes** : le relevé de CT-3.1 ne parlait que de l'allaitement, mais le panneau est le même sur les deux lignes et C8 l'exclut partout ; confirmé le 24/12, « ok ») ; accueil, pages légales, fiches et « Nous écrire » gardent le rappel ;
  - D20 : « Un geste recommandé », « Pourquoi ce geste est recommandé » ;
  - D33 : « Contient du parfum » au lexique (même définition ; « Produit parfumé » y est déjà défini à part), à la page « Traçabilité 5 » et dans `EA-Ingredients-Spray-Mention` ;
  - D34 : « … car ce produit se rince. » (« Traçabilité 5 ») ;
  - D35 : « par le bébé » ; « par le lait maternel » ; « Inhalation du produit par le bébé non évaluée » partout ; « Type de produit à préciser » ; « Bonnes pratiques » avec majuscule sur la case de renvoi ; la phrase de l'accueil dans les pages légales ; « Les produits consultés apparaîtront ici. » (l'historique reçoit aussi les produits trouvés par la recherche, sans limite de nombre) ; aide de l'historique « Retrouvez ici les produits que vous avez consultés. ». « Version [numéro] » : rien à corriger ;
  - état « incomplet » de la zone de tétée : « Zone de tétée : évaluation incomplète » et « Tétée : évaluation incomplète » deviennent **« Zone de tétée évaluée en partie »** (Proposition : il fallait une forme sans deux-points ; à valider). Ces titres ne paraissent pas dans les vues par défaut.
- **Vérifié** : 98 écrans rendus avant et après, sans erreur ; 87 identiques au pixel près ; les 11 autres changent là où le texte change. Captures : `propositions/2026-12-23-pr-3-13-lot-1/planche-I-statistiques-ct32.png`.
- **Pas touché** : les planches « pour mémoire » `E1-Ingredients-Idee*` ; la version de test (`docs/`) ; « Dépôt du produit sur la peau de bébé » (sans article, hors décision : question posée) ; le corps de la fiche « Toilette des seins » (« Ce conseil porte sur un geste… »), la décision ne visant que les titres.
- **Sur le canevas** (ta réponse : « Mettre le lot 8 ») : version `1798099937-d135`. R3 avant : version inchangée depuis la mienne. 98 écrans envoyés depuis les sources (aucun n'utilise `assets/`), relus en ligne : identiques octet par octet.

**Mise à jour du 24/12, fin de soirée : brouillons tranchés** (tes réponses : sur la liste collée sans signal, « j'aime pas du tout » ; « ok pour les 3 autres tu peux publier »)
- **Liste collée sans signal : brouillon écarté.** Le cas reste ouvert (CA2-O6, CA2-D5) : sans signal relevé, pas de verdict rassurant possible ; la forme est à trouver, ou la liste collée sort du lancement (CA-6.2, `T-640`). La liste collée avec un signal est déjà le comportement du prototype : rien à changer.
- **Produit suspendu** : planche nouvelle `E3-Produit-Suspendu` (page « Étape 3 », x 4700, y 964), avec la mention « Proposition ». `E0-Plan` à 218 écrans.
- **Durée provisoire** sur « Recevoir un e-mail » (13 copies du parcours photo) : « … au plus tard au bout de 6 mois si le produit n'est pas publié. », avec la mention « Durée provisoire : 6 mois, à fixer (`T-159`, JU-7.4) ».
- **Vérifié** : rendus sans erreur. Au pixel près, seule `E4-Photo-Courriel` change ; deux écarts tiennent à l'animation ou à un aléa du rendu, levé par un second rendu.
- **Sur le canevas** : version `1798074614-9b17`, 257 fichiers. R3 avant : version inchangée depuis la mienne. 16 fichiers envoyés et relus, identiques octet par octet.

**Mise à jour du 24/12, suite : PR-3.13, lot 7 — avis de service, et trois brouillons** (tes réponses : « ok » ; « au moins montre moi un brouillon » ; « avoir un brouillon avec une durée inscrite marquée comme provisoire »)
- **Avis de service, planche nouvelle `E3-AvisService`** (recommandation 14 du 03/12 ; LT-O9 ; `T-478`) :
  - placée sur la page « Étape 3 », à côté de la mise à jour obligatoire ;
  - « Information sur un incident de sécurité » : ce qui s'est passé, données concernées, conséquences possibles, ce que Ficolia a fait, ce que vous pouvez faire, contact (adresse en texte, aucun lien), « J'ai lu » ;
  - deux modèles au réglage (adresses de l'avertissement ; messages envoyés à Ficolia) ;
  - pas de figue : le récit de la figue s'arrête aux six états du brief ;
  - textes : Proposition, à écrire avec les avocats (2 à 4 modèles).
  - **Sur le canevas** (ta réponse : « Ajouter l'avis ») : version `1798074118-622e`, 256 fichiers. R3 avant : version inchangée depuis la mienne. Envoyés : la planche, `canvas.json` et `E0-Plan` (« Lancements suivants » · 12 ; 217 écrans). Empreintes en ligne identiques au dépôt.
- **Trois brouillons**, hors sources, rien sur le canevas (`propositions/2026-12-24-brouillons/`, avec son `LISEZ-MOI.md`) :
  - liste collée sans signal : pas de verdict rassurant (option CA2-O6) ;
  - produit suspendu pour vérification ;
  - « Recevoir un e-mail » avec une durée de 6 mois, marquée provisoire. Aucune source ne la fixe.
- **Vérifié** : rendus sans erreur. Captures : `propositions/2026-12-24-brouillons/planche-H-avis-et-brouillons.png`.

**Mise à jour du 24/12, suite : PR-3.13, lot 6 — changement de téléphone (LT-J5) et renvoi « détresse » (LT-K6), en captures** (ta réponse : « Enchaîner »)
- **Aide de l'historique** (bulle du premier retour, 3 copies `E1-Aide-*`) : « L'historique et ses alertes ne suivent pas toujours un changement de téléphone. » (décision 9 du 10/12 ; place : CT-3.4, §5.3).
  - Plus haute, la bulle masquait le bas de « Saisir le code-barres » (34 px, mesuré). Elle est élargie (358 px, flèche toujours sur l'onglet) et resserrée : le bouton est entièrement visible, à 5 px.
- **Renvoi « détresse »**, avant d'écrire, en tête des deux formulaires (19 copies du signalement, 4 de « Nous écrire ») : « Ficolia ne peut pas répondre à une urgence. Si vous ou un proche avez besoin d'aide tout de suite, le 15 et le 112 répondent à toute heure. »
  - Renvoi général, sans parler d'un produit déjà utilisé (CT33-D11, règle (i)).
  - Recours repris de la branche « réaction à un produit » : aucun recours nouveau nommé (`T-115`).
  - Sous réserve des avocats (`T-404`) ; relecture par une sage-femme prévue (CT33-D10).
- **Oubli du lot 5, corrigé** : cinq copies n'avaient pas reçu les changements de JU-7.2. Ce sont les trois aides du scanner (`E1-Aide-Historique`, `-Menu`, `-Scan`) pour l'alerte « Photos à reprendre », et `E5-Produit`, `E5-Produit-Reevalue` (gabarit de l'historique). Toutes les copies des gabarits touchés sont maintenant vérifiées par script.
- **Vérifié** :
  - 28 planches rendues sans erreur ;
  - avant et après au pixel près : 6 changements voulus ; 22 inchangées, dont 3 confirmées au second rendu, le premier ayant varié seul, et une animation.
  - Captures : `propositions/2026-12-23-pr-3-13-lot-1/planche-G-telephone-detresse.png`.
- **Limites** :
  - textes de premier jet, à relire (porteuse, avocats, sage-femme pour le renvoi) ;
  - la bulle d'aide ne s'affiche qu'une fois, au premier retour : la phrase ne se relit pas ensuite, sauf dans les réglages (texte de la copie dans la sauvegarde, lot 1) ;
- **Sur le canevas** (ta réponse : « Mettre le lot 6 ») : version `1798072169-604e`. R3 avant : canevas encore à `1798070712-866c`, ma version précédente. 28 planches envoyées, dont 23 préparées pour leurs ressources ; relues depuis le canevas, identiques octet par octet.

**Mise à jour du 24/12, fin : lots 4 et 5 sur le canevas** (ta réponse : « Mettre les lots 4 et 5 ») — version `1798069106-5e42`, 255 fichiers
- **R3 avant** : le canevas était encore à la version `1798067238-326c`, celle de mon envoi précédent, vérifiée alors. Aucune version nouvelle, donc aucune retouche entre-temps.
- **Envoyés** : 110 fichiers (107 planches modifiées depuis `35d81e4`, 3 nouvelles, `canvas.json`). Les 13 planches du parcours photo sont passées par `outils/preparer-publication.py`.
- **Vérifié après** : les 110 fichiers relus depuis le canevas (`read_file`, quatre lots) sont identiques, octet par octet, au dépôt et aux copies préparées.
- **`E0-Plan` à jour** (ta réponse : « Mettre à jour E0-Plan ») : 7 planches ajoutées. Ce sont les 5 de PR-3.13, plus `E3-Produit-Actualiser` et `E3-Verdict-Actualiser`, absentes du plan alors que le compteur de leur section les comptait déjà (12 annoncés, 10 liens). Compteurs à 11 et 19, total à 216 ; titre de l'écran Android aligné sur `canvas.json`. Plus aucune planche du canevas absente du plan, chaque compteur égal au nombre de liens (vérifié par script). Sur le canevas : version `1798070712-866c`, empreinte identique au dépôt.
- **Reste** : la version de test (`docs/`) n'est pas touchée.

**Mise à jour du 24/12, suite : PR-3.13, lot 5 — « Photos à reprendre » et « Annuler l'avertissement » (JU-7.2), en captures** (ta réponse : « on le fait maintenant »)
- **Écran 1, « Photos à reprendre »** (décision 6 du 09/12 ; décisions 10 et 11 du 16/12) :
  - à l'ouverture, une carte neutre sans nom de produit : « Des photos que vous avez envoyées n'ont pas pu être utilisées. », puis « Voir ». C'est un quatrième cas de l'alerte, dans les 10 copies du scanner, plus `E5-Scan-PhotosAReprendre` ;
  - « Voir » ouvre l'historique : la ligne « Produit inconnu » porte l'étiquette « Photos à reprendre » ;
  - la ligne ouvre un volet : « Les photos envoyées pour ce produit n'ont pas pu être utilisées. Si vous l'avez encore, vous pouvez en prendre de nouvelles. », avec « Reprendre les photos » et « Retirer ce rappel » ;
  - dans les 7 copies de l'historique, plus `E5-Historique-PhotosAReprendre`.
  - **Forme à trancher par toi sur ce dessin** (16/12 : « je trancherai une fois que j'aurai vu l'écran »).
- **Écran 2, « Annuler l'avertissement »** (option B du 03/12 ; décision 13 du 16/12) :
  - sur « C'est noté » (13 copies du parcours photo), « Annuler l'avertissement », une confirmation, puis « C'est fait : votre adresse est effacée. » ;
  - dans l'historique (`E5-Historique-Avertissement`), la ligne garde « Avertissement par e-mail » tant qu'il attend, et ouvre le même geste. Un réglage montre le jeton inconnu : « Il n'y a plus rien à annuler : nous ne gardons pas votre adresse. » ;
  - confirmation d'« Effacer l'historique » (4 copies des réglages) : « Les avertissements par e-mail en attente seront annulés. »
- **Correction du lot 1** (déjà sur le canevas) : trois mentions de statut s'affichaient même statuts coupés, faute de doubles accolades (photo en grand ; copie et rapport d'erreur des réglages). Corrigé dans les 17 copies ; vérifié statuts coupés.
- **Textes** : Proposition, sauf les deux messages de fin, écrits dans l'analyse d'impact le 16/12. Les textes du 15/12 n'étaient ni dans les fichiers de travail ni dans l'analyse, qui ne garde que les règles et ces deux messages : ceux de l'écran 1 sont donc nouveaux.
- **Vérifié** :
  - 34 planches modifiées et 3 nouvelles, rendues sans erreur ;
  - 31 identiques au pixel près (dont `E5-Historique-Evalue` au second rendu, le premier ayant varié seul), 2 changements voulus, 2 différences dues à l'instant de l'animation (vérifié en rendant deux fois la version d'avant) ;
  - captures : `propositions/2026-12-23-pr-3-13-lot-1/planche-F-ju72-deux-ecrans.png`.
- **Limites** :
  - le prototype ne modélise ni la règle « photos envoyées le jour du constat ou avant », ni l'arrêt du rappel après un nouvel envoi (correction 4 du 09/12), ni le plafond de la trace ;
  - le code affiché reste « 0 000000 000000 », comme la ligne « Produit inconnu » existante ; aucune date, selon `D-52` ;
  - le focus n'est pas déplacé à l'ouverture des volets ;
  - pas sur le canevas sans ton accord : 3 planches nouvelles (page « Étape 5 », y 3856, x 470 à 1410) et 34 modifiées.

**Mise à jour du 24/12 : PR-3.13, lot 4 — les trois limites de l'avocat (CT-3.4, CT34-D2), en captures** (ta réponse : « ok ca me va », « vas y »)
- **18 écrans « Ingrédients »** : sous la liste, un encadré avec CT34-P1 (« La liste des ingrédients ne dit pas en quelle quantité chacun est présent. Le verdict n'en tient donc pas compte. ») et CT34-P2 (« Une formule peut changer sans que le code-barres change. Le verdict porte sur la liste relevée par Ficolia. »). Non touchés : les quatre idées du 29/10 (`E1-Ingredients-Idee*`, pour mémoire) et `E4-Photo-Ingredients` (la photo de la liste, pas l'écran des ingrédients).
- **54 volets « i »** (les 53 de l'inventaire, plus le niveau 4 réévalué) : section « Ce que ce verdict ne dit pas », avec CT34-P3 (« Chaque produit est évalué seul. L'effet de plusieurs produits ensemble n'est pas évalué. »), placée avant « Ce n'est pas un avis médical. ». Aucune ligne de plus sur l'écran du verdict.
- **Textes** : Proposition, à arrêter (CT-5.2, toxicologue, avocat).
- **Vérifié** : 72 planches rendues sans erreur. Avant et après au pixel près : 60 identiques ; 11 diffèrent là où c'est voulu (listes courtes, volet ouvert d'office) ; une diffère de 2/255 au plus derrière un voile semi-transparent (`EA-Ingredients-Baume`), sans changement de contenu. Captures : `propositions/2026-12-23-pr-3-13-lot-1/planche-E-limites-avocat.png`.
- **Limites** :
  - la place sous la liste est mon choix (CT34-D2 dit « dans l'écran Ingrédients »). En haut de la liste, l'encadré serait plus visible mais passerait avant les ingrédients ;
  - au niveau 1, on ouvre moins ces deux écrans (CT34-L5) ;
  - CT34-P2 ajoute une phrase sans date ni état dégradé, à rapprocher de `D-16` (CT34-L9) ;
  - pas sur le canevas sans ton accord.

**Mise à jour du 23/12, nuit, fin : PR-3.13, lot 3 — le produit réévalué au niveau 4** (fil de la séance : le dernier point du plan de PR-3.13 qui restait à construire ; CT32-D13 laissé tel quel, ta réponse : « pour l'instant on laisse tel quel… suivons le fil rouge de la séance »)
- **Planche nouvelle `E5-Verdict-Reevalue-N4`** : copie de `E5-Verdict-Reevalue-N3`. Changent seulement le niveau par défaut (« 4 · Composition incompatible »), le titre et le nom de la pile « Retour ». Entrée dans `canvas.json` : page « Étape 5 », à droite du niveau 3 (x 4230, y 964).
- **Vérifié** : rendu sans erreur ; image identique au pixel près à la planche du niveau 3 réglée sur le niveau 4. Encadré « Ce produit a été réévalué. », lien « J'ai déjà utilisé ce produit », phrase validée G4b, volet « i » du niveau 4.
- **Limites** : le volet « i » garde « [Texte propre au niveau 4 — à rédiger avec la toxicologue] » ; les textes de `T-404` attendent la phase 2 de l'avocat retenu ; `E0-Plan` ne la nomme pas encore.
- **Sur le canevas** (ta réponse : « Ajouter le niveau 4 ») : version `1798067238-326c`. R3 avant, sur la version `1798066871-3a82` : le moteur du canevas avait changé, les 213 planches et l'index étaient identiques au dépôt. Envoyés : la planche et `canvas.json`. Vérifié après : empreintes identiques au dépôt, 252 fichiers. Capture : `propositions/2026-12-23-pr-3-13-lot-1/planche-D-reevalue-n4.png`.
- **CT32-D13** : laissé tel quel pour l'instant (23/12 : « c'est un prototype il se peut qu'on ne rencontre jamais ce cas »).

**Mise à jour du 23/12, nuit, suite : les reports de CT-3.2 (ton relevé du 23/12, « non exhaustif »), en attente de ton feu vert**
- **Six reports demandés par CT-3.2 (§11), aucun fait** :
  - **CT32-D13** : la phrase « La liste de ce produit cite un ingrédient interdit dans les cosmétiques. » n'est sur aucun écran. L'ancienne phrase reste dans le code de 24 écrans, visible sur 2. CT-3.2 la voulait « dès maintenant ».
  - **CT32-D20** : fiche « Toilette des seins », « Un geste recommandé ».
  - **CT32-D32** : le rappel « Pour toute question de santé… » est encore au volet « i » des écrans de verdict et au panneau d'un ingrédient (22 écrans « Ingrédients », ligne allaitement comprise).
  - **CT32-D33** : « Contient du parfum » au lexique, « Produit parfumé » à part, « Traçabilité 5 », un écran « Ingrédients ».
  - **CT32-D34** : « Traçabilité 5 » : « … car ce produit se rince. »
  - **CT32-D35** : anciennes formes encore là. « via le lait maternel » (lexique) ; en-tête des pages légales ; « Type du produit à préciser » ; « scannés » (historique, sous condition) ; « bonnes pratiques » précédées du nom de la fiche ; « par bébé » (dans le code de 16 écrans, affichage non vérifié). « Version [numéro] » : non trouvé. Deux-points des zones non évaluées : non vérifiable par simple recherche.
- **Point à trancher avant CT32-D13** (inventaire du 23/12, §4) : les avocats réservent « interdit » et « non conforme » aux situations juridiquement vérifiées (18/12, II.1). La phrase décidée à CT-3.2 (14 au 16/12) emploie « interdit » ; elle est antérieure à cette réserve.
- **Claude** : je ne touche à aucun de ces écrans sans ton feu vert. Ton relevé n'est pas encore revérifié de mon côté.

**Mise à jour du 23/12, nuit : Android par défaut ; l'écran caméra Android revu (PR-3.13, lot 2)** (ta réponse : « Android par défaut »)
- **Parcours de référence** : le réglage `telephone` des quatre copies de l'accueil (`E1-Accueil-Bienvenue`, `E1-Accueil-Conditions`, `E1-Ouverture-Arbre`, `E1-Ouverture-Arbre-Reduit`) passe à « Android » par défaut. « Accepter » mène donc à `E3-Scan-InfoAndroid` ; « iPhone » reste au réglage. Décision 299 révisée selon PU12-D6 (g). L'image de ces écrans ne change pas (vérifié au pixel près). **Sur le canevas** (version `1798064743-273a`) : R3 juste avant, 251 fichiers identiques ; ces quatre planches seules envoyées ; vérifié après, tout est identique au dépôt sauf `E3-Scan-InfoAndroid`, gardé hors ligne exprès.
- **`E3-Scan-InfoAndroid`** (PU12-D1 et PU12-D6, 01/12 ; JU-7.2 suite, L17), construit et montré en captures (`propositions/2026-12-23-pr-3-13-lot-1/planche-C-camera-android.png`) :
  - un texte qui dit les données : l'image reste sur le téléphone, le code d'un produit inconnu part (`D-437`), les photos ne partent que si on les envoie, la caméra sert aussi aux photos ;
  - « Autoriser la caméra » (libellé de travail) et « Pas maintenant », qui mène au parcours sans caméra (`T-212`) sans compter comme un refus ;
  - l'écran revient avant chaque fenêtre du téléphone, y compris après « Activer la caméra » ; deux refus, puis les réglages ;
  - la zone centrale défile : avec un texte agrandi, la barre du bas reste en place (`T-220`).
- **Textes** : Proposition, à soumettre aux avocats avec les libellés (question 1.17).
- **Sur le canevas** (ta réponse : « Mettre l'écran Android ») : version `1798065118-dd5d`. R3 juste avant : l'écran en ligne était l'ancienne version du dépôt, sans retouche de ta part. Envoyés : `E3-Scan-InfoAndroid` et `canvas.json` (titre de l'écran : « revu le 23/12 selon PU12-D1 »). Vérifié après : 251 fichiers identiques au dépôt.
- **Pas fait** : `E0-Plan` (titre de l'écran Android, écran des deux produits) ; la version de test (`docs/`), qui garde iPhone par défaut.

**Mise à jour du 23/12, fin : PR-3.13, lot 1 construit, montré en captures, puis mis sur le canevas** (ton accord : « Publier le lot 1 ») (`propositions/2026-12-23-pr-3-13-lot-1/` ; journal, « 23/12 »)
- **Construit dans les sources, enregistré sur la branche, rien publié sur le canevas** (ton accord d'abord, R6) :
  - réglages : « Copier l'historique dans la sauvegarde » (8 A), rapport d'erreur à part, désactivé par défaut (décision 7 du 09/12), statistiques sans les erreurs ;
  - saisie du code à 8, 12, 13 ou 14 chiffres (RF-2, D6) ;
  - **écran nouveau** `E3-Code-DeuxProduits` (RF2-R11) ;
  - « Vos photos » : photo en grand, « Vérifiez qu'on ne voit que le produit. » ;
  - « C'est noté » : adresse indiquée et « Corriger l'adresse ».
- **Vérifié** : aucune erreur au rendu ; les autres états sont identiques au pixel près avant et après (« Photos envoyées » ne diffère que par l'instant de la vidéo).
- **Sur le canevas, version `1798064163-04d1`** :
  - R3 fait juste avant : 250 fichiers identiques au dépôt, aucune retouche de ta part ;
  - 20 fichiers envoyés : 17 planches modifiées, l'écran nouveau `E3-Code-DeuxProduits` (page « Étape 3 », rangée du scanner, x 1880, y 1928) et `canvas.json` ;
  - vérifié après : 251 fichiers identiques au dépôt et aux copies préparées.
- **À toi** : les textes restent provisoires ; dis-moi ce que tu veux changer.
- **Non fait** : le plan du prototype (`E0-Plan`) ne nomme pas encore l'écran nouveau ; la version de test (`docs/`) n'est pas touchée.
- **Pas fait dans ce lot** : l'écran caméra Android (il attend ton choix du parcours par défaut) ; les écrans 1 et 2 de JU-7.2 (« pas maintenant ») ; les limites de l'avocat (textes à arrêter).

**Mise à jour du 23/12, suite : inventaire des écrans apparus depuis la v7.1 ; les tests hors cible ont eu lieu** (détail : `propositions/2026-12-23-inventaire-ecrans-v7-1/inventaire.md` ; journal, « 23/12 »)
- **Ta demande** : « Fais d'abord l'inventaire des nouveaux écrans qui sont apparus à modéliser depuis v7.1. »
- **Lu** : les 47 fichiers de travail versés à l'archive du 30/11 au 23/12 (rien n'est encore au registre), la consultation de l'avocat (18/12), le cadre des tests (22/12), la liste fermée des textes (CT-3.1) ; puis rapproché des 212 planches.
- **Résultat** :
  - **écrans nouveaux** : 5 décidés (« photos à reprendre », « annuler l'avertissement », choisir entre deux produits, avis de service, écran d'information des testeuses de PR-4), 1 à trancher (produit suspendu, TE-2.6), 5 conditionnels ;
  - **éléments nouveaux sur des écrans existants** : 15, dont 2 à trancher (le parcours Android par défaut ; la liste collée sans verdict rassurant, CA-6.2) ;
  - des **textes** à changer (CT-3.2, CT-3.4) ; 7 points à trancher avant de dessiner ; 10 manques plus anciens.
- **PR-3.13** n'en couvre qu'une partie ; tu as dit « pas maintenant » (16/12) au dessin de ses deux écrans de JU-7.2 ; son estimation de 8 h est à refaire.
- **Les tests hors cible ont eu lieu** : tu l'as dit le 21/12 dans la conversation de JU-7.7 (« les test sont déjà passé »). Le 22/12, JU-7.8 a décidé :
  1. dépublier tout de suite la page de test ;
  2. relire le formulaire ;
  3. exporter les réponses ;
  4. écrire aux cinq personnes ;
  5. supprimer les réponses dans Tally avant le 31/12/2026 ;
  6. confier l'analyse à Claude (PR-2.5), à trois conditions ;
  7. supprimer la copie au plus tard le 31/01/2027.
- **La page de test est encore en ligne** (vérifié le 23/12 : réponse 200, dépôt public, GitHub Pages actif). Rien n'a été touché sans ton accord.
- **À toi** :
  - ~~la dépublication~~ : **tu la fais toi-même** (23/12 : « Je le ferai moi. Ne t'en préoccupes pas »), sans rappel de Claude ;
  - le parcours de référence (Android par défaut, PU12-D6, contre la décision 299) ;
  - la liste des écrans à prototyper maintenant, d'après l'inventaire.

**Mise à jour du 23/12 : `PR-3.13` n'est pas faite**
- **Ce qu'elle est** (page « Planning Ficolia », plan du 16/12, version `1797451782-3981`) : « Prototyper les écrans et textes décidés depuis le 30/11 », d'après les fichiers de `PU-1`, de `JU-7.2` et de sa suite, et les points que tu as demandé de garder (08/10 et 18/11). 8 h, estimation de Claude. Elle est placée avant le contrôle final (`PR-3.7`), semaine 10, celle du 04/01/2027. Ajoutée au plan le 10/12 : cette liste ne la portait pas, parce qu'elle avait été tenue sur le plan du 27/11.
- **Pas cochée** : aucune des 227 coches ne la porte (relu le 23/12).
- **Point par point, dans le prototype au 23/12** :
  1. écran d'information avant la caméra sur Android : **existe** (`E3-Scan-InfoAndroid`, décision 293, 25/11) ; à relire contre ce qui a été décidé après le 30/11 ;
  2. statut « photos à reprendre » : **absent** ;
  3. annulation, depuis l'application, de l'avertissement par courriel : **absent** (« C'est noté. Ficolia vous préviendra si ce produit est publié. » n'offre pas d'annuler) ;
  4. rapport d'erreur « sur option » : **à changer**, si « sur option » veut dire « si l'utilisatrice le choisit » (ma lecture). Aujourd'hui il partage l'interrupteur des compteurs, actif par défaut sous réserve des avocats (21/11, `D-438`, `D-439`) ;
  5. adresse rappelée et « Corriger l'adresse » : **faits sur « Message envoyé »** (« Nous écrire », 21/11), **pas sur « C'est noté »** (contribution photo) ;
  6. interrupteur des compteurs dans « Réglages » : **fait** (21/11, décision 285, publié le 22/11) ;
  7. aucun retour quand une correction ne change pas le niveau : **aucune trace** ; il n'y a peut-être rien à dessiner, à confirmer ; **confirmé le 24/12 : rien à dessiner** (« oui ok ») : le verdict ne change pas et aucun message ne s'affiche ;
  8. photos inutilisables sans courriel : **absent** ;
  9. réévaluation vers un niveau 3 ou 4 (`T-404`) : **le niveau 3 existe** (`E5-Verdict-Reevalue-N3`, 04/11) ; **le niveau 4 construit le 23/12** (`E5-Verdict-Reevalue-N4`, PR-3.13, lot 3) ; `T-404` attend la phase 2 de l'avocat retenu.
- **Où sont les décisions** : à l'archive Drive, `a_inscrire_registre_JU7-2_suite_03-12_2026.md`, `…_JU7-2_deux_colonnes_10-12_2026.md`, `…_JU7-2_points_verts_10-14_12_2026.md`. Le fichier de `PU-1` n'est pas trouvé par son titre. Aucun n'est au dépôt ni dans le registre v7.1 (25/11). Non lus à ce jour : à lire avant de construire.

**Mise à jour du 22/12 : la taille des vignettes** (détail : journal, « 22/12 »)
- **R1 et R3** : canevas lisible, en version `1797884243-39ae`. Ses 250 fichiers de projet sont identiques au dépôt : aucune retouche à rapatrier. Seuls les fichiers du moteur ont changé depuis le 14/12.
- **Ta question** (« la taille des vignettes dont les écrans ont besoin (240 ou 320 px ?) », pour `D-437` et `O-94`) : mesurée sur les 212 planches. 126 montrent la photo du catalogue. La plus grande est sur l'écran produit : 141 × 183 points, dans un disque de 220.
  - **240** suffit aux listes (52 points) et au formulaire de signalement (64 points), pas à l'écran produit : floue.
  - **320** : presque nette sur un téléphone ×2, douce sur un téléphone ×3.
  - **Net sur l'écran produit** : environ 480 px pour un téléphone ×2,6, 550 px pour un ×3.
  - **Ma réponse : 320 entre les deux ; environ 480 si le poids le permet.** Le poids reste à mesurer sur de vraies photos (`O-94`).
- **À toi** : choisir la taille, ici ou dans la conversation de l'architecture. Un essai sur téléphone avec une vraie photo à 240, 320 et 480 dirait si une photo un peu floue suffit à reconnaître son produit.

**Mise à jour du 14/12 : ce qui est décidé ici est-il répertorié ?** (détail : journal, « 14/12 »)
- **R1 et R3** : canevas lisible, en version `1797284277-6272`. Ses 250 fichiers (212 planches, 37 ressources, `canvas.json`) sont identiques au dépôt, empreinte par empreinte : aucune retouche à rapatrier. Depuis la 182, seuls les fichiers du moteur du canevas ont changé (`SKILL.md`, `index.html`, `artifact-type/…`). **La prochaine séance compare à cette version.**
- **Ta question** (« tout ce qui est décidé ici est répertorié ? ») : tous tes messages de cette conversation (02 au 14/12) ont été relus et rapprochés des traces.
  - **Décisions 296 à 337** : toutes tracées, avec tes mots, au journal et dans cette liste.
  - **Manquait** : le tableau numéroté (§2 bis du complément de la note de reprise) s'arrêtait à 318. Les décisions 319 à 337 y sont ajoutées.
  - **Manquait aussi** : trois choix faits dans les fils du canevas (nuit du 08 au 09/12), appliqués et publiés, mais jamais numérotés. Ils le sont après coup : 338, l'écran grisé derrière la bulle du « i » (fil `14547e9e`) ; 339, l'accord des cases allaitement (« oui ok : tout accordé », fil `e762595a`) ; 340, le parfum qui détermine le niveau 2 dans les listes grossesse du lait corps (« 1 », fil `d12449e8`).
  - Ce qui n'est pas numéroté (corrections de défauts, propositions restées sans réponse, réponses de méthode) est dit sous le tableau.
- **Les séances de test n'ont pas eu lieu les 12 et 13/12** (toi, 14/12 : « Pas encore faites »). **Nouvelle date à fixer.** *(23/12 : elles ont eu lieu depuis, d'après ce que tu as dit le 21/12 ; voir le bloc du 23/12.)* La version de test et le guide de séance ne portent pas de date : rien à y changer. Restent valables le contrôle « économie d'énergie » avant chaque séance (318) et le gel de `docs/` sans ton accord.
- **Encore à toi, sans réponse à ce jour** :
  - **le dépôt en privé après les tests** (315 : « on reste en public, après les test on passe en privé ») : c'est toi qui le fais, dans les réglages du dépôt. Sur l'offre gratuite, le lien de la version de test cesse alors de marcher : le dépôt reste donc public jusqu'à la dernière séance ;
  - **« la juriste » sur les planches** (bloc du 10/12, après-midi) : je remplace par « l'avocat retenu », ou pas ? `docs/` est figé sans ton accord depuis le 11/12 au soir. Les séances étant reportées, il reste le temps de le faire avant, si tu le veux ;
  - **le compte rendu des séances**, une fois faites, pour l'analyse (2.13, `PR-2.5`).

**Mise à jour du 10/12, après-midi : les références du registre revérifiées sur la v7.1 ; ton calendrier pour la suite** (détail : journal, « 10/12, après-midi »)
- **Ta demande** (« vérifie ») : les 70 identifiants du registre que citait cette liste ont été relus un à un dans la v7.1 ; ceux que ce bloc ajoute aussi. Tous y existent. 11 ont changé depuis la v7.0 (`D-223`, `D-310`, `D-347`, `D-385`, `D-438`, `O-67`, `O-71`, `O-96`, `O-107`, `T-192`, `T-242`), dont 3 refermés et réduits à leur tête (`O-67`, `O-107`, `T-192`). Les numéros de questions du dossier v4 cités ci-dessous viennent de sa copie lue le 03/12 (table de correspondance, 119 questions).
- **Corrigé dans cette liste** :
  - **`D-206` était une fausse référence**, héritée de la décision 272 (05/11) et déjà relevée à l'étape 8 (`propositions/2026-11-25-etape-8/releve-218-286.md`, §6) : `D-206` porte les niveaux de NB_nourrisson. Le risque d'une marque nommée à côté d'un verdict défavorable est posé aux avocats par la question 2.12 b du dossier v4 (« Nom indiqué », renvoi à la 2.1 c, la frontière du dénigrement) ; au registre, par `C-154` (question rétablie en 2.3 bis du dossier v2) et par l'additif A1 (`D-326`), repris par le dossier v4 (`T-610`, fermée le 20/11) ;
  - **la juriste est remplacée par l'avocat retenu** (`D-364`, 09/11) : avocat choisi (`JU-1.6`, coché par toi le 23/11), convention signée (`JU-1.8`, coché le 25/11) ; sa note de phase 1 n'est pas cochée au 10/12 (`JU-1.9`). Corrigé là où la liste parle au présent : « L'ordre en une phrase », l'introduction du §2, les lignes 3.9, 3.17 et 3.20, le §5, le §6 ; la liste « Pour la juriste » (§0, 05/11) est annotée. Les blocs datés gardent leurs mots ;
  - **`O-67`** (« plusieurs versions ») est fermé depuis le 20/11 : repris par la question 2.10 du dossier v4 (`D-468`) ;
  - **le calendrier de la toxicologue** (§6) : `D-310` est annotée (envoi 2 programmé au 30/11 à 9 h 12, `D-507` ; R1 au plus tôt le 07/12 ; au 25/11, retour de la tranche 1 non consigné, `O-122` point 8). Tes coches disent la suite : envoi 1 (`AL-4.2`, 23/11), envoi 2 (`GR-7.5`, coché le 25/11, jour où il a été programmé ; `GR-7.7`, le contrôle d'avant son départ, coché le 30/11), R1 (`GR-5.2`, coché le 07/12). Le retour de la tranche 1 n'est ni au registre ni dans les coches que j'ai lues.
- **Relevé, sans correction** :
  - **`T-242`** (le seuil long) est annotée le 24/11 : `D-502` ne fixe aucune péremption aux notes (revue annuelle, alerte après douze mois sans revue) ; le seuil long est « à revoir à la lumière de cette règle ». L'état « verdict à actualiser » (3.6a) repose sur `D-92`, `T-511` et `T-242` : si le seuil long disparaît, cet état est à revoir. Rien à changer avant ;
  - **deux écarts pour l'étape 8** : `T-373` (le design jugé moche, séance dédiée) est toujours ouverte, alors que `PR-3.6` est coché le 24/11 ; `O-74` est toujours ouvert, alors que les phrases de CT-1.2 v2 sont validées le 20/11 ;
  - **`O-107` est réduit** : que la relecture des textes ne soit comprise dans aucune des deux offres se lit au planning (`JU-8`) et dans le texte entier de la v7.0 ; dans la v7.1, seulement au fichier compagnon ;
  - **les planches nomment encore « la juriste »** : 183 fois sur 109 planches du dépôt ; dans la version de test, 101 crochets sur 86 pages (par exemple « [durée à fixer avec la juriste] », sur 49 planches). C'est l'écart « la juriste devient l'avocat » d'`O-73`. Non corrigé : cela touche les planches, le canevas et `docs/`, figé sans ton accord à partir de vendredi soir ;
  - **un point de la liste n'est pas dans le dossier v4** : l'envoi du nom et de la marque d'une liste collée (272). La question 2.12 c ne porte que sur la liste envoyée au serveur.
- **Ton calendrier** (aux points 5 et 6 de « Ce qui reste », bloc ci-dessous : « cette fin de semaine si j'ai encore des tokens claude sinon reporté à la semaine prochaine. ») : la date de la séance des textes, ton test de navigation et les restes de décisions se font ce week-end, à côté des séances de test, s'il te reste des jetons Claude ; sinon, la semaine du 14/12.

**Mise à jour du 10/12, midi : registre v7.1, coches du planning, cette liste remise à jour**
- **Coches du planning** (par toi, 10/12) : `CT-1.5`, `PR-2.8` (la version de test est validée), `PR-3.11`, `PR-3.12`.
- **Registre v7.1** (25/11) : sur `main` depuis le 10/12 (commit `a46a416`), copié dans la branche de travail le même jour ; il fait foi. Pour le prototype :
  - aucune décision de séance n'y est inscrite : elles attendent l'étape 8 (`D-223`, annoté le 21/11 : le fichier du bloc G est versé à l'archive et reste au projet pour l'étape 8) ;
  - `D-438` est annotée (24/11) : sur iOS, les compteurs partent sans action de l'utilisatrice, ce que la règle 5.1.1(ii) de l'App Store pourrait refuser ; à régler avec la réponse des avocats (`O-121`). L'interrupteur des compteurs est prototypé (21/11) : rien à changer avant cette réponse ;
  - `D-528`, nouvelle : « ne jamais faire perdre un scan », règle appliquée par les décisions 53, 107 et 112 du prototype, entre au registre ;
  - **conséquence pour l'étape 8** : la note 218-288 cite 17 entrées qui ont changé de la v7.0 à la v7.1 (dont 5 réduites par la sortie de l'historique, `D-385`, `D-533`), l'annexe A en cite 32 (dont 22 réduites). Les deux sont à repasser sur la v7.1 (4.2, 4.3, 4.5).
- **Erratum** : « 250 planches » dans les blocs du 09/12 et du 10/12 au matin : ce sont 250 fichiers (212 planches, 37 ressources, `canvas.json`), tous comparés ; corrigé là où la phrase disait « ses 250 planches ».
- **Remis à jour dans cette liste** : 2.5, 2.6, 2.8, 2.11, 2.12, 3.6a, 3.12, 3.18, 3.24, 3.25, le §4 entier, « Où trouver ce qui sert », « Sur quoi elle s'appuie », §7 et §8.
- **Ce qui reste, dans l'ordre** :
  1. toi : les cinq séances, ~~samedi 12 et dimanche 13/12~~ ~~pas encore faites au 14/12, date à fixer~~ **faites avant le 21/12** (toi, 21/12, conversation de JU-7.7) ; `PR-2.4` à cocher par toi ; régularisation décidée le 22/12 (JU-7.8), avec le contrôle « économie d'énergie » avant chacune (2.12, `PR-2.4`) ;
  2. Claude : l'analyse (2.13, `PR-2.5`) ; puis toi et Claude : les corrections, reportées dans les planches (2.14, `PR-2.6`) ;
  3. Claude : le contrôle final, puis toi : sa validation (3.25 et 3.26, `PR-3.7` et `PR-3.8`) ;
  4. l'étape 8 : Claude repasse la note 218-288 et l'annexe A sur la v7.1, y ajoute tes réponses (294, 295) et les décisions 289 à 340, puis écrit la note des décisions 1 à 217 ; toi : la validation, dont les questions en attente depuis le 25/11 (4.1 à 4.5, `PR-3.9` et `PR-3.10`) ;
  5. toi : la date de la séance des textes (327, 335), qui reprend aussi la relecture des fiches (`CT-2.4`) ; ton test de navigation complet, en partant du plan (3.21a) ; **ce week-end, sinon la semaine du 14/12** (toi, 10/12, après-midi) ;
  6. les restes de décisions : la phrase du parfum quand un autre ingrédient noté 1 l'accompagne (309), le motif `D-306` et `D-307`, l'envoi à la toxicologue (2.3) ; « ce que ça change » : le parfum, la voie de la tétée, `D-112` A2 (2.4) ; les fiches du bloc G : restent la condition parfum et le signal poitrine (`CT-2.1`), et `CT-2.3` ; les textes « Qui évalue » et « qui finance » (3.11, action 5) ; plus tard, 3.23 ; **ce week-end, sinon la semaine du 14/12** (toi, 10/12, après-midi) ;
  7. hors du prototype : §6, inchangé.

**Mise à jour du 10/12, matin : décision 337, clôture avant les séances de test** (détail : journal, « 10/12, matin » ; rapport de relecture, §9)
- **Tes réponses aux deux points tenus** (« montre moi en brouillon avant de publier », puis « ok puis cloture tout et pousse et met a jour le lien ») :
  - 337 a : la mention « non vérifiée sur l'emballage » des verdicts sur liste collée reste telle quelle (`D-344`) ;
  - 337 b : « Ficolia ne donne pas de verdict à partir de ces photos : la liste doit être lue et vérifiée. » (Proposition, en attente de la juriste) dans les 13 planches `E4-Photo*` (commit `a1f2a30`).
- **Contrôles** : version de test 0 erreur, mêmes 70 « à voir », onze parcours sans incident ; lien en ligne : 237 fichiers identiques.
- **Publié, version 182** (`1796894433-0527`) : les 13 planches, par `outils/preparer-publication.py`. Avant l'envoi, le canevas était en version 181 (`1796893916-8673`) ; les versions 179 à 181 ne sont pas de moi : seul le moteur change, `SKILL.md` et `canvas.json` inchangés ; ses 250 fichiers (212 planches, 37 ressources, `canvas.json`) sont identiques au dépôt, aucune retouche. Après, 250 empreintes identiques. **La prochaine séance compare à la version 182.**
- **Clôture** : tout est appliqué, poussé et publié ; la version de test en ligne est celle du dépôt. `docs/` ne se touche plus sans ton accord à partir de vendredi 11/12 au soir.
- **À toi** : la date de la séance des textes (327, 335). Relevé, non corrigé : « du toxicologue » dans deux notes de traçabilité (`E0-Trace-2`, `E0-Trace-5`), hors version de test.

**Mise à jour du 09/12, nuit, fin : décision 336** (détail : journal, « 09/12, nuit, fin » ; rapport de relecture, §8)
- **Fait** : les corrections de la relecture (étiquette « Proposition », phrase « vérifié » de l'écran de collage, crochets sans références du registre, « la toxicologue ») ; les deux fiches en « [Fiche en cours de rédaction] » dans la version de test seulement ; le guide retouché (tâches 5, 6 et 9).
- **Contrôles** : version de test 0 erreur, mêmes 70 « à voir », onze parcours sans incident ; lien en ligne : 237 fichiers identiques.
- **Publié, version 178** (`1796848657-1f30`, commit `96bd6e0`) : les 45 planches. Avant l'envoi, le canevas était en version 177 (`1796848064-c18f`), mise à jour du moteur qui n'est pas de moi : ses 250 fichiers (212 planches, 37 ressources, `canvas.json`) sont identiques au dépôt, aucune retouche. Après, 250 empreintes identiques. **La prochaine séance compare à la version 178.**
- **À toi** (deux points tenus, mes propositions heurtaient des décisions que je n'avais pas vérifiées) :
  - ~~la mention « non vérifiée sur l'emballage » des verdicts sur liste collée (`D-344`) : la garder (mon choix) ?~~ gardée (337 a, bloc ci-dessus) ;
  - ~~la phrase de la contribution photo (décision 152) : « Ficolia ne donne pas de verdict à partir de ces photos : la liste doit être lue et vérifiée. » (mon choix), ou la garder telle quelle ?~~ remplacée, après brouillon (337 b, bloc ci-dessus).
- **Toujours ouvert** : la date de la séance des textes (327, 335).

**Mise à jour du 09/12, nuit, suite : la relecture complète** (détail : journal, « 09/12, nuit, suite » ; rapport : `propositions/2026-12-09-relecture-version-de-test/relecture.md`)
- **Fait** : relecture du guide de séance (chaque phrase citée comparée aux écrans des onze parcours) et des textes des 180 planches de la version de test (rendu, 1016 touchers, mots interdits, règles du brief, fautes) ; aucune faute d'orthographe. Mon outil de rejeu corrigé (parcours 9, commit `dd9eeb6`).
- **Le lien** : les 237 fichiers en ligne sont identiques à `docs/` ; canevas toujours en version 175, rien publié.
- **À toi** (~~rien n'est corrigé sans ton accord~~ : « ok », décision 336, bloc ci-dessus ; deux points tenus) :
  - les six corrections proposées (rapport §2) : l'étiquette « Proposition » visible de `E2-Liste-Coller` ; « vérifié » (`E2-Liste-*`) ; « pas de verdict tout de suite » (13 planches `E4-Photo*`) ; les références du registre dans deux crochets ; « validation du toxicologue » ; les deux fiches non validées (a, b ou c ; mon choix : c) ;
  - les quatre retouches du guide de séance (rapport §3) ;
  - à faire avant vendredi soir (limite pour `docs/`) si tu dis oui.

**Mise à jour du 09/12, nuit** (décisions 334 et 335 ; détail : journal, « 09/12, nuit »)
- **Fait** : 334, l'ingrédient signalé et la mention « produit rincé » (313, forme 316) sur la liste allaitement du gel des cinq planches `EA-Ingredients-*` ; listes écran/formulaire identiques sur les 28 verdicts du test ; version de test : 0 erreur, onze parcours sans incident.
- **Décidé** : 335, la séance des textes (327) aura lieu après la relecture complète de la version de test. Date à fixer.
- **Publié, version 175** (`1796844928-199e`, commit `1d07c62`) : les cinq planches. Avant l'envoi, le canevas était en version 174 (`1796833125-1a7e`), qui n'est pas de moi (seul le moteur de l'artéfact y change) : ses 250 fichiers de planches sont identiques au dépôt, aucune retouche. Après, 250 empreintes identiques. **La prochaine séance compare à la version 175.**
- **Ensuite** : ~~la relecture complète de la version de test, puis le contrôle du lien en ligne~~ : faits (bloc ci-dessus).

**Mise à jour du 09/12, fin de soirée** (décisions 331 à 333 ; détail : journal, « 09/12, fin de soirée »)
- **Fait** :
  - 331 : l'écran des ingrédients suit le niveau du verdict d'où l'on arrive (14 listes ; 16 verdicts allaitement notent aussi la zone de tétée) ;
  - 332 : le formulaire reprend les listes de l'ingrédient non reconnu, du type non précisé et du verdict à actualiser (8 verdicts, 19 formulaires) ; les six planches d'étude allaitement notent leur état et mènent au formulaire allaitement ;
  - 333 : tâche 8 bis « Un produit inconnu » au guide de séance, tâche 10 à 5 minutes.
- **Contrôles** : 31 couples verdict → ingrédients concordants (8 discordaient) ; listes écran/formulaire identiques sur 27 des 28 verdicts du test et sur les six planches d'étude ; version de test : 0 erreur, 70 « à voir », onze parcours sans incident.
- **Publié, version 173** (`1796832263-7274`, commit `d2d8355`) : les 63 planches. Avant l'envoi, le canevas était en version 172 (`1796831973-e4b7`), qui n'est pas de moi : ses 250 fichiers de planches sont identiques au dépôt, aucune retouche. Après, 250 empreintes identiques (les 19 copies préparées du formulaire comprises). **La prochaine séance compare à la version 173.**
- **À toi** : ~~`EA-Ingredients-Gel` n'a ni l'ingrédient signalé ni la mention « produit rincé » de la décision 313 (écart ancien, dans la version de test) : y appliquer 313 ?~~ « oui », fait (334) ; ~~la date de la séance des textes (327)~~ : après la relecture complète (335), date à fixer.

**Mise à jour du 09/12, soir** (décisions 328 à 330 ; détail : journal, « 09/12, soir »)
- **Tes réponses aux trois points de l'après-midi** :
  - 328 : sur la ligne allaitement du lait corps, le parfum ne détermine plus le niveau ; au niveau 2, la phrase validée A2a-2 revient (10 listes, 22 verdicts) ;
  - 329 : la phrase du niveau 1 du volet « i » est retirée (53 planches) ;
  - 330 : la liste du formulaire de signalement suit celle de l'écran des ingrédients, sur la ligne et au niveau du dernier verdict touché (47 verdicts, 19 formulaires).
- **Contrôles** : version de test reconstruite (0 erreur, 70 « à voir », onze parcours sans incident) ; sept trajets jusqu'au formulaire, listes attendues.
- **Publié, version 170** (`1796829361-45ce`, commit `4c0ec80`) : les 82 planches. Avant l'envoi, le canevas était en version 169 (`1796827012-a5fe`), qui n'est pas de moi : ses 250 fichiers sont identiques au dépôt, aucune retouche. Après, 250 empreintes identiques. **La prochaine séance compare à la version 170.**
- **À toi** :
  - ~~le niveau de l'écran des ingrédients aux niveaux 3 et 4 du parcours 11~~ : « ok », fait (331) ;
  - ~~l'animation « produit inconnu » dans le guide de séance~~ : « ok », fait (333) ;
  - la date de la séance des textes (327).

**Mise à jour du 09/12, après-midi** (décisions 324 à 327 ; détail : journal, « 09/12, après-midi »)
- **Fait, dans le dépôt** : la variante « avec connexion » du verdict à actualiser retirée du plan et du simulateur de scan (324, planches gardées) ; la phrase du panneau du renvoi sur 22 planches (325) ; le guide de séance validé (326).
- **Publié, version 168** (`1796826081-67c3`, commit `f76db56`) : les 34 planches de 324 et 325. Avant l'envoi, le canevas était en version 167 (`1796824813-f96b`), qui n'est pas de moi : ses 250 fichiers sont identiques au dépôt, aucune retouche. Après, 250 empreintes identiques. **La prochaine séance compare à la version 168.**
- **327, une séance dédiée à tous les textes de l'application** (ta proposition : « Les phrases sont trop génériques. le chantier me semble plus gros qu'une simple relecture. ») : remplace la relecture des deux fiches (`CT-2.4`) ; les fiches restent en Proposition, non validées. Date à fixer.
- **À toi** (réponses le soir même, 328 à 330, sauf la date) : la phrase du niveau 1 du volet « i » (1 ou 2) ; « [Ingrédient déterminant — exemple] » dans le formulaire de signalement (retirer ? mon choix : oui) ; le repère du parfum sur les dix listes allaitement du lait corps (garder ? mon choix : oui) ; la date de la séance des textes.

**Mise à jour du 09/12, midi** (détail : journal, « 09/12, midi »)
- **Publié, version 166** (`1796818806-d120`, commit `6b38e78`) : les deux fiches. Avant l'envoi, 250 fichiers identiques au dépôt, aucune retouche ; après, 250 empreintes identiques. **La prochaine séance compare à la version 166.**
- **Écrit, en Proposition** : les fiches « Toilette des seins » et « Crevasses » (`CT-2.1`, `CT-2.2`), sources relues à l'original (ANAES 2002 sur has-sante.fr, autorisé dans l'environnement ; Cochrane 2014 dans PubMed). `T-606` : aucun texte plus récent de la HAS ; Cochrane 2014 reste la dernière version Cochrane, deux revues de 2026 hors Cochrane sont à peser par la toxicologue. **À inscrire au registre (étape 8)** : la citation de `D-191` sur les topiques n'est pas mot pour mot (« insuffisamment évaluée pour être recommandée », au singulier, et elle vise aussi protège-mamelons et coupelles).
- **À toi** : relire les deux fiches (`CT-2.4`) ; garder ou non « Ce que dit un verdict » dans « Crevasses » (exigé par `D-274`, voisin du signal poitrine retiré le 04/11) ; la phrase du panneau du renvoi (« [Ce que la fiche apporte, en une phrase — à rédiger] », 22 planches, proposition en conversation ; réglée l'après-midi, 325). Puis la toxicologue. Restent de `CT-2.1` : la condition parfum et le signal poitrine (Afssaps 2011, EMA), non faits.

**Mise à jour du 09/12, matin** (décisions 319 à 323 ; détail : journal, « 09/12, matin »)
- **Publié, version 165** (`1796817631-819e`, commit `b973ad2`) : ta phrase du verdict à actualiser (319, fil a5b20715, 8 planches ; la note des listes d'ingrédients accordée, Proposition) ; tes choix de CT-1.5 : A2, l'accord (320, 52 planches), B2, le spray (321, 22 planches) ; C2, la ligne entre crochets du volet « i » masquée dans la version de test seulement (322). Avant : 250 fichiers identiques au dépôt, aucune retouche ; après : 250 empreintes identiques. Version de test : 0 erreur, onze parcours sans incident. **La prochaine séance compare à la version 165.**
- **Fait** : le relevé des phrases figées (`propositions/2026-12-09-ct-1-5-phrases-figees/phrases-figees.md`) ; le guide de séance (2.10, `propositions/2026-12-03-test-hors-cible/guide-de-seance.md`, Proposition) ; les quatre choix sur les animations tracés (323, `exports/LISEZMOI.md`), ton « ok » lu comme un oui aux quatre.
- **À toi** : choisir la nouvelle phrase du niveau 1 du volet « i » (« sens pas clair », propositions en conversation) ; la variante « avec connexion » du verdict à actualiser (fil a5b20715, mon choix 1) ; valider le guide de séance (2.11) ; relire les fiches « Toilette des seins » et « Crevasses » (à écrire par Claude, `CT-2.1`, `CT-2.2`). Toujours en attente : « [Ingrédient déterminant — exemple] » dans le formulaire de signalement ; l'extension à la ligne allaitement du parfum déterminant. *(Corrigé l'après-midi : j'y avais aussi mis l'essai en plein écran et la phrase de santé du formulaire Tally, faits selon ta réponse « 1. Fait ».)*

**Mise à jour du 09/12, nuit** (détail : journal, « 09/12, nuit »)
- **Publié, version 161** (`1796776000-21a8`) : tes deux choix du 08/12 au soir. L'accord des cases allaitement (« n'est pas prise en compte », « n'est pas pris en compte », « est pris en compte », 16 planches, fil e762595a). Le parfum qui détermine le niveau 2 du lait corps dans la liste des ingrédients (fil d12449e8), sur les listes grossesse et, correction de mon erreur, sur les listes allaitement, qui portaient le même repère. Avant : 250 fichiers identiques au dépôt, aucune retouche ; après : 250 empreintes identiques au dépôt. Commit `826aaea`. **La prochaine séance compare à la version 161.**
- **À toi** : retirer « [Ingrédient déterminant — exemple] » du formulaire de signalement (19 planches ; mon choix : oui) ; garder ou non l'extension à la ligne allaitement ; le verdict « à actualiser » (fil a5b20715, ta remarque « ce cas ne se produira pas ») : 1, 2 ou 3, mon choix 1, avec la phrase qui règle aussi « Les données » (3.6a) ; les quatre propositions sur le moment des animations (conversation du 08/12) ; l'essai en plein écran (étape 9) ; la phrase de santé dans la description du formulaire Tally.
- **Fils résolus par toi sans réponse à leur question** : griser les quatre autres bulles (14547e9e) ; les quatre encadrés ardoise restants (66d544cc). Rien n'est fait ; à reposer si tu le veux.

**Mise à jour du 08/12** (décision 307 et suivantes ; ses mots : même journal, « 08/12 »)
- **R1 et R3** : canevas lisible, toujours en version 152 (`1796311159-2ab5`) ; les 250 fichiers du projet sont identiques au dépôt ; aucune retouche à rapatrier.
- **Les mots courants** (307, action 6 de l'audit) : appliqués dans le dépôt sur 73 planches (« innocuité », « INCI », l'entrée « Signalé » du lexique, « est signalé » sous le verdict du gel douche) ; « grossesse physiologique » gardé. Rendus vérifiés. Publication sur le canevas : à faire (R2).
- **Le parfum** (308) : tes amorces adoptées (« oui ») ; la phrase du niveau 2 est posée sous le verdict du lait corps, grossesse (28 planches) et allaitement (22), étiquette « Phrase validée (CT-1.3, le seul parfum) ». **Tâche nouvelle** (309) : la phrase quand un autre ingrédient noté 1 accompagne le parfum (« je ne sais pas encore. à inscrire comme tâche à régler »), en 2.3.
- **Le calendrier du 03/12 a glissé** : la version de test n'est pas construite (prévue les 03-04/12). Les tests des 12-13/12 restent possibles si la version de test est validée d'ici au jeudi 10/12.
- **Ce soir (310) : finir la version de test**, étape par étape, chaque étape poussée : `propositions/2026-12-08-version-de-test/planning.md`. Ensuite, si possible avant les tests : CT-1 (2.4, 2.5, 2.6) et CT-2 (le bloc G du planning : fiches « Toilette des seins » et « Crevasses », que deux parcours du test ouvrent ; sources).
- **Version de test, étapes 2 et 3 faites** : construite (`docs/`, 180 planches) et vérifiée (0 erreur, iPhone et Android). Deux défauts corrigés : « Texte provisoire » restait visible sous « Aucun résultat » de la recherche (10 planches, corrigées dans les sources, à publier sur le canevas avec 307 et 308) ; l'ouverture coupait le haut de la révélation sur iPhone. Détail : journal, « 08/12, suite : la version de test ».
- **Étape 4 faite** : les dix parcours joués de bout en bout, captures dans `propositions/2026-12-08-version-de-test/parcours/`. Deux défauts corrigés : « Retour » depuis les conditions relançait l'ouverture (planche `E1-Ouverture-Arbre`, à publier avec 307 et 308) ; la bulle du petit rond revenait au retour de la fiche (version de test seulement).
- **Tes réponses du soir** (311 à 314) : Tally pour les commentaires (311 ; le formulaire est à créer par toi, son lien à m'envoyer) ; un parcours 11 « Les quatre niveaux » et le parcours 9 depuis l'alerte (312) ; « ce que ça change » (`CT-1.4`, 313) fait, dans ce test, sur les deux lignes (2.4 ci-dessous) ; les crochets visibles, sans avertissement (314 : la phrase qui les annonçait est retirée de la page d'accueil du test). **Fait ensuite** : les parcours 9 et 11 (312), joués avec les neuf autres, 0 incident ; vérification complète 0 erreur ; `formulaire.md` réécrit pour Tally. **Fait ensuite** : le formulaire Tally reçu (`https://tally.so/r/4a8E9o`) et relié (étapes 6 et 7) ; décision 315 (le dépôt reste public pendant les tests, privé après) ; décision 316 (la mention « ce que ça change » jamais sur l'ingrédient qui détermine le niveau, 17 planches). Version reconstruite et revérifiée : 0 erreur, onze parcours sans incident. **Puis** : GitHub Pages activé par toi (étape 8), `https://niinaa1299.github.io/Ficolia_animation/`, contrôlé en ligne (233 fichiers identiques à `docs/`, 0 erreur, onze parcours sans incident) ; ton formulaire lu : le champ caché `ecran` est juste. **À toi** : compléter la description du formulaire, où manque la phrase « Ne donnez aucune information sur votre santé ni sur celle d'un proche. » (`formulaire.md`, §4) ; puis l'essai sur ton téléphone, avec un commentaire d'essai (étape 9). **Publié le 08/12, version 153** (`1796765720-4931`, étape 10) : les 101 planches changées ce soir (307, 308, 313, les corrections des étapes 3 et 4). Avant : version 152, les 250 fichiers identiques au dépôt (empreintes), aucune retouche. Après : les 250 empreintes en ligne sont celles du dépôt ; moteur et `SKILL.md` inchangés (mêmes empreintes que le 03/12). **Publié ensuite, version 154** (`1796769212-9363`) : les 17 planches de la décision 316 ; avant, canevas en 153, inchangé, et les 17 planches en ligne identiques à leur version d'avant la 316 (aucune retouche) ; après, les 250 empreintes en ligne sont celles du dépôt. **La prochaine séance compare à la version 154.** **Puis** : ton essai sur iPhone 13 ; le plein écran (317 : la version de test s'ajoute à l'écran d'accueil du téléphone ; poussé en `39b7d74`, contrôlé en ligne) ; le mode économie d'énergie bloquait l'animation (318 : ajouté aux contrôles d'avant séance, plan §5). Canevas : abonnement aux commentaires ; à la version `1796771939-118e`, les 250 fichiers du projet sont toujours ceux du dépôt (seuls tes commentaires ont changé la version). **À toi** : deux choix sur tes commentaires du soir (le parfum sous le verdict du lait corps contredit sa liste d'ingrédients, option 1 recommandée ; « n'est pas prise / pris en compte », accord et portée) ; l'essai en plein écran (étape 9) ; le fil « Les données » (A à F). **Puis, nuit du 08 au 09/12, version 159** (`1796774528-0204`, commit `8d55947`) : tes commentaires envoyés à Claude, traités et répondus dans leurs fils (aucun résolu) : l'écran grisé derrière la bulle du « i » ; les bulles du « i » et de l'échelle replacées sur téléphone (version de test) ; la barre de navigation calée en bas de E2-Liste-Produit ; 12 px entre l'encadré « liste collée » et la carte du verdict (E2-Liste-Allaitement, E2-Liste-Verdict) ; « Sans connexion : la recherche porte… » dans l'encadré à « i » sur les dix copies de la recherche (mon erreur du 25/11) ; ta retouche de E2-Liste-Coller reprise (R3). Contrôles : 0 erreur, onze parcours sans incident, site en ligne redéployé ; après publication, les 250 empreintes en ligne sont celles du dépôt. **La prochaine séance compare à la version 159.** **À toi, dans les fils** : le parfum (d12449e8, mon choix 1) ; « n'est pas pris(e) en compte » (e762595a, mon choix 1, l'accord) ; griser les quatre autres bulles (14547e9e, mon choix : oui) ; les quatre encadrés restés en bleu ardoise (66d544cc, mon choix : l'encadré à « i ») ; puis l'essai en plein écran (étape 9) et le fil « Les données » (A à F). Détail : journal, section « 08-09/12, nuit ».

**Mise à jour du 03/12, suite** (décisions 301 à 306 ; ses mots : même journal, « 03/12, suite »)
- **Publié le 03/12, version 152** (`1796311159-2ab5`) : 23 fichiers (la planche nouvelle `E2-Recherche-HorsLigneCatalogue`, l'étiquette de l'encadré bleu sur les dix copies de la recherche, le réglage « Téléphone » sur les quatre copies de l'accueil, le lexique option 1, le second paragraphe des conditions sur les six planches juridiques, le plan, `canvas.json`). Avant : canevas en `1796255415-e2f0`, les 22 fichiers remplacés relus par leur empreinte, identiques au dépôt (aucune retouche). Après : les 23 empreintes en ligne sont celles envoyées, et les 212 planches en ligne sont identiques au dépôt. `SKILL.md` lu avant la publication ; moteur inchangé (empreintes ci-dessous).
- **Objectif fixé par elle** (306) : **le test hors cible au plus tard les 12 et 13/12**. Plan, calendrier et décisions qui bloquent : `propositions/2026-12-03-test-hors-cible/plan.md`. Essai de faisabilité de la version de test fait le 03/12 (brouillon) : les planches tournent hors du canevas et leurs liens se suivent.
- **Remis, à trancher par elle** : le tableau des mots (action 6 de l'audit, 305) : `propositions/2026-12-03-mots-courants/tableau-mots.md` ; le sens de son « ok » sur le parfum (amorces adoptées pour le test, ou phrase qu'elle écrit ?) ; « ce que ça change » (`CT-1.4`) hors du test, proposé ; les chemins du menu ; le feu vert pour construire la version de test et pour GitHub Pages ; les textes entre crochets laissés visibles, proposé.
- **Abandonné** : nommer sur le verdict l'ingrédient qui fixe le niveau (action 1 de l'audit, 304).

**Mise à jour du 03/12** (décisions 296 à 300 ; ses mots : journal `propositions/2026-11-02-voie-savon/journal-01-02-11.md`, section du 03/12)
- **R1 et R3** : canevas lisible ; version `1796254580-1f81` (au lieu de `1796238860-7348`, la 148) ; les 211 planches, `canvas.json` et les 37 ressources sont identiques au dépôt octet par octet (la liste donne désormais l'empreinte SHA-256 de chaque fichier) ; aucune retouche de la porteuse à rapatrier. La cause du changement de version n'est pas prouvée (le moteur n'avait pas été relevé le 02/12). Pendant la séance, la version est encore passée à `1796255415-e2f0` : liste relue, les 211 planches et `canvas.json` ont gardé leur empreinte, et les 37 ressources la leur (chaque nom de ressource est le début de son empreinte). **Empreintes du moteur à cette version** (SHA-256, 12 premiers caractères ; à comparer au prochain contrôle) : `index.html` `9861c6b412d6`, `artifact-type/app.js` `74fb6c762c6b`, `artifact-type/dc-runtime.js` `8d8b98c65d69`, `artifact-type/app.css` `96a29e7ce1dc`, `SKILL.md` `2338738a99b8`. Avant toute publication, la liste signale aussi un fichier `SKILL.md`, les instructions du type de canevas, à lire avant de changer quoi que ce soit.
- **Faits dans le dépôt, non publiés** : la recherche sans connexion dans le catalogue embarqué, sur une planche nouvelle à côté de l'écran actuel (296, `E2-Recherche-HorsLigneCatalogue`) ; le réglage « Téléphone » de l'accueil, qui mène « Accepter » à l'écran Android (299). Planche nouvelle : **publication sur son accord, après captures** (R6).
- **Tranché, à écrire** : le parfum, « voie 3 » (297, phrase à écrire par elle) ; le lexique, définitions des niveaux à remplacer (298, deux propositions remises, à choisir).
- **Dossier v4 à l'archive** (300) : la liste des écarts du 11/11 n'existe que par ses six titres. Le second paragraphe des conditions est identifié (le dossier envoyé le 11/11 porte une autre rédaction que les six planches juridiques, décision 269) : aligner ou garder, à son choix. Le panneau ouvert de l'écran É3.3 reste à identifier (sauvegarde du 16/11 de 39,6 Mo illisible par le connecteur ; elle seule peut l'ouvrir).
- **En réflexion chez elle** : « Les données » (3.6a) ; « Sources » dans « À propos et méthode ». **Réexpliquées le 03/12** : les actions 1 et 6 de l'audit du 18/10 (3.11).

**Mise à jour du 02/12** (décision 295) : R1 et R3 passés (canevas identique à la version 144, seul le moteur du canevas a changé). Les phrases validées de CT-1.2 v2 sont posées sous le verdict, d'après la table produit → chemin validée (52 planches). Note CT-1.3 remise (`propositions/2026-12-02-ct-1-3-parfum/note-ct-1-3.md`) : A, B ou la troisième voie, à trancher. Étape 8 : questions 2, 3 et 11 répondues. Reste en attente : la recherche sans connexion (encadré bleu, captures du 25/11). **Publié le 02/12, version 148** (`1796238860-7348`, 52 planches, relues en ligne et identiques octet par octet).

**Mise à jour du 25/11, suite** (décisions 290 à 294) : la phrase sous le badge reste (290) ; table produit → chemin proposée, à valider (`propositions/2026-11-25-phrases-par-chemin/table-produit-chemin.md`) ; « bébé » partout (291) ; recherche sans connexion refaite avec l'encadré bleu d'information, nouvelles captures, non publiée (292) ; écran caméra Android intégré (293) ; réponses aux questions de l'étape 8 appliquées : la France seulement dans « À propos et méthode » et dans les conditions, le panneau du parfum en attente de son texte « ce qui est en cause » (294). Restent à réexpliquer : les questions 2, 3 et 11 de l'étape 8, et le sujet de CT-1.3. **Publié le 25/11, version 144** (`1795615411-2bed`, 38 fichiers, relus en ligne et identiques octet par octet ; canevas encore à la version 143 juste avant) : « bébé », écran Android, la France, panneau du parfum. Non publiés : la recherche sans connexion (captures refaites) et les phrases par chemin (table à valider).

**Mise à jour du 25/11** (décisions 287 à 289 ; ses mots : journal `propositions/2026-11-02-voie-savon/journal-01-02-11.md`, section du 25/11)
- **Faits** : le retour « là d'où l'on vient », sur toutes les planches (288 ; mécanisme et limites au journal) ; « J'ai déjà utilisé ce produit » en deux sections, grossesse et allaitement, et son lien depuis le verdict allaitement réévalué (niveaux 3 et 4) ; le coffret et la coloration dans la recherche par nom (neuf copies du gabarit) ; le rappel d'un lot déplacé du verdict à l'écran du produit (289). **Publiés le 25/11, version 143** (`1795608899-458b`, 211 fichiers, relus en ligne et identiques octet par octet ; avant la publication, le canevas était encore à la version 142 publiée et vérifiée, sans retouche).
- **Construits, en attente de son accord** (captures montrées le 25/11) : la recherche sans connexion dans le catalogue embarqué ; l'écran d'information caméra Android (`O-71`, option A). Tout est dans `propositions/2026-11-25-hors-ligne-et-camera/` (LISEZ-MOI, script, planche, captures).
- **Étape 8** : la note d'inscription des décisions 218 à 288 (4.3, pour 218 à 288 seulement : `propositions/2026-11-25-etape-8/note-inscription-218-288.md`, sept questions au §9) et la confrontation de l'annexe A au v7.0 (4.2 : `propositions/2026-11-25-etape-8/annexe-A-contre-v7-0.md`, sept questions) sont rédigées, à valider par elle. Restent les décisions 1 à 217 pour 4.3.
- **Phrases sous le verdict** : `CT-1_2-phrases-sous-le-verdict_v2_20_11_2026.md.docx` (sur `main`) porte les 31 phrases qu'elle a validées le 20/11, chemin par chemin. Non lu par Claude avant le 25/11 : le récapitulatif du 25/11 parlait à tort des « huit décisions de `O-74` » comme ouvertes. Son §8.6 demande de remplacer, au prototype, « [Phrase du niveau N … — à rédiger par la porteuse (D-105)] » par les phrases par chemin : à faire sur son accord.

**Mise à jour du 21/11 : registre v7.0 (20/11), lu pour la conception** — synthèse : `propositions/2026-11-21-registre-v7-0/lecture-conception.md` (méthode, limites, état vérifié de chaque planche). Le v7.0 fait foi ; il est copié dans la branche de travail (`mamaCARE_Registre_Projet_20_11_26_v7-0 (1).md`, SHA-256 `12797ccd…`). Le canevas est identique au dépôt, octet par octet, le 21/11 (version `1795252244-8eeb`, mise à jour du moteur seulement). Ce que le v7.0 change pour le prototype, en bref :
- **Écarts à corriger** (`O-73`, liste remise le 11/11 et non reprise au registre) : le rappel d'un lot va sur l'écran du produit (`D-367`) — `E3-Produit-Rappel` n'en affiche aucun ; « la juriste » devient l'avocat (`D-364`, choix de l'avocat le 21-22/11) ; les références internes visibles (« Formes à éprouver (D-159) ») ; le second paragraphe des conditions et le panneau de l'écran « E3.3 » du dossier v4, à identifier avec la liste ou le dossier v4.
- **À prototyper** (« à faire », 21/11, décision 285) : l'interrupteur des compteurs (`D-438`), l'adresse rappelée sur « Message envoyé » (`O-96`), l'écran du coffret (`D-410`) — **construits le 21/11, publiés le 22/11 (version 136, « vas y »)**. Le volet de première alerte est bien prototypé (« erreur de ma part », décision 284).
- **Ficolia devient un nom de travail** (`D-366`) : ne plus investir dans ce qui dépend du nom avant son choix (299 occurrences visibles sur 82 planches ; logo et animation d'ouverture posés aux avocats, `T-636`).
- **Qui relit les textes ?** La relecture des textes n'est comprise dans aucune des deux offres d'avocat (`O-107`, JU-8).
- **Phrases sous le verdict** : `O-74` attend huit décisions, dont deux (7 et 8) absentes des six choix reposés ici le 10/11 (erreur de Claude Code) ; l'idée du 19/11 (supprimer la phrase sous le badge, l'explication ailleurs : trois pistes A, B, C décrites dans la conversation) est **en suspens** (porteuse, 21/11 : « on laisse de cote, je ne trancherai plus tard »).

**État à la fin de la séance**
- Le canevas de travail est en **version 108** (`1793861127-82dd`), publiée depuis le dépôt (commit `4fac683`, suivi `f7aae0a`). Avant chaque publication, les fichiers remplacés ont été relus en ligne et comparés octet par octet : aucune retouche de la porteuse n'a été écrasée. Les numéros de version montent aussi seuls quand le moteur du canevas est mis à jour (`app.js`, `index.html`) : ce n'est pas une retouche.
- **Retouche de la porteuse enregistrée** (05/11, en fin de séance, version `1793861359-fc86`) : sur la page « Ligne allaitement », les sept traces des 17 et 22/10 descendues sur une rangée à y = 3257, sous un titre « CADUC » (note `note-o3ukvt`, taille 40). Seul `canvas.json` change ; les 209 planches ont été comparées à la liste, toutes de même taille que dans le dépôt. Elle travaillait sur la page à ce moment : **la prochaine session refait R3 en entier** avant toute publication.
- **209 planches** au dépôt et dans `canvas.json`. Ajoutées les 04 et 05/11 : le gel douche du parcours principal (`E1-…-Gel`, `E2-…-Gel`, décision 266) ; « plusieurs versions connues » (`E3-Produit-AutreVersion`, 267) ; « J'ai déjà utilisé ce produit » (`E6-Fiche-DejaUtilise`, `E5-Verdict-Reevalue-N3`, 270) ; la liste d'ingrédients collée (`E2-Recherche-ListeA`, `E2-Recherche-ListeC`, `E2-Liste-…`, 271 et 272).
- Décisions numérotées jusqu'à **272** (§2 bis du complément de la note de reprise ; détail et mots de la porteuse dans `propositions/2026-11-02-voie-savon/journal-01-02-11.md`).
- **Registre v6.9** (02/11, `mamaCARE_Registre_Projet_02_11_26_v6-9.md`, copié de `main` dans la branche de travail le 04/11) : il fait foi. `D-354` (gel douche), `D-353` (présomption européenne, décision 269), `D-342` (268), `D-347` (267), `D-344` (271, 272) sont appliqués au prototype. `D-259` (« Contact rapproché non évalué ») reste en écart avec la case du canevas (« Dépôt du produit sur la peau de bébé », 264) : à trancher.
- **Tous les écrans nouveaux prévus sont modélisés.**
- La branche `claude/magical-mendel-cwpmji` est à jour sur GitHub. Une seule session à la fois (R5) : fermer l'ancienne avant d'ouvrir la nouvelle.

**Ce qui attend la porteuse**
- **Les phrases sous le verdict** (2.2, `CT-1.2`) : les six choix du §2 de `propositions/2026-11-04-phrases-sous-le-verdict/CT-1.2-preparation.md`, puis les phrases (`CT-1.1`, l'inventaire, est fait).
- **« Les données » du verdict à actualiser** : une formulation parmi A à F, préférence de Claude : D (3.6a ; fil `a5b20715`). **09/12** : ta remarque « ce cas ne se produira pas » ; proposé : garder le seul écran sans connexion, avec une phrase unique (voir 3.6a).
- ~~**`D-259`**~~ : **tranché le 10/11** (décision 280, « Dépôt du produit sur la peau de bébé — oui ») : la case du canevas reste telle quelle ; l'écart au registre (`D-259`, « Contact rapproché non évalué ») est à tracer à l'étape 8 (4.1).
- **Pour la juriste** (à réunir) : la date à côté du lien (abandonnée, rien à faire) ; la mention « plusieurs versions » (`O-67`) ; le texte de la présomption européenne (269) ; le signal poitrine dans les CGU (257) ; l'envoi du nom et de la marque d'une liste collée (272) ; « Nom indiqué » et le risque pour une marque nommée (`D-206`).
  - **10/12, revérifié** : la juriste est remplacée par l'avocat retenu (`D-364`). Ces points, hors la date abandonnée, sont dans le dossier v4, envoyé aux deux avocats le 11/11, sauf un : « plusieurs versions », question 2.10, phase 1 (`O-67`, fermé le 20/11, `D-468`) ; la présomption européenne, 1.16, phase 2 ; le signal poitrine dans les conditions, 1.7, phase 2 ; la liste collée, 2.12, phase 1 (b : « Nom indiqué » et le dénigrement, avec la 2.1 c ; c : la liste envoyée au serveur). **Absent du dossier : l'envoi du nom et de la marque** (272). **`D-206` était une fausse référence** (niveaux de NB_nourrisson) : le risque d'une marque nommée est la question 2.12 b, au registre `C-154` et l'additif A1 (`D-326`).
- Les autres questions encore ouvertes : 3.11 (le plan de l'audit), 3.23.

**Ce que la prochaine session fait d'abord** (liste du 10/11, dépassée : suivre le bloc le plus récent en tête de cette section, qui dit aussi à quelle version du canevas comparer)
1. R1 et R3 : l'accès au canevas, puis les retouches faites sur la page (comparer à la dernière version publiée le 10/11, voir le journal ; 208 planches au canevas et au dépôt).
   - **10/11** : la porteuse a supprimé `E4-Signalement-Detail` sur la page (la planche et son entrée de `canvas.json`, rien d'autre ; constaté au contrôle R3, version `1794268580-458a`). Enregistré dans le dépôt ; le plan régénéré (209 écrans) ne mène plus à elle. **Supprimée par la porteuse sur la page le 10/11 (version `1794315046-1ccd`), enregistrée au dépôt ; plus aucune planche marquée « À SUPPRIMER » dans le plan (208 écrans, 19 rubriques).** Elle était : `E3-SansVerdict-Source`, page « Étape 3 », colonne de droite, juste au-dessus de « Mise à jour obligatoire » (x 2820, y 4820). Son titre sur la page était « Scan en attente », le même que la planche vivante ; renommé le 10/11 à sa demande (fil `0dd57caa`, « oui ») : « À SUPPRIMER · doublon de « Scan en attente » ».
2. Lire les fils du canevas de travail (outil `ArtifactComments`, `action: read`) ; répondre à ceux que la porteuse a envoyés à Claude, sans les résoudre.
3. **Prise en main au premier lancement** reliée et publiée le 09/11, version 122 (décision 277, « j'ai pas le tuto en première utilisation ») : « Autoriser » mène à la bulle du scanner, puis les bulles du « i » et de l'échelle aux deux premiers verdicts depuis `E1-Produit`. Le même jour : bulles Historique et Menu au premier toucher des onglets (279) ; « Ce n'est pas ce produit » affiche et rouvre le bon produit (278).
4. **Relier tous les écrans** (3.21a) : fait et **publié le 07/11, version 119** (`1794041171-965e`, décisions 273 à 276 : le plan `E0-Plan`, la copie `E4-Signalement-Allaitement`, le retour exact du signalement et de « Ce n'est pas ce produit »). Le canevas est en version 123 depuis le 09/11 : la prochaine séance compare à celle-là. Ensuite : le test de navigation de la porteuse ; puis les phrases sous le verdict (`CT-1.2`) ; puis la version de test (2.8), à ne pas construire avant son signal.
4. Ce qui ne dépend que de Claude : le relevé des écarts au registre avec les décisions 218 à 283, contre le registre **v7.0** (4.1 ; le v6.9 ne fait plus foi depuis le 20/11), et la confrontation de l'annexe A (4.2).

**Méthode tenue pendant la séance** (à garder) : pistes décrites d'abord, rien construit avant le choix ; une planche nouvelle se montre en captures avant publication ; une retouche d'un gabarit partagé est portée à toutes ses copies, et l'état par défaut de chaque copie est vérifié au pixel près (les planches animées, sur plusieurs rendus : le rendu est parfois instable) ; une variante écartée n'est pas supprimée, elle est rangée dans `propositions/`.

**Où trouver ce qui sert**
- **Le registre v7.1** (25/11) fait foi : déposé sur `main` le 10/12 (commit `a46a416`), copié dans la branche de travail le même jour (`mamaCARE_Registre_Projet_25_11_26_v7-1.md`, SHA-256 `aee6e3cb…`). Son fichier compagnon, qui garde le texte entier des entrées refermées réduites (`D-385`, `D-533`), est à l'archive du projet, pas au dépôt. Les versions antérieures restent au dépôt (la v6.8 sur `main` seulement : `git show "origin/main:mamaCARE_Registre_Projet_29_10_26_v6-8.md"`).
- **Le planning** : page « Planning Ficolia », https://claude.ai/artifact/6LnGHNHjsMJELgzBKjCojR. Le plan est dans son fichier `plan.json` (outil « Artifact », `action: read`, `path: plan.json`). Les coches sont dans sa base (outil `ArtifactData`, `action: list`, `collection: coches`), à lire seulement : seule la porteuse coche (`D-309`).
- **Les commentaires de l'ancien canevas** : l'inventaire du 02/11, `propositions/2026-11-02-commentaires-ancien-canevas/fils-ancien-canevas.md`.
- **Les outils** : `outils/rendre.mjs` (rendu) ; `outils/rendre-reglage.mjs` (rendu avec un réglage imposé, et les liens présents à l'écran) ; `outils/verifier-liens.py` (audit des liens et des boutons, pour le contrôle final) ; `outils/preparer-publication.py`.

## Sur quoi elle s'appuie

- **Le registre** : les tableaux ont été écrits sur la v6.8 (02/11), puis tenus à jour séance par séance ; la v7.1 (25/11) fait foi depuis le 10/12.
- **Le planning**, page « Planning Ficolia » : plan à l'état du 27/11, 11 h 45 (version `1795776571-316f`) ; ses coches relues le 10/12 (187 sous-tâches cochées).
- **La note de reprise du 31/10** (§5, et §2 bis pour les décisions 218 à 250) et les journaux des 22 et 29/10, puis des 01 et 02/11.
- **L'inventaire des commentaires de l'ancien canevas** (02/11).
- **L'état du dépôt et du canevas de travail** au 02/11 au soir.

## Comment la lire

- **Les numéros entre parenthèses** (`PR-2.1`, `CT-1.3`…) sont ceux des sous-tâches du planning. C'est là que tu coches : le planning fait foi pour les coches (`D-309`), et Claude ne coche rien.
- **« Nouveau »** marque une tâche absente du planning, à y ajouter (message prêt au §7).
- **Les durées** sont les estimations du planning (Claude, 31/10). « ? » veut dire non estimé.
- **Les dates** sont celles du scénario central du planning. La semaine 0 commence le lundi 26/10/2026.
- **« toi »** désigne la porteuse.

## L'ordre en une phrase

Régler tout de suite les quelques points qui bloquent ou qui pressent (§1). Puis suivre le chemin du **test hors cible** (§2) : c'est le premier test, et il n'attend ni l'avocat ni la fin du prototype. En parallèle, **clore le prototype** (§3) et préparer **l'étape 8** (§4). Les **tests avec la cible** (§5) viennent après la note de phase 1 de l'avocat retenu, versée au registre (`JU-1`, `JU-2`), et la clôture.

---

## 1. Tout de suite (cette semaine)

| N° | Tâche | Qui | Durée | Dépend de | État |
| --- | --- | --- | --- | --- | --- |
| 1.1 | **Données d'un tiers dans le dépôt public** : réglé le 02/11. La porteuse a eu l'autorisation (« on s'en fiche. j'ai eu l'autorisation. ») ; rien à retirer. | toi | — | — | **réglé** |
| 1.2 | **Mettre le planning à jour.** Le canevas de référence de PR-1 est maintenant le canevas de travail (depuis le 01/11). La question « Canevas refusé à Claude » est réglée. Coches proposées au §7. | toi (Claude prépare le message, §7) | 0,25 h | — | **fait le 02/11** (« c'est fait ») |
| 1.3 | **Fermer les fils réglés de l'ancien canevas** (`PR-1.2`). Inventaire : `propositions/2026-11-02-commentaires-ancien-canevas/fils-ancien-canevas.md`. 26 fils ouverts non envoyés à Claude : c'est toi qui les fermes, sur la page. 4 fils envoyés à Claude : `6c55f949` (réglé le 01/11) et `778d3ee5` (réglé le 02/11, tenue de 2 s), Claude y répond puis les ferme si tu le demandes ; `2c39b9fd` (police 29LT Riwaya) : capture ou abandon ; `3355a2cf` (question de la personne extérieure du 17/10) : y répondre ou non. | toi, Claude | 4 h | 1.1 pour `3355a2cf` | **réglé le 02/11** : « c'est bon ne plus tenir compte de l'ancien canevas même si des fils y restent ouverts » |
| 1.4 | **Supprimer les trois planches marquées « À SUPPRIMER »** : `E3-Scan-Avant`, `E6-APropos`, `E6-BonnesPratiques`. Tu les supprimes sur la page, ou tu me le dis (R6). | toi | 0,1 h | — | **fait le 02/11** par toi sur la page ; rapatrié dans le dépôt (R3) |
| 1.5 | **Tenue du slogan sur les trois autres planches** au même réglage (`E1-Ouverture-Arbre-Reduit`, `E1-Accueil-Bienvenue`, `E1-Accueil-Conditions`) : 2 s aussi ? Question posée dans le fil du 02/11. | toi | — | — | **fait le 02/11** : « oui passe les à 2s » |
| 1.6 | **Numéroter les décisions des 01 et 02/11** (218 et suivantes) dans la note de reprise, d'après le journal. L'étape 8 en a besoin (§4). | Claude, sur ton accord | 0,5 h | — | **fait le 02/11** (accord : « oui d'accord ») : décisions 218 à 250, au §2 bis du complément de la note de reprise |

---

## 2. Le chemin vers le premier test : le test hors cible (`PR-2`)

**Ce qu'est ce test** (protocole du 20/10, « Premier tour de test hors cible ») : cinq personnes **hors** de la population cible, aucune donnée de santé, des tâches et des critères fixés d'avance. Il ne mesure que la compréhension, pas l'usage par des femmes enceintes ou qui allaitent. Il éprouve les phrases sous le verdict (`CT-1`) et le lien vers la fiche « Toilette des seins ». Il n'attend pas l'avocat : `T-464`, le cadre juridique des tests, vise les testeuses de la cible et attend la note de phase 1 de l'avocat retenu (question 7.29 du dossier v4, « Le cadre des tests »). Estimation du 20/10 : 10 à 26 h en tout.

**Ce dont il dépend dans le planning** : `CT-1` (les phrases) et `PR-1` (le canevas, dont les fils de commentaires, tâche 1.3).

### 2.1 Les phrases sous le verdict (`CT-1`), du 09/11 au 07/12

| N° | Tâche | Qui | Durée | Dépend de | État |
| --- | --- | --- | --- | --- | --- |
| 2.1 | Inventaire des causes par niveau et par ligne, avec les chemins du moteur (`CT-1.1`) | Claude | 1 h | — | **fait le 04/11** : `propositions/2026-11-04-phrases-sous-le-verdict/CT-1.1-inventaire-des-causes.md` (registre v6.9 ; chemins reconstitués du registre, le moteur n'étant pas au dépôt) ; trois trous en allaitement (les chemins du calcul), cinq candidates fausses sur une partie de leur chemin, une règle d'ordre manquante |
| 2.2 | Écrire les phrases par cause, pour les deux lignes, en une passe, à partir des séries candidates du 24 au 27/10 (`CT-1.2` ; `D-302`, `T-604`, `T-609`) | toi | 4 h | 2.1 | **matière prête le 04/11** : `propositions/2026-11-04-phrases-sous-le-verdict/CT-1.2-preparation.md` (six choix à faire d'abord, puis une proposition par cause) ; **10/11** : la v2 de l'inventaire (`CT-1.1-inventaire-des-causes_v2_05_11_2026.md`, 05/11, faite dans une autre conversation, remise par la porteuse) est au dépôt ; elle dit que la v1 de CT-1.2 hérite de ses erreurs (§7) : les six choix sont reposés d'après elle, dans la conversation du 10/11 ; deux points qu'elle dit non vérifiés le sont dans le dépôt : la décision 264 existe (« bébé » sans article pour les cases, 04/11) et la règle de « textes, §1 » est au §1 de `design/textes.md` du brief du 09/10 ; **à toi** ; **fait le 20/11** : 31 phrases validées, chemin par chemin (`CT-1_2-phrases-sous-le-verdict_v2_20_11_2026.md.docx`, sur `main`) |
| 2.3 | Vérifier la phrase du niveau 2 sur le chemin du seul parfum (`CT-1.3`) | Claude, puis toi | 0,5 h | 2.2 | **note remise le 02/12** (`propositions/2026-12-02-ct-1-3-parfum/note-ct-1-3.md`) ; **tranché le 03/12** : « voie 3 » (décision 297), une phrase propre au parfum, sur un chemin « le seul parfum », **à écrire par toi** (amorces de Claude dans la conversation du 03/12), puis au toxicologue ; restent la règle quand un autre ingrédient noté 1 est présent, et le motif du registre (`D-306`, `D-307`) à réviser ; **03/12, suite** : « ok. les trois points à trancher, rappelle les moi » ; le sens de « ok » est à confirmer (amorces adoptées pour le test ?) ; pour le test, seule la phrase bloque, les trois points peuvent attendre ; **08/12** : amorces adoptées (« oui », décision 308), posées sur le lait corps niveau 2, grossesse et allaitement ; **reste à régler** (décision 309, « à inscrire comme tâche à régler ») : la phrase quand un autre ingrédient noté 1 accompagne le parfum ; restent aussi le motif du registre (`D-306`, `D-307`) et l'envoi au toxicologue |
| 2.4 | Spécifier la mention « ce que ça change » (`CT-1.4`, `T-528`) | Claude | 1 h | 2.2 | **fait le 08/12** (décision 313) : `propositions/2026-12-08-ct-1-4-ce-que-ca-change/specification.md` ; fin de phrase « … car ce produit se rince. » (12 planches grossesse) ; mention étendue à la ligne allaitement (5 planches) ; dans le test hors cible, avec une tâche (plan du 03/12, §5). Restent : trois questions (l'ingrédient qui détermine le niveau, le parfum, la voie de la tétée), le toxicologue, le registre (`D-112` A2) |
| 2.5 | Relire l'ensemble et le figer pour le test (`CT-1.5`) | toi | 2 h | 2.3, 2.4 | **fait le 09/12** (décisions 319 à 322) : `propositions/2026-12-09-ct-1-5-phrases-figees/phrases-figees.md` ; ~~reste la phrase du niveau 1 du volet « i », à réécrire (« sens pas clair »)~~ retirée le 09/12 (329) ; relu avec toute la version de test (336, 337) ; **`CT-1.5` coché par toi le 10/12** |
| 2.5a | **Nouveau. Reformuler les mentions de la ligne allaitement et leurs explications** (« ne sont toujours pas clair pour un user tiers », fils `111f9ffa` et `8b340b1d`, 02/11). **Tranché le 02/11** : pas de phrases entières (décision 241) ; explications 1 et 2 retenues (décision 242). **Tranché le 04/11** : la présentation des cases, d'abord une seule étiquette tout en gras (décision 261, fil `1c156675`), puis, le même jour, la forme « sujet · état » de la piste A avec tes mots, l'état en gras à la même taille que le sujet (décision 262, fil `111f9ffa`) ; l'explication 6, le parfum, dans ta forme (décision 260). Posé sur les 13 planches vivantes du verdict allaitement le 04/11. **04/11, 15:00** (décision 263, fil `8b340b1d`) : les six explications des volets sont posées (1, 4, 5 et 6 les tiennes ou validées ; 2 et 3 reformulées, « Proposition ») ; validées à 15:31, la 6 en version neutre (décision 265) ; cases et titres des volets alignés (« Application du produit sur le mamelon »). **Reste** : la source de l'explication 6 (`D-261`), à voir avec la toxicologue. Textes « Proposition », provisoires jusqu'à `T-604`, à relire par la toxicologue. Les listes d'ingrédients n'affichent plus ces textes depuis le 30/10 : rien à y reporter. | toi, puis Claude ; toxicologue | ? | — | **fait le 04/11** (décisions 262 à 265) ; source de l'explication 6 à la toxicologue |
| 2.6 | **Nouveau.** Reporter les phrases figées dans les planches de verdict, grossesse et allaitement, et leurs copies (règle R2) | Claude | ? | 2.5 | **fait le 02/12 pour les phrases validées le 20/11** (décision 295, 52 planches, version 148), avant leur figement : à reprendre pour ce que 2.3 et 2.5 changeront (la phrase du parfum ; le lexique, décision 298) ; **fait le 09/12** pour 2.5 (319 à 321, 55 planches, version 165) ; ~~reste la phrase du niveau 1 du volet « i »~~ retirée (329, 53 planches, version 170) ; `CT-1.7` coché par toi le 08/12 |

### 2.2 Ce que le prototype doit offrir pour le test

| N° | Tâche | Qui | Durée | Dépend de | État |
| --- | --- | --- | --- | --- | --- |
| 2.7 | Valider le lien vers la fiche « Toilette des seins » (`PR-1.7`). Il est publié depuis le 02/11, sur le verdict du gel douche et dans « Bonnes pratiques ». Coche-le si ton « ok » du 02/11 valait validation. | toi | 0,5 h | — | **validé le 02/11, à éprouver au test** : « oui vaut validation à éprouver lors de tests » ; `PR-1.7` coché le 02/11 ; le test hors cible le met à l'épreuve (2.10 : une tâche sur ce lien) |
| 2.8 | **Nouveau. La version de test.** Forme choisie le 02/11 (décision 245) : **un fichier HTML hors de claude.ai** (« je veux un fichier hmtl avec la possibilité de mettre des commentaires sans que l'user passe par claude.ai »), qui ouvre le prototype comme une application téléchargée, en navigation libre, avec **un menu des chemins critiques visible des testeurs** ; **les commentaires reçus par un formulaire Google** ; **diffusion par un lien en ligne** (GitHub Pages proposé, à activer par toi dans les réglages du dépôt). **Construction reportée** : « non lance pas maintenant on a pas fini de peaufinner le prototype ». À fournir le moment venu : la liste des chemins (dix chemins provisoires dans `propositions/2026-11-02-version-de-test/proposition.md`), le formulaire (Claude donne les questions, tu le crées, tu envoies son lien prérempli). Notes techniques pour la construction : journal des 01 et 02/11. Captures avant toute diffusion (R6). Limite : les commentaires passent par Google, à dire aux testeurs. | toi, puis Claude | ? | 2.6 (les phrases) ; fin des retouches | **traité le 02/11** (« c'était 2.8 ») : forme choisie ; construction en attente de ton signal ; **03/12** : essai de faisabilité réussi (cinq planches servies comme pages web, liens suivis, aucune erreur) ; construction proposée dans `docs/`, à son feu vert (plan du 03/12, §2 et §4) ; **construite le 08/12** (`docs/`, 180 planches, en ligne sur https://niinaa1299.github.io/Ficolia_animation/ ; commentaires par Tally, 311), `PR-2.7` coché le 09/12 ; relue en entier le 09/12 et corrigée (336, 337) ; **validée le 10/12** (`PR-2.8` coché par toi) |

### 2.3 Le test lui-même, du 16/11 au 18/01

| N° | Tâche | Qui | Durée | Dépend de | État |
| --- | --- | --- | --- | --- | --- |
| 2.9 | Recruter cinq personnes hors cible (`PR-2.2`) | toi | 1 h | — | **fait le 02/11** : 2 hommes, 3 femmes |
| 2.10 | Préparer les tâches et les critères, selon le protocole du 20/10, dont une tâche sur le lien de la troisième voie du savon (`PR-2.1`) ; ce lien est celui de la fiche « Toilette des seins », validé le 02/11 sous réserve du test (2.7) | Claude | 1 h | 2.5 | **fait le 09/12** : `propositions/2026-12-03-test-hors-cible/guide-de-seance.md`, validé le même jour (326) |
| 2.11 | Valider la préparation (`PR-2.3`) | toi | 2 h | 2.8, 2.10 | **guide validé le 09/12** (326, « ok »), `PR-2.3` coché le 09/12 ; ~~la version de test se revoit à la relecture finale, avant les séances~~ relue le 09/12, corrigée (336, 337), validée le 10/12 (`PR-2.8`) |
| 2.12 | Passer les cinq tests (`PR-2.4`) | toi | 5 h | 2.9, 2.11 | ~~samedi 12 et dimanche 13/12~~ **pas faites à ces dates** (toi, 14/12 : « Pas encore faites ») ; **faites avant le 21/12** (toi, 21/12, conversation de JU-7.7) ; page de test à dépublier (JU-7.8, décision 1, 22/12 ; encore en ligne le 23/12) ; contrôle « économie d'énergie » avant chaque séance (318) ; guide : `propositions/2026-12-03-test-hors-cible/guide-de-seance.md` |
| 2.13 | Analyser les résultats (`PR-2.5`) | Claude | 1 h | 2.12 | **commencé le 28/12** : commentaires analysés (`propositions/2026-12-28-pr-2-5-analyse-tests/analyse.md`) ; **clos le 02/01/2027 sans les cinq grilles de séance** (« passe outre ») |
| 2.14 | Lire l'analyse ; corriger les phrases et les repères (`PR-2.6`), puis les reporter dans les planches (Claude) | toi, Claude | 3 h + ? | 2.13 | **points 1, 2, 3, 5, 6 et 7 appliqués** (28/12 au 01/01) ; le 4, l'accroche, à la séance des textes (février ou mars) |

---

## 3. Clore le prototype (`PR-3`, hors étape 8)

### 3.1 Les décisions qui t'attendent

Elles débloquent des modifications de planches. Pour chacune, tu peux répondre en un mot.

| N° | Question | D'où elle vient | État |
| --- | --- | --- | --- |
| 3.1 | « Icône verdict allaitement » (31/10) : qu'est-ce qui doit changer ? | note du 31/10, §5.2 | **traité** (« rien oublié ça a été traité », 02/11) |
| 3.2 | L'encadré « réévalué » : combien de temps ? Trois possibilités proposées le 02/11 (fil `19560b13`) : (1) à la première ouverture seulement, recommandée ; (2) jusqu'à ce qu'on le ferme ; (3) un nombre de jours, déconseillé. | fil `907c529c` ; décision 200 ; `D-282` | **tranché le 02/11** : possibilité 1 (« on garde la 1 », fil `19560b13`) |
| 3.3 | La phrase de la bulle de l'échelle : trois propositions, au réglage de `E1-Aide-Echelle` | fil `8192aeeb` | **fait le 02/11** : « inclure le fait que l'échelle se lit de gauche à droite » ; phrase par défaut sur `E1-Aide-Echelle` et `E1-Aide-Info` : « Ce repère se lit de gauche à droite : quatre niveaux, de « sans signal identifié » à « incompatible ». » (Proposition) |
| 3.4 | La taille de l'arc (76 × 40 px) : assez grande ? Plus grand, il faut accepter que le nom du produit passe à la ligne, ou déplacer l'arc | fils `92b44169`, `d9867524` | **tranché le 02/11** : « laisse comme ça » (76 × 40 px) |
| 3.5 | Décisions 206 à 209 : ton « ok, go etape 7 » valait-il accord ? | note du 31/10, §5.2 | **confirmé le 02/11** (« oui ») |
| 3.6 | Ta retouche de `E2-Recherche-Aucun` (29/10) : la garder ? la reporter sur les quatre autres copies ? Le filigrane est tranché le 02/11 au soir : le symbole de Ficolia, au milieu de l'espace blanc (« non juste le logo simple », version 39, commit `eac7321`) ; reste son report sur les quatre autres copies. | journal du 29/10, §18 ; fil `99641baa` | **fait le 02/11** : report sur les quatre copies (« a ») |
| 3.6a | Le verdict « à actualiser » : « Les données de ce verdict… » est flou. Formulations A et B (02/11), puis, après ton idée InciBeauty, C à F (fil `a5b20715`). L'idée InciBeauty (drapeau orange, appareil photo, reprendre la liste en photo) répond à une liste changée, pas à un verdict trop vieux sur le téléphone, et touche quatre règles (orange = niveau 3, `D-115` D2 ; alerte, `T-512` ; placement B, `D-66`, `T-192` ; appel à l'action, `T-117`). Préférence de Claude : D, « Une mise à jour est nécessaire pour afficher un verdict pour ce produit. », sans promesse d'affichage, avec une ligne « sans connexion » qui ne promet pas de mise à jour automatique. 9 planches, et la ligne « Pas de connexion » sur 6. **09/12** : ta remarque « je trouve que ce cas ne se produira pas en réalité : la connexion internet mettra directement à jour les données ». Juste avec une connexion qui marche (`D-92`, `T-511` : blocage « après échec de synchronisation ») ; le cas reste possible sans réseau, avec un réseau trop faible ou Ficolia en pause, une fois le seuil long dépassé. Proposé : 1. garder l'écran sans connexion seul (variante « avec connexion » retirée du plan et du simulateur, gardée sur le canevas) ; 2. garder les deux ; 3. retirer l'état (contraire à `D-92`, `T-511`). Avec 1, la phrase (Proposition) : « Ce verdict n'a pas été mis à jour depuis trop longtemps pour être affiché. La mise à jour demande une connexion. » Mon choix : 1. | fil `a5b20715` ; `D-91`, `D-92`, `T-511`, `T-242` | **tranché le 09/12** : ta phrase, sur 8 planches (319) ; 1 retenu : la variante « avec connexion » retirée du plan et du simulateur, planches gardées (324) ; `PR-3.12` coché par toi le 10/12 |
| 3.6b | **Nouveau.** La recherche sans connexion (5 copies du gabarit) : la barre de recherche reste, les messages en bas (décision 246). | fil `99641baa` | **tranché le 02 et le 03/11** (décisions 251 et 252) : champ actif, un seul message de connexion (« Pas de connexion. Réessayez quand le téléphone sera de nouveau connecté. », Proposition ; l'autre formulation reste au réglage) ; « on garde actif avec une planche dédiée + animation pas de connexion // en image fixe à décider plus tard » : planche `E2-Recherche-HorsLigne` (« Rechercher · sans connexion », étape 2, troisième rangée) et l'animation « pas de connexion » du récit sur les 6 planches de recherche. 03/11 : « Version grise du filigrane avec la queue tombante c'est mieux » (décision 253) : par défaut, la version grise en image fixe (la queue retombe) ; l'animation reste au réglage. Le retrait du paragraphe de la décision 201 est confirmé le 03/11 (« on laisse ») ; il reste au réglage « Sans connexion : messages affichés », pour mémoire |
| 3.6c | **Nouveau.** « Rechercher · aucun résultat » : l'étiquette « Texte provisoire », seule en haut depuis ta retouche, vaut pour quel texte ? | fil `99641baa` | **sans objet** (« on s'en fout en haut en bas rien ne change », 02/11) |
| 3.6d | **Nouveau.** En texte très grand (200 %), la bulle de l'échelle (`E1-Aide-Echelle`, `E1-Aide-Info`) ne grandit pas et couvre l'arc et le nom du produit. Défaut antérieur au 02/11, relevé en vérifiant 3.3 (`T-220`, `T-559`). | captures du 02/11 | **au contrôle final** (« contrôle final », 02/11) : ajouté à 3.25 |
| 3.7 | Fil `0bf17029` de l'**ancien** canevas (`EA-Verdict-Lait-Sous`, 24/10) : « la phrase est mal formulée », sans dire laquelle. | inventaire du 02/11 | **sans objet** : tu ne vois pas de quel écran il s'agit (02/11), l'ancien canevas n'est plus suivi (décision 248), et les textes de la ligne allaitement sont reformulés de toute façon (2.5a) |
| 3.8 | Panneau « source » du verdict (« pas intuitif, pas joli », fil `b89f1c0b`) : veux-tu des idées de disposition ? Claude les décrit d'abord, sans rien construire. | inventaire du 02/11 | **tranché le 04/11** (décision 260) : « ma forme dans le volet fait foi ». Le volet d'une case dit l'explication dans ta forme, nomme sa source par un lien, sans date ; le lien ouvre le panneau « source », qui garde sa présentation actuelle (quatre champs, la date y reste : « non on reste sur mon ancienne decision », `D-52`, `D-270`). L'idée 1, la phrase rédigée, reste jouable au réglage de `EA-Verdict-Gel-Source`, pour mémoire |
| 3.9 | Le signal poitrine : `D-273` contre le cap de l'accueil (§2) | journal du 22/10 | **tranché le 04/11** (décision 257, « ok » à la piste B, revue le même jour : « non pas ici, seulement en méthode », puis « non aussi en CGU ») : rien à l'accueil ; le signal poitrine est sur le verdict (case du mamelon et de l'aréole), dans la fiche méthode et dans les conditions d'utilisation (« Sur le mamelon et l'aréole », Proposition, à relire par la juriste, aujourd'hui l'avocat retenu, `D-364` : question 1.7 du dossier v4, phase 2 ; dans le gabarit des six pages juridiques) ; la section de la fiche « Crevasses » est retirée. Écart à `D-273` à tracer (`T-605`) |
| 3.10 | La police du logo : nom, source, licence (`T-558`, `T-636`) | fil `2c39b9fd` ; ta réponse du 02/11 (fil `0940e8c9`) | **répondu le 02/11** : 29LT Riwaya Informal, sous licence ; gardée pour le prototype ; une police gratuite à trouver pour le lancement (§6) |
| 3.11 | **Le plan de l'audit du 18/10.** À trier : ses huit actions P1 « avant les tests ». (1) nommer sur le verdict ce qui détermine le niveau ; (2) les textes des niveaux 2 à 4 (toxicologue, juriste) ; (3) le moment « je l'ai déjà utilisé » ; (4) un écran « Réaction » ; (5) « À propos » et « Méthode » ; (6) le langage courant ; (7) supprimer les impasses de l'étape 3 ; (8) la version de test (tâche 2.8). Certaines ont avancé depuis (par exemple la fusion d'« À propos » et de « Méthode », décisions 206 et 207), mais leur état n'a pas été vérifié une à une. | note du 21/10, plan de l'audit | **état vérifié le 10/11 sur les sources** (la porteuse a demandé « lesquelles ? ») : (1) ouverte : rien sur les verdicts ne nomme l'ingrédient déterminant ; la variante « Idée 4 » des ingrédients le fait dans la liste, hors parcours ; lié aux phrases sous le verdict (2.2) ; (2) ouverte : relectures de la toxicologue (premier envoi le 23/11) et de la juriste ; (3) faite (décisions 258, 270 ; textes à écrire avec la toxicologue et la juriste) ; (4) faite (259) ; (5) en partie : « À propos » et « Méthode » sont fusionnées (206, 207) ; **10/11** (« ajoute », décision 281) : intertitres « Qui évalue » (texte à rédiger : rien sur la manière dont les verdicts sont établis, `textes.md` §1) et « Indépendance et financement » (phrase d'après `D-19`, Proposition, juriste ; qui finance, à rédiger) ; l'engagement sur les données y est remonté (283) ; « sources » (aussi dans l'audit) : proposé en capture le 10/11, à publier sur son « oui » ; (6) ouverte : « innocuité », « INCI », « données nuancées, sans position formelle », « grossesse physiologique » (accueil), « Signalé » sont toujours écrits sur les planches ; **03/12** : (1) abandonnée (« idée abandonnée », décision 304) ; (6) tableau des mots remis (`propositions/2026-12-03-mots-courants/tableau-mots.md`), à trancher ; **08/12** : (6) **faite dans le dépôt** (décision 307 : « innocuité », « INCI », l'entrée « Signalé », « est signalé » remplacés sur 73 planches ; « grossesse physiologique » gardé) ; (7) **faite** (porteuse, 10/11 : « oui c'est bon », décision 282) ; (8) forme choisie (245), construction à ton signal (2.8). À trier : pour 5, les textes à rédiger et les sources ; pour 6, les mots à observer pendant le test (tableau, §3). |

### 3.2 Valider les étapes 5 à 7

| N° | Tâche | Qui | Durée | Dépend de | État |
| --- | --- | --- | --- | --- | --- |
| 3.12 | Préparer chaque étape et tenir la note de reprise (`PR-3.4`) | Claude | 3 h | — | **`PR-3.4` coché par toi le 06/11** ; la tenue continue à chaque séance (journal, ce fichier) |
| 3.13 | Valider l'étape 5 : historique, réévaluation, réglages, échelle (`PR-3.1`) | toi | 4 h | 3.12 | **fait le 02/11** (« ok fait ») ; coché le 03/11 |
| 3.14 | Valider l'étape 6 : menu, pages, fiches, « Nous écrire » (`PR-3.2`) | toi | 4 h | 3.12 | **fait le 02/11** (« ok fait ») ; coché le 03/11 |
| 3.15 | Valider l'étape 7 : l'écran de refus des flacons d'huile essentielle pure, construit le 30/10 (`E7-NonEvalue`, décision 211) (`PR-3.3`) | toi | 1 h | — | **fait le 02/11** (« ok fait ») ; coché le 03/11 |
| 3.16 | L'échelle (`PR-3.5`) : tranchée le 30/10, l'arc sans aiguille (décision 213), sous réserve de sa taille (3.4). Coche proposée. | toi | — | 3.4 | **fait le 02/11** (« ok fait ») ; `PR-3.5` coché le 30/10 |

### 3.3 Ce qui reste à modéliser

| N° | Tâche | Qui | Durée | Dépend de | État |
| --- | --- | --- | --- | --- | --- |
| 3.17 | Le produit déjà utilisé qui passe au niveau 3 ou 4 : premier verdict de niveau 3 ou 4, ou réévaluation d'un produit de l'historique (`T-404` ; audit, action 3) | toi, puis Claude ; toxicologue et avocat retenu pour les textes (question 5.1 du dossier v4, phase 2) | ? | 3.11 | **tranché le 04/11** (décision 258, « A et C ») : le volet de première alerte reste tel quel (A) ; un lien « J'ai déjà utilisé ce produit » vers une page des bonnes pratiques (C), page à écrire avec la toxicologue et la juriste. **C modélisé le 04/11** (décision 270, « C + B. ») : la page `E6-Fiche-DejaUtilise` dans les bonnes pratiques, proposée par l'encadré « réévalué » aux niveaux 3 et 4 (`E5-Verdict-Reevalue-N3`) ; textes à écrire avec la toxicologue et la juriste ; **B et C validés** (« je valide b et c ») et publiés ; le lien depuis le volet de première alerte n'est pas retenu (planche de comparaison rangée dans `propositions/2026-11-04-deja-utilise/`) |
| 3.18 | Les ajouts du 30/10 (`PR-3.11`) : la limite déterminante au panneau de détail et la version des règles sur la fiche méthode (`PI4-D4`) ; la liste fournie par l'utilisatrice (`PI4-D6`) ; le choix entre les variantes d'un même code (`PI4-D7`). Le fichier de travail du 30/10 qui les définit n'est pas dans le dépôt : seules les définitions du planning sont connues. | Claude, toi | 3,5 h | les définitions | **reporté le 04/11** : « pas maintenant on termine de peaufiner les écrans existants puis on passera aux nouveaux » ; **04/11** : l'autre formule (`D-347`) est modélisée (décision 267, `E3-Produit-AutreVersion`, la mention sur l'écran produit, en encadré bleu), publiée en version 100 (`1793835541-94ee`, « go ») ; la liste fournie (`D-344`) : **modélisée le 05/11** (décisions 271 et 272 : le sélecteur « Par nom | Coller une liste », le lien de A, nom et marque facultatifs, « Nom indiqué », le type par champ et groupes ; sept planches de l'étape 2), publiée en version 108 (« ok ») ; **tous les écrans nouveaux prévus sont modélisés** ; reste : relier tous les écrans (3.21a) ; la raison principale de la limite et la version des règles (`D-342`) : **tranché le 04/11** (décision 268, « limite B, version A » : rien de plus au panneau ; « Règles d'évaluation : version [numéro] » sur la fiche méthode) ; ensuite, dans l'ordre proposé : la raison principale de la limite et la version des règles (`D-342`), puis la liste fournie (`D-344`) ; **`PR-3.11` coché par toi le 10/12** |
| 3.19 | « Type de produit non pris en charge » : on ne l'obtient que par le réglage « Raison » des écrans d'évaluation incomplète. Une planche dédiée, ou le réglage suffit ? | toi | 0,1 h | — | **fait le 03/11** (« oui planche dédiée », décision 254) : `E3-Verdict-TypeNonPrisEnCharge`, « Évaluation incomplète · type de produit non pris en charge », étape 3, à côté des planches du type ; texte existant : « Ficolia ne sait pas évaluer ce type de produit. » |
| 3.20 | L'écran « Réaction » (audit, action 4), à décider avec 3.11 | toi, avocat retenu | ? | 3.11 | **fait le 04/11** (décision 259, revue le même jour : « pas trop alarmiste ? », puis « ok ») : plus d'encadré à part ; dans le cadre de l'écran « Réaction » (19 planches du signalement), dans l'ordre : « Merci de nous le dire. », « Nous sommes désolés que cela vous soit arrivé. », « Pour toute question sur cette réaction, parlez-en à un professionnel de santé. Si elle est importante ou ne passe pas, le 15 et le 112 répondent à toute heure. » (Proposition), puis le portail. Texte à valider par la juriste (`T-457`), aujourd'hui l'avocat retenu (`D-364`) : question 4.10 du dossier v4, « Les textes de l'écran « réaction » », phase 2 ; question à la toxicologue : nommer le centre antipoison si un bébé a avalé du produit ? |
| 3.21 | Les « deux retours manquants » relevés le 21/10 : la note ne dit pas lesquels. À retrouver ou à abandonner. | toi | — | — | **abandonné le 03/11** (décision 255) : « on vérifiera une fois que tous les écrans seront modélisés et que tu auras tout relié. je ferai un test » ; d'où 3.21a |
| 3.22 | La voie du savon, c'est le renvoi d'un nettoyant (gel douche…) vert ou jaune vers la fiche « Toilette des seins » des bonnes pratiques, sous la même forme que le renvoi « Crevasses » (décision 228) ; il n'était que sur `EA-Verdict-Gel`. | Claude | ? | — | **fait le 03/11** (« oui pose le renvoi sur les autres planches du même modèle de verdict », décision 256) : sur les 12 autres planches vivantes du modèle ; les 6 traces datées et la planche « À SUPPRIMER » du même modèle ne sont pas touchées ; états par défaut inchangés au pixel près |
| 3.21a | **Nouveau.** Relier tous les écrans, une fois tous modélisés (décision 197, vérification globale des liens, demandée de nouveau le 31/10), avant ton test de navigation (3.21) | Claude, puis toi | ? | fin de la modélisation | **fait et publié le 07/11, version 119** (décisions 273 à 276, tes choix « Plan du prototype », « Copie par ligne », puis « NON CHANGE ça » : le signalement ramène au verdict d'où l'on vient ; le 07/11, le même mécanisme pour « Ce n'est pas ce produit ») : la planche « Plan du prototype » (`E0-Plan`) mène aux 210 autres ; `E4-Signalement-Allaitement` ramène au verdict allaitement. Aucune erreur de script, trois boutons sans action laissés tels quels, retours fixes connus : journal du 05/11, « relier les écrans ». **À toi** : ton test de navigation, en partant du plan (page Étape 0) ; dis-moi si les retours du signalement et de « Ce n'est pas ce produit » sont exacts sur le canevas (vérifiés seulement en local) ; **09/11, après la version 123 : « parfait »** (lu comme accord sur les liens, la prise en main et « Ce n'est pas ce produit » ; le test de navigation complet reste à toi, en partant du plan) |
| 3.22a | **Nouveau.** `EA-Verdict-Spray-Icones` est marquée « À SUPPRIMER · forme A écartée le 17/10 (spray) » et existe toujours : la supprimes-tu sur la page, comme les trois autres le 02/11 ? | toi | 0,1 h | — | **supprimée par toi sur la page** (vue le 04/11, version 1793786681-7685) ; rapatrié (R3) |
| 3.23 | Plus tard, selon toi : les produits reconnus de la recherche, l'écran de pause, les fiches grossesse (`D-66` à rouvrir) | toi | — | — | plus tard |

### 3.4 Finir

| N° | Tâche | Qui | Durée | Dépend de | État |
| --- | --- | --- | --- | --- | --- |
| 3.24 | La séance de design dédiée (`PR-3.6`, `T-373` : « le design est jugé moche, une session dédiée est prévue ») | toi | 4 h | 3.13 à 3.15 | **`PR-3.6` coché par toi le 24/11** |
| 3.25 | Le contrôle final (`PR-3.7`) : mots interdits, contrastes (4,5:1), cibles de 44 px, texte agrandi, mouvement réduit, liens et boutons, cohérence entre les copies d'un même gabarit, sur les 189 planches ; dont la bulle de l'échelle en texte agrandi (3.6d) | Claude | 2 h | 3.24 | **Zones à toucher : au moins 48 × 48 px** (ta décision du 25/12, 19 h 42 ; remplace « cibles de 44 px » dans la consigne du contrôle), planche des règles `E0-Fondations` comprise, qui dit encore « Au moins 44 × 44 px. ». **fait le 26/12** (`propositions/2026-12-26-pr-3-7-controle-final/controle-final.md`, outil `outils/verification/controle-final.mjs` ; défauts et choix à faire : §4 du document) ; **séance du samedi 26/12, avec la relecture des textes déposés pendant PR-3.13** (24/12 : « correspondra à PR3 .7 » ; tâche planifiée `trig_01TBUTqwXv28ZhqAqe6W4tmh`) ; à faire sur les 218 planches du dépôt (10/12 : 212). La relecture du 09/12 en couvre une partie : les textes des 180 planches de la version de test (mots interdits, règles du brief, fautes ; `propositions/2026-12-09-relecture-version-de-test/relecture.md`). Restent, sur toutes les planches : contrastes, cibles, texte agrandi, mouvement réduit, liens et boutons, cohérence des copies |
| 3.25a | **Nouveau (planning du 28/12).** Reporter au prototype ce qui est décidé depuis le 14/12 (`PR-3.14`), puis seconde passe du contrôle (`PR-3.7`) | Claude, toi | 4 h | tes réponses | **relevé fait le 28/12** (`propositions/2026-12-28-pr-3-14-ecarts/ecarts.md`) ; e-mail retiré, dépôt et canevas ; cinq points appliqués, dépôt et canevas ; l'écran d'avant l'envoi des photos, piste B, appliqué dans le dépôt et sur le canevas (32 planches, version `1798487111-2236`) ; restent les autres propositions du §4 et les réponses de l'avocat du §5 ; **seconde passe faite le 02/01/2027**, 196 écrans (`propositions/2027-01-02-pr-3-7-seconde-passe/LISEZ-MOI.md`) |
| 3.26 | Valider le contrôle final (`PR-3.8`) | toi | 2 h | 3.25, 3.25a | **fait le 02/01/2027** (« Valider le contrôle », session principale) |

---

## 4. L'étape 8 : inscrire au registre (`PR-3.9`, `PR-3.10`), sur la base du registre v7.1 (25/11)

**Ce que c'est** : faire entrer au registre les décisions de séance du prototype (`D-223`), qui n'y sont pas encore, sauf la décision 86 (`D-334`). Le registre se tient dans la discussion de méthodologie : Claude prépare, tu valides, l'inscription se fait là-bas.

| N° | Tâche | Qui | Durée | Dépend de | État |
| --- | --- | --- | --- | --- | --- |
| 4.1 | Compléter le relevé des écarts au registre (`propositions/2026-10-31-hors-canevas/ecarts-au-registre-etape-8.md`, décisions 182 à 217) avec les décisions 218 à 259 (01 au 04/11 ; §2 bis du complément de la note de reprise) : savon, « Crevasses », bandeau grisé, idée 5, boutons, piste (a), « Accepter », tenue du slogan, encadré « réévalué » (`D-282`), police du logo (`T-636`, `T-558`)… | Claude | ? | 1.6 (fait) | **fait pour 218 à 286 le 25/11** (`propositions/2026-11-25-etape-8/releve-218-286.md`, avec relecture indépendante ; 287 et 288 confrontés dans la note d'inscription) ; 182 à 217 : relevé du 31/10 ; 289 à 340 : **fait le 02/01** dans la note de `PR-3.9`, contre la v7.2 |
| 4.2 | Confronter l'annexe A de la note du 21/10 (177 lignes) au registre, ligne à ligne | Claude | ? (le planning ne compte que 2 h pour tout `PR-3.9`, ce qui semble court) | — | **fait le 25/11 contre la v7.0** (`propositions/2026-11-25-etape-8/annexe-A-contre-v7-0.md`, sept questions), **à valider par toi** ; à repasser sur la v7.1 : 32 des entrées citées y ont changé, dont 22 réduites par la sortie de l'historique |
| 4.3 | Rédiger la note d'inscription : les décisions de séance, la correction de la palette de verdict de `D-107`, et la mise à jour de `D-312` (le canevas de référence est maintenant le canevas de travail) | Claude | 2 h | 4.1, 4.2, et le §3 | **fait le 02/01/2027 pour 1 à 340 et la suite sans numéro** (branche `claude/registre-pr-3-9`, `propositions/2027-01-02-pr-3-9-note-inscription/note-inscription.md`), contre la v7.2, avec deux relectures ; **à valider par toi**. Elle remplace la note 218-288 du 25/11 |
| 4.4 | Valider l'inscription (`PR-3.10`) | toi | 2 h | 4.3 | **fait le 02/01/2027** (« Valider la note », session `PR-3.9`). Reste l'inscription, dans la discussion de méthodologie |
| 4.5 | Repasser le relevé, la note et l'annexe A sur le registre qui fait foi : ~~v6.9~~, v7.0 (20/11), puis **v7.1** (25/11, au dépôt le 10/12) | Claude | ? | — | fait pour le relevé et la note, contre la **v7.2** (02/01) ; **reste l'annexe A** |

**Pourquoi 4.3 vient en dernier** : chaque décision prise au §3 serait sinon à ajouter après coup. Les tâches 4.1 et 4.2 sont faites jusqu'à la décision 288 ; elles se complètent avant d'achever 4.3.

---

## 5. Les tests avec la cible (`PR-4`), plus tard

**Pas avant** :
- l'avocat retenu (`D-364` : deux avocats consultés à la place de la juriste, 09/11). Choisi (`JU-1.6`, coché le 23/11), convention signée (`JU-1.8`, coché le 25/11) ; reste sa note de phase 1 (`JU-1.9`, non cochée au 10/12). Puis `JU-2` : verser ses réponses au registre. Le planning fait dépendre `PR-4` de `JU-2`, de `PR-3` et de `PI-4` ;
- le cadre juridique du recrutement (`T-464`) : recruter revient à recueillir des informations qui révèlent une grossesse ; il attend la note de phase 1 (question 7.29 du dossier v4, « Le cadre des tests ») ;
- la forme des tests, à fixer (`PI-4.4`, `T-508`) : sur le prototype, par installation directe sur Android, ou par une piste de test d'un store ;
- la clôture du prototype (§3).

Scénario central du planning : juillet à septembre 2027.

| N° | Tâche | Qui | Durée |
| --- | --- | --- | --- |
| 5.1 | Fixer la forme des tests (`PI-4.4`, `T-508`) | toi | 0,5 h |
| 5.2 | Protocole et critères d'acceptation fixés d'avance (`PR-4.1` ; `T-398`, `T-541`, `T-540`) | Claude | 1 h |
| 5.3 | Valider le protocole (`PR-4.2`) | toi | 2 h |
| 5.4 | Recruter les testeuses (`PR-4.3`, `T-414`) | toi | 4 h |
| 5.5 | Passer les tests (`PR-4.4`) | toi | 8 h |
| 5.6 | Analyser (`PR-4.5`) | Claude | 1 h |
| 5.7 | Lire l'analyse ; décider des corrections (`PR-4.6`) | toi | 4 h |

**Deux questions du planning à porter à la juriste** (`JU-1.3`) :
- le savon sort du verdict : un lien vers une fiche « Bonnes pratiques » sous le verdict compte-t-il comme un appel à l'action ?
- le flacon d'huile pure n'aura plus de verdict au lancement (« Ficolia n'évalue pas ce type de produit. »).

**10/12, revérifié** : `JU-1.3` est cochée (13/11) et l'additif est repris en entier par le dossier v4 (`T-610`). Le flacon y est la question 2.15 (phase 2). Le lien sous le verdict n'y est qu'en partie : la 3.9 (phase 1) dit que la condition du savon a été renvoyée vers une fiche ; la 3.11 (phase 2) demande ce que peuvent dire les fiches ouvertes depuis un lien placé sous un verdict. « Ce lien est-il un appel à l'action ? » n'y est pas posée telle quelle.

---

## 6. Hors du prototype, à garder en tête

- **La police du logo** (02/11) : 29LT Riwaya Informal, sous licence, gardée pour le prototype ; une police gratuite à trouver pour le lancement, ou une licence à acheter (`T-636`). Changer de police, c'est changer le lettrage du logo : la révélation, les vidéos d'ouverture exportées et les maquettes du récit et du site seraient à refaire. Aucun fichier de la police n'est dans le dépôt ni sur le canevas (vérifié le 02/11).
- **Le récit de la figue** (`PASSATION.md`) : l'écran de chargement court des lancements suivants, à proposer ; la chair de la figue jusqu'à la queue, à étendre ou non ; les choix des 22 et 29/10, à inscrire dans le cap de l'accueil.
- **Le site vitrine** : il attend tes réponses et ton feu vert.
- **Les relectures** : la toxicologue (calendrier `D-310` : envoi 1 le 23/11 ; envoi 2 programmé au 30/11 à 9 h 12, `D-507` ; R1 au plus tôt le 07/12, coché par toi le 07/12, `GR-5.2` ; au 25/11, le retour de la tranche 1 n'était pas consigné, `O-122` point 8) ; l'avocat retenu, en phase 2 (`JU-8` : textes publics, phrases du niveau 4, version réelle ; relecture comprise dans aucune des deux offres) ; les phrases des niveaux (`D-105`).

---

## 7. Message à coller dans la conversation du planning

**10/12** : les quatre coches proposées le 10/12 (`CT-1.5`, `PR-2.8`, `PR-3.11`, `PR-3.12`) sont faites par toi ; rien à coller.

Le message du 02/11 après-midi est passé (1.2, « c'est fait »). Complément du soir, pour mémoire :

> Mise à jour du 02/11 au soir (session du prototype) :
> 1. Faits, à cocher si tu le juges : PR-1.2 (ancien canevas : on n'en tient plus compte, même si des fils y restent ouverts) ; PR-1.7 (lien « Toilette des seins » validé, à éprouver lors des tests) ; PR-3.1, PR-3.2, PR-3.3 (étapes 5, 6 et 7 validées) ; PR-3.5 (l'échelle, arc de 76 × 40 px gardé).
> 2. Tranché : décisions 218 à 250 numérotées (01 et 02/11) ; encadré « réévalué » à la première ouverture seulement ; forme de la version de test : un fichier HTML hors claude.ai, commentaires par un formulaire Google, diffusion par un lien en ligne, construction après les retouches du prototype.
> 3. Sous-tâches à ajouter, si ce n'est pas déjà fait : PR-2, construire la version de test (Claude), créer le formulaire Google et activer l'hébergement (moi), la valider (moi) ; PR-3, choisir le champ de la recherche sans connexion (grisé ou actif).

---

## 8. Limites de cette liste

- **Le registre** : les tableaux ont été écrits sur la v6.8 ; la v7.1 fait foi depuis le 10/12. Elle n'inscrit aucune décision du prototype (`D-223` : à l'étape 8). Ses entrées refermées sont réduites à leur tête et à leur issue : leur texte entier n'est qu'au fichier compagnon, à l'archive. Les 70 identifiants du registre que citait cette liste, et ceux qu'ajoute le bloc du 10/12 après-midi, ont été relus un à un dans la v7.1 le 10/12 (corrections : bloc du 10/12, après-midi). Ce contrôle vérifie que chaque entrée existe et dit ce qu'on lui fait dire ; il ne vérifie pas que la liste cite toutes les entrées utiles. Les blocs datés gardent les références de leur jour. Les documents de l'étape 8 seront repassés à 4.5.
- **Le planning** : son plan est à l'état du 27/11 ; les dates et durées citées ici viennent de son état du 31/10 et ne sont pas recalculées. Les coches font foi (`D-309`) : relues le 10/12.
- **Le dossier v4** : ses numéros de questions viennent de sa copie lue le 03/12 (sources et table de correspondance) ; le dossier lui-même est à l'archive. Une question posée autrement que dans ces mots a pu échapper à la recherche.
- **Le fichier du 30/10** (`a_inscrire_registre_30_10_2026.md`, qui porte `O-65`) et le fichier de travail du PI-4 restent introuvables. Les définitions de `PI4-D4`, `D6` et `D7` ne viennent que du planning.
- **Les actions de l'audit** (3.11) n'ont pas été revérifiées une à une sur les planches. Tu as pu en trancher sur la page depuis.
- **Le contrôle R3 de fin de séance** compare les tailles : une retouche de même longueur lui échapperait. Avant de remplacer une planche, la relire en ligne.
- **Les durées marquées « ? »** ne sont pas estimées. Les autres sont celles du planning.
