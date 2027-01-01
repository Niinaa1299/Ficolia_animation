# Écrans de l'architecture : carnet de passage

Tenu par la session « écrans de l'architecture », branche `claude/ecrans-architecture`. À lire par la session principale. **Au 01/01/2027 : les §1 à §10 sont intégrés. Dernier lot pour finir `PR-3.14`, dessiné à la demande de la porteuse : le §11, numéros d'aide en volet et désinstallation (27 planches), et le §12, allaitement d'une palette et d'un kit (4 planches nouvelles, 2 modifiées). Validé par la porteuse le 01/01 (« Valider et intégrer ») : à intégrer, puis canevas à mettre à jour, avant sa relecture globale.** Cette session ne modifie aucune planche existante.

## 1. `TE212-E9` et `TE212-E7` : « Ficolia fait une pause » — prêt à intégrer

**Décidé** (`TE28-D35`, porteuse, 28/12, 21 h 48 : « ok a » ; hors registre) : quand le serveur est en pause, le téléphone répond toujours pour les produits de son catalogue. La pause ne touche que les codes absents du catalogue et les envois. À la première ouverture sans catalogue, l'écran de pause s'affiche et réessaie seul.

| Cas | Proposition | Capture |
| --- | --- | --- |
| 1. Produit du catalogue | Rien ne change. La phrase du verdict trop ancien (`E3-Verdict-Actualiser`) ne donne pas de cause fausse. | `pause-cas-1-produit-du-catalogue.png` |
| 2. Code absent du catalogue | Le scan en attente avec son code, « Le résultat s'affichera dans l'historique. », la barre d'onglets. « Réessayer » et « Voir l'historique » partent. **A** : sans bouton. **B** : avec « Scanner un autre produit ». | `pause-cas-2-produit-absent.png` |
| 3. Première ouverture sans catalogue | Deux états : à l'ouverture ; après un scan, qui est gardé. | `pause-cas-3-premiere-ouverture.png` |
| 4. « Votre historique reste consultable. » | Retirée : l'onglet le montre (cas 2) ; elle peut être fausse (cas 3). | |

**Accord de la porteuse** : « a » (28/12), à « Pour un produit absent du catalogue, tu préfères A ou B ? ». Il vaut pour le cas 2. « Créer les deux écrans » (28/12), à « Je crée ces deux écrans ? », pour le cas 3.

**Vérifié** : l'écran de pause ne s'atteint que par la zone « service indisponible » des douze planches de scan (`E1-Scan`, `E1-Aide-Scan`, `E3-Scan-*`, `E5-Scan-*`), sans produit désigné. Aucun lien n'y mène depuis un produit du catalogue.

**Ce que ça change dans les décisions du prototype**
- 78 : pas de barre d'onglets sur « Ficolia fait une pause. » À réviser : l'application n'est plus bloquée.
- 54 : « Réessayer » et « Voir l'historique ». Le premier tombe, le résultat arrivant sans geste ; le second fait double emploi avec l'onglet.
- 07/10, la barre d'onglets remplace « Scanner un autre produit » : la variante B s'en écarte.
- 57 et 62, la source externe muette : sans objet au lancement, le serveur n'interrogeant pas la base ouverte (`D-992`).

**À intégrer maintenant : le cas 2, variante A**
- `python3 -I propositions/2026-12-28-ecrans-architecture/appliquer-pause.py prototype/sources/project` pour un essai ; le même avec `--ecrire` pour modifier. Le script n'écrit rien si une seule planche ne correspond pas.
- Il touche onze planches, qui portent toutes le même gabarit : les neuf `E3-SansVerdict-*`, `E5-SansVerdict-Faible` et `E5-SansVerdict-Recherche`. **Seule `E3-SansVerdict-Service` change à l'ouverture.**
- Page et titre du canevas inchangés ; `canvas.json` et le plan aussi.
- « Cause inconnue » (« Ficolia est indisponible ») reçoit la même disposition. **Elle ne l'a pas vue en capture.**
- **Essayé sur une copie des planches** : les dix autres planches identiques au pixel ; rapport des liens inchangé ; parcours scan → pause → chacun des quatre onglets, et retour au scan, sans erreur. Rendu : `pause-cas-2-essai.png`.

**À intégrer aussi : le cas 3, deux planches nouvelles, créées sur cette branche**

| Planche | Page du canevas | Titre proposé |
| --- | --- | --- |
| `E3-SansVerdict-PauseCatalogue` | Étape 3, avec les autres « sans verdict » | Pause · première ouverture sans catalogue |
| `E3-SansVerdict-PauseCatalogueAttente` | Étape 3, à côté | Pause · première ouverture sans catalogue, scan en attente |

- À ajouter à `canvas.json` (390 × 844, `is_interactive`, vidéo) et au plan (`E0-Plan`, `outils/plan-du-prototype.py`). Elles référencent `assets/`, sans ressource nouvelle : passer par `outils/preparer-publication.py`.
- Elles portent déjà la variante A, et deux options de plus au réglage « État ». Ces options n'existent pas dans les onze autres planches du gabarit.
- **Liens à poser dans les planches existantes (non faits ; sans eux, aucun écran n'y mène)** : sur `E1-Accueil-Conditions`, un réglage où « Accepter » mène à `E3-SansVerdict-PauseCatalogue` ; sur les planches de scan, une option de plus au réglage « Résultat du scan » vers `E3-SansVerdict-PauseCatalogueAttente`.
- **Essayé** : rendu sans erreur (`pause-cas-3-planches.png`), rien ne dépasse de l'écran ; de l'ouverture au scan gardé et retour, retour du service, quatre onglets de chaque planche.
- Pas de bouton « Retour » à l'ouverture : rien ne précède cet écran. Sur l'autre, il fait 48 px.

**Textes** : repris mot pour mot, sauf une phrase nouvelle, PROPOSITION : « Ficolia doit encore installer son catalogue. L'installation se fera toute seule, dès que le service reviendra. »

**Ouvert** : garder le scan du cas 3 (`TE212-P14`) : accepté à l'écran, à valider à TE-2.6 ; les envois pendant une pause, proposés à TE-2.13 (`TE213-P5`), pas dessinés ; ce que montre l'historique sans catalogue (`TE212-E4`).

**Limites** : rendu local, animation figée ; texte agrandi et lecteur d'écran non essayés ; le bouton « Retour » du gabarit reste à 44 px (lot des 48 px).

## 2. `TE212-E11` et `TE212-E5` : la recherche par nom — A choisie sans connexion ; sans catalogue, une planche prête à intégrer

**Décidé** (`TE28-D36`, porteuse, 28/12, 21 h 53 : « ok b » ; hors registre) : la recherche se fait sur le téléphone, dans le catalogue, avec ou sans connexion. Rien ne part. Elle ne trouve que les produits du catalogue.

**Sans connexion** (`recherche-1-sans-connexion.png`)
- **A, conseillée** : le même écran qu'avec connexion, sans message. Les résultats sont les mêmes.
- **B** : le message de `E2-Recherche-HorsLigneCatalogue`, « Sans connexion : la recherche porte sur les produits enregistrés dans l'application. » Il laisse croire qu'une connexion donnerait plus de résultats, ce qui n'est plus vrai.
- Dans les deux cas, `E2-Recherche-HorsLigne` et `E5-Recherche-HorsLigne` ne correspondent plus à la décision (113 du prototype, à réviser). Avec A, `E2-Recherche-HorsLigneCatalogue` non plus. Aucun lien n'y mène, sauf depuis le plan. Leur retrait est accepté (plus bas).

**Aucun résultat** : rien à changer. `E2-Recherche-Aucun` invite déjà à scanner (`TE212-P16`), et sa phrase reste vraie sans connexion.

**Sans catalogue** (`recherche-2-sans-catalogue.png`), PROPOSITION : trois causes, un message chacune (`T-512`). La barre reste et le message est en bas, comme elle l'a demandé le 02/11. Trois phrases nouvelles, PROPOSITIONS :
- « Ficolia installe son catalogue. La recherche par nom sera possible dès qu'il sera installé. »
- « Pas de connexion. Ficolia doit encore installer son catalogue : la recherche par nom sera possible ensuite. »
- « Ficolia fait une pause. Son catalogue doit encore être installé : la recherche par nom sera possible ensuite. »

**Accord de la porteuse** : « A », à « Pour la recherche sans connexion, tu préfères A ou B ? ». Il n'y a donc rien à dessiner sans connexion : `E2-Recherche`, `E2-Recherche-Resultats` et `E2-Recherche-Aucun` valent dans les deux cas. **« Retirer les planches »** (29/12), à « On retire ces trois planches ? ».

**À retirer, du dépôt et du canevas** : `E2-Recherche-HorsLigne`, `E2-Recherche-HorsLigneCatalogue`, `E5-Recherche-HorsLigne`.
- À retirer aussi de `canvas.json`, de `E0-Plan`, d'`outils/plan-du-prototype.py` et de `prototype/sources/noms.json`. Aucune autre planche n'y mène.
- Lire d'abord la version en ligne de chacune (R3) : une retouche ou un commentaire de la porteuse ne doit pas se perdre.
- Leurs ressources (`assets/`) servent à d'autres planches, dont `E2-Recherche-SansCatalogue` : les laisser.
- La version de test (`docs/app/`, `docs/planches.json`) en porte des copies : à voir à sa prochaine mise à jour. « Créer la planche » (29/12), pour la recherche sans catalogue.

**À intégrer : `E2-Recherche-SansCatalogue`**, créée sur cette branche. Page Étape 2, à côté des autres recherches ; titre proposé « Rechercher · avant l'installation du catalogue ». Un réglage, « Sans catalogue : la raison », ouvre les trois cas. À ajouter à `canvas.json` et au plan ; ressources existantes. Aucun écran n'y mène encore. Rendu vérifié pour les trois cas.

## 3. « Retirer cet envoi » (`JU79-D8`, `D-1075`) — prêt à intégrer

**Sa demande** (29/12) : un texte complet, écran par écran, préparé à JU-7.9 (fichier de travail à l'archive, version 3, §17 et §18).

**Ses réponses** (29/12), mot pour mot, aux trois questions posées :
- (a) l'entrée « Vos envois » en haut de l'historique : « ok pour a » ;
- (b) « Garder cet envoi » plutôt que « Annuler » : « ECRIS Laction en entier ». Lu : un bouton dit toujours son action entière. « Garder cet envoi » reste ; par extension, dans « Effacer l'historique ? », « Annuler » devient « Garder l'historique » (dit à la porteuse) ;
- (c) le texte d'avant l'envoi des photos : « oui ok version courte ».

**La phrase d'autorisation, au-dessus d'« Envoyer »** (porteuse, 29/12), pour les photos d'un produit et d'un signalement : « En envoyant vos photos, vous autorisez Ficolia à les utiliser comme indiqué ci-dessus. » Sa raison : « pour ajouter ce produit » ne couvre ni la photo gardée comme preuve, ni celle montrée à une marque, ni un signalement. Appliquée dans `envois.py` (32 planches).
- **Tranché le 29/12** (« ok ») : l'information sur les photos étant sur l'écran d'avant, la phrase devient « … comme indiqué avant de les prendre. » Appliquée dans `envois.py`. **Le §3 peut être intégré.** (`envois-7-autorisation.png` compare les deux versions.)

**Planches nouvelles, créées sur cette branche** (page Étape 5) :

| Planche | Titre proposé | Réglages |
| --- | --- | --- |
| `E5-Envois` | Vos envois | État de départ (liste, page vide, confirmation, après) ; envoi à retirer (cinq cas) ; réponse du serveur |
| `E5-Envois-Confirmer` | Vos envois · « Retirer cet envoi ? » | les mêmes |
| `E5-Envois-Retire` | Vos envois · envoi retiré | les mêmes |

**Planches existantes : 48 à modifier, par script.** `python3 -I propositions/2026-12-28-ecrans-architecture/envois.py adapter prototype/sources/project` pour un essai, avec `--ecrire` pour modifier. Rien n'est écrit si une seule ne correspond pas.
- **Historique** (12 planches) : l'entrée « Vos envois », en haut ; un réglage pour le nombre. Le volet « Photos envoyées » mène à la page, et ses anciens écrans de retrait partent : l'un disait « C'est fait. Vos photos sont effacées de nos serveurs. », sans parler de la preuve.
- **Photos** (13) : la version courte au départ ; l'autorisation au-dessus d'« Envoyer », sans la phrase sur le retrait, qui oubliait l'exception ; la phrase de retrait à la fin. Pour les photos d'un signalement, la même version courte, avec « servent à corriger la fiche ».
- **Signalement** (19) : le texte d'avant l'envoi, le lien « En savoir plus », la phrase de retrait à la fin. Avec des photos jointes, l'encadré ne parle plus que du signalement : les photos ont leur information avant d'être prises. L'autorisation au-dessus d'« Envoyer » y prend la nouvelle phrase.
- **Réglages** (4) : « Effacer l'historique ? », avec un réglage pour le cas où aucun envoi ne reste, et « Garder l'historique » à la place d'« Annuler ».
- 25 des 48 planches sont identiques au pixel à l'ouverture.

**Essayé sur une copie** : les cinq retraits, serveur présent puis absent ; « Garder cet envoi » ; page vide par le réglage ; liens de l'historique, du volet, des réglages et de « Nous écrire » ; fin d'un envoi de photos. Aucune erreur. Aucun lien cassé.

**Écarts et manques, dits à la porteuse**
- `D-52` interdit les dates hors du panneau d'un ingrédient : « envoyées le [date] » et « jusqu'au [date] » s'en écartent. À tracer.
- « Signalement envoyé, photos en attente » n'a pas de texte de confirmation dans la demande. Repris : celui de « Signalement et photos », une partie des photos ayant pu arriver.
- **À écrire dans la politique de confidentialité**, derrière « En savoir plus » : la photo n'est montrée à la marque que si celle-ci conteste la liste d'ingrédients. La version courte ne le dit plus.
- Le nombre de l'historique ne suit pas les retraits faits sur la page : c'est un réglage.
- Règle 4 du §17.4 (dire une fois qu'un retrait en attente a abouti) : pas dessinée.

**Non essayé** : texte agrandi, petit téléphone, vrai lecteur d'écran.

Captures refaites par `generer-envois.py`. `envois-4` garde la trace de la comparaison montrée ; `envois-6` montre la version retenue.

## 4. La coloration, un kit (`TE28-D34`, `TE212-E10`) — prête à intégrer

**Décidé** : un kit dont les éléments s'emploient ensemble suit la règle de la palette (`TE28-D19`) : la couleur la plus défavorable, puis le détail. **Accord** : « Ok » (29/12), à « Je crée les trois planches de la coloration ? ».

- **Planches nouvelles, créées sur cette branche**, copies des trois planches de la palette : `E3-Produit-Kit`, `E3-Verdict-Kit`, `E3-Verdict-KitListe`. Même page du canevas que la palette ; titres proposés « Coloration · produit », « Coloration · verdict grossesse », « Coloration · verdict d'un élément ». À ajouter à `canvas.json` et au plan.
- **Planches existantes** : `python3 -I propositions/2026-12-28-ecrans-architecture/coloration.py adapter prototype/sources/project`, avec `--ecrire` pour modifier. Le coffret perd l'exemple « Boîte de coloration » ; la recherche mène à `E3-Produit-Kit`.
- **Essayé sur une copie** : de la recherche au produit, au verdict, à chaque élément, et retour ; le coffret ne change pas. Capture : `coloration-avant-apres.png`.
- **Limites** : couleurs d'exemple ; verdict allaitement non dessiné, comme pour la palette ; « ce type de produit en accentue les effets » à vérifier pour un produit rincé.

**Ordre d'intégration** : `aide.py adapter <dossier> --ecrire` et `allaitement-listes.py adapter <dossier> --ecrire`, dans l'ordre qu'on veut. Essayés sur les 234 planches du dépôt : aucune refusée.

## 5. La première ouverture sans réseau (`TE212-E2`) — prête à intégrer

**Proposé** par l'architecture, pas décidé. Même modèle que la pause : un écran à l'ouverture, un autre après un scan, qui est gardé. Capture : `sans-reseau-premiere-ouverture.png`. **Accord** : « Je crée les deux écrans : ok » (29/12).

- **Planches nouvelles, créées sur cette branche** : `E3-SansVerdict-ReseauCatalogue` et `E3-SansVerdict-ReseauCatalogueAttente`, page Étape 3, à côté de celles de la pause. Titres proposés « Pas de connexion · première ouverture sans catalogue » et « … scan en attente ».
- **Liens d'entrée à poser**, comme pour la pause : sur l'accueil, réglage « Serveur », un cas « Pas de connexion, sans catalogue » ; sur le scanner, un résultat de plus.
- **Essayé** : de l'ouverture au scan gardé et retour, retour de la connexion, quatre onglets de chaque planche. Aucune erreur.

- Phrase nouvelle, PROPOSITION : « Ficolia doit encore installer son catalogue. L'installation se fera toute seule, dès que la connexion reviendra. »
- **Écart à dire** : l'écran d'ouverture se place entre « Accepter » et le scanner, alors que le cap de l'accueil (§2, 17/10) dit que rien ne s'y intercale. L'écran de pause, déjà décidé, fait de même.
- Non montré : le réseau trop faible.

## 6. La copie de l'historique (`PR-3.14`, tâche 17) — **validé le 29/12, peut être intégré**

**Décidé** (porteuse, 29/12) : l'interrupteur ne commande que la copie sur le compte Google. L'historique peut toujours passer d'un téléphone à l'autre. Cela révise la règle du 10/12 (`D-780`).

**Décidé** (porteuse, 29/12) : l'interrupteur est allumé au départ (`D-627` tient). Le dessin éteint reste, par le réglage du prototype.

**Troisième cas, sans code de verrouillage** (sa demande, 29/12) : « Votre téléphone n'a pas de code de verrouillage : aucune copie n'est faite. », dans « Réglages » et sous l'historique (`copie-5-sans-code.png`). Un réglage de plus, « Code de verrouillage du téléphone ». Il ne se montre que si l'interrupteur est allumé. « La copie s'efface… » disparaît alors d'« Effacer l'historique ? ». Dans ce cas, le lien dit « Voir ce réglage » : le code se règle dans le téléphone (accord du 29/12).

**Ses textes** (29/12) remplacent ceux de JU-7.9 (version 4, §19.8). Repris mot pour mot, « provisoires » :
- **Réglages** (4 planches) : le nom et le texte de l'interrupteur ; « même par transfert direct » disparaît.
- **Historique** (12) : une ligne sous la liste, « En garder une copie » ou « Modifier ce réglage », vers « Réglages » ; l'historique vide.
- **« Effacer l'historique ? »** : « La copie s'efface à la prochaine sauvegarde du téléphone. », seulement si l'interrupteur est allumé. La phrase suit l'interrupteur touché.

**Script** : `copie.py adapter`, essayé avant et après `envois.py`. Captures : `copie-1` à `copie-4`, par `generer-copie.py`. `copie-historique.png` montre les textes d'avant, remplacés.

**Vérifié** : aucune fenêtre ne parle de la copie ; chaque état s'ouvre par un réglage ; liens, interrupteur et retour marchent.

**La place de la ligne sous l'historique** : tranché le 29/12, « Garder sous la liste ».

**Texte de « Réglages » raccourci** (sa règle, 29/12 : trop d'informations, c'est « suspect » et « lourd » ; le détail va dans la politique de confidentialité, pas dans les réglages). Il reste : « Elle permet de retrouver l'historique si votre téléphone est perdu, volé ou cassé. Elle va sur votre compte Google. » La deuxième phrase est une PROPOSITION. Appliqué dans `copie.py`.

**Toute la page « Réglages » en court** (« Toute la page en court », 29/12) : statistiques, « Des totaux, comme le nombre de scans. Jamais le nom d'un produit. » ; rapport d'erreur, « Pour nous aider à la corriger. Jamais le nom d'un produit. » ; un seul lien « En savoir plus », sous les deux, haut de 48 px. Dans `copie.py`. Captures : `copie-4-reglages-courts.png`, `copie-5-sans-code.png`.

**À essayer**
- « La copie s'efface à la prochaine sauvegarde » attend un essai sur un vrai téléphone (JU-7.9, §19.9).

**Limites** : la ligne de l'historique ne suit pas l'interrupteur touché dans les réglages (c'est un réglage du prototype) ; « Google » : autre texte à prévoir sur iPhone ; si les alertes sont arrêtées, la dernière phrase de l'historique vide n'est plus vraie.

## 7. « Nous écrire », urgence et détresse — **validé le 29/12, peut être intégré**

**Sa demande** (29/12), appliquée par `ecrire.py adapter` (4 planches `E6-Ecrire*`, 19 `E4-Signalement*`). Captures : `ecrire-1-nous-ecrire.png`, `ecrire-2-signalement.png`, par `generer-ecrire.py`.

- **Urgence et détresse, DÉCIDÉ le 28/12** : l'encadré « Ficolia ne peut pas répondre à une urgence… » part des deux formulaires. Juste au-dessus du bouton d'envoi : « Les messages ne sont pas lus tout de suite. En cas d'urgence : 15 ou 112. En cas de détresse : 3114, gratuit, jour et nuit. » Il reste aussi au-dessus de « Réessayer ». Les trois numéros s'appellent d'un toucher.
- **« Nous écrire », textes provisoires** : « Choisissez une adresse que personne d'autre ne lit. » ; « Votre adresse sert à vous répondre. Ficolia l'efface, avec votre message, 30 jours après le dernier échange. » (`D-795`) ; à la fin, « L'e-mail aura pour objet « Réponse à votre message ». »
- **Retiré** : « Ficolia vous répond par e-mail. », en haut de « Nous écrire », déjà dit sous l'adresse (accord du 29/12).
- **Essayé** : les deux formulaires, l'envoi, l'échec, « Corriger l'adresse ». Aucune erreur. Les scripts passent dans les deux ordres.
- **Limites** : les numéros sont des liens dans une phrase, plus petits que 48 px ; avec des photos jointes, cinq lignes précèdent « Envoyer », et « En savoir plus » passe sous le pli.

## 8. L'écran d'avant les photos, en court — **validé le 29/12, peut être intégré**

Demande du 29/12 : « Dessiner plus court ». Sa réponse, devant les captures : « Prendre la courte ». Les textes restent provisoires, à relire par l'avocat. Suite de sa règle : trop d'informations, c'est lourd ; le détail va dans la politique de confidentialité.

- **Produit** : « Ficolia ne donne pas de verdict à partir de ces photos. Elles servent à ajouter ce produit, puis sont effacées. »
- **Signalement** : « Vos photos servent à corriger la fiche, puis sont effacées. » (remplacé au §10)
- **Les deux** : « Une photo où l'on ne voit que l'emballage peut être gardée et montrée à la marque, même si vous retirez votre envoi. » Puis « En savoir plus ».
- **Ce qui part** vers la politique de confidentialité : la durée ; « comme preuve, sans lien avec vous » ; la raison (la liste doit être lue et vérifiée) ; le code-barres, envoyé aussi. Le retrait depuis l'historique reste dit à la fin de l'envoi.
- **Script** : `photos-court.py adapter`, 13 planches `E4-Photo*`, aucune refusée ; rendus sans erreur, liens identiques. Capture : `photos-court.png`.

## 9. Le premier catalogue ne s'installe pas (`TE212-E3`) — **validé le 29/12 (« Ok »), planches créées, à intégrer**

**Proposé** par l'architecture, pas décidé. Deux raisons, dites chacune (`T-512`), à l'ouverture puis après un scan. Capture : `catalogue-echec.png`, par `catalogue-echec.py captures`. Textes provisoires :
- **Pas assez de place** : « Ficolia ne peut pas installer son catalogue. Libérez un peu de place sur votre téléphone, puis réessayez. » Bouton « Réessayer l'installation ».
- **Le catalogue n'est pas installé** : « Il est mal arrivé sur votre téléphone. Ficolia réessaie toute seule. » Pas de bouton, comme pour la pause.
- Après un scan, le texte et la carte de `E3-SansVerdict-CatalogueAttente`, inchangés.

**À savoir**
- Pas de figue animée : le récit s'arrête à ses six écrans (brief, §2).
- **`D-528` à essayer** : sur un téléphone plein, peut-on encore enregistrer un scan ? Sinon, « Votre scan est bien enregistré » serait faux (TE-5.4).

**Planches créées sur cette branche**, page Étape 3, à côté de celles de l'installation : `E3-SansVerdict-CatalogueEchec` (« Le catalogue ne s'installe pas · première ouverture ») et `E3-SansVerdict-CatalogueEchecAttente` (« … · scan en attente »). Un réglage donne la raison.
**À faire par la session principale**
- `catalogue-echec.py recherche <dossier>` : `E2-Recherche-SansCatalogue` donne la même raison. Deux phrases, PROPOSITION : « Pas assez de place sur votre téléphone. Ficolia doit encore installer son catalogue : la recherche par nom sera possible ensuite. » ; « Le catalogue est mal arrivé. Ficolia réessaie toute seule : la recherche par nom sera possible ensuite. »
- Liens d'entrée : sur l'accueil, réglage du service, un cas de plus ; sur le scanner, un résultat de plus.
- Les deux planches dans `canvas.json`, `noms.json` et le plan.

**Essayé** : l'ouverture, le scan gardé, la recherche et sa raison, « Réessayer l'installation », dans les deux raisons. Aucune erreur.

## 10. « En savoir plus sur vos données et vos droits » — **décidé le 29/12, 20 h 37, à intégrer**

Un même lien, à trois endroits, vers la politique de confidentialité (pas encore écrite, `T-543`) : « Réglages » (il remplace « En savoir plus ») ; avant les photos, produit et signalement, sous le texte court ; « Nous écrire », sous la phrase sur l'adresse. Raison : un texte court suffit s'il dit à quoi servent les données, qui en est responsable et que la personne a des droits, le reste étant à un geste ; il ne manquait que les droits.

- **Script** : `droits.py adapter`, 40 planches (4, 13, 4 et 19), aucune refusée. Captures : `droits.png`, `droits-signalement.png`. Liens hauts de 48 px, essayés à chaque endroit.
- **Le signalement** (« Faire les deux », 29/12) : le même lien sur le formulaire (19 planches) ; avant les photos d'un signalement, « Ficolia utilise vos photos pour corriger la fiche, puis les efface. » remplace « Vos photos servent à corriger la fiche, puis sont effacées. », qui ne disait pas qui est responsable.
- **Le formulaire en court** (« Raccourcir ce texte », 29/12) : « Ficolia utilise votre signalement pour corriger la fiche, puis l'efface. », puis « Vous ne recevrez pas de réponse. », inchangé. La durée part dans la politique de confidentialité ; le retrait reste dit à la fin de l'envoi.

## 11. Numéros d'aide dans un volet, et désinstallation — **validé le 01/01, à intégrer**

Source : JU-7.9, version 10, §26. Le rendu du 30/12 (une ligne par cas au-dessus d'« Envoyer ») est **refusé** le 01/01 : « non c'est trop lourd, je n'aime pas du tout le rendu. » Puis, à « Ce qui manque pour la finir » : « vas y fait tout ». `aide.py adapter`, 27 planches. Captures : `aide-1-numeros.png`, `aide-2-effacer.png`.

- **« Nous écrire » (4) et signalement (19)**, au-dessus du bouton d'envoi : « Les messages ne sont pas lus tout de suite. », puis un lien, « Besoin d'aide maintenant ? » (PROPOSITION). Il ouvre un volet : « En cas d'urgence », 15 ou 112 ; « En cas de détresse », « Gratuit, jour et nuit », 3114 ; « En cas de violences », « 119 si vous avez moins de 18 ans », 3919 ou 119. Les mots sont les siens, disposés en lignes.
- **Les numéros** : 64 × 48 px au moins. Un appui ouvre le téléphone, numéro déjà écrit ; l'appel ne part pas tout seul.
- **« Effacer l'historique ? »** (4 planches de réglages) : « Ne désinstallez pas l'application avant. », copie activée seulement.
- **Abandonnée** : la phrase de « Message envoyé » sur les mots de passe et les paiements.
- **Essayé** : ouvrir, fermer, message gardé ; 390 × 844, 360 × 640, texte du volet à 200 % (il défile) ; rien ne déborde.
- **Effet utile** : sur « Nous écrire », le lien vers les données et les droits se voit maintenant en entier à l'ouverture. Sur le signalement, il reste sous le pli.
- **Limite** : un appui de plus pour voir les numéros. Révise la décision du 28/12 (numéros au-dessus du bouton) et celle du 29/12 (trois boutons).

## 12. Le verdict allaitement d'une palette et d'un kit (`TE28-D19`, `TE28-D34`) — **validé le 01/01, à intégrer**

La ligne « Allaitement » menait à un lait corps d'exemple. `allaitement-listes.py`. Capture : `allaitement-listes.png`.

- **Planches créées sur cette branche**, page Étape 3, à côté de celles de la grossesse : `E3-Allaitement-Palette`, `E3-Allaitement-PaletteListe`, `E3-Allaitement-Kit`, `E3-Allaitement-KitListe`. À ajouter à `canvas.json`, à `noms.json` et au plan.
- **`adapter`** : `E3-Produit-Palette` et `E3-Produit-Kit` y mènent ; l'étiquette « mène à un exemple » part.
- **Même modèle que la grossesse** : en haut, le niveau de la liste la plus défavorable ; une ligne par liste. Phrases de la ligne allaitement. Niveaux fictifs, les mêmes qu'en grossesse.
- **« Produit parfumé »** : la case d'`E1-Allaitement`, sur une liste jaune qui contient du parfum. Rien sur le mamelon : cette case ne vaut que pour les soins du corps.
- **Essayé** : du produit à chaque liste, aux ingrédients, au signalement, et retour. Aucune erreur.
- **Dépend d'un choix ouvert** : la fin de phrase d'une teinte de palette et la raison de la coloration (petites corrections, point 3 ; toxicologue). À appliquer aussi à ces quatre planches.
- **Limite** : les ingrédients ouverts sont ceux d'un produit d'exemple, comme en grossesse.

## 13. Repéré le 28/12 au soir, pas encore traité

Décidé, dans le fichier de fin de TE-2.12 :
- **La question du type de produit** sort du lancement (`TE28-D37`) : les planches `E3-Question*` restent, pour après. Leurs liens depuis la recherche sont à revoir.

Captures refaites par `generer-pause.py` et `generer-recherche.py`.
