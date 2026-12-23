# Inventaire des écrans à modéliser apparus depuis le registre v7.1 (23/12/2026)

**Ta demande (23/12)** : « Fais d'abord l'inventaire des nouveaux écrans qui sont apparus à modéliser depuis v7.1. »

**Ce qui a été lu**
- Le registre v7.1 (25/11) a inscrit les fichiers de travail jusqu'au 25/11 (PU-1.2 et PU-1.3, TE-2.1, GR-6, collecte…). Tout ce qui suit est postérieur, et **rien n'est encore au registre** : la v7.2 n'est pas générée.
- Les 47 fichiers « à inscrire au registre » versés à l'archive du 30/11 au 23/12, chacun dans sa dernière version.
- La consultation de l'avocat (PDF du 18/12).
- Le document du cadre des tests (JU-7.7 et JU-7.8, 22/12).
- Les trois relectures de l'analyse d'impact (10/12).
- La liste fermée des textes du lancement (CT-3.1, version 1.4, 14/12).
- Le plan du planning (état du 16/12, version `1797451782-3981`).
- Côté prototype : les sources du dépôt au commit `986477c` (212 planches), fouillées par leur texte.

**Statuts employés**
- **DÉCIDÉ** : par toi, ou par Claude sur ta délégation (dit à chaque fois).
- **À TRANCHER** : une décision attendue, nommée.
- **CONDITIONNEL** : n'existe que si une décision en attente le fait naître.

## 1. En bref

- **5 écrans nouveaux décidés**, dont 2 pour lesquels tu as dit « pas maintenant » au dessin le 16/12 ; **1 à trancher** ; **5 conditionnels** (§2).
- **15 éléments nouveaux sur des écrans existants**, dont 2 à trancher (§3).
- **Des textes à changer** sur une quinzaine de familles d'écrans (§4).
- **7 points à trancher avant de dessiner** (§5).
- **10 manques plus anciens**, relevés depuis la v7.1 sur des décisions d'avant (§6).
- **PR-3.13 n'en couvre qu'une partie** (§7).
- **Hors écrans, urgent** : la page de test est encore en ligne, alors que JU-7.8 a décidé le 22/12 de la dépublier tout de suite (§8).

## 2. Écrans nouveaux

### 2.1 Décidés

| # | Écran | Ce qu'il montre | Source | Statut | Dans PR-3.13 ? |
| --- | --- | --- | --- | --- | --- |
| 1 | **« Photos à reprendre »** (écran 1) | À l'ouverture, une carte neutre, sans nom de produit, une fois par constat, sur le seul téléphone qui a envoyé des photos pour ce code ; le produit n'apparaît qu'après « Voir » ; statut gardé dans la ligne de l'historique ; « Retirer ce rappel » ; une ligne reste 90 jours dans la liste | JU-7.2 suite, décision 6 (09/12) ; « points verts », décisions 10 et 11 (16/12) | DÉCIDÉ (règles). **Forme à trancher sur dessin** (« je trancherai une fois que j'aurai vu l'écran », 16/12). **Dessin : « pas maintenant »** (décision 9, 16/12) | oui |
| 2 | **« Annuler l'avertissement »** (écran 2) | Un geste et une confirmation, dans la ligne de l'historique et sur l'écran qui suit l'envoi ; aucune adresse gardée sur le téléphone ; message pour un jeton inconnu : « Il n'y a plus rien à annuler : nous ne gardons pas votre adresse » ; ligne gardée dans l'historique tant qu'un avertissement attend ; effacer l'historique annule les avertissements en attente | JU-7.2 suite, décision 2, option B (03/12) ; « points verts », décisions 8 et 13 (16/12) | DÉCIDÉ (règles). **Dessin : « pas maintenant »** (16/12) | oui |
| 3 | **Choisir entre deux produits** | Un code saisi à 8 chiffres commençant par 0 ou 1 se lit de deux façons (EAN-8, UPC-E) ; si les deux existent au catalogue, les deux produits sont montrés avec leur photo et l'utilisatrice choisit | RF-2, décision D6 et recommandation RF2-R11 (01/12). La revue dit : « un écran de plus à prototyper » | DÉCIDÉ (règle, pour le document d'architecture) | non |
| 4 | **Avis de service dans l'application** | En cas de violation de données, pour les personnes sans adresse connue : un avis livré avec la vérification de version, signé comme le catalogue, « sans lien qui demande quoi que ce soit » | JU-7.2 suite, recommandation 14, retenue (03/12) ; liste CT-3.1, ligne LT-O9 | DÉCIDÉ (mesure). Champ à prévoir en TE-2.2, TE-2.12 et TE-2.6 ; textes : 2 à 4 modèles, aux avocats | non |
| 5 | **Écran d'information des testeuses** (version de test de PR-4, pas l'application) | Le contenu de l'article 13 : responsable et adresse dédiée, finalités, base légale, caractère facultatif de deux accords, destinataires, transferts, durées (trois mois au plus), droits, aucune décision automatisée, consigne « aucun détail de santé personnel » | PI-4.4 (01/12) ; JU-7.8 (22/12) ; contenu au §3 du document du cadre des tests | Prévu en PR-4.7, après la note des avocats | non (PR-4.7) |

### 2.2 À trancher

| # | Écran | Ce qu'il montre | Source | Statut |
| --- | --- | --- | --- | --- |
| 6 | **Produit suspendu** | État « suspendue pour vérification », pour une erreur constatée : critère, écran, texte, et ce que l'historique montre après une suspension. Voisin de la ligne LT-Q17 : ce qu'affiche un produit dont le verdict est suspendu après une contestation étayée (`T-113`) | TE-2.3, TE23-R6 et TE23-O10 (22/12) ; CT-3.1, décision CT31-D6 (14/12) | Intégration acceptée (TE23-D11) ; **à trancher à TE-2.6**, puis au prototype |

### 2.3 Conditionnels

| # | Écran | Condition | Source |
| --- | --- | --- | --- |
| 7 | **Consentement explicite au premier lancement**, avant tout appel au réseau, distinct des conditions ; en cas de refus, usage hors ligne avec le catalogue embarqué ; retrait dans « Réglages » | Si les avocats retiennent l'article 9 pour l'usage. La variante est **à préparer** (recommandation 7 retenue) | JU-7.2 suite (03/12) ; LT-A4, LT-Q3 |
| 8 | **Consentement explicite à l'avertissement par courriel** | Si l'article 9 s'applique (option B) | JU-7.2 suite, décision 2 (03/12) |
| 9 | **« Retirer cet envoi »** (un signalement, des photos) | Selon le fondement retenu par les avocats ; condition de lancement si c'est le consentement | JU-7.2 « deux colonnes », point ouvert d (10/12) ; LT-Q4 |
| 10 | **Ce que voit l'utilisatrice à l'arrêt du service** | Une dernière version signée qui retire les verdicts ; pas nécessaire au lancement, à prévoir pour cette version | CT31-D6 (14/12, ligne gardée) ; LT-Q16 |
| 11 | **Produit « reconnu, pas encore évalué »** | Si CA-6.2 garde l'identification par la base ouverte. Probablement sans objet au lancement : depuis le 22/12, le serveur ne l'interroge ni ne la copie (TE23-D5, TE23-D23) | TE-2.2 (14/12) ; `T-517` |

## 3. Éléments nouveaux sur des écrans existants

| # | Écran (planches) | Ce qui change | Source | Statut | Dans PR-3.13 ? |
| --- | --- | --- | --- | --- | --- |
| 1 | **Caméra, Android** (`E3-Scan-InfoAndroid`) | Bouton « Autoriser la caméra » (libellé de travail) au lieu de « Continuer » ; ajout de « Pas maintenant », qui mène au parcours sans caméra (`T-212`). L'écran précède chaque demande du système, y compris après « Activer la caméra ». Le texte dit les données : l'image est décodée sur le téléphone et ne part pas ; le code d'un produit absent du catalogue part au serveur (`D-437`) ; les photos d'une contribution partent à Ficolia ; la caméra prend aussi les photos du produit | PU-1, décisions PU12-D1 et PU12-D6 (01/12) ; JU-7.2 suite, L17 (09/12) | DÉCIDÉ ; texte et libellés aux avocats (question 1.17) | oui (l'écran) |
| 2 | **Parcours de référence** (les quatre copies de l'accueil, réglage `telephone`) | Le parcours que verront les testeuses passe par l'écran Android, la variante iPhone étant notée à côté. **Écart** : la décision 299 du prototype (03/12) a mis iPhone par défaut. La publication se fait sur Google Play seulement (LT-B2, note du 10/12) | PU12-D6 (g) (01/12) | **À TRANCHER** : passer Android par défaut ? | non |
| 3 | **« C'est noté »** (`E4-Photo-CourrielOk`, `E4-Photo-Envoyees`) | Adresse rappelée (« Nous écrirons à… ») et « Corriger l'adresse », comme pour « Nous écrire » | JU-7.2 « deux colonnes », point 5 (10/12, 13 h 16) | DÉCIDÉ | oui |
| 4 | **« Recevoir un e-mail »** (`E4-Photo-Courriel`) | La durée maximale de conservation écrite à l'écran (« Elle est effacée ensuite » ne suffit plus) | JU-7.2 suite, L16 et L42 (09/12) | DÉCIDÉ ; durée OUVERTE (`T-159`, JU-7.4) | non |
| 5 | **« Vos photos »** (`E4-Photo-Relecture`) | La photo s'ouvre en grand, avec « Vérifiez qu'on ne voit que le produit. » ; pas de recadrage par l'utilisatrice | JU-7.2 « deux colonnes », point 7 (10/12, 13 h 16) | DÉCIDÉ | non |
| 6 | **Réglages : rapport d'erreur** (`E5-Reglages` et ses trois copies) | Un interrupteur propre, distinct de celui des compteurs, sur option (activé par l'utilisatrice) | JU-7.2 suite, décision 7 (09/12) | DÉCIDÉ | oui |
| 7 | **Réglages : statistiques** | Texte à refaire : une finalité par compteur ; 25 compteurs au lieu de 34, sans les familles « caméra » et « détail » ; les erreurs passent sous l'interrupteur du point 6. État par défaut : actif seulement si l'exemption est montrée et si l'article 9 ne s'applique pas, sinon sur option. Aujourd'hui : un seul interrupteur, « actif par défaut, à confirmer avec les avocats » | JU-7.2 suite, recommandation 9 (03/12) ; « points verts », décisions 1 à 7 (14 et 15/12) | DÉCIDÉ ; état par défaut CONDITIONNEL (avocats) | non |
| 8 | **Réglages : historique et sauvegarde** | Un interrupteur qui garde l'historique hors de la sauvegarde du téléphone, avec une information. Par défaut, l'historique n'est sauvegardé que si la sauvegarde est chiffrée de bout en bout. L'interrupteur coupe aussi le transfert direct d'un téléphone à l'autre (Android 12 et plus), et doit le dire | JU-7.2 suite, recommandation 8 A (03/12, confirmée le 09/12) ; « deux colonnes », décision 9 (10/12, Claude sur délégation) | DÉCIDÉ ; révise `D-76` et `T-208` | non |
| 9 | **Aide de l'historique** (`E1-Aide-Historique`) | « Les alertes ne suivent pas toujours un changement de téléphone » (texte à écrire) | « Deux colonnes », décision 9 (10/12) ; LT-J5 ; place fixée par CT-3.4, §5.3 (23/12) | DÉCIDÉ | non |
| 10 | **Renvoi « détresse » sur les deux formulaires** (signalement `E4-Signalement*`, « Nous écrire » `E6-Ecrire*`) | Avant d'écrire, un renvoi général vers une aide. Existe en partie : la branche « réaction à un produit » du signalement cite déjà « le 15 et le 112 » | JU-7.2 suite, recommandations 1 et 3 (03/12), L40 (09/12) ; CT-3.3, CT33-D11 (16/12) ; LT-K6 | DÉCIDÉ ; texte sous réserve des avocats (`T-404`) | non (proposé par CT31-P3) |
| 11 | **Écran « Ingrédients »** (22 planches `E*-Ingredients*`) | Deux phrases, sur les quantités inconnues et sur la formule qui change sous le même code-barres. Textes proposés : CT34-P1 et CT34-P2 | Avocat (18/12, I.2) ; CT-3.4, CT34-D2 (23/12) | DÉCIDÉ (la place) ; textes à arrêter (CT-5.2, toxicologue, avocat) | oui, selon CT-3.4 (« avant PR-4 ») |
| 12 | **Volet « i » du verdict** (53 planches, quatre niveaux, deux lignes) | Une section « Ce que ce verdict ne dit pas », avec CT34-P3 (« Chaque produit est évalué seul… ») ; aucune ligne de plus sur l'écran du verdict | CT34-D2 (23/12) | DÉCIDÉ (la place) ; texte à arrêter | oui, selon CT-3.4 |
| 13 | **Saisie du code** (`E1-Code`) | 8, 12, 13 ou 14 chiffres (aujourd'hui « 8, 12 ou 13 chiffres ») | RF-2, D6 (01/12) | DÉCIDÉ | non |
| 14 | **Page méthode** (`E6-Methode`) | Le produit à offrir (CT31-D7, 14/12) ; le texte complet des limites publiques, les CGU n'en gardant qu'un résumé (CT34-D3) ; la section « qui évalue » (CT34-D9, texte à montrer au toxicologue et à l'avocat) ; les limites nouvelles (un téléphone sans réseau garde l'ancien verdict ; une erreur possible dans le relevé d'une liste ; le drapeau « Données insuffisantes ») | CT-3.1 (14/12) ; CT-3.4 (23/12) | DÉCIDÉ ; textes à CT-5.2 (fin mai, selon CT-3.4) | non |
| 15 | **Liste collée** (`E2-Liste-Verdict`, `E2-Liste-Allaitement`…) | Pas de verdict rassurant sur une liste collée au lancement ; l'option d'une liste qui peut seulement alerter reste à examiner. Aujourd'hui le prototype affiche un niveau 1 (« Composition sans signal identifié ») sur une liste collée | CA-2 (09/12) : annotation proposée de `D-344`, point CA2-O6 | **À TRANCHER à CA-6.2** (toi, avec avis juridique) | non |

## 4. Textes à changer sur des écrans existants

Décidés à CT-3.2 (du 14 au 16/12), listés par son fichier, section « À reporter au prototype » :
- **CT32-D13** : phrases sous le verdict R0272 et R0349 : « La liste de ce produit cite un ingrédient interdit dans les cosmétiques. »
- **CT32-D20** : fiche « Toilette des seins » : « Un geste recommandé » et « Pourquoi ce geste est recommandé ».
- **CT32-D32** : volet « i » : garder « Ce n'est pas un avis médical. » et retirer le rappel ; panneau d'un ingrédient de la ligne allaitement : retirer le rappel.
- **CT32-D33** : lexique : « Présence de parfum » devient « Contient du parfum », même définition ; « Produit parfumé » défini à part ; page « Traçabilité 5 » : mention du parfum.
- **CT32-D34** : page « Traçabilité 5 » : libellé de A2 (« … car ce produit se rince. »).
- **CT32-D35** : huit textes, qui couvrent :
  - « par le bébé » et « par le lait maternel » ;
  - les textes de l'historique ;
  - un seul texte par état de la zone de tétée et de l'inhalation, sans deux-points ;
  - « Type de produit à préciser » et « Version [numéro] » ;
  - « Bonnes pratiques » selon l'usage ;
  - la phrase de l'accueil, partout.

Autres :
- **Les textes qui touchent aux données sont à revoir après les décisions du 03/12** (fichier de la suite de JU-7.2, §7.3, c) :
  - « Recevoir un e-mail » ;
  - « Nous écrire » ;
  - le signalement ;
  - les réglages ;
  - l'accueil ;
  - le motif de la caméra ;
  - « À propos », où l'engagement de non-valorisation des données reste à rédiger.
- **« Interdit » et « non conforme »** sont réservés aux situations juridiquement vérifiées (avocat, 18/12, II.1) : relire les phrases qui les emploient, dont celle de CT32-D13. « Interdit en France » est à revoir avec les avocats (GR-7.6, point l, 08/12).
- **Rien à faire** pour CT33-D11 (un lien du volet « i » vers la méthode) : les 53 planches qui portent le volet ont déjà le lien « Méthode ».

## 5. À trancher avant de dessiner

1. **Drapeau « Données insuffisantes »**. Ses libellés sont ouverts : deux situations sous un même libellé, « peu de données publiques » proposé (GR16-O6). Les écrans où il paraît attendent la réponse du toxicologue à la question b, ou ta décision (GR16-O13, 02/12). Lignes LT-I6 et LT-I7.
2. **Mentions nouvelles proposées par le toxicologue** (« à surveiller », « évaluation en cours », « sources divergentes »…). Leur affichage est repoussé « avant les écrans » (GR-7.6, point l, 08/12 ; LT-Q6).
3. **Ce que voit l'utilisatrice pour chacune des quatre origines d'un 0**, ligne allaitement (AL71-P8). C'est un « choix d'écran », proposé le 14/12 et non tranché à AL-7.3.
4. **La taille des vignettes**, « 366 ou 549 px, à l'œil au prototype » (TE23-O29, 22/12) : un essai visuel au prototype.
5. **Photos téléchargées après l'installation, en une seule taille, produit détouré sur fond uni** (TE23-O34, proposition du 22/12). Si c'est retenu, l'écran produit devra montrer un état « photo pas encore chargée ».
6. **Ce que l'historique montre d'un produit inconnu**, si la base ouverte ne sert plus à l'identifier (TE-2.3, §4, A).
7. **La règle de « interdit » et « non conforme »** (§4), à appliquer avant de figer les phrases.

Sans objet depuis le 14/12 : la question de savoir si « Pas maintenant » de l'écran Android doit entrer dans les compteurs « caméra » (PU12-D6, h). Ces compteurs sont retirés (« points verts », décision 1).

## 6. Manques plus anciens, relevés depuis la v7.1

Ce ne sont pas des décisions nouvelles. La liste de CT-3.1 (14/12, ses constats) les a trouvés absents du prototype.

1. **« Source externe indisponible »**, distincte de « produit inconnu » (`T-512`, LT-F8) : aucun texte ni écran propre.
2. **Un ingrédient signalé sans texte « ce qui est en cause »** : le produit reste sans verdict (`D-68`, LT-F11). Le message n'a jamais été conçu.
3. **L'avertissement santé du champ message du signalement** (`D-114`, C10 ; LT-K3), si `T-510` le retient.
4. **À l'accueil, la France seulement, les données datées et le signal poitrine** (`D-114`, C7 ; `D-273`). À vérifier d'abord : le cap de l'accueil met les limites essentielles au second écran, que l'avocat doit écrire.
5. **L'écran affiché après la mise à jour** (`E3-MiseAJour-Faite`) : ses textes sont à écrire, et l'écran est « hors registre ».
6. **Deux écrans du « verdict à actualiser »** sont sur le canevas mais absents du plan (`E0-Plan`).
7. **« la juriste » et « la toxicologue »** restent écrits dans le prototype (15 et 12 textes selon CT-3.1) ; déjà noté dans `A-FAIRE.md`.
8. **Les libellés des favoris** (hors plancher) sont présents dans 34 planches.
9. **Le verdict de l'huile essentielle pure** porte encore les phrases de `D-104`.
10. **Trois emplacements « en attente de la clôture du module allaitement »**, peut-être caducs.

## 7. PR-3.13 au regard de cet inventaire

- **Ce que PR-3.13 couvre** (plan du 16/12) :
  - l'écran Android (§3.1) ;
  - « photos à reprendre » et l'annulation de l'avertissement (§2, écrans 1 et 2) ;
  - le rapport d'erreur (§3.6) ;
  - « C'est noté » (§3.3) ;
  - les points que tu avais demandé de garder : l'interrupteur des compteurs, fait le 21/11 ; l'absence de retour quand une correction ne change pas le niveau ; les photos inutilisables sans courriel, que couvre l'écran 1 ; la réévaluation vers un niveau 3 ou 4, dont seul le niveau 3 existe.
- **Ce qui est venu après le plan, ou n'y est pas** :
  - **Écrans 1 et 2 du §2 : « pas maintenant ».** Tu l'as dit le 16/12 à 22 h 18, après l'état du plan (16/12, 20 h 55).
  - **Les trois limites de l'avocat** (§3.11 et §3.12) : CT-3.4 les met dans PR-3.13, avant PR-4.
  - **Les ajouts proposés par CT-3.1 (CT31-P3), non reportés au plan** : le renvoi « détresse », le texte sur le changement de téléphone, l'avertissement santé du message, le report au plan des deux écrans du verdict à actualiser.
  - **Absents de PR-3.13** :
    - l'écran de choix entre deux produits ;
    - l'avis de service ;
    - le parcours Android par défaut ;
    - « Recevoir un e-mail », « Vos photos » ;
    - les réglages de statistiques et de sauvegarde ;
    - la saisie à 14 chiffres ;
    - la page méthode ;
    - les textes du §4.
- **Estimation** : celle de 8 h précède la plupart de ces ajouts ; elle est à refaire.

## 8. Hors écrans, à te signaler

1. **La page de test est encore en ligne.** Les faits :
   - le 21/12 à 23 h 08, dans la conversation de JU-7.7, tu as écrit que les tests hors cible « sont déjà passé[s] », sur la page GitHub Pages, avec des commentaires dans Tally pas encore exportés ;
   - le 22/12 à 0 h 26, la décision 1 de JU-7.8 dit : « Dépublier tout de suite la page de test sur GitHub Pages », puis relire le formulaire, exporter, écrire aux cinq personnes, et supprimer les réponses dans Tally avant le 31/12/2026 ;
   - vérifié le 23/12 : la page répond encore (200), le dépôt est public et GitHub Pages est actif.

   La dépublication passe par les réglages du dépôt (désactiver Pages, ou passer le dépôt en privé, comme le prévoyait la décision 315 après les tests). Je ne l'ai pas faite : c'est une action sur un service extérieur, qui demande ton accord. Ta réponse (23/12) : « Je le ferai moi. Ne t'en préoccupes pas ».
2. **`A-FAIRE.md` disait les séances « pas encore faites » (14/12)** : à corriger d'après ce que tu as dit le 21/12. PR-2.4 est à cocher par toi ; l'analyse PR-2.5 revient à Claude, à trois conditions (noms et détails personnels retirés ; le message le dit ; réglage d'entraînement du compte Claude coupé).
3. **La version de test de PR-4 ne sera pas sur GitHub Pages** : son hébergeur est statichost.eu (JU-7.8, décision 9).

## 9. Méthode et limites

- **Méthode** :
  - délimiter le corpus par l'en-tête de la v7.1 (fichiers inscrits) et la liste de l'archive ;
  - télécharger chaque fichier ;
  - extraire par programme les passages qui nomment un écran, une planche, une maquette ou le prototype ;
  - lire en entier, pour chaque fichier qui touche l'interface, les sections « Décisions », « Planning » et « À reporter au prototype » ;
  - rapprocher chaque point des sources des planches, par leur texte.
- **Limites** :
  - **Corpus** : seuls les fichiers versés à l'archive Drive ont été lus. Les fichiers restés au projet seulement et les conversations elles-mêmes ne l'ont pas été. Pour chaque fichier, j'ai pris sa dernière version, pas nécessairement celle que désigne l'index de l'archive.
  - **Extraction** : une décision formulée sans ces mots, hors des sections lues en entier, a pu échapper. Les fichiers scientifiques (AL, CA, MC, RF, GR) n'ont été lus que par leurs passages.
  - **Statuts** : ils sont ceux des fichiers. Les « lectures de Claude » qu'ils consignent ne valent pas décision. Les décisions 1 à 17 du fichier « deux colonnes » ont été prises par Claude sur ta délégation.
  - **Textes** : les textes cités comme « proposés » ne sont pas arrêtés. Ceux des écrans 1 et 2 du §2, proposés le 15/12, ne sont pas consignés mot pour mot dans le fichier de travail, sauf « Retirer ce rappel » et le message pour un jeton inconnu.
  - **Prototype** : il est vérifié par le texte de ses sources, dans l'état par défaut des réglages, pas par un rendu de chaque réglage.
