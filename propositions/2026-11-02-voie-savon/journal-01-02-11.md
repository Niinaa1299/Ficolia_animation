# Journal des 01 et 02/11 : ce que la porteuse a tranché

Séance de reprise sur le canevas de travail « ficolia - prototype_vTravail » (https://claude.ai/artifact/FB6cC6xawyir9Y1QwCYosb). Ce journal reprend les choix de la porteuse, avec le commit qui les applique. Les numéros de décision (218 et suivants) restent à attribuer dans la note de reprise : ce journal n'en donne pas.

## Choix appliqués

| Choix | Ses mots | Date | Commit |
| --- | --- | --- | --- |
| Le canevas neuf devient le canevas de travail ; l'ancien reste une archive | « ok maintenant cet artéfact est notre canevas de travail » | 01/11 | `e70aa19`, `e50b70a` |
| Planches non reprises : les 8 anciennes de l'étape 1, et Main, A à D | « non on ne les reprend pas » | 01/11 | — |
| Cases de la ligne allaitement en largeur partagée par défaut | (31/10) | 01/11 | `217fea9` |
| L'idée 5 « à plat » sur les 10 listes d'ingrédients vivantes | « parfait » | 01/11 | `6caac47` |
| « Réessayer » ramène à l'écran d'où l'on vient ; « Accès à la caméra » marqué comme action du téléphone | « ok » | 01/11 | `f77b5fa` |
| Bandeau grisé avec son motif quand le verdict n'est pas établi | « reporter dans un bandeau grisée "évaluation incomplète" et si il y a d'autres types d'évaluation partielle inscrire le bon motif » | 01/11 | `478bd19` |
| Décision 217 appliquée : la ligne allaitement dans le parcours principal (étapes 1, 2, 5), recherche comprise | « go », puis « ok » | 01/11 | `092aafd` |
| Écart minimal de 24 px avant « Ce n'est pas ce produit » ; l'arc dans Fondations et Polices | « go » | 01/11 | `79a1011`, `8e237e3` |
| L'ouverture et l'accueil en deux écrans (4 planches) | « 1et 2 OK » | 02/11 | `47089e6` |
| Écrans produit défilants en texte agrandi, barre d'onglets fixe en bas (`T-220`) | « oui traite le », puis « 1et 2 OK » | 02/11 | `0cfec0c` |
| Renvoi « Crevasses » : **première lecture** (voir ci-dessous) | « ok » | 02/11 | aucun : c'est le comportement du prototype |
| Troisième voie du savon publiée, pour le test hors cible (voir ci-dessous) | « ok » | 02/11 | `4259d83`, `78a5c92` |

« Palette Ficolia — contrôle-html.zip » (racine du dépôt, déposé le 01/11 ; une seule planche, `D-Accent.dc.html`) : « Garde là dans le dépot mais ne l'affiche pas sur l'artefact » (02/11). Il reste dans le dépôt, hors de `prototype/sources/`, et n'est pas publié sur le canevas.

Modification faite par la porteuse sur la page, rapatriée (R3) : la page « Étape 1 — sans animation » s'appelle « Étape 1 » (`37a99a1`, 02/11).

## Le renvoi « Crevasses » : première lecture

Le renvoi s'affiche sur un soin des mamelons (produit à l'attribut) qui n'est pas vert, dont l'évaluation est incomplète, ou qui porte une mention (`D-214`, étape 7). Une condition compte comme une mention (décision 170). Un soin des mamelons vert et parfumé reçoit donc le renvoi, parce que le parfum est une condition.

- C'est le seul cas où les deux lectures divergent. L'autre lecture s'appuie sur `D-272` (l'élément ② n'est pas une mention) ; elle n'aurait pas montré le renvoi sur ce produit.
- `O-65`, cité par la proposition PR-1.5, n'est pas dans le registre v6.7 du dépôt : le fichier du 30/10 reste introuvable. À relire quand il revient.
- À tracer au registre, dans la discussion de méthodologie.

## La troisième voie du savon (PR-1.6)

**Publié le 02/11** (versions 30 et 31 du canevas) :
- `E6-Fiche-ToiletteSeins` (nouvelle planche, étape 6, troisième rangée) : la phrase de la condition savon validée le 17/10, « Selon les recommandations professionnelles, la douche habituelle suffit : nettoyer les mamelons avant ou après une tétée complique inutilement l'allaitement. », source « ANAES, 2002 · [référence à vérifier] », le rappel général et des sections à rédiger. Texte provisoire, pour le test hors cible.
- `EA-Verdict-Gel` : un nettoyant **vert ou jaune** renvoie à cette fiche, sous la même forme que le renvoi « Crevasses » (le petit rond sur la photo par défaut). Jamais sur « Évaluation incomplète », ni sur l'orange ou le rouge. Le renvoi « Crevasses » est inchangé ; les deux ne se rencontrent pas, un nettoyant n'ayant pas l'attribut.

**Sur quels produits** :
- *Dans l'application* : les nettoyants de la condition savon (`D-262` ; `D-266`, groupe 12). Ce sont le gel douche, le savon solide corps, le produit moussant pour le bain, le gommage corps et le savon liquide. Leur sont rattachés : le savon liquide pour le corps et l'huile de douche, ainsi que le produit 2 en 1 cheveux et corps (`T-495`), qui vont au gel douche ; les sels et huiles de bain, qui vont au produit moussant ; le savon solide pour les mains, qui va au savon solide corps. Exclus : le lavant intime, les nettoyants et gommages visage, l'eau micellaire, les démaquillants, le shampoing et les lingettes nettoyantes corps.
- *Dans le prototype* : un seul produit porte ce profil, le « Gel douche surgras » de l'étude de la ligne allaitement. Seule la planche `EA-Verdict-Gel` montre donc le renvoi. Le parcours principal (le lait corps) ne le montre jamais.

**Limites, à ne pas perdre de vue** :
- **Tension avec la décision 168**, maintenue par la 183. Le 17/10, la porteuse a écrit que la condition savon « n'a rien à faire ici […] meme pas en pop up ». Un lien sur le verdict revient en partie sur ce choix. Son « ok » du 02/11 porte sur la publication pour le test hors cible, et la 168 n'est pas annulée pour autant. À trancher après le test.
- **Écart au registre** : `D-262`, `D-265` et `D-266` gardent la condition savon sur le verdict, alors que le prototype l'a remplacée par un lien vers une fiche. À réviser dans la discussion de méthodologie, avec `T-605`.
- **Le lien ne vit que sur `EA-Verdict-Gel`.** Les autres planches du même gabarit (`EA-Verdict-Gel-Source`, `EA-Verdict-Lait-*`, `EA-Verdict-Baume-*`, `E*-Allaitement`…) n'ont pas reçu la logique. Si l'on y choisit « Gel douche surgras » dans les réglages, le renvoi n'y paraît pas. Rien de faux ne s'affiche, mais c'est incomplet. À étendre si le test le retient.
- **La fiche s'ouvre aussi depuis le menu** (porteuse, 02/11 : « OUI », à « J'en fais un lien ? »). Dans « Bonnes pratiques par thème », la ligne « Toilette des seins » était marquée « à écrire » sans être un lien ; elle mène désormais à la fiche, comme « Crevasses ». La fiche reste un texte provisoire, et c'est la fiche elle-même qui le dit.
- **Source à vérifier** : l'ANAES 2002 est ancienne, sans grade et au conditionnel (`L-77`). Il faut vérifier, avant toute publication publique, qu'aucun texte plus récent de la HAS ne la remplace (`T-606`, `T-581`).
- **Le texte final** revient au toxicologue et à la porteuse.

## 02/11, fin de matinée

Les commits `23c0a20` et `a3c25f0` sont datés à tort « 03/11 » dans leur message : c'était le 02/11.

| Choix | Ses mots | Commit |
| --- | --- | --- |
| Piste (a) de la question du type reliée (décision 184) : 12 scanners (résultat simulé « Produit reconnu, type suggéré (piste a) ») et 5 écrans de recherche (lien de prototype sous celui de l'option (b)) ; l'option (b) reste | « ok pour tout » | `23c0a20` |
| « Mettre à jour » mène à « Après la mise à jour », pour le prototype ; la note dit que le vrai bouton ouvre le magasin d'applications | « ok pour tout » | `23c0a20` |
| « Accepter » (ouverture et accueil, 4 planches) mène à la demande de caméra (`T-232`) | « ok pour tout » | `23c0a20` |
| Étape 8 : lancée dès que le registre v6.9 est dans le dépôt | « on le lance des que le regstre v6.9 est dans le dépot » | — |
| Tenue du slogan : **2 s**, validée (« 3s c'est trop long ») ; la porteuse a changé le réglage par défaut de `E1-Ouverture-Arbre` sur la page, rapatrié dans le dépôt (R3). Les trois autres planches au même réglage (`-Reduit`, `E1-Accueil-Bienvenue`, `-Conditions`) restent à 3 s : question posée. Règle la question 10 du 31/10 et le fil `778d3ee5` de l'ancien canevas | « slogan 2s c'est validé, 3s c'est trop long. changement fait manuellemnt » (commentaire sur la page, 02/11) | voir le commit de ce rapatriement |
| Tenue du slogan à **2 s** aussi sur `E1-Ouverture-Arbre-Reduit`, `E1-Accueil-Bienvenue` et `E1-Accueil-Conditions` (réglage par défaut, comme la retouche de la porteuse sur `E1-Ouverture-Arbre`) ; « 3 s », « 4 s » et « Aucune » restent dans le réglage | « oui passe les à 2s » (fil `b2bd2428`, 02/11 au soir) | voir ce commit |
| Police du logo : 29LT Riwaya Informal, sous licence ; gardée pour le prototype ; une police gratuite à trouver pour le lancement. Complète `T-636` et `T-558` (à inscrire). Aucun fichier de la police dans le dépôt ni sur le canevas (vérifié) | « la police est sous-licence : 29lt riwaya informal / Pour l'instant sur le prototype on garde celle-ci, mais je vais devoir en chercher une gratuite. » (fil `0940e8c9`) | — |
| Mentions de la ligne allaitement et leurs explications à reformuler : propositions dans les fils (deux pistes pour les cases, explications nouvelles), choix attendu ; rien n'est posé | « Toutes les mentions sont à reformuler car elles ne sont toujours pas clair pour un user tiers. » ; « Les explications aux mentions sont aussi à reformuler car pas comprise du premier coup par un user tiers. » (fils `111f9ffa`, `8b340b1d`) | — |
| Mentions de la ligne allaitement : **piste A retenue, pas de phrases entières** ; problème relevé : « Produit présent à la tétée » se lit comme une affirmation, et l'état, en petit gris en bas de case, se manque. Propositions 1 (l'état d'abord, en gras), 2 (un thème sans verbe pour sujet), 3 (étiquette d'état doublée d'une forme plein, demi, vide, encre seulement). 1 + 2 et 1 + 2 + 3 construites en réglage « Cases : présentation » sur `EA-Verdict-Baume-Jaune` seulement, « Actuelle » par défaut (identique au pixel près) ; choix attendu | « non pas de phrases entières, je préfère A mais […] on peut louper <évaluation incomplète> juste en dessous » ; « montre moi ce à quoi peut ressembler 1 et 2 ensemble // 1 et 2 et 3 » (fil `111f9ffa`) | voir ce commit |
| Explications du volet (ligne allaitement) : **1 et 2 retenues** ; 3 « trop alambiqué », 4 et 5 à commencer par « Ce verdict ne tient pas compte… » : nouvelles versions proposées, choix attendu. Parfum : sa seule raison est M14 (`D-126`, `D-261`), pas la toxicité (zone de tétée : `D-276`) ; « un parfum peut couvrir cette odeur » n'a pas de source rattachée : version conforme à `D-261` et version explicite à valider (`T-604`) | « 1. ok 2. ok 3. non trop alambiqué 4. mauvaise syntaxe […] 6. c'est la seule raison du flag parfum ? » (fil `8b340b1d`) | — |
| Lien vers la fiche « Toilette des seins » (verdict du gel douche, « Bonnes pratiques ») : **validé, à éprouver lors des tests** (`PR-1.7` ; A-FAIRE 2.7) ; le test hors cible le met à l'épreuve | « 2.7 oui vaut validation à éprouver lors de tests » (conversation, 02/11 au soir) | — |
| Les trois planches marquées « À SUPPRIMER » (`E3-Scan-Avant`, `E6-APropos`, `E6-BonnesPratiques`) supprimées par la porteuse sur la page ; rapatrié (R3) : sources retirées, `canvas.json` enregistré à l'octet près (version 1793655937-3183 ; seul changement : ces trois entrées). Aucun lien ne visait ces planches. Il reste 188 planches. `outils/verifier-liens.py` reconnaît aussi `onClick`, l'écriture de l'éditeur de la page | « c'est bon » (conversation, 02/11 au soir) | voir ce commit |
| Version de test (2.8) : un fichier HTML avec commentaires, **sans passer par claude.ai** ; commentaires reçus par **un formulaire Google** ; diffusion par **un lien en ligne**. Construction **reportée** jusqu'à la fin des retouches du prototype. Notes pour plus tard : servir des écrans copiés (le moteur relit sa propre page, une page fabriquée en mémoire ne marche pas) ; régler « Statuts des textes » sur non, « Animation » sur « Lue une fois », « Lecture de l'ouverture » sur « Une seule fois », « Animations » sur « Selon le téléphone » ; ne copier que les écrans atteignables depuis les parcours ; Babel vient d'un CDN | « je veux un fichier hmtl avec la possibilité de mettre des commentaires sans que l'user passe par claude.ai » ; « par un formulaire Google » : « oui » ; « par un lien en ligne » : « oui » ; « non lance pas maintenant on a pas fini de peaufinner le prototype » | — |
| Recherche, état « Sans connexion » (les cinq copies du gabarit) : la barre de recherche reste (titre, libellé, champ), les messages passent en bas, au-dessus de la barre d'onglets. Champ **grisé et inactif** par défaut (proposition de Claude : la recherche par nom ne marche pas sans connexion, et un champ actif ferait monter le clavier sur les messages du bas), relié au message par `aria-describedby` ; réglage « Sans connexion : champ de recherche » avec « Actif » pour comparer | « quand on change le tweak en sans connexion de l'écran recherche, il n'y seulement les messages d'erreurs sans la barre de recherche. garder la barre de recherche, et mettre les messages en bas » (fil `99641baa`) | voir ce commit |
| Retouches de la porteuse sur la page, rapatriées (R3, version 1793657393-3e7e, relue en 1793657691-605a) : `E1-Aide-Echelle`, texte du conseil de l'échelle par défaut : « Ce repère situe le produit sur quatre niveaux, de « sans signal identifié » à « incompatible ». » (au lieu de « du moins au plus préoccupant ») ; `E1-Verdict` : contenu identique, seule l'écriture a été réécrite par l'éditeur de la page. Aucune autre planche n'a changé (comparaison des 188 tailles) | (retouches sur la page) | voir ce commit |
| Réponses de la porteuse à A-FAIRE : 1.2 planning mis à jour (« c'est fait ») ; 1.3 ancien canevas : « ne plus tenir compte de l'ancien canevas même si des fils y restent ouverts » ; 1.6 numérotation des décisions des 01 et 02/11 : « oui d'accord » ; 2.8 « traité » (d'abord écrit « 2.6 », corrigé : « c'était 2.8 ») ; 3.1 icône verdict allaitement : « rien oublié ça a été traité » ; 3.4 taille de l'arc : « laisse comme ça » ; 3.5 décisions 206 à 209 : accord confirmé (« oui ») ; 3.13 à 3.16 validation des étapes 5, 6, 7 et de l'échelle : « ok fait » | (conversation, 02/11 au soir) | — |
| Phrase de la bulle de l'échelle (3.3) : « Ce repère se lit de gauche à droite : quatre niveaux, de « sans signal identifié » à « incompatible ». » (Proposition), par défaut sur `E1-Aide-Echelle` et `E1-Aide-Info` (réglage « Texte du conseil de l'échelle »), espaces insécables autour des guillemets et avant les deux-points ; l'arc va bien du niveau 1 (à gauche) au niveau 4 (à droite) ; la phrase de la porteuse et les autres restent au réglage. Le sens de lecture est doublé par les noms des deux extrémités (WCAG 1.3.3) | « inclure le fait que l'échelle se lit de gauche à droite. » | voir ce commit |
| Retouche de la porteuse sur la page, rapatriée (R3, version 1793658254-4b79) : `E2-Recherche-Aucun`, réglage « Sans connexion : champ de recherche » par défaut sur « Actif » (seul changement ; aller-retour par `preparer-publication.py` identique à l'octet). Les quatre autres copies restent « Grisé, inactif » : question posée (A-FAIRE 3.6b). Sa question « sur téléphone ? » : oui, le clavier n'existe que sur téléphone ; l'argument du clavier qui cache les messages était trop fort (en Flutter, l'écran se réduit par défaut au-dessus du clavier) | (retouche sur la page) ; « sur téléphone ? » | voir ce commit |
| Recherche sans connexion (décision 251) : champ actif par défaut sur les cinq copies ; l'écran ne montre que le message de connexion, au réglage « Sans connexion : le message » (« Pas de connexion. Réessayez quand le téléphone sera de nouveau connecté. » par défaut, « La recherche par nom demande une connexion. Réessayez quand le téléphone sera de nouveau connecté. », et l'ancien texte) ; le paragraphe de la décision 201 retiré par défaut, gardé au réglage « Sans connexion : messages affichés » (revient sur la 201, à confirmer) ; bouton « Effacer » quand on a tapé. Vérifié par une saisie réelle : ni « Aucun produit », ni « Scannez », ni « En attendant » ; autres états inchangés au pixel près. Le message du commit `d2e92f9` annonce aussi la mise à jour d'A-FAIRE, de la note et du journal : elle a échoué (erreur de script) et a été faite dans le commit suivant | « 3.6b on peut taper dans la barre de recherche, mais avec juste le message "pas de connexion, réessayer dès que la connexion est de retour" (un truc dans le genre mieux formulé) pas "aucun produit ne correspond à cette recherche" car c'est factuellement faux ni le message scannez le code-barres etc ... » | `d2e92f9` |
| 3.6c (étiquette « Texte provisoire » sur « aucun résultat ») : sans objet ; 3.6d (bulle de l'échelle en texte agrandi) : au contrôle final ; 3.7 (fil `0bf17029` de l'ancien canevas) : sans objet | « 3.6c : on s'en fout en haut en bas rie ne change » ; « 3.6d : contrôle final » ; « 3.7. je ne vois pas de quel écran tu parles » | — |
| 03/11 : `E2-Recherche` et `E2-Recherche-Aucun` enregistrées depuis la page (version 1793744101-0fd6) : l'éditeur a seulement réécrit une apostrophe (`&#39;` en `'`) dans le nom d'un réglage ; rapatriées (R3), aller-retour identique à l'octet. Les 186 autres planches et l'index : identiques au dépôt (tailles) | (enregistrement depuis la page) | voir ce commit |
| 03/11, décision 252 : nouvelle planche `E2-Recherche-HorsLigne` (« Rechercher · sans connexion », étape 2, troisième rangée, x 0, y 1928 ; copie de `E5-Recherche-HorsLigne`, qui s'ouvre sur l'état « Sans connexion ») ; sur les six planches de recherche, l'animation « pas de connexion » du récit (vidéos validées le 12/10, déjà dans la réserve du canevas : `pas-de-connexion_couleurs` et `_gris`) entre la barre et le message, décorative ; réglages « Sans connexion : animation » (en boucle sur le canevas, lue une fois comme dans l'application, image fixe) et « Animation des écrans de connexion » (couleurs, gris). Vérifié : vidéo jouée, image fixe au réglage et quand le téléphone demande de réduire les animations, saisie possible, aucun « Aucun produit » ; aucun lien cassé. Limites : la nouvelle planche double `E5-Recherche-HorsLigne` (même gabarit, une sixième copie à tenir cohérente) ; aucun lien du prototype ne mène encore à l'état sans connexion | « on garde actif avec une planche dédiée + animation pas de connexion // en image fixe à décider plus tard » | voir ce commit |
| 03/11, décision 253 : sur les six planches de recherche, réglages par défaut « Animation des écrans de connexion : Gris » et « Sans connexion : animation : Image fixe » (la dernière image grise, queue tombante) | « Version grise du filigrane avec la queue tombante c'est mieux » (lu comme portant sur l'écran sans connexion, dont elle venait de voir les captures) | voir ce commit |
| 03/11, décision 254 : `E3-Verdict-TypeNonPrisEnCharge` (copie de `E3-Verdict-TypeNonPrecise`, réglage « Raison » sur « Type de produit non pris en charge »), étape 3, x 3290, y 964, à côté des planches du type ; texte existant « Ficolia ne sait pas évaluer ce type de produit. » ; produit d'exemple inchangé (le lait corps) | « 3.19 oui planche dédiée » | voir ce commit |
| 03/11, décision 255 : « deux retours manquants » abandonnés ; la porteuse testera une fois tous les écrans modélisés et reliés (A-FAIRE 3.21a) | « 3.21 à abandonner, on vérifiera une fois que tous les écran seront modéliser et que tu auras tout relier. je ferai un test » | — |
| 03/11, décision 256 : le renvoi « Toilette des seins » (nettoyant vert ou jaune) porté de `EA-Verdict-Gel` sur `E1-Allaitement`, `E2-Allaitement`, `E5-Allaitement-Reevalue`, `E5-Allaitement`, `EA-Verdict-Baume-Incomplet`, `EA-Verdict-Baume-Jaune`, `EA-Verdict-Baume-Vert`, `EA-Verdict-Baume-ZoneIncomplete`, `EA-Verdict-Gel-Source`, `EA-Verdict-Lait-Orange`, `EA-Verdict-Lait-Sous`, `EA-Verdict-Spray`, par la même transformation (vérifiée : appliquée à `EA-Verdict-Gel-Source`, elle redonne `EA-Verdict-Gel` hors réglages). Non touchées : les traces `EA-Verdict-Baume-RenvoiLien`, `-Gel-Icones`, `-Lait-Drapeau`, `-Renvoi-Panneau`, `-Renvoi-Photo`, `-Renvoi-Rond`, et `EA-Verdict-Spray-Icones` (« À SUPPRIMER »). Vérifié : états par défaut inchangés au pixel près ; avec le gel douche, le lien mène à `E6-Fiche-ToiletteSeins` sur les 13 planches ; le baume garde « Crevasses » ; le gel douche orange n'a pas de renvoi | « 3.22 "retient le voie du savon" c'est à dire ? renvoi aux pages bonnes pratiques ? si c'est le cas, oui pose le renvoi sur les autres planche du meme modèle de verdict » | voir ce commit |
| 03/11 : le paragraphe « En attendant, vous pouvez scanner… » (décision 201) reste retiré de la recherche sans connexion ; `EA-Verdict-Spray-Icones` (« À SUPPRIMER ») reste en place, rien n'est supprimé | « on laisse » (réponse aux deux questions ; lecture de Claude) | — |
| 04/11, contrôle R3 (version 1793786681-7685, les 189 planches relues et comparées octet par octet) : la porteuse a supprimé `EA-Verdict-Spray-Icones` sur la page ; rapatrié (source retirée, `canvas.json` enregistré à l'octet ; seul changement de l'index). Aucune autre planche n'a changé ; aucun lien ne visait cette planche | (suppression sur la page) | voir ce commit |
| 04/11, décision 257 : `E6-Fiche-Crevasses`, nouvelle section « Sur le mamelon et l'aréole » : « Un verdict de Ficolia vaut pour l'usage prévu du produit. Il ne dit rien d'un produit appliqué sur le mamelon ou l'aréole s'il n'est pas fait pour cette zone. » (Proposition), après les sections à rédiger | « ok » (à la piste B de 3.9) | voir ce commit |
| 04/11, décision 258 : 3.17, « A et C » ; C (la page « J'ai déjà utilisé ce produit ») attend, comme 3.18 | « A et C » ; « pas maintenant on termine de peaufiner les ecrans existants puis on passera aux nouveaux » | — |
| 04/11, décision 259 : sur les 19 planches du signalement, l'état « Réaction » reçoit un encadré bleu d'information avant le cadre du portail : « Si la réaction est forte ou ne passe pas, appelez le 15 ou le 112. » (les numéros sont des liens d'appel) et « Pour toute question, parlez-en à un professionnel de santé. » ; les autres états des planches sont inchangés au pixel près | « professionnel de santé » (au lieu de « médecin ou pharmacien ») | voir ce commit |
| 04/11, 3.8 : réglage « Panneau « source » : présentation » sur `EA-Verdict-Gel-Source` (« Actuelle (quatre champs) » par défaut, « Phrase rédigée (proposition, 04/11) ») ; chaque source reçoit sa phrase et l'indication d'un lien officiel stable (`D-94`) : l'ANAES oui, Schaal et Marlier non (des articles, pas une source officielle) ; la vue actuelle est inchangée au pixel près | « ok montre la capture » | voir ce commit |
| 04/11, décision 259 revue : l'encadré bleu en tête de l'écran « Réaction » est retiré ; le cadre dit, dans l'ordre, « Merci de nous le dire. », « Nous sommes désolés que cela vous soit arrivé. », « Pour toute question sur cette réaction, parlez-en à un professionnel de santé. Si elle est importante ou ne passe pas, le 15 et le 112 répondent à toute heure. » (numéros en liens d'appel), « Votre réaction compte : … », puis le portail ; sur les 19 planches du signalement, autres états inchangés | « pas trop alarmiste ? », puis « ok » à la version recommandée | voir ce commit |
| 04/11, retouches de la porteuse sur la page, rapatriées (R3, version 1793801431-64b5, comparaison octet par octet) : `EA-Verdict-Lait-Sous`, dans le volet d'une case, l'explication remplacée par « Des études sur les nouveaux-nés montrent que ... c'est pour cela que ... » (ce bloc est commun à toutes les cases de la planche) ; `EA-Verdict-Lait-Orange`, sujet de la case du mamelon : « Zone du mamelon et aréole non évaluée ». L'éditeur de la page a aussi réécrit l'écriture des deux planches. Aucune autre planche n'a changé | (retouches sur la page) | voir ce commit |
| 04/11, décision 260 : `EA-Verdict-Lait-Sous`, le volet reprend l'explication de chaque case (le texte posé sur la page valait pour toutes) ; celle du parfum prend la forme de la porteuse : « Des études sur les nouveau-nés montrent qu'ils se guident vers le sein à son odeur, c'est pour cela que Ficolia signale un produit parfumé. » (Proposition ; « nouveau-nés », sans « x ») ; sous le texte, « Source : Schaal et Marlier » reste le lien, suivi de « ([année à préciser]) », puis l'étiquette « Proposition ». Écart à `D-52` et `D-270`, signalé dans le fil | « à compléter avec la date de la source entre parenthèse à coté du lien cliquable comme sur l'écran » (fil `478d884c`) | voir ce commit |
| 04/11, décision 261 : `EA-Verdict-Lait-Orange`, la case du mamelon perd son état (« non évalués ») : une seule étiquette, en gras | « supprime non évalués en bas. on laisse la carte comme ca tout en gras au même niveau = même niveau de lecture » (fil `1c156675`) | voir ce commit |
| 04/11, décision 257 revue : la section « Sur le mamelon et l'aréole » quitte `E6-Fiche-Crevasses` (planche rendue, à l'octet, à son état d'avant le commit `cc29e3c`) ; la même phrase va dans la fiche méthode, sous « [Rappel des limites de la méthode — à rédiger] », dans `E6-Methode` et dans le même gabarit des cinq autres pages juridiques (`E6-CGU`, `E6-CGU-Accueil`, `E6-Confidentialite`, `E6-Confidentialite-Accueil`, `E6-MentionsLegales`), où elle ne paraît qu'au réglage « Méthode » | « non pas ici, seulement en méthode » (fil `9d5fb425`) | voir ce commit |
| 04/11, réponses aux trois fils, sur les 13 planches vivantes du verdict allaitement : (1) plus de date à côté du lien, la source est nommée sans date, la date reste au panneau (décision 260 revue) ; l'explication du parfum dans la forme de la porteuse, partout, avec l'étiquette « Proposition » dans le volet ; (2) chaque case n'a plus qu'une étiquette en gras, le titre du volet, sauf la case du mamelon, « Zone du mamelon et de l'aréole non évaluée », dont le volet garde son titre ; l'étiquette de la case est aussi son nom pour les lecteurs d'écran (WCAG 2.5.3) ; la case suit la hauteur de son contenu (`min-height` 44 px au lieu de 116) ; sur `EA-Verdict-Baume-Jaune`, quatrième présentation « Une étiquette, tout en gras (porteuse, 04/11) », par défaut, « Actuelle (30/10) » identique au pixel près (vérifié) (décision 261) ; (3) le signal poitrine aussi dans les conditions d'utilisation, sous « [Limites de la méthode — à rédiger] », dans les six pages du gabarit juridique (décision 257) ; (4) 3.8 fermé : le panneau garde sa présentation actuelle | « 1. non on reste sur mon ancienne decision 2. oui; garde le titre actuel; oui et ajuste la taille de l'encadré 3. non aussi en CGU » ; « ma forme dans le volet fait foi » ; « ajuste la taille de l'encadré » | voir ce commit |
| 04/11, décision 262 : sur les 13 planches vivantes, les cases reviennent à « sujet · état », avec les mots de la porteuse (champs `sujetA` et `etatA`) : le sujet en texte normal, l'état en gras, à la même taille (15 px) et dans la même encre ; « Produit parfumé » sans état ; la case garde la hauteur de son contenu ; le nom pour les lecteurs d'écran est « sujet, état ». Sur `EA-Verdict-Baume-Jaune`, cinquième présentation « Sujet · état, l'état en gras (porteuse, 04/11, piste A) », par défaut ; « Actuelle (30/10) » identique au pixel près ; « Une étiquette, tout en gras » identique à l'un des deux rendus de la version 92 (la même source de la version 92, rendue deux fois, donne deux images qui diffèrent par l'anticrénelage du texte) | « Piste A : on garde les cases « sujet · état », avec des mots courants. 1. Produit présent à la tétée · **pris en compte** 2. Produit présent à la tétée · **évaluation incomplète** 3. Si le produit est appliqué sur le mamelon ou l'aréole · **pas pris en compte** 4. Inhalation du produit par le bébé · **pas pris en compte** 5. Ce qui se dépose sur la peau d'un bébé · **pas pris en compte** 6. Produit parfumé — **..** en gras » (fil `111f9ffa`, 14:52) | voir ce commit |
| 04/11, décision 263 : sur les 13 planches vivantes, les six explications des volets (textes au §2 bis de la note de reprise) ; 2 et 3 reformulées par Claude ; chaque volet porte « Proposition » ou « Texte provisoire » (réglage « Statuts des textes ») ; la trace `EA-Ingredients-Spray-Mention`, où est ancré le fil, reste telle quelle | « 1. ok 2. reformule la fin de la phrase est trop alambiquée 3. reformule 4. ok 5. phrase est construite à l'envers. mauvaise syntaxe : utilise "produit déposé sur la peau de bébé" 6. Le parfum peut couvrir votre odeur par laquelle bébé se repère pour trouver le sein. » (fil `8b340b1d`, 15:00) | voir ce commit |
| 04/11, décision 264 : sur les 13 planches vivantes, « Inhalation du produit par bébé », « Dépôt du produit sur la peau de bébé », « Application du produit sur le sein » ; une case sans état a son sujet en gras (« Produit parfumé ») ; sur le Spray, la rangée de trois cases passe de cinq lignes à quatre au plus ; « Actuelle (30/10) » de `EA-Verdict-Baume-Jaune` identique au pixel près (trois rendus sur quatre ; le quatrième diffère par l'anticrénelage, comme la même source rendue deux fois) | « 1. inhalation du produit par  bébé (sans déterminant) 2. en gras 3. Dépôt du produit sur la peau de bébé // Application du produit sur le sein » (fil `111f9ffa`, 15:04) | voir ce commit |
| 04/11, décision 265 : sur les 13 planches vivantes, explications 2 et 3 en « Texte provisoire » ; la 6 en version neutre ; case du mamelon « Application du produit sur le mamelon » ; titre de chaque volet « sujet : état » (« Produit parfumé » seul) ; « Actuelle (30/10) » de `EA-Verdict-Baume-Jaune` identique au pixel près | « OUI 2 ET 3 OK - Le parfum peut couvrir l'odeur par laquelle un bébé se repère pour trouver le sein. OK laisse 5 comme ca » (fil `8b340b1d`, 15:31) ; « oui sur le mamelon suffit aligne les » (fil `111f9ffa`, 15:32) | voir ce commit |
| 04/11, décision 266 (`D-354`) : le gel douche « Gel douche surgras, Marque essai, 500 ml » dans le parcours principal, par le scan et par la recherche. **Étape 1** : `E1-Produit-Gel` (copie de `EA-Produit-Gel`, la ligne Grossesse reliée), `E1-Verdict-Gel`, `E1-Ingredients-Gel` (liste d'exemple du gel, un ingrédient signalé, produit rincé), `E1-Allaitement-Gel` (vert, renvoi « Toilette des seins »), `E1-Ingredients-Allaitement-Gel` ; le scan simulé y mène par le réglage « Résultat » (« Produit évalué : gel douche surgras (D-354) »), ajouté aux 10 copies du gabarit du scan (les deux planches d'aide `E1-Aide-Historique` et `E1-Aide-Menu`, d'une version plus ancienne, restent telles quelles). **Étape 2** : les cinq mêmes en `E2-…-Gel` ; dans les 6 copies du gabarit de la recherche, le gel douche (p9) mène à ses verdicts, un réglage « Écran produit : produit affiché » s'ajoute, sa photo est rétablie (l'exemple « photo indisponible » passe au shampooing pour cheveux fins) ; les 9 copies de l'historique ne sont pas touchées. États par défaut des 16 planches retouchées identiques au pixel près (les planches animées comparées sur trois rendus). Non publié | « C. Les deux, pour le même produit. » : « oui » ; « go » | voir ce commit |
| 04/11, décision 266 publiée : version 98 (`1793833494-ca9f`). Avant la publication, la version en ligne (`1793832104-c08a`, mise à jour du moteur du canevas : `app.js`, `index.html`) a été comparée au dépôt : toutes les planches de même taille (les 59 à ressources par leurs copies préparées), et les 17 fichiers remplacés relus en entier, identiques octet par octet ; aucune retouche de la porteuse | « ok publie » | voir ce commit |
| 04/11, décision 267 (`D-347`) : `E3-Produit-AutreVersion`, copie de `E1-Produit` (lait corps), avec sous le nom et la marque : « Ce produit existe en plusieurs versions : les verdicts ci-dessous portent sur la plus récente que nous connaissons. », puis l'étiquette « Proposition · à soumettre à la juriste » (réglage « Statuts des textes ») ; ses deux lignes mènent aux verdicts du parcours principal ; le scan simulé y mène (réglage « Résultat » : « Produit évalué : plusieurs versions connues (D-347) », 10 copies du gabarit, états par défaut identiques au pixel près) ; non publié | « je préfère sur l'écran produit => les verdicts ci-dessous portent sur la version la plus récente dans notre base de donnée (reformule) » ; « celle ci » (la formulation 3) | voir ce commit |
| 04/11, décision 267 retouchée : la mention dans un encadré bleu, le bleu ardoise d'information du prototype (proposé le 29/10 pour le repère du parfum ; fond `#E9EFF4`, bordure `#C9D6E2`, texte `#2F4A62`, contraste 7,96:1) ; non publié | « mettre en encadré bleu » | voir ce commit |
| 04/11, décision 267 publiée : version 100 (`1793835541-94ee`) ; les 11 fichiers remplacés (10 copies du scan, l'index) relus en ligne avant, identiques octet par octet à la version 98 | « go » | voir ce commit |
| 04/11, décision 268 (`D-342`) : rien de plus au panneau de détail ; « Règles d'évaluation : version [numéro] » sous « Version du [date] » de la fiche méthode (`E6-Methode` et le gabarit des cinq autres pages juridiques, où il ne paraît qu'au réglage « Méthode » ; leurs états par défaut identiques au pixel près) | « limite B, version A » | voir ce commit |
| 04/11, décision 269 (`D-353`) : dans le bloc des conditions d'utilisation du gabarit juridique (six copies), après « Sur le mamelon et l'aréole » : « Ce que Ficolia présume des produits », deux paragraphes adaptés de `L-147` ; états par défaut des pages qui ne montrent pas les conditions identiques au pixel près | « conditions d'utilisation » : « ici » | voir ce commit |
| 04/11, décision 269 publiée en version 102 (six pages relues en ligne avant, identiques). Décision 270 (3.17 C) : `E6-Fiche-DejaUtilise` (copie de la fiche « Toilette des seins », squelette) ; section « Grossesse et allaitement » dans `E6-BonnesPratiques-Themes` ; dans les 7 copies du gabarit de verdict de l'étape 3, l'encadré « Ce produit a été réévalué. » porte le lien « J'ai déjà utilisé ce produit » quand le niveau est 3 ou 4 (états par défaut identiques au pixel près) ; `E5-Verdict-Reevalue-N3`, copie au niveau 3 ; non publié | « C + B. » : « ok go » | voir ce commit |
| 04/11, décision 270, pour comparer : `E2-Verdict-N3-Lien`, copie de `E2-Verdict-N3` (étape 2), le volet de première alerte ouvert par défaut, avec le lien « J'ai déjà utilisé ce produit » avant « Méthode » ; le gabarit du volet (une cinquantaine de planches) n'est pas touché ; non publié | « Je l'ajoute aussi, juste pour comparer » | voir ce commit |
| 04/11, décision 270 tranchée : B et C retenus, le lien du volet de première alerte non retenu ; `E2-Verdict-N3-Lien` sort des sources et de l'index (jamais publiée), rangée dans `propositions/2026-11-04-deja-utilise/` ; B et C publiés après relecture en ligne des 9 fichiers remplacés (identiques au dépôt) | « je valide b et c » | voir ce commit |
| 05/11, contrôle de début de séance : lecture du canevas possible (version `1793836961-23c9`, mise à jour du moteur du canevas) ; tailles des planches touchées depuis le 04/11 et de l'index identiques au dépôt. Décision 271 (`D-344`) : réglage « Liste d'ingrédients collée » (Aucune, A, C) dans les 6 copies du gabarit de la recherche, états par défaut identiques au pixel près ; sept planches nouvelles (`E2-Recherche-ListeA`, `E2-Recherche-ListeC`, `E2-Liste-Coller`, `E2-Liste-Type`, `E2-Liste-Produit`, `E2-Liste-Verdict`, `E2-Liste-Allaitement`) ; non publié | « oui modélise A et C » | voir ce commit |
| 05/11, décision 272 : le réglage « Liste d'ingrédients collée » devient Aucune / A / Sélecteur ; le sélecteur remplace le lien de C (6 copies, états par défaut identiques au pixel près) ; `E2-Liste-Coller` refait dans l'onglet Rechercher (sélecteur sur « Coller une liste », bouton « Coller », nom et marque facultatifs) ; `E2-Liste-Type` : champ « Rechercher un type » et groupes (Corps, Solaires, Bouche, Allaitement, à compléter) ; « Nom indiqué : Lait corps douceur » sur le produit et les verdicts ; non publié | « je vois plutôt une sorte de toggle… » ; « pas bloquant… » ; « rare qu'un nom de produit donne sa catégorie » ; « oui ils quittent le télephone » ; « oui » ; « ok » ; « pourquoi ? chacun son écran suivant le chemin emprunté » ; « ok » | voir ce commit |
| 05/11, décisions 271 et 272 publiées : version 108 (`1793861127-82dd`) ; les 7 fichiers remplacés (6 copies de la recherche, par leurs copies préparées, et l'index) relus en ligne avant, identiques à l'état publié | « ok » | voir ce commit |
| 05/11 (séance de l'après-midi), contrôle de début de séance : lecture du canevas possible (version `1793861359-fc86`) ; R3 complet, par le contenu et non par la taille : les 210 fichiers du canevas (209 planches et l'index) lus en ligne et comparés octet par octet au dépôt (les planches à ressources, à leurs copies préparées) : tous identiques, aucune retouche à rapatrier. Aucun fil de commentaire nouveau ; seul `a5b20715` reste ouvert (3.6a, ton choix attendu) | — | — |
| 05/11, décision 273 : la planche « Plan du prototype » (`E0-Plan`), qui mène à chacune des 210 autres planches, en 20 rubriques ; écrite par `outils/plan-du-prototype.py` ; non publiée | « Plan du prototype (Recommandé) » | voir ce commit |
| 05/11, décision 274 : `E4-Signalement-Allaitement`, copie du signalement dont les deux retours mènent à `E1-Allaitement` ; les 16 verdicts allaitement vivants y mènent ; états par défaut identiques au pixel près (la copie comme les 16 verdicts) ; non publié | « Copie par ligne (Recommandé) » | voir ce commit |
| 05/11, décision 275 : retour exact du signalement par la mémoire de session (48 verdicts notent leur nom, 19 signalements le relisent, le plan l'efface) ; 67 planches, toutes identiques au pixel près dans leur état par défaut (neuf rendues trois fois, rendu instable ; `E4-Signalement-Envoye` comparée animation figée) ; 34 vérifications de comportement réussies dans un montage à plusieurs cadres de même origine ; non publié | « NON CHANGE ça » | voir ce commit |
| 07/11, contrôle de début de séance : lecture du canevas possible, toujours à la version `1793861359-fc86` comparée octet par octet le 05/11 ; branche inchangée | — | — |
| 07/11, décision 276 : retour exact de « Ce n'est pas ce produit » (34 écrans produit notent leur nom, 19 signalements le relisent, le plan l'efface) ; 54 planches identiques au pixel près dans leur état par défaut (19 rendues trois fois de chaque côté, `E4-Signalement-Envoye` animation figée) ; 23 vérifications de comportement réussies, et les 34 du verdict refaites sans régression | « fais le même mécanisme pour ce n'est pas ce produit » | voir ce commit |
| 07/11, décisions 273 à 276 publiées : version 119 (`1794041171-965e`) ; 102 fichiers (2 planches nouvelles, `E0-Plan` et `E4-Signalement-Allaitement` ; 99 planches modifiées, dont 28 par leurs copies préparées ; l'index). Avant : les 100 fichiers remplacés relus en ligne, identiques octet par octet à la lecture du 05/11 (aucune retouche écrasée). Après : les 102 fichiers relus en ligne, identiques à ceux envoyés | « Vas y publie tout » | voir ce commit |
| 09/11, contrôle de début de séance : lecture du canevas possible (version `1794262634-e894`, mise à jour du moteur du canevas : traductions et fichiers du type) ; R3 complet par le contenu : les 212 fichiers (211 planches et l'index) identiques au dépôt | — | — |
| 09/11, décision 277 : la prise en main reliée au premier lancement (12 copies du scanner, `E1-Produit`, les trois bulles, le plan) ; 16 planches identiques au pixel près dans leur état par défaut, et l'écran des réglages du téléphone aussi ; 11 vérifications du tutoriel réussies, et les 34 + 23 des retours exacts refaites sans régression | « j'ai pas le tuto en première utilisation » | voir ce commit |
| 09/11, décision 277 publiée : version 122 (`1794264504-d8b9`) ; 16 planches, sans l'index ; avant, les 16 fichiers en ligne relus identiques à leur version précédente ; après, identiques à ceux envoyés | « j'ai pas le tuto en première utilisation » | voir ce commit |
| 09/11, décisions 278 et 279 : identité et retour exact de « Ce n'est pas ce produit » ; bulles Historique et Menu au premier toucher des onglets ; 189 planches identiques au pixel près dans leur état par défaut (4 planches animées rendues quatre fois de chaque côté) ; 24 vérifications réussies. **Correction de méthode** : le montage de test retrouvait les cadres par leur adresse, et relisait le premier cadre quand deux affichaient la même planche ; les vérifications « signalement neuf » des 05 et 07/11 n'étaient donc pas toutes probantes. Montage corrigé (cadre retrouvé par son identifiant) ; les 68 vérifications des 05, 07 et 09/11 refaites, toutes réussies | « ce n'est pas réglé » ; « oui première fois » | voir ce commit |
| 09/11, décisions 278 et 279 publiées : version 123 (`1794266091-f34f`) ; 189 planches (56 par leurs copies préparées), sans l'index ; avant, le canevas était encore à la version 122 (ma publication précédente, vérifiée) ; après, les 189 fichiers relus en ligne, identiques à ceux envoyés | « ce n'est pas réglé » ; « oui première fois » | voir ce commit |
| 10/11, contrôle de début de séance : lecture du canevas possible (version `1794268580-458a`) ; 211 fichiers de planches et index comparés aux tailles du dépôt (copies préparées pour les planches à ressources) : seule différence, `E4-Signalement-Detail` supprimée par la porteuse sur la page, et son entrée retirée de `canvas.json` (relu en ligne : aucune autre différence). Enregistré ; `E0-Plan` relu en ligne (identique au dépôt, empreinte comparée), régénéré sans elle (209 écrans), rendu regardé ; `verifier-liens.py` : aucun lien vers une planche absente. Décision 280 (`D-259`, la case du canevas reste). |
| 10/11, plan publié : version 125 (`1794269021-7733`), `E0-Plan` seul ; relu en ligne après publication, identique au dépôt (empreinte), `canvas.json` inchangé (celui de la porteuse). |
| 10/11, fil `0dd57caa` (« pas trouvé », puis « oui ») : le titre de `E3-SansVerdict-Source` sur la page devient « À SUPPRIMER · doublon de « Scan en attente » » (il portait le même titre que la planche vivante, « Scan en attente ») ; `canvas.json` relu en ligne avant (version 125, identique au dépôt), une seule ligne change ; le plan, qui reprend les titres, régénéré et rendu. |
| 10/11, contrôle R3 avant la décision 281 : version `1794315046-1ccd` ; `E3-SansVerdict-Source` supprimée par la porteuse sur la page, avec son entrée de `canvas.json` (relu en ligne : seule différence) ; les 208 autres planches de même taille qu'au dépôt ; les six copies du gabarit des pages de texte relues en ligne, identiques au dépôt. Enregistré ; plan régénéré sans la rubrique « À supprimer » (208 écrans, 19 rubriques) ; aucun lien vers une planche absente. |
| 10/11, décision 281 : « Qui évalue » et « Indépendance et financement » dans les six copies du gabarit ; rendus avant et après : cinq copies identiques au pixel près, seule `E6-Methode` change (rendu regardé). Décision 282 (action 7 de l'audit faite). |
| 10/11, décision 281 publiée : version 129 (`1794315392-51ec`) ; sept planches (les six copies du gabarit, `E0-Plan`), sans l'index (celui de la porteuse, inchangé) ; relues en ligne après publication, identiques au dépôt (empreintes). **Limite** : `E0-Plan` n'a pas été relu octet par octet dans la version de la porteuse (`1ccd`) avant d'être remplacé, seulement comparé par sa taille (identique à la version 126 publiée depuis le dépôt) ; les six copies du gabarit, elles, ont été relues. |
| 10/11, décision 283 : avant, les six copies relues en ligne (version 129), identiques au dépôt ; l'engagement sur les données déplacé dans le seul bloc « Méthode » (le bloc « À propos » du réglage garde le sien) ; cinq copies identiques au pixel près ; « Sources » montré en captures défilées (copie hors dépôt), non publié. |
| 10/11, décision 283 publiée : version 130 (`1794316058-e133`) ; les six copies, relues en ligne après publication, identiques au dépôt (empreintes). |
| 19/11, contrôle de début de séance : 210 fichiers du canevas comparés au dépôt par empreinte (un écart venu d'une recopie, levé par relecture du fichier) : identiques. Question de la porteuse sur la phrase sous le badge : trois pistes décrites (A, l'explication dans le « i » ; B, l'ingrédient déterminant nommé à la place de la phrase ; C, en tête de la liste des ingrédients), rien de construit ; 21/11 : « on laisse de cote, je ne trancherai plus tard ». |
| 21/11, contrôle de début de séance : version `1795252244-8eeb` (moteur mis à jour) ; les 210 fichiers du projet téléchargés et comparés au dépôt octet par octet : identiques. Registre v7.0 (20/11, sur `main`) lu pour la conception : comparaison au v6.9 entrée par entrée (311 nouvelles, 203 annotées), titres et ajouts passés en revue, recherche de mots, lecture intégrale des entrées retenues, vérification sur les planches ; synthèse `propositions/2026-11-21-registre-v7-0/lecture-conception.md` ; v7.0 copié dans la branche. |
| 21/11, décisions 284 et 285 : interrupteur des compteurs (quatre copies de « Réglages », réglage « Statistiques d'utilisation »), adresse rappelée et « Corriger l'adresse » (quatre copies de « Nous écrire » ; les trois qui s'ouvrent sur le formulaire, identiques au pixel près), écran du coffret (`E3-Produit-Coffret`, entrée de `canvas.json` page Étape 3, x 4230, y 964 ; plan régénéré, 209 écrans) ; rendus regardés ; gestes vérifiés (interrupteur indépendant des alertes ; retour au formulaire avec adresse et message ; identité du coffret notée pour « Ce n'est pas ce produit ») ; `verifier-liens.py` : aucun lien vers une planche absente ; non publié. |
| 22/11, décision 285 publiée (porteuse : « vas y ») : version 136 (`1795337399-5c9b`) ; avant, la version en ligne était celle du 21/11 (`1795252244-8eeb`) et les dix fichiers remplacés, relus, étaient identiques à leur état d'avant les changements ; publiés : `E3-Produit-Coffret` (nouvelle), quatre « Réglages », quatre « Nous écrire » (copies aux ressources résolues), `E0-Plan`, `canvas.json` ; relus en ligne après publication : 11 sur 11 identiques à la source. |
| 25/11, contrôle R3 : version `1795598993-31a0` ; 211 fichiers comparés : seul `E2-Liste-Coller` différait (réécriture du code par l'éditeur, sans changement visible), repris au dépôt. Décision 287. Publiés en version 142 (`1795601135-14a3`) : saisie guidée du code-barres (`E1-Code`, fil 68e27871), lignes « Pas encore évalué » de l'historique reliées à `E3-SansVerdict-NonEvalue` (sept copies, fil 47b39099), écran à plusieurs éléments (coffret, coloration), plan et index ; fichiers remplacés relus en ligne avant (identiques au dépôt d'avant). Réponses dans les deux fils. |
| 10/11, CT-1.1 : la v2 de l'inventaire des causes (05/11, autre conversation) remise par la porteuse (« on reprend ct 1.1 ») et enregistrée telle quelle (SHA-256 `16e4076d…`) ; relue en entier ; les six choix de CT-1.2 reposés d'après elle ; vérifiés dans le dépôt : décision 264 (trouvée) et « textes, §1 » (règle trouvée au §1 de `design/textes.md`, brief du 09/10, qui renvoie à `D-116`, `T-534`, `T-551`). |
| « Rechercher · aucun résultat » : la figue de l'état « produit inconnu » (la cagette vide, image fixe validée le 12/10) en filigrane sous le message, décorative, sans animation ; réglage « ton chaud » (par défaut), « couleurs atténuées », « aucun » ; seule `E2-Recherche-Aucun` (version 37) | « image en arrière plan en filigrane de la figue : soit celle décidée en image fixe de la figue qui n'a pas trouvé le produit ou (en attendant) le logo en filigrane » (fil `99641baa`) | `f8ffb55` |
| « Rechercher · aucun résultat » : **le symbole de Ficolia** (la figue du logo, sans le nom : logotype à l'accueil, symbole ailleurs, séance du 28/09) en filigrane, à 20 % d'opacité, centré dans l'espace blanc ; réglage « Logo (porteuse, 02/11) » par défaut. « Ton chaud », « Couleurs atténuées » et « Aucun » restent, identiques au pixel près. Limite : centré pour la taille de texte standard ; si le texte grandit, le logo descend avec lui | « non juste le logo simple, le logo de ficolia au milieu de l'espace blanc. » (fil `99641baa`, 02/11 au soir) | voir ce commit |
| Retouche de la porteuse sur la page, rapatriée (R3) : sur « Rechercher · aucun résultat », le texte « Scannez… » passe sous le logo, centré, et devient « s'il nous est **toujours** inconnu » ; l'étiquette « Texte provisoire » monte au-dessus du message ; l'espace du logo passe de 262 à 170 px. L'éditeur de la page a réécrit la syntaxe de la planche (`onClick`, `viewBox`) : la source du dépôt garde maintenant cette écriture ; seule l'adresse de la ressource est remise en chemin relatif, et l'aller-retour par `preparer-publication.py` redonne le fichier en ligne à l'octet près | « j'ai modifié manuellement » (fil `99641baa`) | voir ce commit |
| Report de l'état « aucun résultat » de `E2-Recherche-Aucun` (sa retouche et le logo en filigrane, avec le réglage « Aucun résultat : filigrane ») sur les quatre autres copies du gabarit de recherche : `E2-Recherche`, `E2-Recherche-Resultats`, `E5-Recherche-HorsLigne`, `E2-Produit`. Leur état par défaut est inchangé au pixel près ; réglées sur « Aucun résultat », elles rendent la planche de la porteuse au pixel près. Leur syntaxe reste celle de l'export (`sc-camel-…`) | « a » (fil `99641baa`) | voir ce commit |
| Verdict « à actualiser » : « les données » expliqué (le verdict enregistré sur le téléphone, `D-91`, `T-511`), deux formulations proposées ; choix attendu | « "Les données" c'est à dire ? la liste INCI ou les études scientifique ? » (fil `a5b20715`) | — |
| Verdict « à actualiser » : l'idée InciBeauty (drapeau orange, appareil photo, invitation à reprendre la liste en photo) répond à une liste changée, pas à un verdict trop ancien sur le téléphone ; écarts nommés : orange = niveau 3 (`D-115` D2), alerte (`T-512`), placement B (`D-66`, `T-192`), appel à l'action (`T-117`). Repère proposé à la place : pastille « bleu information ». Formulations C à F proposées (préférence de Claude : D), et deux lignes « sans connexion » sans promesse de mise à jour automatique ; choix attendu | « idée que fait InciBeauty : un flag orange […] propose d'autres formulations » (fil `a5b20715`, 02/11 au soir) | — |
| Encadré « réévalué » : durée non fixée au registre (`D-282`) ; trois possibilités proposées, la première recommandée ; choix attendu | « Durée d'afficage de cet encadré ? apparaît seulement une fois à la première consultation ? » (fil `19560b13`) | — |
| Encadré « réévalué » : **à la première ouverture du verdict après la réévaluation, puis plus jamais** (possibilité 1). Confirme la proposition de la décision 200 ; complète `D-282`, à inscrire au registre. Dans le prototype, la planche reste figée sur l'état « réévalué » : la règle vaut pour l'application. La trace durable reste l'étiquette « Réévalué » de l'historique | « on garde la 1 » (fil `19560b13`, 02/11 au soir) | — |
| Dépôt public et données de la personne extérieure : sans objet, la porteuse a eu l'autorisation | « on s'en fiche. j'ai eu l'autorisation. » | — |
| Forme du test hors cible : un lien à envoyer, le prototype comme une application téléchargée, navigation libre et un menu des chemins critiques à tester | « j'avais imaginé un lien à envoyer avec le prototype comme s'ils avaient téléchargé l'application. navigation libre + menu ou on peut séléctionner des chemins critiques qu'on veut tester absolument. » | — |
| Recrutement du test hors cible fait : cinq personnes, 2 hommes et 3 femmes (`PR-2.2`) | « C'est fait : 2 hommes, 3 femmes hors cible » | — |
| Version de test : une page HTML plein écran, avec la possibilité de laisser des commentaires ; le menu des chemins critiques est visible des testeurs ; la liste des chemins est en réflexion | « non pas un artéfact à part, une page hmtl plein écran c'est possible ? + possibilité de mettre des commentaires » ; « oui » (menu visible) ; « je réflechis » (chemins) | — |
| La porteuse vérifie elle-même que les commentaires de l'ancien canevas sont tous traités | « je dois aussi vérifier les commentaires sur l'original si tout a été traité » | — |

**Limites** :
- Dans la recherche, la piste (a) ne paraît que si le réglage « catalogue » est sur « … option (b) » : c'est ce réglage qui montre les produits reconnus avec la question du type. Le nom du réglage ne le dit pas.
- Les 3 planches marquées « À SUPPRIMER » (`E3-Scan-Avant`, `E6-APropos`, `E6-BonnesPratiques`) restent : leur suppression attend un accord explicite.
- Contrôle des liens du 02/11 : il lit les liens écrits dans les sources. Il ne dit pas si un retour mène au bon écran.

## Contrôle R3 du 02/11 : ce qu'il vérifie, et ce qu'il ne vérifie pas

La liste des fichiers du canevas donne leurs tailles, pas leurs empreintes. Les 190 planches ont été comparées **par la taille** (après réécriture des ressources en `/_blob/`). L'index `canvas.json` a été **lu en entier** puis comparé par son contenu.

Une modification de même longueur, par exemple un mot remplacé par un autre de même taille, échapperait à une comparaison par la taille. Avant de remplacer une planche, il vaut mieux lire sa version en ligne (empreinte sha256) que se fier à la taille. Ce n'a pas été fait le 02/11 pour `EA-Verdict-Gel`, dont seule la taille a été comparée avant la publication de la version 30.

## 05/11, relier les écrans (3.21a) : ce qui a été vérifié, ce qui reste fixe

**Comment les liens ont été relevés.** Trois lectures, dont les résultats concordent :
- `outils/verifier-liens.py`, la lecture des sources ;
- un rendu de chaque planche dans son état par défaut, avec les liens réellement à l'écran (un gabarit partagé écrit plusieurs cibles et le code en choisit une) ;
- une exploration au toucher : chaque planche (hors étape 0) ouverte, chaque bouton touché, les états qui en résultent suivis sur deux gestes au plus (un seul pour les planches sans état interne), avec les liens qui y paraissent et les boutons qui ne changent rien. Aucune erreur de script sur les 199 planches explorées.

**Ce que le canevas ne sait pas faire.** Ni sa documentation (`artifact-type/reference/format.md`) ni le code de son éditeur ne prévoient de retour « à l'écran précédent » ni de paramètre dans l'adresse d'une planche : un lien mène à une planche fixe. D'où le plan (273) et la copie par ligne (274).

**Avant le plan.** Depuis l'ouverture, en jouant, on n'atteignait qu'une partie des écrans : les issues d'un scan autres que le produit évalué, les alertes à l'ouverture, la mise à jour obligatoire, la recherche sans connexion, les états de l'historique, la liste collée (pistes A et C), les aides de prise en main sauf la première (rejouable depuis le menu), l'étude allaitement et les variantes comparées ne s'ouvraient que par un réglage du panneau.

**Boutons qui ne font rien, laissés tels quels.**
- Réglages, « Accès à la caméra … Ouvre les réglages du téléphone » (4 planches) : déjà marqué « Action du téléphone, non simulée dans le prototype ».
- Liste collée, « Coller » (`E2-Liste-Coller`) : bouton prévu par la décision 272, sans action ; « Analyser cette liste » mène à la suite.
- « Fermer » sur `EA-Ingredients-Baume`, `E5-Info-Volet-N1`, `EA-Verdict-Gel-Source` : le panneau y est ouvert par réglage, ce sont des états figés.

**Retours qui restent fixes (limites connues pour le test).**
- ~~« Ce n'est pas ce produit » ramène toujours à `E1-Produit`.~~ Changé le 07/11 (décision 276) : il ramène à l'écran produit d'où l'on vient. **Limite** : dans la recherche et l'historique, un produit qui n'a pas de planche à lui (shampooing, baume lèvres, crème mains, gel douche de l'historique…) ramène à la planche d'où on l'a ouvert, c'est-à-dire aux résultats ou à la liste, pas à son écran produit. **Corrigé le 09/11 (décision 278)** : la recherche et l'historique rouvrent le produit qui était ouvert, et la carte du signalement affiche ce produit (elle montrait toujours le lait corps). Même réserve que pour le verdict : vérifié dans un montage local, à confirmer sur le canevas.
- ~~Le signalement ramène à un verdict fixe.~~ Changé le même jour (décision 275, « NON CHANGE ça ») : il ramène au verdict d'où l'on vient, y compris après le parcours photo. **Limite** : vérifié dans un montage local qui imite le canevas (plusieurs planches dans des cadres de même origine), pas sur le canevas lui-même ; le code de l'éditeur montre que les planches y partagent la même origine (`sandbox: allow-scripts allow-same-origin`), mais le premier test sur le canevas le confirmera. Si la mémoire n'y passe pas, le retour par défaut reste, comme avant.
- « Méthode », ouverte depuis un verdict, ramène au menu ; une fiche de bonnes pratiques ouverte depuis un verdict ramène aux bonnes pratiques.
- Depuis les écrans produit de l'étape 3 (incomplet, à actualiser, rappel, type), la ligne Allaitement mène au verdict allaitement ordinaire de l'étape 1 ; depuis le rappel de lot, « Ingrédients » mène à la liste de l'étape 1, dont le retour mène au verdict de l'étape 1.

**Limite de la vérification.** Le navigateur de vérification ne lit pas les vidéos de transition de l'ouverture : l'enchaînement « Continuer » puis « Accepter » n'a été vérifié que sur la version « mouvement réduit » (`E1-Ouverture-Arbre-Reduit`), qui n'en dépend pas. Le reste de l'ouverture n'a pas été modifié.


**Retour exact du signalement (décision 275), comment il marche.** Chaque verdict qui mène au signalement, quand on le touche (doigt ou clavier), écrit son nom de planche dans la mémoire de session du navigateur (clé `ficolia-verdict`). Chaque planche du signalement relit cette clé pour ses liens « Retour au verdict » et « Revenir au verdict » : quand elle s'affiche, et de nouveau au moment du geste, au cas où le canevas réutiliserait une planche déjà affichée. Le nom lu n'est accepté que s'il a la forme d'un nom de planche. Toucher le plan efface la clé. Vérifié : signalement neuf ou déjà affiché, grossesse et allaitement, dix verdicts de départ (recherche, historique réévalué, étape 3, niveau 4, liste collée, huile essentielle, étude allaitement, gel douche), réaction, chemin photo, effacement par le plan. Quand on ajoute un verdict qui mène au signalement, il faut lui ajouter les trois lignes du début de `renderVals()` (chercher `ficolia-verdict`).

**Retour exact de « Ce n'est pas ce produit » (décision 276).** Même mécanisme que le verdict, avec sa propre clé, `ficolia-produit`. Quand on ajoute un écran produit qui mène à « Ce n'est pas ce produit », il faut lui ajouter les lignes du début de `renderVals()` (chercher `ficolia-produit`) ; dans une copie de la recherche ou de l'historique, aussi la ligne `window.__fxpProduit`, qui dit quelle planche affiche d'emblée le produit ouvert.

**La prise en main au premier lancement (décision 277).** Clé `ficolia-tuto` dans la mémoire de session : `verdict1` (posée en touchant `E1-Aide-Scan`), puis `verdict2` (en touchant `E1-Aide-Info`), puis `fini` (en touchant `E1-Aide-Echelle`) ; l'écran produit `E1-Produit` choisit d'après elle la cible de « Grossesse ». **Limites** : seul l'écran produit du parcours principal (`E1-Produit`, le lait corps) mène aux bulles du verdict ; ouvrir d'abord un verdict allaitement, ou un produit par la recherche, ne les montre pas. Les bulles des deuxième et troisième lancements (`E1-Aide-Historique`, `E1-Aide-Menu`) ne se déclenchent pas d'elles-mêmes : un relancement de l'application ne se simule pas ; elles restent dans le plan. Vérifié dans le montage local à plusieurs cadres, à confirmer sur le canevas comme les retours exacts.

**Identité du produit (décision 278).** Clés `ficolia-produit-id` (nom, ligne, forme, lus à l'écran au moment du geste), `ficolia-produit-sel` (produit ouvert dans la recherche ou l'historique) et `ficolia-ouvrir` (demande de réouverture, posée en touchant « Retour au produit », valable 15 s). **Limites** : la carte reprend ce qui est affiché à l'écran au moment du geste ; une forme de photo inconnue s'affiche en pompe. Les bulles Historique et Menu (décision 279, clés `ficolia-tuto-historique` et `ficolia-tuto-menu`) n'apparaissent qu'une fois le tutoriel ouvert par la bulle du scanner.

## 25/11 : les mots de la porteuse (décisions 287 à 289) et le retour « là d'où l'on vient »

**Ses messages, mot pour mot** (conversation du 25/11, heure de Paris ; « > » : le passage de Claude auquel elle répond, abrégé ici). Ils fondent les décisions 287 à 289 du complément de la note de reprise (§2 bis).

- 10 h 37, en réponse aux treize points du §5 du relevé de l'étape 8 : « 1. * on garde bébé sans article * phrase à modifier * ok 2. validé 3. ok 4. pas compris 5. ok 6. lequel 7. ok à modéliser 8. je ne retrouve pas l'écran du coffret qui doit aussi être adapté aux boites de coloration et tout produits qui contient plusieurs sous produits 9. ok 10. à ajouter si c'est factuellement vrai. 11. ok, arrete de le mentionner c'est considéré comme traité 12. on garde pour la version prototype 13. ok »
- 11 h 02 :
  - > poser l'explication du parfum que tu choisis — « on laisse tel quel. »
  - > publier l'écran à plusieurs éléments — « ok. rend les disponibles lors de la recherche par nom »
  - > modéliser la recherche sans connexion avec le catalogue embarqué (point 7), avec des captures avant toute publication — « ok »
  - > Lequel ? Le paragraphe « Ce que Ficolia présume des produits » des conditions d'utilisation… — « de toute facon ca sera rédiger en session dédiée de tous les textes CGU politique de confidentialité etc.. »
  - > un lien sous un verdict peut passer pour un appel à l'action, une question déjà posée à l'avocat — « non pas ici là on exagère. »
  - > elle a une section « grossesse » […] ; son lien s'ajoute à l'encadré « Ce produit a été réévalué » — « on garde. peut être même différencier grosses et allaitement. tout bien connecter entre écrans. signaler une reaction > page portail gouvernenemnt // quand tu retournes, on doit atterir d'où l'on vient. ici à "j'ai déjà utilisé ce produit". compris ? quand tu retournes, on doit atterir d'où l'on vient. : valable pour tout »
- 11 h 11 :
  - > Les produits à plusieurs éléments dans la recherche par nom — « ok »
  - > La recherche sans connexion avec le catalogue embarqué : je te montrerai des captures avant de publier — « ok »
  - > faut-il une page pour la grossesse et une pour l'allaitement ? — « non je voulais dire : sur la page "j'ai déja utilisé ce produit" mettre une section grossese et une section allaitement. tout sur la meme page » ; puis « recap toutes les taches pas priorité. »
- 11 h 17 :
  - > 2. « J'ai déjà utilisé ce produit » en deux sections […] 3. Les produits à plusieurs éléments dans la recherche par nom […] 4. La recherche sans connexion avec le catalogue embarqué : captures d'abord. 5. L'écran d'information caméra propre à Android (ton « ok » au point 13), avec captures d'abord. — « tu fais ca maintenant »
  - > Le rappel d'un lot sur l'écran du produit (`D-367`), qui n'est aujourd'hui que sur le verdict : le déplacer seulement, ou l'afficher aussi sur l'écran du produit ? — « à déplacer seulement »
  - > Les phrases sous le verdict : soit les huit décisions de `O-74`, soit supprimer la phrase… — « il y a le fichier CT 1.2 dans le dépot. tu l'as consulté ? »
  - > 14. Inscrire les décisions 218 à 288 […] 15. Confronter l'annexe A au registre (4.2). — « et tu fais ca aussi »

**Le retour « là d'où l'on vient » (décision 288), comment il marche.** Toutes les planches sauf le plan (209 sur 210) portent, au début de `renderVals()`, un même bloc (chercher `ficolia-pile`), qui connaît le nom de sa planche. Le plan, refait par `outils/plan-du-prototype.py`, ne le porte pas : le toucher efface la pile, avec les autres clés.
- Au moment du geste, tout lien vers une autre planche ajoute une note à la clé `ficolia-pile` de la mémoire de session : planche de départ, planche d'arrivée, produit ouvert (`window.__fxpSel`, celui de la recherche, de l'historique ou l'exemple du coffret), recherche tapée (`window.__fxrQ`, dans les copies de la recherche), heure. 50 notes au plus.
- La flèche « Retour » d'une planche (les 426 liens dont le libellé commence par « Retour », toutes des flèches d'en-tête) cherche la dernière note qui arrive sur elle, et mène à sa planche de départ ; son libellé pour les lecteurs d'écran suit (« Retour au verdict », « Retour au produit »…). En la touchant, les notes à partir de celle-là sont retirées ; si la planche de départ montrait un produit ou une recherche, une demande `ficolia-ouvrir` les rouvre (planches de la recherche, de l'historique, coffret).
- Une planche qui s'ouvre sur une sous-étape (27 planches, recensées le 25/11 : signalement, photo, accueil, écran produit de la recherche ou de l'historique) : sur son écran d'arrivée (même titre `h1` qu'à l'ouverture), son bouton « Retour » interne mène lui aussi à la planche de départ. Après un pas dans la planche, il reprend son rôle interne.
- Sans note (planche ouverte directement sur le canevas), tout garde sa destination par défaut. La barre d'onglets et les planches `E0` (plan, fondations) commencent un parcours neuf : elles vident la pile.
- Les sorties de fin de signalement (« Revenir au verdict », « Revenir au produit ») gardent leur logique (décisions 275 et 276).

**Vérifié le 25/11**, en suivant vraiment les liens dans un seul onglet (outil de session `parcours.mjs`, hors du dépôt) : l'exemple de la porteuse (verdict réévalué → « J'ai déjà utilisé ce produit » → « Signaler une réaction » → retour → « J'ai déjà utilisé ce produit » → retour → le verdict réévalué) ; scan → produit → verdict → ingrédients, puis trois retours ; recherche « lait corps » → produit → verdict → retour sur le même produit, puis « Retour aux résultats » avec « lait corps » dans le champ ; recherche « colo » → coloration → verdict d'un élément → retour sur la coloration → retour sur la recherche « colo » ; historique → produit → verdict → retour sur le même produit ; menu → À propos et méthode → lexique, puis deux retours ; un onglet vide la pile. Sans note, le bouton de « Réaction » ramène au choix du signalement, comme avant.

**Limites.**
- Le canevas lui-même n'a pas été essayé : la reconstitution suit les liens avec le navigateur, pas avec le lecteur du canevas. Si le canevas lisait la destination d'un lien avant le geste, le retour par défaut s'appliquerait ; le mécanisme repose, comme ceux des décisions 275 à 278, sur la mise à jour au moment du geste.
- L'écran d'arrivée d'une planche se reconnaît à son titre `h1` : une sous-étape qui aurait le même titre serait prise pour l'écran d'arrivée.
- Le bouton interne redirigé ouvre la planche de départ par un lien créé au moment du geste : à éprouver sur le canevas.
- Un geste commencé sur un lien puis abandonné (défilement) laisse une note ; elle ne compte que si l'on arrive ensuite sur la même planche sans autre note.

**Sa réponse suivante, 25/11, mot pour mot** (décisions 290 à 294) :
- > Ton idée de supprimer la phrase reste en suspens — « non on ne supprime pas. »
- > Pour les autres exemples, je te proposerais d'abord une table produit → chemin — « ok »
- > bébé — « on met bébé partout »
- > puis CT-1.3 (le parfum) — « à traiter : c'est quoi le sujet ? »
- > La recherche sans connexion — « ce n'est pas en accord avec la DA de l'app : le message est dans un encadré bleu normalement car c'est une information »
- > 5. L'écran caméra Android… — « ok »
- Aux onze questions de l'étape 8 : « 1. on les laisses retirées. dans tous les cas un travail sera fait à part entière sur ces textes 2. pas compris 3. rappelle moi les intitulés 4. oui 5. non c'est bon 6. oui 7. b et c 8. oui 9. non 10. non 11. décision 46 ? c'est quoi l-47 ? »

**02/12, sa réponse, mot pour mot** (décision 295) :
- > La table produit → chemin … Mes choix à valider — « ok »
- > Je te prépare une note courte avec les deux options, leurs arguments et ce que chacune change à l'écran ? — « ok »
- > (b) on garde cette place et on la teste quand même ? — « oui »
- > ton accord du 25/11 sur l'écran à plusieurs éléments vaut-il confirmation, — « oui »
- > La question : la décision 46 est-elle la réponse du prototype à L-47, en attendant que les avocats répondent sur la phrase de refus ? — « oui »

**03/12, sa réponse, mot pour mot** (décisions 296 à 300) :
- > 1. La recherche sans connexion : valides-tu l'encadré bleu ? Remplace-t-il l'écran « sans connexion » actuel, ou s'ajoute-t-il à côté ? — « il s'ajoute à côté »
- > 2. Le parfum : option A, option B ou la troisième voie ? — « voie 3 »
- > 3. Le lexique (`E6-Methode-Lexique`) définit encore les niveaux avec les anciennes phrases : faut-il les remplacer ? — « oui »
- > 4. L'écran caméra Android : aucun lien n'y mène depuis « Accepter ». Je propose un réglage « Téléphone : iPhone / Android » sur l'accueil. — « ok »
- > « Les données » du verdict à actualiser — « je réfléchis »
- > Les écarts du dossier v4 : il me faut ta liste du 11/11, ou ton accord pour lire le dossier v4 dans l'archive. — « je te donne l'accord pour le dossier v4 à l'archive »
- > Deux actions de l'audit du 18/10 — « détaille, pas compris »
- > « Sources » dans « À propos et méthode » — « je réfléchis »

**Ce qui en est fait le 03/12, dans le dépôt seulement (rien n'est publié).**
- **296.** `propositions/2026-11-25-hors-ligne-et-camera/appliquer-recherche-hors-ligne.py` appliqué aux neuf copies du gabarit de la recherche ; planche nouvelle `E2-Recherche-HorsLigneCatalogue` (copie de `E2-Recherche-HorsLigne` : titre, libellé, ses trois noms propres du retour de la décision 288, réglage allumé par défaut) ; entrée dans `canvas.json` (page « Étape 2 », x 470, y 1928, interactive, juste après `E2-Recherche-HorsLigne` dans l'ordre) ; ligne du plan (`outils/plan-du-prototype.py`, rubrique de la recherche) et plan régénéré (211 écrans, 19 rubriques). Vérifié : l'image par défaut des neuf copies est identique au pixel près à celle d'avant ; la planche nouvelle rendue champ vide, avec « lait » (quatre résultats, l'encadré bleu en tête) et avec « zzz » (« Aucun produit enregistré dans l'application ne correspond à cette recherche. », « Réessayez une fois le téléphone connecté. »), sans erreur ; `outils/verifier-liens.py` : aucun lien cassé, aucune planche hors de `canvas.json`.
- **299.** Réglage `telephone` (« iPhone », par défaut, ou « Android ») sur les quatre copies du gabarit de l'accueil (`E1-Accueil-Bienvenue`, `E1-Accueil-Conditions`, `E1-Ouverture-Arbre`, `E1-Ouverture-Arbre-Reduit`) ; le lien d'« Accepter » devient `{{lienAccepter}}`. Vérifié : image par défaut identique au pixel près sur trois des quatre ; `E1-Ouverture-Arbre` s'ouvre sur la vidéo de la révélation, captée à un instant qui varie d'un rendu à l'autre (l'ancienne version aussi) : ses écrans « Accueil 1/2 » et « Accueil 2/2 » sont identiques au pixel près avant et après (correction du 03/12, voir plus bas) ; sur l'écran des conditions de chaque copie, « Accepter » mène à `E3-Scan-Demande` avec iPhone et à `E3-Scan-InfoAndroid` avec Android.
- **297 et 298.** Propositions de textes remises dans la conversation du 03/12 (amorces de la phrase du parfum ; deux jeux de définitions des niveaux), rien d'appliqué.
- **300.** Lecture du dossier v4 à l'archive par un agent de la session, en lecture seule : la liste du 11/11 n'a été gardée que par ses six titres (notes du PI-4 de 11 h 50 et 12 h 29, §9.12, point 2 ; passation juridique du 13/11, §8 et §13). Non lue : la sauvegarde `2026-11-16_10h26_dossier-juriste-v4-passation_sauvegarde.zip` (39,6 Mo, au-delà des 10 Mo que le connecteur accepte).

**Limites.**
- Le canevas lui-même n'a pas été essayé : les rendus sont ceux du moteur local.
- Dans la planche nouvelle, l'encadré bleu (« Sans connexion : la recherche porte sur les produits enregistrés dans l'application. ») ne porte pas d'étiquette de statut, alors que c'est un texte nouveau (Proposition) ; l'étiquette « Texte provisoire » sous le champ vaut pour l'exemple du champ. Tel que montré le 25/11 ; signalé à la porteuse, non corrigé.
- Les rendus de l'accueil ont été faits sur l'écran des conditions seulement (réglage « Écran de départ : Accueil 2/2 ») ; l'enchaînement complet ouverture → accueil → « Accepter » n'a pas été joué.

**03/12, suite : sa réponse, mot pour mot** (décisions 301 à 306) :
- > 1. Je publie ? … J'ajoute aussi une étiquette à l'encadré bleu ? — « ok, oui ajout l'étiquette »
- > 2. Le parfum : ta phrase. — « ok. les trois points à trancher, rappelle les moi » (le sens de « ok » est à confirmer : amorces adoptées, ou phrase qu'elle écrira ; rien n'est appliqué)
- > 3. Le lexique : option 1 ou 2. — « option 1 »
- > 4. Les conditions : a, b ou c. — « a »
- > 6. L'audit : je te montre une maquette « En cause : Parfum › » en captures ? Je te prépare le tableau des mots à remplacer ? — « action 1 : non on ne dit pas quel ingrédient fixe le niveau. idée abandonnée. » ; « action 6 : prépare le tableau des mots à remplacer »
- Sans question : « but urgent : lancer la phase de test hors cible ce weeken ou dans la semaine (weekend prochain au plus tard. Travaillons en fonction de cet objectif »

**Correction d'une méthode de vérification (03/12).** Les comparaisons d'images du 03/12 au matin étaient faites sur des images RGBA : la fonction employée (`getbbox` de Pillow) ne regarde alors que la transparence, et toute paire d'images opaques sortait « identique ». Toutes les comparaisons ont été refaites sur les couleurs (RGB), avec un témoin qui doit différer (le lexique avant et après). Résultat : les neuf copies de la recherche et trois des quatre copies de l'accueil sont bien identiques ; `E1-Ouverture-Arbre` ne l'est pas, parce que sa vidéo est captée à un instant variable (deux rendus de l'ancienne version diffèrent entre eux de la même façon) ; ses écrans d'accueil sont identiques. À retenir : comparer en RGB, et vérifier qu'un témoin différent est bien vu différent.

**Ce qui en est fait, dans le dépôt** :
- **301.** Sous l'encadré bleu, une étiquette « Texte provisoire », dans la condition « Statuts des textes » : posée sur les dix copies du gabarit de la recherche ; l'image par défaut des neuf autres copies ne change pas (`E2-Recherche-ListeA` a varié une fois, d'un rendu à l'autre, par son animation ; trois rendus de l'ancienne et trois de la nouvelle version sont identiques).
- **302.** `E6-Methode-Lexique` : introduction et définitions des quatre niveaux (option 1).
- **303.** Les six planches du gabarit juridique (`E6-CGU`, `E6-CGU-Accueil`, `E6-Confidentialite`, `E6-Confidentialite-Accueil`, `E6-MentionsLegales`, `E6-Methode`) : second paragraphe de « Ce que Ficolia présume des produits » remplacé par le texte du dossier v4, mot pour mot. Seule `E6-CGU-Accueil` change d'image par défaut (le paragraphe y est visible en bas de l'écran).

**03/12, publication et suite.**
- **Publié** sur son « ok » (décision 301), version 152 (`1796311159-2ab5`), 23 fichiers. `SKILL.md` du canevas lu d'abord. Juste avant : les 22 fichiers remplacés relus en ligne par leur empreinte, identiques au dépôt. Juste après : les 23 empreintes en ligne sont celles envoyées, et les 212 planches en ligne sont identiques au dépôt (ou à leur copie préparée).
- **Remis** : le tableau des mots (action 6, décision 305), `propositions/2026-12-03-mots-courants/tableau-mots.md` ; le plan du test hors cible (décision 306), `propositions/2026-12-03-test-hors-cible/plan.md`.
- **Essai de faisabilité de la version de test** (brouillon de la session, rien dans le dépôt ni en ligne). Cinq planches copiées telles quelles, avec React et `support.js` du dépôt, servies comme pages web par un petit serveur local. Elles s'affichent sans erreur ; le lien « Lire les conditions d'utilisation » ouvre l'écran des conditions ; l'écran produit porte ses sept liens. Non essayé : un téléphone réel, GitHub Pages, les vidéos.
- **Le parfum** : les trois points rappelés à sa demande ; le sens de son « ok » est demandé (amorces adoptées pour le test ?). Rien n'est appliqué.

## 08/12 : les mots courants (décision 307)

**Sa réponse, mot pour mot**, au tableau des mots (`propositions/2026-12-03-mots-courants/tableau-mots.md`) :
- > grossesse physiologique — « on garde ce terme »
- > Retirer l'entrée (il me faut ton accord pour supprimer). — « ok »
- « action 6 : ok pour le reste sauf pour les commentaires inscrits »

Lu ainsi : les recommandations de Claude valent pour toutes les lignes du tableau, sauf la ligne 1, où le terme reste tel quel (ni explication ajoutée, ni autre mot). Les « commentaires inscrits » sont les deux réponses écrites dans son message ; aucun commentaire nouveau sur le canevas depuis le 25/11.

**Ce qui en est fait, dans le dépôt** (73 planches) :
- Volet « i », niveau 1 : « Une absence de signal n'est pas une preuve d'innocuité. » devient « Une absence de signal ne prouve pas que les ingrédients sont sans effet. » (53 planches).
- Signaler une erreur, étape de l'ingrédient : « Parcourez la liste INCI de ce produit, dans l'ordre de l'emballage. » devient « Parcourez la liste des ingrédients de ce produit, dans l'ordre de l'emballage. » (19 planches).
- Lexique (`E6-Methode-Lexique`) : l'entrée « Liste INCI » devient « Liste des ingrédients (INCI) », sa définition ne change pas ; l'entrée « Signalé » est retirée.
- Gel douche, niveau 1 (G1b, grossesse ; A1b, allaitement) : « Au moins un ingrédient de ce produit est signalé. Cependant, … » devient « Au moins un ingrédient de ce produit appelle l'attention. Cependant, leurs effets sont atténués car ce produit se rince. » (2 planches grossesse, 22 planches allaitement). C'est une phrase qu'elle avait validée le 20/11 : l'écart est à reporter dans CT-1.2 v2.
- Inchangé : « grossesse physiologique » ; « signalé par précaution » (G3a, A3a, lexique), qui n'est pas la mention nue relevée par l'audit ; les textes propres aux traces (`E0-Trace-2`, `E0-Trace-5`, `EA-Ingredients-Spray-Mention`). Les traces « CADUC » qui partagent le gabarit ont reçu le changement, comme pour les décisions 295 et « bébé ».

**Vérifié** :
- Chaque remplacement a été compté avant d'être appliqué ; tous les comptes attendus sont tombés juste.
- Les 73 planches ont été rendues avant et après (0 erreur). 65 images par défaut sont identiques au pixel près, sur les couleurs (RGB). Huit diffèrent. Six portent la phrase changée, visible par défaut : `E1-Verdict-Gel`, `E2-Verdict-Gel`, `E1-Allaitement-Gel`, `E2-Allaitement-Gel`, `EA-Verdict-Gel` (G1b ou A1b, toujours sur trois lignes), `E4-Signalement-Ingredient` (la phrase de l'étape). La septième, `E5-Info-Volet-N1`, montre le volet ouvert. La huitième, `E4-Signalement-Envoye`, diffère par son animation : un second rendu de la même version diffère au même endroit.
- Le lexique, défilé jusqu'aux entrées concernées : « Signalé » a disparu entre « Détermine ce niveau » et « Fonction cosmétique », et les séparateurs restent réguliers ; « Liste des ingrédients (INCI) » tient sur une ligne.
- `outils/verifier-liens.py` : aucun lien cassé.

**Limites.**
- Dans les 65 autres planches, le texte changé n'est visible que dans un autre état : volet fermé, autre niveau, autre étape. Il a été vérifié par le texte et par les comptes, pas par l'image.
- Le rendu est celui du moteur local, pas le canevas.

## 08/12, suite : le parfum (décisions 308 et 309) et la soirée de la version de test (310)

**Ses réponses, mot pour mot** :
- > Un autre ingrédient noté 1 avec le parfum : quelle phrase s'affiche ? Ça ne touche pas le test, le lait corps n'a que le parfum. — « je ne sais pas encore. à inscrire comme tâche à régler »
- > Ton « ok » veut-il dire que tu prends mes amorces telles quelles ? — « oui »
- > les dix provisoires, — « lesquels ? » (la liste lui est redonnée dans le planning de la soirée)
- « programme de cette soirée : finir la version test ! planning minutieux afin de ne rien laisser au hasard. on fonctionne étape par étape, tout est poussé pour ne rien perdre. »
- « idéalement ct 1 et ct 2 (cf. taches du planning) doivent être faites mais toujours priorité à la version test hors cible/ tu as compris ce que j'ai en tete ? »

**Ce qui en est fait (308)** : la phrase du niveau 2 du chemin « le seul parfum » remplace G2a-2 sous le verdict grossesse du lait corps (28 planches : la phrase dans la page, et l'étiquette de statut de ce niveau) et A2a-2 dans la liste des phrases allaitement (22 planches : l'entrée du lait corps, niveau 2, avec une étiquette propre ; la ligne de l'étiquette lit cette étiquette quand elle existe). Les comptes attendus (28, 28, 22, 22) sont tombés juste. Rendus des 50 planches avant et après (0 erreur) : 27 identiques ; 23 différentes, dont 21 au lait corps niveau 2, où la phrase et l'étiquette nouvelles s'affichent (la phrase prend une ligne de plus) ; `E5-Info-Bas-N1` et `EA-Verdict-Spray` diffèrent par l'instabilité du rendu (un second rendu de la version d'avant, ou d'après, efface l'écart).

**Limites.** La phrase du niveau 1 n'est posée nulle part (aucun produit du prototype ne prend ce chemin). Le code « G2a-2 » reste cité dans des commentaires des planches et dans la table du 25/11 : ce sont des traces, la table n'a pas été réécrite.

**310** : planning de la soirée, `propositions/2026-12-08-version-de-test/planning.md`. CT-1 et CT-2 lus dans la page « Planning Ficolia » (lecture seule, version `1795776571-316f`).

## 08/12, suite : la version de test, étapes 2 et 3 (construction et vérification)

**Construite** par `outils/construire-version-test.py`, dans `docs/` : 180 planches sur 212, réglées pour le test (statuts éteints, animations lues une fois, ouverture lue une seule fois, mouvement selon le téléphone), avec la barre « Parcours du test » et « Commenter cet écran ». Le formulaire n'est pas encore relié.

**Vérifiée** par `outils/verifier-version-test.mjs`, sur un iPhone (390 × 664) et un petit Android (360 × 640) : 0 erreur. Pour chaque écran : erreurs de page, liens vers des écrans qui existent, étiquettes de statut masquées, barre présente, chaque bouton atteignable sans passer sous la barre. Les 68 « à voir » sont tous des volets, bulles d'aide ou alertes ouverts exprès par-dessus l'écran.

**Deux défauts trouvés, corrigés** :
- **« Texte provisoire » sous « Aucun résultat »** (recherche) restait affiché même avec « Statuts des textes » éteint. C'était une erreur de planche, pas un choix : l'étiquette est désormais soumise au réglage, comme toutes les autres. Dix planches sont concernées (`E2-Produit-Gel`, `E2-Produit`, `E2-Recherche-Aucun`, `E2-Recherche-HorsLigne`, `E2-Recherche-HorsLigneCatalogue`, `E2-Recherche-ListeA`, `E2-Recherche-ListeC`, `E2-Recherche-Resultats`, `E2-Recherche`, `E5-Recherche-HorsLigne`). Leurs images par défaut sont identiques avant et après ; statuts éteints, l'étiquette disparaît. Publication sur le canevas : avec 307 et 308 (étape 10 du planning).
- **L'ouverture sur un téléphone.** L'ouverture et l'accueil gardent leurs 844 px, à taille réelle, calés sur le bas : le texte et « Continuer » se voient d'emblée. Mais la révélation se fait vers le haut du cadre, et un iPhone coupait le haut de la grande figue. Désormais, la page part du haut, puis descend avec la caméra, calée sur l'horloge de la vidéo : de 6 à 7,75 s, pendant la descente dans le feuillage. Elle est en bas avant que le texte paraisse (7,95 s) : rien ne bouge pendant qu'on lit. En mouvement réduit (pas de vidéo, des fondus), elle est calée en bas d'emblée, sans déplacement ; le logo y est haut dans l'écran, mais entier. Vérifié par des captures à douze instants, sur les deux téléphones et en mouvement réduit.

**Limites.**
- La vérification regarde chaque écran 2,5 s après son ouverture. « Continuer » de l'ouverture n'a pas encore paru à ce moment-là : il est contrôlé par les parcours joués (étape 4).
- Les polices viennent de Google Fonts : l'adresse IP de chaque testeuse est transmise à Google. Il en va de même pour le formulaire.
- C'est un navigateur, pas l'application : en haut de l'ouverture et de l'accueil, une part du ciel n'entre pas dans l'écran d'un téléphone ; elle se retrouve en faisant défiler la page.

## 08/12, suite : la version de test, étape 4 (les dix parcours joués)

**Joués** par `outils/jouer-parcours-test.mjs`, comme une testeuse : depuis la page d'accueil du test, en touchant les éléments visibles par leur nom, sur un iPhone (390 × 664). Les dix parcours vont au bout, sans incident. Une planche de captures par parcours : `propositions/2026-12-08-version-de-test/parcours/`.

**Deux défauts trouvés, corrigés** :
- **« Retour » depuis les conditions relançait toute l'ouverture** (la révélation, le figuier, puis le 1/2), au lieu de revenir au 2/2 d'où l'on était parti. C'est contraire à la décision 288 (« quand tu retournes, on doit atterir d'où l'on vient […] valable pour tout »). Le défaut était dans la planche, donc aussi sur le canevas. `E1-Ouverture-Arbre` note désormais le 2/2 dans la pile de retour, avec la même mémoire que les planches produit (`ficolia-ouvrir`, moins de 15 s, une seule fois), et se rouvre sur l'image fixe du 2/2. Le rendu par défaut est identique avant et après, au pixel près. Publication sur le canevas : avec 307 et 308 (étape 10).
- **La bulle « Touchez ce rond pour lire la fiche »** revenait au retour de la fiche. Ta règle du 30/10 est « à la première utilisation ; « Compris » ou le rond le ferment ». Or chaque planche ne retient que le temps de la page. Corrigé dans la version de test seulement : une fois fermée, la bulle ne revient plus jusqu'au parcours suivant. Les 16 planches qui la portent ne changent pas : sur le canevas, elle doit rester visible pour la relecture (réglage « Conseil du petit rond sur la photo »).

**Vu en jouant, sans le changer** :
- Les volets (« i », cases « À savoir ») ne se ferment pas avec la touche Échap d'un clavier. Sur un téléphone, cela ne se voit pas ; sur un ordinateur, on les ferme avec « Fermer ». Pour l'application, ce sera le bouton retour du téléphone (Flutter).
- Les textes entre crochets restent visibles, comme décidé jusqu'ici : par exemple « [Ce que la fiche apporte, en une phrase — à rédiger] » dans le volet des fiches, « [Introduction — à rédiger] » dans la fiche « Crevasses », « [durée à fixer avec la juriste] » sous « Ajouter ce produit », et les conditions d'utilisation, toutes entre crochets. C'est une question qui t'est posée (planning, « Ce qu'il te faut trancher »).

**Limites.**
- Les parcours sont joués sur un seul format (iPhone, 390 × 664) ; la vérification de l'étape 3 couvre aussi l'Android.
- Le joueur touche les éléments par leur nom : il ne dit pas si une testeuse les trouverait. C'est l'objet du test.

## 08/12, suite : tes réponses (décisions 311 à 314) et « ce que ça change » (CT-1.4)

Ses mots : « 1. tally 2. ok 3. ok 4. non pas d'avertissement, oui on laisse ».

- **311, Tally** pour les commentaires. Le nom de l'écran passe par un champ caché « ecran ». Elle crée le formulaire et envoie son lien de partage ; je le relie ensuite (étape 7). La page d'accueil du test dit désormais « ouvre un formulaire, hébergé par Tally ». Limite : les pages de Tally n'ont pas pu être lues depuis la session (réseau fermé).
- **312, les parcours** : un parcours 11, « Les quatre niveaux » ; le parcours 9 part de l'alerte d'ouverture. À faire juste après cet enregistrement, puis à rejouer.
- **313, CT-1.4**, fait :
  - (a) La fin de phrase « … car ce produit se rince. » sur les 12 planches grossesse qui portaient la mention. `E0-Trace-5`, la planche « à plat » du 01/11 et le registre gardent l'ancienne phrase : une trace, une archive, et le registre, qui est à toi.
  - (b) La mention sur la ligne allaitement : 5 planches. La liste du gel y gagne « [Ingrédient signalé — exemple] », comme sur la ligne grossesse, pour qu'on puisse la voir. Déclencheur repris de la ligne grossesse ; pas de mention quand l'évaluation est incomplète (proposition de Claude, absente de `D-112`).
  - (c) Une tâche ajoutée au plan du test (`propositions/2026-12-03-test-hors-cible/plan.md`, §5), marquée Proposition.
  - Spécification : `propositions/2026-12-08-ct-1-4-ce-que-ca-change/specification.md`.
  - **Vérifié** : 17 planches rendues avant et après (15 identiques au pixel près, les 2 listes allaitement du gel gagnent leur ligne). Dans la version de test, la mention paraît en touchant l'ingrédient signalé du gel (grossesse, allaitement `E1` et `E2`), pas sur le tensioactif, pas sur le lait corps. Les 13 planches concernées de la version de test, sur les deux écrans : 0 erreur. Vérification des liens : sortie identique.
  - **Relevé en vérifiant** :
    - Au niveau 1, le gel affiche « Composition sans signal identifié » et, dans sa liste, un « Ingrédient signalé ». C'est le cas exact de `T-528` : le test dira si la mention suffit.
    - Aux niveaux 2 et 3, la mention paraît aussi sous « Détermine ce niveau ». C'est conforme à la lettre de `D-112`, et déjà le cas côté grossesse avant ce soir, mais peut se lire comme une contradiction. Question posée dans la spécification, §7.
- **314, les crochets** : visibles, sans avertissement. La phrase « certains textes ne sont pas encore écrits, et certains boutons simulent une situation. Les uns et les autres apparaissent entre crochets [ ]. » est retirée de la page d'accueil du test. Elle garde : « Ce n'est pas l'application elle-même. »
- **Au passage** : une séquence `\s` non échappée dans le script de construction (étape 4) faisait afficher un avertissement à Python. Corrigée ; le JavaScript produit est identique.

## 08/12, suite : les parcours 9 et 11 (décision 312) et le formulaire Tally (311)

- **Parcours 11, « Les quatre niveaux de verdict, sur le même produit pour l'exemple »** : une ligne de la page d'accueil du test, avec quatre liens, « Niveau 1 » à « Niveau 4 » (`E2-Verdict-N1` à `N4`, le lait corps). Chaque lien a sa cible tactile de 44 px ; le titre du parcours lui est rattaché pour les lecteurs d'écran (`aria-describedby`). Il vient en dernier, pour que les numéros 1 à 10 des captures et du plan ne bougent pas. Au plan du test : le tri des libellés sur cartes se fait **avant** ce parcours, la jauge montrant l'ordre.
- **Parcours 9** : il part de l'alerte d'ouverture (`E5-Scan-Alerte`, « Un produit de votre historique a été réévalué »), puis « Voir l'historique », le lait corps « Réévalué », son verdict.
- **Parcours 5** : il passe désormais par les ingrédients du gel et la mention « ce que ça change » (313) avant la ligne allaitement.
- **Vérifié** :
  - les onze parcours joués de bout en bout (iPhone 390 × 664), 0 incident ;
  - vérification complète, 180 planches × 2 écrans, 0 erreur ; les 68 « à voir » sont les mêmes qu'à l'étape 3 ;
  - page d'accueil : 15 liens, aucun cassé, mémoire vidée au lancement.
- **Captures** : les planches 5 et 9 sont refaites, la 11 est nouvelle (`propositions/2026-12-08-version-de-test/parcours/`). Les huit autres sont gardées telles quelles : refaites ce soir, elles ne diffèrent que par le bruit du rendu (écart maximal de 24 à 33 sur 255), et, pour le parcours 1, par l'instant capturé de l'animation de lecture.
- **Le formulaire** : `formulaire.md` réécrit pour Tally. Le nom de l'écran passe par un champ caché « ecran » ; le testeur ne le voit pas. Les étapes de l'interface de Tally ne sont pas vérifiées (pages inaccessibles depuis la session) ; c'est dit en tête du fichier et dans ses limites.

## 08/12, suite : l'étape 10, le canevas publié (version 153)

- **R1** : canevas lisible, toujours en version 152 (`1796311159-2ab5`). La liste donne l'empreinte de chaque fichier.
- **R3** : les 250 fichiers `project/` en ligne comparés, par leur empreinte, au dépôt d'avant la soirée (`17cb076^`). Pour les planches à ressources, la comparaison se fait avec leur copie préparée. 0 différence : aucune retouche de ta part à rapatrier.
- **Ce qui part** : les 101 planches que le dépôt a changées ce soir. La liste calculée par les empreintes coïncide exactement avec celle de git. Le lot :
  - décision 307 : les mots ;
  - décision 308 : le parfum ;
  - les corrections de l'étape 3 : « Texte provisoire » de la recherche ;
  - la correction de l'étape 4 : « Retour » de l'ouverture ;
  - décision 313 : « ce que ça change ».

  Aucune planche nouvelle, `canvas.json` inchangé. 30 planches à ressources sont parties par leur copie préparée (`outils/preparer-publication.py`, dans `prototype/publication/2026-12-08-soir/`, ignoré par git).
- **Avant d'écrire** : `SKILL.md` du canevas lu (même empreinte que le 03/12), et moteur inchangé (`index.html` `9861c6b412d6`, `app.js` `74fb6c762c6b`, `dc-runtime.js` `8d8b98c65d69`, `app.css` `96a29e7ce1dc`).
- **Publié** : un seul envoi, en mode « patch », version 153 (`1796765720-4931`).
- **Après** : liste relue. Les 250 fichiers `project/` en ligne sont identiques au dépôt (ou à leur copie préparée), et les 101 envoyés s'y retrouvent à leur empreinte.
- **Limite** : la vérification porte sur les octets, pas sur l'affichage dans la page du canevas. Les rendus des planches ont été regardés dans le dépôt (étapes 0, 1 et CT-1.4) ; je n'ai pas ouvert le canevas lui-même.

## 08/12, suite : décisions 315 et 316, le formulaire Tally relié (étapes 6 et 7)

- **Décision 315, le dépôt** : à sa question « avant ça, passer en mode privé ? aucune conséquence ? », trois voies (A : rester public et activer Pages ; B : privé avec une offre payante de GitHub ; C : privé, plus un second dépôt public avec la seule version de test). D'abord « ok » à C, puis : « on reste en public, après les test on passe en privé ». Rien n'est changé de mon côté ; Pages reste à elle (étape 8). Après les tests, sur l'offre gratuite, le passage en privé arrête le site.
- **Décision 316, « ce que ça change »** : à « ne jamais afficher la mention sur l'ingrédient qui détermine le niveau », « oui je suis d'accord ». Le déclencheur des 17 planches (12 grossesse, 5 allaitement) ne retient plus que l'ingrédient signalé.
  - Contrôle systématique, avant puis après : chaque niveau (et « Évaluation incomplète » sur la ligne allaitement), l'ingrédient qui détermine le niveau et l'ingrédient signalé, « rincé » allumé (146 rendus chaque fois). 28 changements, tous attendus : l'ingrédient qui détermine le niveau perd la mention aux niveaux 2 et 3, dans les 14 planches où il l'avait ; l'ingrédient signalé la garde partout. 0 erreur.
  - Rendues avec leurs réglages par défaut, les 17 planches sont inchangées. `E1-Ingredients-Idee4` et `-Idee5` varient d'un rendu à l'autre, même sans modification ; rendues à nouveau, elles sont identiques, octet pour octet, à un rendu d'avant.
  - Spécification mise à jour (§3, §4, §5, §7 point 1) et nouvelle capture : `propositions/2026-12-08-ct-1-4-ce-que-ca-change/determinant-sans-mention.png`.
  - Écart à la lettre de `D-112` A2 (NB 1 à 3 dans un produit rincé) : à inscrire au registre, à soumettre au toxicologue.
- **Le formulaire relié** (décision 311 ; étapes 6 et 7) : lien reçu, `https://tally.so/r/4a8E9o`. `FORMULAIRE` posé dans `outils/construire-version-test.py` ; version reconstruite (13 planches de la 316, et `vt.js`).
  - Dans un navigateur, sur cinq écrans, « Commenter cet écran » ouvre dans un nouvel onglet `https://tally.so/r/4a8E9o?ecran=` suivi du nom de l'écran (par exemple « E1-Scan · Scanner »).
  - Vérification complète, 180 planches × 2 écrans : 0 erreur ; les 68 « à voir » sont les mêmes qu'avant (comparés triés).
  - Les onze parcours rejoués : 0 incident. Le parcours 5 montre toujours la mention sur l'ingrédient signalé.
  - Les captures des parcours 5 et 10 diffèrent de celles de 21 h 29 par le seul lissage des lettres (écart maximal 86 à 92 sur 255, contenu identique). Ni la 316 ni le lien n'en sont la cause : le parcours 10 ne passe par aucune planche de la 316, et rejoués avec l'ancien `vt.js` les deux parcours donnent le même écart. Les autres parcours sont identiques à l'octet près (le 1 diffère par l'instant de l'animation). Les planches de captures du dépôt sont gardées.
  - **Limite** : je n'ai pas pu ouvrir le formulaire (le réseau de la session n'atteint pas Tally). Que le champ caché s'appelle bien `ecran`, seul ton essai `?ecran=essai` le prouve (`formulaire.md`, §4 ; étape 9).
- **Le canevas, version 154** (`1796769212-9363`, R2) : avant, canevas toujours en 153 et liste identique au contrôle du début (296 fichiers) ; les 17 planches en ligne étaient exactement leur version d'avant la 316, donc aucune retouche de ta part à rapatrier. `SKILL.md` et le moteur, mêmes empreintes. Un seul envoi, en mode « patch », des 17 sources (aucune n'a de ressource). Après : les 250 fichiers `project/` en ligne sont identiques au dépôt. Même limite qu'à la version 153 : contrôle des octets, pas de l'affichage dans la page du canevas.

## 08/12, suite : le site en ligne (étape 8) et le formulaire lu

- **L'adresse** : `https://niinaa1299.github.io/Ficolia_animation/` (Pages activé par toi, branche de travail, dossier `/docs`).
- **Le réseau de la session** refusait cette adresse et `tally.so`. L'environnement par défaut sert tous tes dépôts : un environnement personnel, « Ficolia_animation », a été créé avec ton accord, limité à ces deux adresses en plus des registres de paquets. La session l'utilise.
- **Construit** : l'API de Pages est fermée à la session, mais les Actions montrent « pages build and deployment » réussi sur `9186269`, le dernier commit, et un déploiement « github-pages » sur ce commit.
- **Servi** : les 233 fichiers de `docs/`, téléchargés depuis le site, sont identiques à l'octet près.
- **Vérifié en ligne** (outils du dépôt, nouvelle variable `BASE`, qui vise le site au lieu du serveur local) : 180 planches × 2 écrans, 0 erreur, les mêmes 68 « à voir » qu'en local ; page d'accueil, 15 liens, 0 cassé ; les onze parcours, 0 incident. 51 captures sur 54 sont identiques au contrôle local ; les trois autres sont celles de l'ouverture, prise à un autre instant de son animation, aux mêmes écrans.
- **Le formulaire lu** (lecture seule, rien envoyé ; détail dans `formulaire.md`, §4) : le champ caché s'appelle bien `ecran`. Le reste est conforme, sauf la description : il y manque « Merci de tester Ficolia. », « Ne donnez aucune information sur votre santé ni sur celle d'un proche. » et « Vos réponses sont enregistrées par Tally. » La réponse courte s'intitule « Votre identifiant ».
- **Limites** : Chromium et non Safari, comme en local ; aucun commentaire n'a été envoyé, donc l'arrivée d'une réponse dans Tally reste à prouver par ton essai (étape 9).

## 08/12, suite : l'essai sur iPhone, le plein écran (317) et l'économie d'énergie (318) ; tes commentaires du soir

**Tes mots** : « sur iphone 13 : ecran trop zoomé, l'animation de première ouverture n'est pas lancée » ; puis « c'est bon animation réglée — 4. oui aA affiche 100%. on ne voit pas l'écran affiché dans son entiereté » ; à mes deux questions, « Plein écran (Recommandé) » et « Économie d'énergie ».

- **Le plein écran (317)**, version de test seulement, poussé en `39b7d74` : ajoutée à l'écran d'accueil du téléphone, elle s'ouvre sans les barres du navigateur (manifeste, balises Apple, icône « Ficolia test » : le symbole de la figue sur ivoire rosé, proposition, `outils/icones-version-test.mjs`). La barre du test s'agrandit de la zone de la barre d'accueil d'iOS, et `vt.js` lit sa hauteur au lieu de supposer 52 px : sans cela, ses boutons auraient débordé dès que Safari replie ses barres, défaut déjà présent avant ce soir. La page d'accueil du test porte la consigne « Sur téléphone, en plein écran » (proposition), masquée sur ordinateur et une fois en plein écran.
- **Contrôles** : les 180 planches ne diffèrent que par les six lignes ajoutées ; vérification complète, 0 erreur (les mêmes 68 « à voir ») ; onze parcours, 0 incident ; émulation d'un iPhone 13 (zones sûres de 34 px en bas et de 47 px en haut) : barre de 86 px, boutons de 44 px au-dessus de la barre d'accueil, écran de 711 px au lieu de 612 ; site en ligne reconstruit depuis `39b7d74`, ses 235 fichiers identiques à `docs/`, manifeste servi comme tel.
- **Limites** : Chromium n'émule pas le mode plein écran lui-même (`display-mode`) : le chemin propre à l'iPhone (`navigator.standalone`) a été simulé, pas essayé ; ton essai le confirmera. L'ouverture et l'accueil, à hauteur fixe, montrent 711 px sur 844 (le haut du ciel en faisant défiler) ; ils pourraient s'afficher entiers, réduits à 84 %. Plus de bouton « Précédent » du navigateur dans ce mode. Tally s'ouvrira probablement dans une feuille Safari par-dessus l'application : non vérifié. Le nom « Ficolia test » s'écarte de `D-108` (le nom seul) : proposition.
- **L'économie d'énergie (318)** : en ce mode, Safari ne lance pas les vidéos d'elles-mêmes ; l'ouverture passe à sa version sans vidéo. Ajouté aux contrôles d'avant séance (`propositions/2026-12-03-test-hors-cible/plan.md`, §5). Lancer la vidéo au premier toucher reste possible : à montrer d'abord en captures, si tu le veux.
- **Le canevas** : abonnement aux commentaires envoyés à Claude (à ta demande). Contrôle R3 à la version `1796771939-118e` (deux versions après la 154, nées de tes commentaires) : les 250 fichiers du projet sont identiques au dépôt ou aux copies préparées ; aucune retouche à rapatrier.
- **Tes deux commentaires du soir**, réponses données en conversation (R6 : pas de réponse sur le canevas sans ton accord) :
  - *E1-Verdict, la phrase du parfum* (« pourquoi cette phrase ? alors que le parfum n'est pas la raison du niveau du produit si on suit le détail de la liste inci ? ») : la phrase est juste pour le produit réel (`T-621` : le lait corps est jaune par le seul parfum), mais la liste d'exemple du lait corps marque toujours, au niveau 2, deux « [Ingrédient déterminant — exemple] » ; elle n'a pas été mise à jour avec la décision 308. L'écran se contredit, sur la tâche « Comprendre un verdict » du test. Proposé : au niveau 2 du lait corps, le parfum devient l'ingrédient qui détermine le niveau, sans autre déterminant (recommandé) ; ou revenir à l'ancienne phrase ; ou laisser tel quel (déconseillé). En attente de ton choix.
  - *E1-Allaitement, « pas pris en compte »* (« n'est pas pris en compte ») : 3 fois dans 16 planches ; avec « n'est », l'accord : « Application… » et « Inhalation… » → « n'est pas prise en compte », « Dépôt… » → « n'est pas pris en compte » ; la case positive « pris en compte » → « est pris en compte », par symétrie. En attente de ton accord sur l'accord et la portée.
- **Trois anciens fils encore ouverts** : « Les données » (02/11) attend ton choix entre A et F (ma préférence : D) ; « relier au produit non évalué » et « guider la saisie du code » (25/11) sont faits depuis la version 142, à résoudre par toi.


## 08-09/12, nuit : tes commentaires envoyés à Claude, traités sur le canevas (version 159)

Tes commentaires arrivent maintenant « envoyés à Claude » : chacun demande d'agir et de répondre dans son fil, sans le résoudre. Les six fils ont reçu leur réponse ; aucun n'a été résolu.

- **Contrôle R3** (version `1796773344-4646`) : une retouche de ta part sur E2-Liste-Coller (la phrase « Le nom et la marque nous sont envoyés pour aider à compléter le catalogue. La liste n'est pas conservée. » retirée ; il reste un paragraphe vide). Reprise telle quelle dans le dépôt, avant tout le reste. E1-Aide-Info et E1-Aide-Echelle étaient, en ligne, leur version d'avant mes modifications.
- **E1-Aide-Info, fil 14547e9e** (« mettre l'écran en fond en mode grisé, une fois appuyé sur compris les couleurs reviennent ») : tant que la bulle est ouverte, le contenu et la barre de navigation sont en gris (`filter: grayscale(1)`) ; « Compris », ou le « i » qui ferme la bulle, rend les couleurs en fondu de 0,32 s, sans fondu si « réduire les animations ». Question posée : griser aussi les quatre autres bulles (échelle, scanner, historique, menu) ; mon choix : oui.
- **E1-Aide-Info et E1-Aide-Echelle, version de test** : sur téléphone, les bulles ne pointaient plus leur cible (position mesurée sur 844 px). Elles suivent maintenant la hauteur de l'écran (`--vt-h`) et le tassement du cadre de la photo (jusqu'à 45 px, `clamp`). Mesuré : la bulle du « i » est 22 à 25 px au-dessus de lui, celle de l'échelle 19 à 21 px au-dessus de la jauge, de 360 × 640 à 412 × 915. Sur le canevas, rien ne change.
- **E2-Liste-Produit, fil ec2527b0** (« bug emplacment ») : la barre de navigation remontait sous « Allaitement ». Cause : le cadre « Pas de photo : liste collée » fait 132 px et l'écran n'a pas de bouton « Ce n'est pas ce produit » pour remplir le bas. La barre est calée en bas (`margin-top: auto`). Mesuré sur les 154 planches qui montrent la barre dans leur état par défaut, et sur les 12 fiches produit en variante sans photo : c'était la seule.
- **E2-Liste-Allaitement, fil 7855b9fc** (« bug emplacement : trop collé à l'encadré bleu ») : la marge du haut de la carte du verdict est « auto » sans photo, donc nulle quand l'écran est plein. L'encadré « liste collée » porte maintenant 12 px sous lui (et la carte 0 avec photo, pour ne pas faire 24). Même correction sur E2-Liste-Verdict : sur le canevas, la carte y descend de 6 px (l'espace libre se partage entre deux marges automatiques) ; sur téléphone, elle aurait touché l'encadré. Mesuré dans la version de test : 12 px.
- **E2-Recherche-HorsLigneCatalogue, fil 66d544cc** (« pourquoi ce bleu ? pas homogène avec le bleu de l'encadré info ») : mon erreur du 25/11. Tu avais demandé « l'encadré bleu d'information » (292) ; j'avais pris le bleu ardoise (fond `#E9EFF4`, proposé le 29/10 pour le repère du parfum, repris le 04/11 pour la décision 267) au lieu de l'encadré à « i » (fond `#E3EDF8`, contour `#2B5C8F`, décisions 51 et 88). Corrigé sur les dix copies de la recherche, texte inchangé, avec le « i » de chaque planche. Question posée : passer aussi à l'encadré à « i » les quatre encadrés restés en bleu ardoise (liste collée sur trois écrans, « plusieurs versions ») ; mon choix : oui.
- **Fils d12449e8 (phrase du parfum) et e762595a (« n'est pas pris en compte »)** : les réponses données en conversation ont été postées dans leurs fils, avec les options numérotées. Rien n'est appliqué avant ton choix : pour le parfum, mon choix est que le parfum devienne l'ingrédient qui détermine le niveau 2 dans la liste du lait corps ; pour « pas pris en compte », l'accord (« n'est pas prise en compte » pour l'application et l'inhalation, « n'est pas pris en compte » pour le dépôt, « est pris en compte » pour la case positive).
- **Contrôles** : rendus avant et après comparés (seules les zones attendues changent) ; version de test reconstruite, vérification complète 180 planches × 2 écrans, 0 erreur, 70 « à voir » : les 68 d'avant, plus deux sur E1-Aide-Info (le « i » couvert par la bulle), qui viennent de ce que l'outil fait défiler le « i » jusqu'au milieu de l'écran alors que la bulle reste fixe ; sans défilement, il est visible sous la bulle. Onze parcours : 0 incident.
- **Enregistré et poussé** (`8d55947`) ; site en ligne redéployé (fichiers servis identiques à `docs/`).
- **Le canevas, version 159** (`1796774528-0204`, R2) : avant l'envoi, les 15 planches en ligne étaient exactement leur version d'avant mes modifications (aucune retouche à écraser) ; un seul envoi en mode « patch », dont dix copies préparées par `outils/preparer-publication.py` (planches à ressources). Après : les 250 fichiers du projet sont identiques au dépôt ou aux copies préparées.
- **Limites** : Chromium, pas Safari ; la mesure de la barre de navigation porte sur l'état par défaut des planches (et sur la variante sans photo des fiches produit), pas sur chaque combinaison de réglages ; le paragraphe vide laissé par ta retouche de E2-Liste-Coller ajoute une ligne blanche sous le champ « Marque », gardée telle quelle.


## 09/12, nuit : tes trois commentaires d'après minuit (version 161)

Trois commentaires « envoyés à Claude » ; chacun a reçu sa réponse dans son fil, aucun n'a été résolu. Les fils 14547e9e, ec2527b0, 7855b9fc, 66d544cc et 68e27871 ont été résolus par toi sans réponse aux questions qu'ils portaient (griser les quatre autres bulles ; passer à l'encadré à « i » les quatre encadrés ardoise restants) : rien n'est fait de ces deux propositions.

- **E1-Allaitement, fil e762595a** (« oui ok : tout accordé ») : sur les 16 planches, « Application du produit sur le mamelon » et « Inhalation du produit par bébé » → « n'est pas prise en compte » ; « Dépôt du produit sur la peau de bébé » → « n'est pas pris en compte » ; « Produit présent à la tétée » → « est pris en compte ». L'état devenant une phrase, le titre du volet et le libellé pour lecteur d'écran joignent sujet et état par une espace (« … sur le mamelon n'est pas prise en compte »), au lieu de « : » et « , ». « Tétée : évaluation incomplète » inchangé. Le texte tient dans les cases, même à trois de front (six lignes).
- **E1-Verdict, fil d12449e8** (« 1 ») : au niveau 2 du lait corps, le parfum porte « Détermine ce niveau » dans la liste et dans son volet (texte sous « Ce qui est en cause ») ; les exemples de déterminants n'y paraissent plus ; le réglage « Ingrédient qui détermine le niveau » ouvre le volet du parfum. Dix listes grossesse. **Correction d'une erreur de ma réponse** : j'avais écrit que la liste allaitement n'avait pas ce repère ; elle l'a, et la phrase du parfum est aussi sous le verdict allaitement du lait corps. Même règle appliquée aux dix listes allaitement, pour le seul cas « Lait corps » au niveau 2 ; dit dans le fil, réversible sur ton mot. Niveaux 1, 3 et 4, produit rincé, spray, baume : inchangés. **Question posée** : retirer « [Ingrédient déterminant — exemple] » de la liste du formulaire de signalement (19 planches), qui ne correspond plus à la liste du niveau 2 ; mon choix : oui.
- **E3-Verdict-ActualiserHorsLigne, fil a5b20715** (« je trouve que ce cas ne se produira pas en réalité : la connexion internet mettra directement à jour les données ») : réponse, sans rien modifier. Juste avec une connexion qui marche, et le registre le dit déjà : le blocage n'a lieu qu'« après échec de synchronisation » (`D-92`, `T-511`). Le cas reste possible quand la copie du téléphone a dépassé le seuil long (`T-242`, non fixé) et que la mise à jour échoue (pas de réseau, réseau trop faible, Ficolia en pause) : par exemple, une personne qui ouvre Ficolia rarement, en magasin, où le réseau est souvent mauvais (brief §1, `T-130`) ; ni iOS ni Android ne garantissent la mise à jour en arrière-plan d'une application peu ouverte, et l'iPhone la suspend en économie d'énergie. Et `D-92`/`T-511` (au plancher) interdisent alors d'afficher un vert périmé. Proposé : 1. garder l'écran sans connexion seul, retirer la variante « avec connexion » du plan et du simulateur de scan (planches gardées sur le canevas, pour mémoire) ; 2. garder les deux ; 3. retirer l'état (contraire à `D-92`, `T-511`). Avec 1, une seule phrase (Proposition) : « Ce verdict n'a pas été mis à jour depuis trop longtemps pour être affiché. La mise à jour demande une connexion. » ; elle règle aussi « Les données » (3.6a). Mon choix : 1. La version de test ne montre que la variante sans connexion (parcours 8).
- **Contrôles** : rendus avant et après comparés (36 planches, aucune erreur ; configurations non concernées identiques au pixel près, après un premier rendu instable refait) ; version de test reconstruite, vérification complète 180 planches × 2 écrans, 0 erreur, les mêmes 70 « à voir » ; onze parcours, 0 incident.
- **Enregistré et poussé** (`826aaea`).
- **Le canevas, version 161** (`1796776000-21a8`, R2) : avant l'envoi, canevas en `1796774717-9342` (tes résolutions de fils), les 250 fichiers du projet identiques au dépôt, les 36 planches remplacées exactement leur version d'avant (aucune retouche) ; aucune ne porte de ressource : envoi direct, mode « patch ». Après : les 250 empreintes en ligne sont celles du dépôt.
- **Limites** : Chromium, pas Safari ; la liste d'exemple du lait corps change selon le niveau (déjà vrai au niveau 1) : c'est un prototype, la liste réelle d'un produit ne change pas ; le seuil long (`T-242`) n'étant pas fixé, la fréquence du cas « à actualiser » ne peut pas être chiffrée.


## 09/12, matin : tes choix de CT-1.5, ta phrase du verdict à actualiser, les animations (décisions 319 à 323, version 165)

Tes mots, en réponse au relevé des phrases sous le verdict (CT-1.5) et aux quatre propositions sur les animations (conversation du 08/12) : « ok » au point A2, au point B2 et au point C2 ; « à modifier car sens pas clair » sur la phrase du niveau 1 du volet « i » ; « ok » à « Ce sont quatre propositions indépendantes : oui ou non pour chacune. » Dans le fil a5b20715 : « Ce verdict n'a pas été mis à jour par le téléphone depuis trop longtemps pour être affiché. La mise à jour demande une connexion internet. »

- **319, le verdict à actualiser** (fil a5b20715), 8 planches (E3-Verdict-Actualiser, -ActualiserHorsLigne, -Incomplet, -Rappel, -TypeNonPrecise, -TypeNonPrisEnCharge, E5-Verdict-Reevalue, -Reevalue-N3) : sans connexion, ta phrase entière, à la place de « Les données de ce verdict… » et de la ligne en gras « Pas de connexion : … » ; la variante avec connexion garde la première phrase seule et le bouton de prototype ; étiquette « Phrase de la porteuse (09/12) ». La note des listes d'ingrédients (E3-Ingredients-Actualiser, -Incomplet, -TypeNonPrecise) devient, **Proposition** : « Ce verdict n'a pas été mis à jour par le téléphone depuis trop longtemps : les ingrédients sont listés sans évaluation. » La question du fil (« Les données », 02/11, options A à F) est réglée par ta phrase, qui ne dit plus « les données ». **Reste à toi** : retirer ou non la variante avec connexion du plan et du simulateur de scan (mon choix 1 ; question reposée dans le fil).
- **320 (A2), l'accord** : « De plus, ce type de produit en accentue les effets. » (G3a, A3a ; 50 planches) et « Cependant, ce produit se rince, ce qui en atténue les effets. » (G1b, A1b ; 24 planches). Le sens des phrases validées le 20/11 ne change pas ; leurs étiquettes disent toujours « Phrase validée (CT-1.2, …) ».
- **321 (B2), le spray** : « Pour ce type de produit, un ingrédient est signalé par précaution. » (A2c, 22 planches).
- **322 (C2), les crochets du volet « i »** : la version de test masque la ligne « [Texte propre au niveau 2 (3, 4) — à rédiger avec la toxicologue] » (`outils/construire-version-test.py`, `masquer_crochets_volet`, 37 planches de la version de test) ; le canevas la garde (314).
- **Le niveau 1 du volet « i »** (« Une absence de signal ne prouve pas que les ingrédients sont sans effet. », décision 307) : « sens pas clair ». Rien n'est changé avant ton choix ; propositions en conversation. Contrainte relevée : ce volet paraît pour tout verdict de niveau 1, y compris le gel douche, dont la phrase dit qu'un ingrédient « appelle l'attention » ; une phrase « aucun effet nocif n'est connu » y serait fausse.
- **323, quand les animations jouent** : ton « ok » lu comme un oui aux quatre propositions (ma recommandation), à corriger si ce n'est pas le cas. Tracé pour l'étape Flutter dans `exports/LISEZMOI.md` (« Quand chaque animation joue ») : la connexion, le produit inconnu et le service indisponible animés la première fois de la séance, image fixe ensuite ; le délai de connexion sans rien pendant une seconde, un tour des cent pas, puis l'image fixe (remplace la boucle de 137) ; un écran de démarrage fixe, sans figue animée, aux lancements suivants ; l'image fixe en mode économie d'énergie. `cap-onboarding.md` (§2 et §4 : l'écran de chargement court « à proposer ») n'est pas modifié sans ton accord.
- **CT-1.5** : relevé des phrases figées pour le test, `propositions/2026-12-09-ct-1-5-phrases-figees/phrases-figees.md`. Correction de mon relevé du matin : l'écran hors parcours qui montre la phrase de niveau 1 en allaitement est le lait corps (`EA-Verdict-Gel-Source`), pas le gel douche.
- **Guide de séance (2.10)** : `propositions/2026-12-03-test-hors-cible/guide-de-seance.md`, Proposition, à valider par toi (2.11). Dix tâches, critères fixés d'avance, déroulé d'une heure, grille de notes sans donnée de santé. Le classement des niveaux passe avant tout écran de verdict (la jauge montre l'ordre). Le lien « Toilette des seins » est sur le verdict allaitement du gel douche : le chercher fait partie de la tâche 6, qui dépend de la fiche (`CT-2.1`, à écrire).
- **Contrôles** : rendus des planches changées regardés (verdict à actualiser avec et sans connexion, liste des ingrédients, gel douche, spray) ; version de test reconstruite, vérification complète 180 planches × 2 écrans, 0 erreur, les mêmes 70 « à voir » ; onze parcours, 0 incident ; captures du volet « i » au niveau 2 (ligne masquée) et du parcours 8 regardées.
- **Enregistré et poussé** (`b973ad2`).
- **Le canevas, version 165** (`1796817631-819e`, R2) : avant l'envoi, canevas en `1796816592-c5c5` (tes commentaires), les 250 fichiers du projet identiques au dépôt d'avant mes modifications (aucune retouche) ; 55 planches envoyées en un seul envoi « patch », aucune ne porte de ressource ; après, les 250 empreintes en ligne sont celles du dépôt. Réponse postée dans le fil a5b20715, non résolu.
- **Limites** : Chromium, pas Safari ; le relevé des phrases suit les liens visibles, pas ceux qui n'apparaissent qu'après un toucher ; la lecture de ton « ok » sur les animations est une interprétation.


## 09/12, midi : les fiches « Toilette des seins » et « Crevasses » (CT-2.1, CT-2.2)

Ta consigne : « 4. Ok », en réponse à « Relire les deux fiches (CT-2.4), si je les écris ». Les deux fiches sont écrites, en Proposition, à relire par toi puis par la toxicologue. Aucun numéro de décision : rien n'est validé.

- **Sources relues à l'original le 09/12.** Le site de la HAS a été autorisé dans l'environnement de la session (ton accord, 09/12) pour cette lecture.
  - ANAES, « Allaitement maternel – Mise en œuvre et poursuite dans les 6 premiers mois de vie de l'enfant », recommandations, mai 2002, chapitre VII.1, sans grade, donc accord professionnel (P3). La page de la HAS porte « Mis en ligne le 01 mai 2002 - Mis à jour le 19 juil. 2006 » et ne signale aucun texte de remplacement (`T-606`, première moitié).
  - Revue Cochrane CD007366.pub2 (Dennis, Jackson, Watson, 15/12/2014) : dernière version Cochrane dans PubMed le 09/12 (`T-606`, seconde moitié). Deux revues plus récentes, hors Cochrane, sont à peser par la toxicologue. Barja-Ore et al., 2026 : lait maternel contre lanoline, aucune différence, certitude très faible. Atli et al., 2026 : méthodes non médicamenteuses, lait maternel compris, jugées utiles, avec prudence.
- **Correction à porter au registre** : `D-191` cite l'ANAES sur les topiques par « insuffisamment évalués pour être recommandés ». Le texte dit : « En cas de lésions du mamelon, l'utilisation de topiques, de protège-mamelon et de coupelles d'allaitement a été insuffisamment évaluée pour être recommandée. » Le sens est le même, les guillemets ne l'étaient pas. Ma première version de la fiche « Crevasses » reprenait la citation fautive ; corrigée avant tout envoi. La citation de `D-191` sur l'hygiène est exacte, mot pour mot.
- **« Toilette des seins »** (`E6-Fiche-ToiletteSeins`) :
  - l'introduction est ton texte de la condition savon (17/10), repris mot pour mot ;
  - « Pourquoi ce conseil » rend en mots simples « semble augmenter l'incidence des douleurs des mamelons » ;
  - « Un conseil sur un geste » dit pourquoi la fiche paraît sur le verdict d'un nettoyant (`D-339`, motif 1) ;
  - le rappel général est à la fin.
- **« Crevasses »** (`E6-Fiche-Crevasses`) : les quatre points obligatoires de `D-274`, rien de plus.
  - La cause et l'aide d'un professionnel, d'après l'ANAES.
  - Les soins appliqués sur le mamelon, d'après Cochrane et l'ANAES.
  - Ce que dit un verdict : il porte sur la composition et ne dit pas de renoncer à soigner.
  - Le rappel général, à la fin.
  - Pas de section « Sur le mamelon et l'aréole » (fil 9d5fb425, 04/11). Le dernier point en est voisin, mais `D-274` l'exige : c'est à toi de le garder ou non.
- **Écarté, faute de place dans `D-274` ou par la règle `T-402`** :
  - l'ANAES : « Une sensibilité douloureuse est souvent inévitable au début de l'allaitement » ; « La persistance de la douleur malgré une prise correcte du sein doit faire évoquer une pathologie, en particulier une mycose » ;
  - Cochrane : la douleur redescend à un niveau léger vers 7 à 10 jours pour la plupart (une durée, `T-402`, et une forme de promesse).
- **Contrôles** :
  - rendus regardés, haut et bas de chaque fiche, 0 erreur ;
  - version de test reconstruite : seules les deux fiches changent dans `docs/` ;
  - vérification complète, 180 planches × 2 écrans, 0 erreur, les mêmes 70 « à voir » ;
  - onze parcours, 0 incident ; les parcours 4 et 5 ouvrent les fiches, étiquettes de statut masquées.
- **Enregistré et poussé** (`6b38e78`).
- **Le canevas, version 166** (`1796818806-d120`, R2). Avant l'envoi, le canevas était en version 165 (`1796817631-819e`) et ses 250 fichiers du projet étaient identiques au dépôt d'avant mes modifications : aucune retouche de ta part. Les deux fiches ont été envoyées en un seul envoi « patch » ; elles n'utilisent aucune ressource. Après l'envoi, les 250 empreintes sont identiques au dépôt.
- **Reste visible dans les parcours 4 et 5** : la phrase du panneau du renvoi, « [Ce que la fiche apporte, en une phrase — à rédiger] », sur 22 planches de verdict (j'avais écrit 24 : c'est le nombre de planches qui mènent à « Crevasses »). Proposition en conversation, rien n'est appliqué.
- **Limites** :
  - Chromium, pas Safari ;
  - PubMed seulement pour Cochrane, la bibliothèque Cochrane n'a pas été consultée ;
  - les deux revues de 2026 ne sont lues que par leur résumé ;
  - « de la façon dont le bébé prend le sein » adoucit « une mauvaise prise du sein » de l'ANAES ; le sens est gardé, le mot ne l'est pas.


## 09/12, après-midi : tes réponses (décisions 324 à 327)

Tes mots, en réponse à mon message sur les fiches : « ok » à la variante « avec connexion » (mon choix 1), « ok » aux deux phrases du panneau, « ok » à la validation du guide de séance ; sur la relecture des fiches : « Je propose une session dédiée à tous les contenus textes de l'application. Les phrases sont trop génériques. le chantier me semble plus gros qu'une simple relecture. » ; sur les points plus anciens : « lesquels ? ».

- **324, le verdict à actualiser avec connexion** (fil a5b20715, option 1 de ma réponse du 09/12) :
  - le plan (`E0-Plan`) ne mène plus à `E3-Produit-Actualiser` ni à `E3-Verdict-Actualiser` (« 209 écrans » au lieu de 211) ;
  - le simulateur de scan ne propose plus « Verdict à actualiser », sur les 11 écrans qui le portent (`E1-Scan`, `E1-Aide-Scan`, les quatre `E3-Scan-*`, les cinq `E5-Scan-*`) ; sa liste interne garde l'entrée, pour que les autres résultats gardent leur numéro ;
  - les planches de verdict et d'ingrédients gardent « Verdict à actualiser » dans leur réglage d'état : c'est lui qui fait de `E3-Verdict-Actualiser` la variante gardée pour mémoire ;
  - les deux planches restent sur le canevas, pour mémoire ;
  - `E3-Ingredients-Actualiser` reste au plan : la chaîne sans connexion y mène aussi.
  - Je n'ai pas répondu dans le fil : ton « ok » est venu en conversation.
- **325, la phrase du panneau du renvoi**, ta validation de ma proposition :
  - « Ce que disent les recommandations sur les crevasses. » ;
  - « Ce que disent les recommandations sur la toilette des seins. »
  - Elle est posée sur 22 planches. Sur 16, une valeur `ficheApport` suit la fiche ouverte ; les 6 autres ne mènent qu'à « Crevasses ».
  - Le texte prend la couleur du texte courant (`#321C31`), le gris étant réservé aux crochets.
- **326, le guide de séance validé** (2.11, pour le guide). La version de test se revoit à la relecture finale.
- **327, une séance dédiée à tous les textes de l'application** (ta proposition). Elle remplace la relecture des deux fiches (`CT-2.4`) ; les fiches restent en Proposition, non validées. Date à fixer ; mon avis : après les tests, qui diront quelles phrases ne passent pas.
- **Correction de mon erreur du matin** : dans `A-FAIRE.md`, j'avais laissé en attente l'essai en plein écran et la phrase de santé du formulaire Tally, alors que ta réponse « 1. Fait » les couvrait.
- **Les points plus anciens, relevés pour ta question** :
  - « [Ingrédient déterminant — exemple] » dans le formulaire de signalement, 19 planches (mon choix : le retirer) ;
  - le repère du parfum sur les dix listes allaitement du lait corps, que j'ai ajouté de moi-même le 09/12 (mon choix : le garder) ;
  - la phrase du niveau 1 du volet « i » (1 ou 2).
- **Contrôles** :
  - rendus avant et après des 24 premières planches changées : 21 identiques au pixel près ; le plan et les deux planches qui montrent le panneau ouvert changent comme prévu ; puis les 10 autres simulateurs de scan : voir ci-dessous ;
  - les 10 autres simulateurs de scan : identiques au pixel près (seule la liste du réglage change) ;
  - version de test reconstruite : les 16 planches à `ficheApport` et les simulateurs de scan présents dans la version de test changent dans `docs/` ;
  - vérification complète, 180 planches × 2 écrans, 0 erreur, les mêmes 70 « à voir » ;
  - onze parcours, 0 incident ; les panneaux des parcours 4 et 5 portent les deux phrases.
- **Limite** : `E3-Produit-Actualiser` et `E3-Verdict-Actualiser` restent dans la version de test, car les écrans de scan et la planche commune des verdicts contiennent des liens vers elles. Ces liens ne s'affichent que pour le résultat de scan « Verdict à actualiser », qui n'est plus proposé, ou dans l'état « avec connexion » lui-même (`retAct`). La version de test ne montre ni l'un ni l'autre, et aucun parcours n'y mène.
- **Le canevas, version 168** (`1796826081-67c3`, R2) :
  - avant l'envoi, le canevas était en version 167 (`1796824813-f96b`). Ce n'est pas un envoi de ma part ; ses 250 fichiers du projet sont identiques au dépôt d'avant mes modifications (`b93c491`), empreinte par empreinte, et `canvas.json` aussi. Cette version ne change donc aucun fichier, et il n'y a aucune retouche à rapatrier. Je ne sais pas ce qui l'a créée ;
  - les 34 planches changées (`f76db56`) ont été envoyées en un seul envoi « patch » ; aucune ne cite `assets/` ;
  - après l'envoi, les 250 empreintes en ligne sont celles du dépôt.
  - **La prochaine séance compare à la version 168.**

## 09/12, soir : tes réponses sur les trois points anciens (décisions 328 à 330)

Tes mots, en réponse à mon message de l'après-midi :
- sur le parfum de la ligne allaitement : « pour la ligne allaitement : ne pas mettre le parfum comme ingrédient déterminant afin de pouvoir tester une autre phrase du niveau jaune. » ;
- sur la phrase du niveau 1 du volet « i » : « supprimer cette phrase elle est trop ambigue » ;
- sur « [Ingrédient déterminant — exemple] » dans le formulaire de signalement : « adaoter en fonction de la liste inci depuis la grossesse/ depuis l'allaitement pour que tout soit cohérent ».

Puis ta question : « l'animation produit inconnu peut être glissé dans le test ? si oui à quel moment ? » (réponse en conversation, rien de changé).

- **328, la ligne allaitement du lait corps** :
  - les dix listes allaitement : le parfum ne détermine plus le niveau ; au niveau 2, l'exemple « [Ingrédient déterminant — exemple] » revient, marqué « Détermine ce niveau ». C'est l'état d'avant mon extension du 09/12 (fil d12449e8) ;
  - les 22 verdicts allaitement : au niveau 2 du lait corps, la phrase validée A2a-2 revient, celle de la table du 25/11 (décision 295) : « Au moins un ingrédient de ce produit est peu étudié pour l'allaitement. De plus, ce type de produit augmente l'exposition aux ingrédients. » ;
  - la ligne grossesse ne change pas : le parfum y détermine le niveau 2, avec sa phrase (308) ;
  - « Contient du parfum » en tête de liste et la case « Produit parfumé » du verdict restent ;
  - c'est mon choix de phrase pour « une autre phrase du niveau jaune » : A2a-2 est la phrase que la table attribuait à ce cas. Autre possible : A2c, « Pour ce type de produit, un ingrédient est signalé par précaution. », déjà sur le spray.
- **329, la phrase du niveau 1 du volet « i »** :
  - retirée des 53 planches qui la portaient, dans le canevas comme dans la version de test ;
  - la ligne vide ne s'affiche pas (même mécanisme que la décision 322) ;
  - le volet du niveau 1 garde « Ce niveau porte sur la composition, dans ce type de produit. » et le rappel « Ce n'est pas un avis médical… » ;
  - `outils/construire-version-test.py` n'enveloppe plus deux fois cette ligne.
- **330, la liste du formulaire de signalement** :
  - les 47 écrans de verdict notent, au toucher, leur produit, leur ligne et leur niveau (mémoire de session, `ficolia-verdict-etat`, à côté de `ficolia-verdict` de la décision 275) ;
  - les 19 planches du formulaire en tirent la liste de « Choisir dans la liste ». C'est celle de l'écran des ingrédients, pour le produit de la carte (décision 278), sur la ligne et au niveau du dernier verdict touché de ce produit ;
  - sans verdict de ce produit, la liste prend la ligne de la planche (allaitement pour `E4-Signalement-Allaitement`, grossesse sinon) et le niveau du verdict d'exemple du produit ;
  - mêmes listes et mêmes règles que les écrans des ingrédients : pas d'exemple déterminant au niveau 1, ni pour une évaluation incomplète, ni au niveau 2 du lait corps en grossesse (le parfum) ;
  - conséquence : depuis la grossesse, « [Ingrédient déterminant — exemple] » n'est plus proposé au niveau 2 du lait corps ; depuis l'allaitement, il l'est.
- **Contrôles** :
  - rendus avant et après des 82 planches touchées. 13 changent comme prévu : les verdicts allaitement du lait corps au niveau 2, ses listes, le volet ouvert du niveau 1, la liste du formulaire. Cinq autres varient d'un rendu à l'autre sans changement de source (leurs animations : vérifié en rendant deux fois l'état actuel). Les autres sont identiques au pixel près ;
  - sept trajets réels, du produit au verdict puis à « Choisir dans la liste », dans la version de test : lait corps en grossesse et en allaitement, niveaux 1 et 3 du parcours 11, gel douche, baume, formulaire ouvert seul. Les sept listes sont celles attendues, 0 erreur ;
  - dans les mêmes trajets, la liste du formulaire est identique à celle de l'écran des ingrédients, sauf aux niveaux 3 et 4 du parcours 11 (limite 1) ;
  - version de test reconstruite : 180 planches × 2 écrans, 0 erreur, les mêmes 70 « à voir » ; onze parcours, 0 incident ; le parcours 3 montre A2a-2.
- **Limites** :
  1. **Défaut ancien, relevé ce soir** : depuis `E2-Verdict-N3` et `E2-Verdict-N4` (parcours 11), l'écran des ingrédients (`E2-Ingredients`) s'ouvre à son propre niveau, le 2. Il affiche « Composition à signal modéré » et le parfum déterminant, sous un verdict de niveau 3 ou 4. Le formulaire, lui, suit le verdict. Proposition en conversation : que l'écran des ingrédients suive aussi le niveau du verdict d'où l'on arrive.
  2. La liste suit le produit de la carte. Si le dernier verdict touché est celui d'un autre produit, la liste est celle du produit de la carte, à son niveau d'exemple : cohérente avec la carte, pas avec ce verdict. La carte elle-même suit l'écran produit (décision 278), pas le verdict.
  3. Les produits sans liste d'exemple (gel hydroalcoolique, crème mains, coloration, coffret, huile essentielle) gardent la liste du lait corps, comme avant.
  4. Les listes propres à l'évaluation incomplète et au verdict à actualiser (« [Ingrédient non reconnu — exemple] ») ne sont pas reprises : le formulaire montre la liste ordinaire au niveau noté.
  5. Six planches d'étude allaitement (`EA-Verdict-Renvoi-*`, `-Gel-Icones`, `-Lait-Drapeau`, `-Baume-RenvoiLien`) ne notent rien et mènent au formulaire grossesse. Elles sont hors de la version de test.
  6. Au niveau 2 de la ligne allaitement, le lait corps a désormais deux causes : le parfum et l'exemple déterminant. La règle quand deux causes donnent le même niveau reste ouverte (CT-1.2 v2, §5 ; 309) : A2a-2 est le choix du test, pas une règle.
- **Le canevas, version 170** (`1796829361-45ce`, commit `4c0ec80`) :
  - avant l'envoi, il était en version 169 (`1796827012-a5fe`), qui n'est pas de moi. Ses 250 fichiers de planches sont identiques au dépôt (commit `e046440` et copies préparées) : aucune retouche à rapatrier ;
  - envoyées : les 82 planches touchées. 63 directement ; les 19 du formulaire de signalement, qui référencent `assets/`, par `outils/preparer-publication.py` ;
  - après l'envoi, 250 empreintes identiques au dépôt (les 19 copies préparées comprises) ;
  - **la prochaine séance compare à la version 170.**

## 09/12, fin de soirée : décisions 331 à 333

Tes mots, en réponse à mon message de 328 à 330 :
- sur ma proposition « que l'écran des ingrédients suive le niveau du verdict d'où l'on arrive, seulement quand on y arrive depuis ce verdict. Les planches ouvertes seules sur le canevas garderaient leur réglage » : « ok » ;
- sur la limite « Évaluation incomplète et verdict à actualiser : leurs listes propres ne sont pas reprises dans le formulaire. Six planches d'étude allaitement, hors de la version de test, mènent encore au formulaire grossesse » : « à corriger » ;
- sur ma question « est-ce que je corrige l'écran des ingrédients […] et est-ce que j'ajoute la tâche 8 bis « produit inconnu » au guide de séance, en passant la tâche 10 à 5 minutes ? » : « ok ».

- **331, l'écran des ingrédients suit le verdict** :
  - cinq listes grossesse (`E1-`, `E2-`, `E5-Ingredients`, `E1-`, `E2-Ingredients-Gel`) et neuf listes allaitement (`E1-`, `E2-Ingredients-Allaitement(-Gel)`, `E5-Ingredients-Allaitement`, `EA-Ingredients-Baume`, `-Gel`, `-Lait`, `-Spray`) ;
  - elles prennent le niveau du verdict noté (décision 330) à une condition : le dernier pas noté dans la mémoire de session (`ficolia-pile`, décision 288) mène du verdict noté à cet écran. Le produit et la ligne doivent aussi être les mêmes ;
  - sur la ligne allaitement, la zone de tétée incomplète suit aussi : les 16 verdicts allaitement la notent désormais (`zone`) ;
  - planche ouverte seule, ou arrivée d'ailleurs : son réglage reste.
- **332, les listes propres et les six planches d'étude** :
  - les huit verdicts à état (`E3-Verdict-*`, `E5-Verdict-Reevalue`, `-N3`) notent la liste qu'ils ouvrent : ingrédient non reconnu, type de produit non précisé, verdict à actualiser ;
  - le formulaire (19 planches) en reprend la liste. Pour l'ingrédient non reconnu, « [Ingrédient non reconnu — exemple] » est ajouté. Dans les trois cas, aucun exemple déterminant, comme sur ces écrans (aucun niveau affiché) ;
  - les six planches d'étude (`EA-Verdict-Renvoi-Panneau`, `-Photo`, `-Rond`, `EA-Verdict-Gel-Icones`, `EA-Verdict-Lait-Drapeau`, `EA-Verdict-Baume-RenvoiLien`) notent leur état (décisions 275, 330) et mènent au formulaire allaitement (`E4-Signalement-Allaitement`).
- **333, le guide de séance** :
  - tâche 8 bis « Un produit inconnu » (parcours 7, 2 min, utile), après la tâche 8 : consigne, critère (`T-196`, `T-512`), notes, ligne dans la grille ;
  - la tâche 10 passe de 7 à 5 minutes ; la 8 bis rejoint les tâches à sauter en cas de retard (2, 8, 8 bis, 9) ;
  - limites ajoutées : public hors cible, animation qui peut passer inaperçue, animation rejouée à chaque ouverture dans le test (323).
- **Contrôles** :
  - rendus avant et après des 63 planches touchées : identiques au pixel près, à part l'animation du formulaire envoyé. Deux écarts d'un premier rendu venaient du rendu « avant » lui-même (deux nouveaux rendus « avant » sont identiques aux rendus « après ») ;
  - version de test reconstruite : 180 planches × 2 écrans, 0 erreur, les mêmes 70 « à voir » ; onze parcours, 0 incident ;
  - **31 couples verdict → écran des ingrédients** dans la version de test : 8 discordaient avant (parcours 11 aux niveaux 1, 3 et 4 ; `E5-Verdict-Reevalue-N3` ; quatre planches `EA-Verdict-*`), aucun après ;
  - **28 verdicts** de la version de test, liste de l'écran des ingrédients comparée à celle du formulaire : 27 identiques, 1 écart (limite 1). Mêmes contrôles sur les six planches d'étude, dans une version de test temporaire qui les inclut, hors du dépôt : 6 identiques, et « Retour au verdict » du formulaire ramène à la planche d'étude ;
  - les sept trajets de la décision 330 donnent toujours les listes attendues ;
  - écran des ingrédients ouvert seul, ou rouvert après la barre d'onglets : son réglage (niveau 2).
- **Limites** :
  1. **Écart ancien, relevé ce soir** : la liste allaitement du gel douche de `EA-Ingredients-Gel` n'a ni « [Ingrédient signalé — exemple] » ni la mention « produit rincé ». La décision 313 (08/12) les avait ajoutés aux cinq autres listes allaitement du gel, pas à celle-ci. Elle est dans la version de test (depuis `EA-Verdict-Gel`) ; le formulaire, lui, propose l'ingrédient signalé. Proposition en conversation : y appliquer 313.
  2. Sur le canevas, la mémoire de session est commune à l'onglet. Si ton dernier geste dans l'onglet a mené d'un verdict à un écran des ingrédients, cette planche montre le niveau de ce verdict sur la page du canevas, jusqu'au geste suivant. Elle reprend son réglage dès qu'on touche la barre d'onglets ou une planche `E0`. C'est déjà le cas des boutons « Retour » (décision 288).
  3. Le niveau suit le verdict, pas les autres réglages de l'écran des ingrédients (panneau ouvert au départ, produit rincé, photosensibilité).
  4. Les autres limites de 330 restent : la carte du formulaire suit l'écran produit (278) ; les produits sans liste d'exemple prennent celle du lait corps.
- **Le canevas, version 173** (`1796832263-7274`, commit `d2d8355`) :
  - avant l'envoi, il était en version 172 (`1796831973-e4b7`), qui n'est pas de moi. Ses 250 fichiers de planches sont identiques au dépôt (commit `4c0ec80` et copies préparées) : aucune retouche à rapatrier ;
  - envoyées : les 63 planches touchées. 44 directement ; les 19 du formulaire de signalement, qui référencent `assets/`, par `outils/preparer-publication.py` ;
  - après l'envoi, 250 empreintes identiques au dépôt (les 19 copies préparées comprises) ;
  - **la prochaine séance compare à la version 173.**

## 09/12, nuit : décisions 334 et 335

Tes mots, en réponse à ma question « J'ajoute l'ingrédient signalé et la mention « produit rincé » à `EA-Ingredients-Gel`, puis je publie cette planche et je reconstruis la version de test avant la relecture complète ? » : « oui, la séance des textes interviendra après la relecture complete pour les tests ».

- **334, la décision 313 sur les listes `EA-Ingredients-*`** :
  - la liste allaitement du gel douche reçoit « [Ingrédient signalé — exemple] », et son panneau la mention « L'incidence de cet ingrédient sur le verdict reste limitée, car ce produit se rince. », dans la forme de la décision 316 (jamais sur l'ingrédient qui détermine le niveau ; pas de mention si l'évaluation est incomplète) ;
  - appliqué à `EA-Ingredients-Gel`, et aussi aux quatre autres planches de la même famille (`EA-Ingredients-Baume`, `-Lait`, `-Spray`, `-Spray-Mention`). Elles portent la même liste du gel, que leur réglage « Produit d'exemple » affiche. C'est ainsi que 313 avait été posée le 08/12 : sur toutes les listes allaitement qui portent le gel, y compris celles dont le produit par défaut est un autre. Ces quatre planches ne changent pas avec leurs réglages par défaut.
- **335, la séance des textes (327)** : elle aura lieu après la relecture complète faite pour les tests. Sa date reste à fixer ; ta réponse ne dit pas si elle vient avant ou après les séances de test des 12 et 13/12.
- **Contrôles** :
  - rendus avant et après des cinq planches : seule `EA-Ingredients-Gel` change (une ligne de plus dans la liste) ; les quatre autres sont identiques au pixel près ;
  - le panneau de l'ingrédient signalé, aux niveaux 1 et 2 et en évaluation incomplète, est identique au pixel près à celui de `E1-Ingredients-Allaitement-Gel`, la planche qui portait déjà 313. Réglées sur le gel, `EA-Ingredients-Baume`, `-Lait` et `-Spray` sont aussi identiques à elle. `-Spray-Mention` en diffère seulement sous le panneau : c'est une variante d'étude, avec sa mention en tête de liste ;
  - version de test reconstruite : 180 planches × 2 écrans, 0 erreur, les mêmes 70 « à voir » ; onze parcours, 0 incident ;
  - listes de l'écran des ingrédients et du formulaire : **28 verdicts sur 28 identiques** (l'écart de `EA-Verdict-Gel` est corrigé).
- **Limite** : `EA-Ingredients-Spray-Mention` n'est pas dans la version de test ; sa correction ne se voit que sur le canevas, en réglant son produit sur le gel.
- **Le canevas, version 175** (`1796844928-199e`, commit `1d07c62`) :
  - avant l'envoi, il était en version 174 (`1796833125-1a7e`), qui n'est pas de moi : seul le moteur de l'artéfact y change (`artifact-type/app.js`) ; ses 250 fichiers de planches sont identiques au dépôt, aucune retouche à rapatrier ;
  - envoyées : les cinq planches `EA-Ingredients-*`, directement (aucune ne référence `assets/`) ;
  - après l'envoi, 250 empreintes identiques au dépôt ; les cinq planches envoyées sont exactement celles du commit `1d07c62` ;
  - **la prochaine séance compare à la version 175.**

## 09/12, nuit, suite : la relecture complète de la version de test

Ta demande : « Ensuite on relit tout, puis tu vérifies que la version teste est bien celle du lien » ; et « la séance des textes interviendra après la relecture complete pour les tests » (335).

- **Rapport** : `propositions/2026-12-09-relecture-version-de-test/relecture.md`, avec deux annexes. La première est le détail de l'agent qui a relu les textes. La seconde liste les textes entre crochets, planche par planche.
- **Relu** :
  - le guide de séance : chaque phrase qu'il cite est comparée aux écrans des onze parcours ;
  - le plan du 03/12 et la page d'accueil du test ;
  - les textes des 180 planches de la version de test : rendu, 1016 touchers sur deux niveaux, chaînes du gabarit et du script ;
  - contrôles : mots interdits, règles du brief, fautes, incohérences, restes de travail.
- **Constats repris** : chacun vérifié dans les fichiers ; les comptes de planches sont refaits par recherche dans `docs/app` et dans les sources. Aucune faute d'orthographe.
- **Proposé, en attente de ton accord** (rien n'est corrigé dans `docs/` ni sur le canevas) :
  - six corrections avant les séances (rapport §2) ;
  - quatre retouches du guide de séance (§3).
- **Rappelé sans proposition** (§4) : des points que tu as déjà tranchés (262/320, 60, 132, 264/265, 118, le rappel du volet « i » chez la juriste).
- **Fait** : mon outil de rejeu, qui ouvrait au parcours 9 la ligne grossesse du produit réévalué au lieu de la ligne allaitement (commit `dd9eeb6`) ; la version de test n'est pas touchée.
- **Le lien** :
  - les 237 fichiers de `docs/` en ligne sur GitHub Pages sont identiques au dépôt, octet pour octet (contrôle refait en fin de relecture, cache contourné) ;
  - `docs/` est inchangé depuis `1d07c62` ;
  - le canevas est toujours en version 175 (`1796844928-199e`) : rien n'a été publié.
- **Limites** :
  - non vérifiés : les états qui demandent une saisie, un long défilement ou plus de deux gestes ; les retours à la ligne sur un vrai téléphone avec le texte agrandi ;
  - la grammaire est relue à la main (aucun correcteur grammatical disponible) ;
  - le formulaire Tally ne s'ouvre pas depuis la session.

## 09/12, nuit, fin : décision 336

- **Ta réponse** : « ok », à « J'applique les corrections 1 à 5 et les quatre retouches du guide, avec l'option (c) pour les fiches, puis je reconstruis la version de test, je pousse, je publie les planches sur le canevas et je revérifie le lien ? ».
- **336, fait** :
  - l'étiquette « Proposition · » de `E2-Liste-Coller` retirée ;
  - la phrase « vérifié » de l'écran de collage remplacée ;
  - les références du registre retirées de deux crochets ;
  - « validation de la toxicologue » ;
  - les deux fiches en « [Fiche en cours de rédaction] » dans la version de test seulement ;
  - le guide retouché (tâches 5, 6 et 9, limites).
  - Détail : rapport de relecture, §8.
- **Tenu pour ton avis**, parce que mes propositions heurtaient des décisions que je n'avais pas vérifiées pendant la relecture :
  - la mention « non vérifiée sur l'emballage » des verdicts sur liste collée (`D-344`, forme gardée le 25/11) ; ma recommandation : la garder ;
  - la phrase de la contribution photo (décision 152) ; ma recommandation : « Ficolia ne donne pas de verdict à partir de ces photos : la liste doit être lue et vérifiée. » (Proposition).
- **Contrôles** :
  - 45 planches rendues avant et après, un seul écart voulu ;
  - version de test : 0 erreur, les mêmes 70 « à voir », onze parcours sans incident ;
  - canevas en version 178 (`1796848657-1f30`, commit `96bd6e0`), 250 empreintes identiques au dépôt ;
  - lien en ligne : 237 fichiers sur 237 identiques.
  - listes de l'écran des ingrédients et du formulaire : 28 verdicts sur 28 identiques.
- **Le canevas avant l'envoi** :
  - versions 176 (`1796847100-050b`) et 177 (`1796848064-c18f`), qui ne sont pas de moi : mise à jour du moteur, son `SKILL.md` compris, relu ;
  - ses 250 fichiers (212 planches, 37 ressources, `canvas.json`) étaient identiques au dépôt : aucune retouche ;
  - **la prochaine séance compare à la version 178.**

## 10/12, matin : décision 337, clôture avant les séances de test

- **Tes réponses** : à « je garde « non vérifiée sur l'emballage » telle quelle sur les trois verdicts sur liste collée, et je remplace la phrase des 13 écrans de contribution photo par « Ficolia ne donne pas de verdict à partir de ces photos : la liste doit être lue et vérifiée. » ? » : « montre moi en brouillon avant de publier » ; puis, devant le brouillon : « ok puis cloture tout et pousse et met a jour le lien ».
- **337 a** : la mention « Verdict calculé sur une liste collée, non vérifiée sur l'emballage. » reste telle quelle (`D-344`, forme gardée le 25/11).
- **337 b** : dans les 13 planches `E4-Photo*`, « Ficolia ne donne pas de verdict à partir de ces photos : la liste doit être lue et vérifiée. » (Proposition, en attente de la juriste) remplace « …pas de verdict tout de suite : la liste doit d'abord être lue et vérifiée. ». « lue et vérifiée » reste (décision 152). Commit `a1f2a30`. Visible seulement à l'étape « Avant de commencer » hors signalement ; détail et limites : rapport de relecture, §9.
- **Contrôles** :
  - 13 planches rendues avant et après : deux écarts voulus (`E4-Photo`, `E4-Photo-Liste`) ; celui de `E4-Photo-Envoyees` vient de l'instant de capture de son animation (deux rendus de l'ancienne version diffèrent de même) ;
  - version de test : 0 erreur, les mêmes 70 « à voir », onze parcours sans incident ;
  - canevas en version 182 (`1796894433-0527`), 250 empreintes identiques au dépôt ;
  - lien en ligne : 237 fichiers sur 237 identiques.
- **Le canevas avant l'envoi** :
  - versions 179 à 181 (`1796889077-779c`, `1796890099-778e`, `1796893916-8673`), qui ne sont pas de moi : entre la 178 et la 181, seuls les fichiers du moteur changent ; `SKILL.md` et `canvas.json` sont inchangés ;
  - ses 250 fichiers (212 planches, 37 ressources, `canvas.json`) étaient identiques au dépôt : aucune retouche ;
  - **la prochaine séance compare à la version 182.**
- **Clôture** : toutes les décisions jusqu'à 337 sont appliquées, poussées et publiées ; la version de test en ligne est celle du dépôt. Rien n'attend Claude avant les séances des 12 et 13/12. Restent ouverts, à toi : la date de la séance des textes (327, 335) ; « du toxicologue » dans deux notes de traçabilité (`E0-Trace-2`, `E0-Trace-5`, hors version de test), relevé, non corrigé.

## 10/12, midi : registre v7.1, coches, la liste « à faire » remise à jour

- **Tes mots** : « le dépot est mis ajour avec la derniere version du registre / met à jour "à faire" / les coches sont faites ».
- **Coches relues** dans la page « Planning Ficolia » : `CT-1.5`, `PR-2.8`, `PR-3.11`, `PR-3.12`, cochées par toi le 10/12 (187 sous-tâches cochées en tout).
- **Registre v7.1** (25/11), sur `main` (commit `a46a416`, 10/12), copié dans la branche de travail (SHA-256 `aee6e3cb…`). Il n'inscrit aucune décision du prototype (`D-223`) ; `D-438` annotée (compteurs et règle 5.1.1(ii) de l'App Store, à régler avec les avocats) ; `D-528` nouvelle (« ne jamais faire perdre un scan », décisions 53, 107 et 112 du prototype). Pour l'étape 8 : 17 entrées citées par la note 218-288 et 32 par l'annexe A ont changé de la v7.0 à la v7.1 ; à repasser.
- **`prototype/A-FAIRE.md`** : bloc « 10/12, midi » en tête (ce qui reste, dans l'ordre) ; lignes périmées des §2 à §4 corrigées ; registre et planning de référence mis à jour (§0, « Sur quoi elle s'appuie », §7, §8).
- **Erratum** : « 250 planches » (09/12 et 10/12 au matin) : 250 fichiers du canevas, soit 212 planches, 37 ressources et `canvas.json`, tous comparés.

## 10/12, après-midi : les références du registre revérifiées ; ton calendrier

- **Tes mots** : à « Les autres références citées dans A-FAIRE.md n'y ont pas été revérifiées », « vérifie » ; aux points 5 et 6 de « Ce qui reste » (la date de la séance des textes et ton test de navigation ; les restes de décisions), « cette fin de semaine si j'ai encore des tokens claude sinon reporté à la semaine prochaine. ».
- **Méthode** : les 70 identifiants du registre cités par `prototype/A-FAIRE.md` relevés automatiquement, puis chacun relu dans la v7.1 (tête et annotations), à côté de chaque phrase de la liste qui le cite ; comparaison avec la v7.0 pour repérer ce qui a changé. Les questions du dossier v4 retrouvées dans sa copie lue le 03/12 (sources et table de correspondance, 119 questions). Les coches des sous-tâches `JU`, `AL` et `GR` relues dans la base du planning (état du 10/12).
- **Résultat** : les 70 entrées existent. 11 ont changé depuis la v7.0, dont 3 refermées et réduites (`O-67`, `O-107`, `T-192`).
- **Erreurs trouvées et corrigées dans la liste** :
  - `D-206` : fausse référence pour le risque d'une marque nommée (`D-206` porte les niveaux de NB_nourrisson). L'erreur vient de la décision 272 (05/11) ; l'étape 8 l'avait relevée (`releve-218-286.md`, §6), sans qu'elle soit reportée dans la liste. Le bon renvoi : question 2.12 b du dossier v4 ; au registre, `C-154` et l'additif A1 (`D-326`), repris par le dossier v4 (`T-610`) ;
  - « la juriste » au présent : remplacée par l'avocat retenu (`D-364`) ; avocat choisi et convention signée (`JU-1.6`, `JU-1.8`) ; note de phase 1 non cochée (`JU-1.9`). §5 réécrit d'après le planning (`PR-4` dépend de `JU-2`, `PR-3`, `PI-4`) ;
  - `O-67`, fermé le 20/11 (question 2.10 du dossier v4, `D-468`) ;
  - le calendrier de la toxicologue (`D-310`, `D-507`, `O-122` point 8 ; coches `AL-4.2`, `GR-7.5`, `GR-7.7`, `GR-5.2`).
- **Relevé, sans correction** : `T-242` et `D-502` (le seuil long, sous l'état « verdict à actualiser ») ; `T-373` et `O-74`, encore ouverts au registre (écarts pour l'étape 8) ; `O-107` réduit ; « la juriste » sur les planches (183 occurrences sur 109 planches ; 101 crochets sur 86 pages de la version de test), écart d'`O-73`, non corrigé (planches, canevas, `docs/`) ; l'envoi du nom et de la marque d'une liste collée (272) absent du dossier v4.
- **Ton calendrier**, tracé aux points 5 et 6 : ce week-end, s'il te reste des jetons Claude ; sinon, la semaine du 14/12.
- **Limites** : le contrôle dit si chaque entrée citée existe et dit ce que la liste lui fait dire ; il ne dit pas si la liste oublie une entrée utile. Les blocs datés gardent les références de leur jour. Les numéros du dossier v4 viennent d'une copie ; le dossier est à l'archive.

## 14/12 : ce qui est décidé ici est-il répertorié ?

- **Ta question** : « tout ce qui est décidé ici est répertorié ? ».
- **R1 et R3** : canevas lisible, version `1797284277-6272` ; ses 250 fichiers (212 planches, 37 ressources, `canvas.json`) identiques au dépôt, empreinte par empreinte ; depuis la 182, seuls les fichiers du moteur ont changé. Aucune retouche à rapatrier ; la prochaine séance compare à cette version.
- **Méthode** :
  - tous tes messages de cette conversation, du 02/12 au 14/12, ont été tirés de sa transcription : ceux envoyés entre deux tâches, ceux envoyés pendant que je travaillais, et les commentaires du canevas envoyés à Claude ;
  - chacun a été rapproché de sa trace ;
  - pour chaque numéro de 289 à 337, j'ai compté où il paraît : journal, `prototype/A-FAIRE.md`, tableau numéroté du complément de la note de reprise (§2 bis), passation du 02/12.
- **Résultat** :
  - les décisions 296 à 337 sont toutes au journal, avec tes mots, et dans `A-FAIRE.md` ;
  - le tableau numéroté s'arrêtait à 318 : **319 à 337 y sont ajoutées**, d'après le journal ;
  - trois choix des fils du canevas (nuit du 08 au 09/12) étaient appliqués et publiés sans numéro : **numérotés 338 à 340**, après coup (écran grisé derrière la bulle du « i », fil `14547e9e` ; accord des cases allaitement, fil `e762595a` ; parfum déterminant dans les listes grossesse du lait corps, fil `d12449e8`) ;
  - ce qui n'est pas numéroté (corrections de défauts, deux propositions restées sans réponse, réponses de méthode) est dit sous le tableau ;
  - le titre du §2 bis, « Décisions 218 à 272 », devient « Décisions 218 à 340 » (l'ancien titre est noté) ;
  - dans `A-FAIRE.md`, l'étape 8 porte sur les décisions 289 à 340.
- **Sans réponse de ta part à ce jour** :
  - le passage du dépôt en privé après les tests (315) ;
  - « la juriste » sur les planches (10/12) ;
  - le compte rendu des séances des 12 et 13/12, dont je ne sais rien.
- **Limites** :
  - la transcription est relue par programme puis à l'œil : un message coupé, ou mêlé à un autre texte, a pu échapper ;
  - le contrôle porte sur cette conversation seulement, pas sur les autres conversations du projet (registre, juridique, planning) ;
  - `CLAUDE.md` dit encore « décisions jusqu'à 295, canevas en version 148 » pour la passation du 02/12. C'est exact pour cette note, mais ce n'est plus l'état du prototype. Non modifié sans ton accord.
- **Les séances de test** : à ma question « Les séances de test des 12 et 13/12 ont-elles eu lieu ? », ta réponse : « Pas encore faites ». Nouvelle date à fixer. Noté dans `A-FAIRE.md` (bloc du 14/12, « Ce qui reste », point 1, ligne 2.12) et en tête du plan du test (`propositions/2026-12-03-test-hors-cible/plan.md`). La version de test et le guide ne portent pas de date : inchangés. Le dépôt reste public jusqu'à la dernière séance (315).

## 22/12 : la taille des vignettes (240 ou 320 px ?)

- **R1 et R3** : canevas lisible, en version `1797884243-39ae`. Ses 250 fichiers de projet sont identiques au dépôt, empreinte par empreinte : aucune retouche à rapatrier. Depuis la `1797284277-6272` (14/12), seuls les fichiers du moteur ont changé. Aucune autre session n'a poussé sur la branche.
- **Ta question** : « la taille des vignettes dont les écrans ont besoin (240 ou 320 px ?) ». Elle prolonge `D-437` (« la photo, une vignette livrée avec le catalogue ») et `O-94` (« le poids du catalogue et des vignettes, à mesurer »). Le registre ne donne aucune taille en pixels.
- **Méthode** : les 212 planches rendues avec le moteur du canevas, chacune dans son état par défaut, sur l'écran du prototype (390 × 844 points). Chaque dessin de produit est mesuré, avec ou sans libellé, ainsi que son cadre. Outil : `outils/verification/tailles-photos.mjs`. Aucun écran ne permet d'agrandir la photo.
- **Ce que les écrans affichent** : 126 planches montrent la photo du catalogue. Tailles en points d'écran (la taille « logique », avant la densité du téléphone) :

| Écran | Planches | Dessin du produit | Cadre |
| --- | --- | --- | --- |
| Écran produit (dont coffret, rappel, autre version) | 18 | 141 × 183 (coffret : 160 × 183) | disque blanc de 220, dans une carte de 350 × 273 |
| Sans verdict | 4 | 128 × 166 | disque de 184 |
| Type à préciser | 3 | de 88 × 115 à 101 × 132 | disque de 164 à 188 |
| Verdicts et volets | 51 | de 62 × 81 à 129 × 168, selon la longueur du texte du verdict | en-tête de 348 de large |
| Listes (recherche, historique, listes, ingrédients) | 36 | 30 × 39 | carré de 52 |
| Formulaire de signalement | 14 | 37 × 48 | carré de 64 |

  Écartés, parce qu'ils ne viennent pas du catalogue : tes propres photos dans le parcours photo et dans les « photos jointes » (cadres de 44 et 64), et les dessins de l'aide et du scanner.
- **Ce qu'il faut en pixels**, sur le plus grand côté de l'image, pour qu'elle soit nette : taille en points × densité du téléphone (×2 ou ×3, les deux tailles pour lesquelles iOS et Android préparent les images) :

| Affichage | Plus grand côté (points) | Net à ×2 | Net à ×3 |
| --- | --- | --- | --- |
| Écran produit, la photo à la place du dessin | 183 | 366 | 549 |
| Écran produit, la photo remplit le disque | 220 | 440 | 660 |
| Verdict, au plus grand | 168 | 336 | 504 |
| Formulaire de signalement | 64 | 128 | 192 |
| Listes | 52 | 104 | 156 |

- **Ce que donnent 240 et 320** :
  - **240** suffit aux listes et au formulaire, même à ×3. Sur l'écran produit, l'image est étirée ×1,5 sur un téléphone ×2 et ×2,3 sur un téléphone ×3 : floue.
  - **320** suffit aussi aux listes et au formulaire. Sur l'écran produit, elle est étirée ×1,14 à ×2 (presque nette) et ×1,7 à ×3 (douce). Sur le plus grand verdict, elle est presque nette à ×2 (étirée ×1,05).
  - **Aucune des deux n'est nette sur l'écran produit à ×3.** Il faudrait environ 480 px pour être net à ×2,6 et 550 px à ×3 (lecture « à la place du dessin »).
- **Pourquoi l'écran produit fixe la taille** : la photo y sert à reconnaître son produit, « seule barrière contre un mauvais appariement silencieux » (dossier de conception, §3.1, repris par `C-403`). Et une seule image doit servir partout. `D-437` veut que « tout ce qui s'affiche voyage avec le catalogue » (condition 2), et ne laisse partir du téléphone que certaines demandes (condition 3) : aller chercher une photo plus grande au moment de l'afficher dirait quel produit on regarde. Les listes n'ont pas besoin d'un fichier à part : le téléphone réduit l'image.
- **Ma réponse** : entre les deux, **320**. Si le poids le permet, environ 480 est le meilleur compromis pour l'écran produit.
- **Le poids** : le nombre de pixels est multiplié par 1,78 de 240 à 320, et par 4 de 240 à 480. Le poids réel ne suit pas exactement : il se mesure sur de vraies photos (`O-94`).
- **Limites** :
  - mesuré sur le prototype, état par défaut de chaque planche, avec des dessins et non des photos ;
  - comment une vraie photo sera cadrée (à la place du dessin, dans le disque ou dans toute la carte) n'est pas décidé, d'où les deux lignes de l'écran produit ;
  - en Flutter, si la photo suit la largeur de l'écran, elle grandit d'environ 10 % sur un téléphone de 430 points ;
  - 240 et 320 sont lus comme le plus grand côté de l'image ; si c'est la largeur d'une image en portrait, le calcul change ;
  - la part des téléphones ×2 et ×3 en France ne m'est pas connue ;
  - savoir si une photo un peu floue suffit à reconnaître son produit n'est pas vérifié : un essai sur téléphone, avec une vraie photo à 240, 320 et 480, le dirait.

## 23/12 : PR-3.13, puis l'inventaire des écrans apparus depuis la v7.1

- **Ta question** : « PR 3.13 est elle faite ? ». **Réponse** : non.
  - Elle n'est pas cochée (227 coches relues).
  - Elle a été ajoutée au plan le 10/12 (« écrans et textes décidés depuis le 30/11 », 8 h, semaine du 04/01/2027).
  - État point par point : `prototype/A-FAIRE.md`, bloc du 23/12.
- **Ta demande suivante** : « Fais d'abord l'inventaire des nouveaux écrans qui sont apparus à modéliser depuis v7.1. » **Fait** : `propositions/2026-12-23-inventaire-ecrans-v7-1/inventaire.md`.
- **Méthode** :
  - **corpus** : les 47 fichiers de travail versés à l'archive du 30/11 au 23/12 (la v7.1 a inscrit ceux d'avant), plus la consultation de l'avocat (18/12), le cadre des tests (22/12), les relectures de l'analyse d'impact (10/12) et la liste fermée des textes (CT-3.1, v1.4) ;
  - téléchargés à part, fouillés par programme, puis lus en entier dans leurs sections « Décisions », « Planning » et « À reporter au prototype » ;
  - rapprochés des 212 planches par leur texte ;
  - 60 références citées dans l'inventaire, toutes retrouvées par programme dans les sources ou le registre.
- **Résultat** :
  - écrans nouveaux : 5 décidés, 1 à trancher, 5 conditionnels ;
  - 15 éléments nouveaux sur des écrans existants ;
  - des textes à changer ; 7 points à trancher avant de dessiner ; 10 manques plus anciens ;
  - PR-3.13 n'en couvre qu'une partie.
- **Trouvé en chemin, hors écrans** :
  - les tests hors cible ont eu lieu (toi, 21/12, conversation de JU-7.7) ;
  - JU-7.8 a décidé le 22/12 de dépublier tout de suite la page de test ; elle est encore en ligne le 23/12 (réponse 200, dépôt public, GitHub Pages actif) ;
  - rien n'a été touché sans ton accord ;
  - `A-FAIRE.md` corrigé là où il disait les séances « pas encore faites ».
- **Écart relevé** : PU-1 a décidé le 01/12 que l'écran caméra Android entre dans le parcours des testeuses (PU12-D6, g) ; le prototype a mis iPhone par défaut le 03/12 (décision 299). À trancher par toi.
- **Limites** :
  - seuls les fichiers de l'archive Drive ont été lus (pas ceux restés au projet, ni les conversations) ;
  - dernière version de chaque fichier, pas nécessairement celle que désigne l'index ;
  - les fichiers scientifiques n'ont été lus que par leurs passages ;
  - les textes « proposés » ne sont pas arrêtés ;
  - le prototype est vérifié par le texte de ses sources, dans l'état par défaut des réglages.

### 23/12, suite : PR-3.13, lot 1

- **Ta réponse** : « Commencer PR-3.13 ». Lot construit dans les sources, rendu et montré en captures (`propositions/2026-12-23-pr-3-13-lot-1/`) ; rien publié.
- **Planches** :
  - `E5-Reglages` et ses trois copies : deux interrupteurs (copie dans la sauvegarde, activée par défaut ; rapport d'erreur, désactivé par défaut) ; texte des statistiques sans les erreurs ;
  - `E1-Code` : 14 chiffres ; exemple « Deux produits » (04120179, valide en EAN-8 et en UPC-E, calculé) ;
  - `E3-Code-DeuxProduits` : écran nouveau ;
  - les 13 copies `E4-Photo*` : photo en grand sur « Vos photos » ; adresse indiquée et « Corriger l'adresse » sur « C'est noté ».
- **Contrôles** :
  - rendu sans erreur ;
  - avant et après comparés au pixel près sur les 18 planches modifiées : différences là où elles sont voulues seulement ;
  - « Photos envoyées » ne diffère que par l'instant de capture de la vidéo, vérifié en rendant deux fois la version d'avant.
- **Limites** :
  - le texte des statistiques garde « nombre de scans et niveaux affichés » sans détailler les 25 compteurs (à relire) ;
  - « chiffrée » simplifie la règle 8 A, qui varie selon la version d'Android ;
  - la vue en grand montre l'illustration du prototype, une seule photo de la liste même s'il y en a deux, et le focus de la fenêtre n'est pas géré ;
  - « Aucun des deux » mène à « Nous ne connaissons pas ce produit » : c'est ma proposition, RF2-R11 ne dit rien de ce cas ;
  - l'écran nouveau n'a pas encore son entrée dans `canvas.json`, à ajouter à la publication.
- **Mise sur le canevas** (ta réponse : « Publier le lot 1 ») :
  - R3 juste avant : version `1798064019-4e0e`, 250 fichiers identiques au dépôt d'avant le lot ;
  - le mode d'emploi du type de canevas (`SKILL.md`) a changé ; relu pour l'ajout d'une planche : fichier, entrée dans `boards`, place dans `order`, position libre sur la page ;
  - envoyés : 20 fichiers (17 planches modifiées, `E3-Code-DeuxProduits`, `canvas.json`) ; le parcours photo passe par `outils/preparer-publication.py` ;
  - nouvelle version `1798064163-04d1` ; vérifié après : 251 fichiers identiques au dépôt et aux copies préparées ;
  - non fait : `E0-Plan` ne nomme pas encore l'écran nouveau ; `docs/` n'est pas touché.

### 23/12, nuit : Android par défaut, l'écran caméra Android (PR-3.13, lot 2)

- **Ta réponse** : « Android par défaut ». Le réglage `telephone` des quatre copies de l'accueil passe à « Android » ; la décision 299 (03/12) est révisée selon PU12-D6 (g) (01/12).
- **`E3-Scan-InfoAndroid`** revu selon PU12-D1 : texte sur les données, « Autoriser la caméra » et « Pas maintenant », écran avant chaque fenêtre du téléphone. Le compteur de refus remplace l'ancien indicateur `retried` : « Pas maintenant » ne compte pas comme un refus ; deux refus dans la fenêtre du téléphone mènent aux réglages.
- **Contrôles** :
  - rendu sans erreur, sur sept parcours de l'écran et deux états de texte agrandi ;
  - liens d'« Accepter » vérifiés : Android → `E3-Scan-InfoAndroid` sur les quatre copies ; iPhone → `E3-Scan-Demande` ;
  - les autres états de l'écran et les écrans d'accueil sont identiques au pixel près, avant et après.
- **Limites** :
  - « Seul le code… » retiré : rien ne prouve l'exclusivité ; la phrase dit seulement que le code d'un produit inconnu part ;
  - à la taille par défaut, la carte touche presque la barre du bas (2 px), à cause de la mention « Proposition », absente de l'application réelle ;
  - le texte agrandi est simulé (police imposée à 26 px), pas le réglage du téléphone ;
  - rien sur le canevas tant que tu n'as pas vu l'écran revu.
- **Sur le canevas** (Android par défaut, que tu as décidé) :
  - R3 juste avant : version `1798064163-04d1`, 251 fichiers identiques au dépôt ;
  - envoyées : les quatre copies de l'accueil seules, par `outils/preparer-publication.py`. Chaque copie diffère de sa version en ligne par la seule ligne du réglage ;
  - nouvelle version `1798064743-273a` ; vérifié après : tout est identique au dépôt, sauf `E3-Scan-InfoAndroid` (écran revu, gardé hors ligne jusqu'à ton accord). Sur le canevas, « Accepter » mène donc pour l'instant à l'ancien écran Android.
- **Écran Android revu, sur le canevas** (ta réponse : « Mettre l'écran Android ») :
  - R3 avant : l'écran en ligne était l'ancienne version du dépôt (même empreinte), sans retouche de ta part ;
  - envoyés : `E3-Scan-InfoAndroid` et `canvas.json`, pour le titre de l'écran ;
  - version `1798065118-dd5d` ; vérifié après : 251 fichiers identiques au dépôt.
- **Ton relevé CT-3.2** (« pour que tu saches ce que j'ai inventorié (non exhaustif) ») : six reports au prototype, aucun fait. Noté dans `A-FAIRE.md` avec la réserve des avocats sur « interdit » (18/12, II.1), qui touche CT32-D13. Rien n'est modifié sans ton feu vert.

### 23/12, nuit, fin : PR-3.13, lot 3, le produit réévalué au niveau 4

- **Ta réponse** sur CT32-D13 : « pour l'instant on laisse tel quel, car c'est un prototype il se peut qu'on ne rencontre jamais ce cas. ne nous perdons pas. suivons le fil rouge de la séance ».
- **Fil de la séance** : dans le plan de PR-3.13, il restait un seul point à construire, la réévaluation vers un niveau 4 (« photos à reprendre » et « annuler l'avertissement » sont sur « pas maintenant »). Le reste est fait aux lots 1 et 2.
- **`E5-Verdict-Reevalue-N4`** : copie du niveau 3 (04/11, décision 270). Seuls changent le niveau par défaut, le titre et le nom de la pile « Retour ». Placée sur la page « Étape 5 », à droite du niveau 3.
- **Contrôles** :
  - rendu sans erreur ;
  - identique au pixel près à la planche du niveau 3 réglée sur le niveau 4.
- **Limites** :
  - texte propre au niveau 4 du volet « i » encore à rédiger ;
  - `T-404` attend l'avocat retenu ;
  - `E0-Plan` ne la nomme pas ;
  - pas sur le canevas sans ton accord (planche nouvelle, R6).
- **Sur le canevas** (ta réponse : « Ajouter le niveau 4 ») :
  - la version était passée de `1798065118-dd5d` à `1798066871-3a82` sans envoi de ma part ; seul le moteur du canevas avait changé (`artifact-type/app.js`) ;
  - la liste des fichiers s'affichait sans copie sur disque : j'en ai recopié les empreintes (12 premiers caractères) pour la machine. Elle a relevé 4 écarts, tous des fautes de recopie, vérifiées une à une dans la liste. Les 213 planches et l'index étaient identiques au dépôt ;
  - envoyés : `E5-Verdict-Reevalue-N4` et `canvas.json` ; nouvelle version `1798067238-326c`, 252 fichiers ; empreintes des deux fichiers en ligne identiques au dépôt.

### 24/12 : PR-3.13, lot 4, les trois limites de l'avocat

- **Tes réponses** : « on le fait maintenant » (« Photos à reprendre », « Annuler l'avertissement ») ; « ok ca me va » (textes CT34-P1 à P3 marqués « Proposition », captures d'abord) ; « vas y ».
- **Construit** :
  - encadré sous la liste des 18 écrans « Ingrédients » (CT34-P1, CT34-P2) ;
  - section « Ce que ce verdict ne dit pas » dans les 54 volets « i » (CT34-P3). Le volet avait un seul balisage dans 53 planches, et une variante voisine dans `E7-Verdict` : même ancre, même ajout.
- **Non touchés** : `E1-Ingredients-Idee*` (idées du 29/10, pour mémoire) ; `E4-Photo-Ingredients`.
- **Contrôles** :
  - 72 rendus sans erreur ;
  - 60 identiques au pixel près, 11 différences voulues, une de 2/255 sans changement de contenu ;
  - huit captures : fin de liste sur les deux lignes ; volet aux niveaux 1, 2 et 4, en allaitement, pour l'huile pure, et à 200 %.

### 24/12, suite : PR-3.13, lot 5, les deux écrans de JU-7.2

- **Sources** :
  - JU-7.2 suite, décisions 2 et 6, correction 4 ;
  - points verts, décisions 8 à 13 et §7.5 (le 15/12, les textes devaient servir de base ; on ne les retrouve ni dans les fichiers ni dans l'analyse) ;
  - analyse d'impact (Claude Docs, révision 889), lue par recherche, sans écriture : règles et deux messages de fin.
- **Construit** :
  - quatrième cas de l'alerte à l'ouverture (10 copies du scanner), avec sa variante de l'onglet « Historique ». Elle manquait d'abord : l'onglet disparaissait, repéré sur la capture ;
  - deux états de l'historique (7 copies), avec ligne et volet ;
  - annulation sur « C'est noté » (13 copies). Le volet avait d'abord été placé dans la vue de relecture et ne s'ouvrait pas ; déplacé ;
  - phrase de l'effacement (4 copies) ;
  - trois planches nouvelles.
- **Incident** : un premier script s'est arrêté sur la deuxième copie de l'historique, l'ancre variant d'une copie à l'autre. La première copie, déjà écrite, a été remise à son état enregistré ; le script a été refait en deux passes (toutes les ancres vérifiées avant toute écriture).
- **Correction du lot 1** : conditions `{showStatus}` à accolades simples, toujours vraies, dans 17 copies ; corrigées et vérifiées.
- **Contrôles** :
  - rendus sans erreur ;
  - comparaison au pixel près : 31 identiques, 2 voulues, 2 dues à l'animation ;
  - 17 captures.
- **Lots 4 et 5 sur le canevas** (ta réponse : « Mettre les lots 4 et 5 ») :
  - R3 : canevas toujours à `1798067238-326c`, ma version précédente, aucune version intermédiaire ;
  - 110 fichiers envoyés en un appel ; nouvelle version `1798069106-5e42`, 255 fichiers ;
  - relecture des 110 fichiers depuis le canevas : identiques octet par octet au dépôt et aux copies préparées.
- **`E0-Plan`** (ta réponse : « Mettre à jour E0-Plan ») :
  - 7 planches ajoutées, dont deux oubliées depuis plus longtemps (`E3-Produit-Actualiser`, `E3-Verdict-Actualiser`), que le compteur de leur section comptait déjà ;
  - compteurs et total (216) vérifiés par script ;
  - titre de l'écran Android aligné ;
  - rendu sans erreur ;
  - canevas en version `1798070712-866c`, plan relu, identique au dépôt.

### 24/12, suite : PR-3.13, lot 6, changement de téléphone et renvoi « détresse »

- **Sources** :
  - pour la phrase : « deux colonnes », décision 9 ; LT-J5 ; CT-3.4, §5.3 ;
  - pour le renvoi : JU-7.2 suite, recommandation 3 et L40 ; LT-K6 ; CT-3.3, CT33-D3, CT33-D10, CT33-D11 ;
  - formule existante de la branche « réaction à un produit ».
- **Construit** :
  - phrase dans la bulle de l'historique (3 copies), avec une mise en page refaite après mesure du recouvrement ;
  - renvoi en tête des deux formulaires (23 copies).
- **Oubli du lot 5 corrigé** : cinq copies de gabarits (trois aides du scanner, deux écrans produit de l'historique). Le premier script sur `E5-Produit` s'est arrêté avant d'écrire (ancre différente) ; relancé avec l'ancre relâchée.
- **Contrôles** :
  - rendus sans erreur ;
  - comparaison au pixel près sur 28 planches, avec seconds rendus pour départager l'aléa du rendu ;
  - mesure de la bulle par le navigateur.
- **Lot 6 sur le canevas** (ta réponse : « Mettre le lot 6 ») : R3 (version inchangée depuis la mienne) ; 28 planches envoyées ; version `1798072169-604e` ; relecture des 28 fichiers, identiques octet par octet.

### 24/12, suite : PR-3.13, lot 7, l'avis de service ; trois brouillons

- **Tes réponses** : « ok » (avis de service) ; « au moins montre moi un brouillon » (liste collée, produit suspendu) ; « avoir un brouillon avec une durée inscrite marquée comme provisoire ».
- **`E3-AvisService`** :
  - planche nouvelle, construite à partir de la mise à jour obligatoire, sans la figue ;
  - contenu de l'article 34, deux modèles au réglage, aucun lien ;
  - « prévenu » remplacé par une tournure sans genre.
- **Brouillons** : copies modifiées de `E2-Liste-Verdict`, `E1-Produit` et `E4-Photo-Courriel`, dans `propositions/2026-12-24-brouillons/`, hors sources. Rendues depuis une copie de travail reliée aux ressources.
- **Limites** :
  - la durée de 6 mois n'a pas de source ;
  - le brouillon du produit suspendu ne montre que l'écran produit ;
  - la ligne allaitement de la liste collée n'est pas dessinée.
- **Avis de service sur le canevas** (ta réponse : « Ajouter l'avis ») :
  - R3 (version inchangée) ;
  - `E3-AvisService`, `canvas.json` et `E0-Plan` envoyés (le plan compte 217 écrans, tous les compteurs justes) ;
  - version `1798074118-622e` ; empreintes vérifiées.
- **Brouillons tranchés** (tes réponses : « j'aime pas du tout » pour la liste collée sans signal ; « ok pour les 3 autres tu peux publier ») :
  - liste collée sans signal écartée, cas ouvert ;
  - produit suspendu devenu planche (`E3-Produit-Suspendu`) ;
  - durée provisoire de 6 mois dans les 13 copies du parcours photo ;
  - `E0-Plan` à 218 écrans ;
  - canevas en version `1798074614-9b17`, 16 fichiers relus, identiques.
- **PR-3.13, point 7 du plan** (« aucun retour quand une correction ne change pas le niveau ») : rien à dessiner, confirmé (« oui ok »).
- **Statistiques, précision** : la finalité de chacun des 25 compteurs (« points verts », 14/12) est écrite dans l'analyse d'impact et ira dans la politique de confidentialité, pas à l'écran. À l'écran, il reste à dire à quoi servent les compteurs, avec un lien vers cette politique. L'état par défaut attend les avocats. Ma formule du 24/12 (« le texte avec une finalité par compteur ») était trompeuse ; elle est corrigée dans la conversation.

### 24/12, nuit : PR-3.13, lot 8, statistiques et textes de CT-3.2

- **Tes réponses** : « AJOUTE » (finalité et lien des statistiques) ; « pour l'instant laisser actif, à modifier sur réponse des avocats » ; « oui vas y » (reports de CT-3.2).
- **Fait** : voir `A-FAIRE.md`, « 24/12, nuit ». 98 écrans touchés au total ; script en deux passes (tous les comptes vérifiés avant d'écrire ; jamais dans les réglages des planches) ; un libellé qui sert aussi de clé de table dans `EA-Verdict-Baume-Jaune` remplacé partout à la fois.
- **Écarts dits** :
  - rappel retiré du panneau sur les deux lignes (le relevé disait allaitement) ;
  - « Zone de tétée évaluée en partie », forme nouvelle (Proposition).
- **Questions** : « peau de bébé » ; le corps de la fiche « Toilette des seins ».
- **Lot 8 sur le canevas** (« Mettre le lot 8 ») : R3 (version inchangée) ; 98 écrans envoyés ; version `1798099937-d135` ; 98 fichiers relus, identiques.

### 24/12, matin : séance de relecture planifiée ; « peau du bébé »

- **Tes réponses** : « ok » au rappel retiré sur les deux lignes ; « ok » à « peau du bébé » ; « tous le slots que tuas déposé seront relus et valider lors d'une séance dédiée (je penses en fin de semaine) : ajoute le en tant que tache à faire + tache planifiée ».
- **Fait** :
  - « peau du bébé » dans les 16 copies, case et explication ;
  - tâche ajoutée à `A-FAIRE.md` ;
  - tâche planifiée le samedi 26/12 à 10 h, heure de Paris (`trig_01TBUTqwXv28ZhqAqe6W4tmh`). L'heure est un choix de Claude, à déplacer si elle ne convient pas.
- **La séance de samedi correspond à `PR-3.7`** (24/12 : « correspondra à PR3 .7 ») : le contrôle final de la tâche 3.25 s'ajoute à la relecture des textes ; la tâche planifiée est renommée et son déroulé complété (`trig_01TBUTqwXv28ZhqAqe6W4tmh`, samedi 26/12, 10 h, heure de Paris).

### 25/12 : bloc « Vos données » dans les réglages

- **Ta demande** : « Je propose un petit bloc « Vos données » dans Réglages : politique de confidentialité, retirer un envoi, demander ses droits, se plaindre à la CNIL » ; « avant la relecture totale du prototype : ajouter cette modification ».
- **Fait** : bloc en fin de page dans les 4 copies des réglages (voir `A-FAIRE.md`, « 25/12 »). « Retirer un envoi » reste une place réservée : la fonction dépend des avocats (LT-Q4).
- **Limites** :
  - l'adresse des demandes de droits est à fixer ;
  - le lien vers le site de la CNIL n'est pas simulé ;
  - le prototype n'a pas de réglage de taille de texte sur cette planche : l'affichage en texte agrandi sera vu au contrôle de samedi.
- **Skills de design** (25/12) : ta question, « as tu utilisés les skills de design que j'avais importé ? ». Réponse : non, dans cette conversation. La note de reprise garde ta demande du 05/10 et l'installation partielle de ui-ux-pro-max (enregistrement `a2bf6c5`, 10/10, sur une autre branche). Rien ne dit si ces skills ont servi aux séances d'octobre et de novembre. Ta réponse : « Oui samedi ». Ils sont ajoutés à la séance de `PR-3.7`, pour vérifier et critiquer, et à la tâche planifiée.
- **Zones à toucher : 48 × 48 px au moins** (ta décision du 25/12, 19 h 42).
  - La consigne du contrôle programmé (`trig_01TBUTqwXv28ZhqAqe6W4tmh`) est corrigée sur ce seul point : « cibles de 44 px » devient « zones à toucher d'au moins 48 × 48 px, planche des règles comprise ». Une comparaison complète de l'ancienne et de la nouvelle consigne confirme que rien d'autre n'a changé.
  - Notée à la tâche 3.25 de `A-FAIRE.md`.
  - Restent à 44 px, et non modifiés : la planche des règles `E0-Fondations` (« Au moins 44 × 44 px. »), que le contrôle relèvera, et le brief (`FICOLIA_DESIGN.md` §4, « cibles tactiles d'au moins 44 px »), qui ne se change pas sans ton accord.
- **Brief passé à 48 × 48 px** (ta réponse : « Passer le brief ») : `FICOLIA_DESIGN.md` §4, « zones à toucher d'au moins 48 × 48 px (porteuse, 25/12/2026, 19 h 42 ; 44 px auparavant) ». La planche des règles `E0-Fondations` dit encore 44 px : le contrôle du 26/12 la relèvera.

### 25/12, nuit : l'attente du premier catalogue (`TE212-E1`)

- **Ton message** : l'écran manquant `TE212-E1`, ses six exigences et la proposition « sous une seconde, pas d'écran ». Le fichier de travail de TE-2.12 (version 2, §3) a été lu à l'archive : il dit la même chose, et ajoute que seul E1 t'avait été nommé avant ton « ok ».
- **Fait** : deux états du gabarit « sans verdict », dans ses 9 copies, et deux planches nouvelles (voir `A-FAIRE.md`, « 25/12, nuit »). Textes : Proposition, à écrire en séance. Pas d'animation de figue (brief §2).
- **Vérifié** : rendus et comparaison au pixel. Les écarts sur les trois copies animées viennent de la vidéo, chacun confirmé par un nouveau rendu.
- **Non fait** : le canevas, sans ton accord (R6) ; les états E2 à E7.
- **`TE212-E1` sur le canevas** (« Ajouter au canevas ») : R3 (version inchangée) ; 13 fichiers envoyés ; version `1798243042-e0a4` ; relus, identiques.

### 26/12 : l'écran produit dans 11 styles

- **Ta demande** : « choisis un écran du prototype et décline le moi dans chaque style », avec 10 images de référence et une vidéo.
- **Fait** : 11 maquettes de l'écran produit et une planche de comparaison (`propositions/2026-12-26-styles-ecran-produit/`). Pour chaque style, ce qu'il heurte : thème sombre (1) ; polices hors marque pour le titre (2, 3, 5, 8, 11) ; décor dans la photo (2, 4, 10, 11) ; titre trop pâle, 2,7:1 (3) ; bords des cartes invisibles, 1,4:1 et 1,1:1 (7, 9) ; teintes voisines des couleurs de verdict (2, 4, 11).
- **Non fait** : le canevas (refonte, R6) ; la vidéo, hors des 11 styles.
- **Mélange 6, 7 et 9** (ta demande du 26/12) : maquette `melange-6-7-9.html` et planche de comparaison. Contours `#9A8C96`, à 3,2:1 ; effet enfoncé sur la photo, l'onglet actif et la ligne touchée ; grands arrondis ; couleurs du prototype seulement. Rien sur le canevas.
- **Le mélange sur trois écrans** (ta demande : « ecran rechercher (avec des résultats) , réglages et verdict ») : trois maquettes et une planche avant-après. La carte du verdict garde sa couleur exacte ; deux descriptions des réglages sont raccourcies pour la maquette seulement. Rien sur le canevas.
- **Styles 6, 7 et 9 chacun seul, sur trois écrans** (« non j'aime pas le mélange : fais 6, 7 9 pour les 3 écrans à part ») : 9 maquettes et une planche ; couleurs propres à chaque style ; textes complets ; couleur de verdict exacte.
- **Correction de la planche des 11** : « aucune règle heurtée » pour 6 et 10 était faux, faute d'avoir mesuré les bords. Mesure faite : seuls 2 et 5 atteignent 3:1 ; le prototype actuel est à 1,3:1. Planche refaite. Typologie proposée : affirmation sans mesure complète.
- **Styles 6, 7 et 9 aux couleurs du prototype** (« non reprend les couleurs du prototype ») : 9 maquettes et une planche. Bords : 3,0:1 (6), 1,3:1 (7), 1,1:1 (9). Deux valeurs de la planche, mal recopiées (1,2 et 1,05), ont été corrigées avant l'envoi. Rien sur le canevas.
- **Neumorphisme avec le prune** (ta demande du 26/12) : prune pour le haut de Rechercher et l'onglet sélectionné, sur les trois écrans ; 3 maquettes et une planche. Bords toujours à 1,3:1. Rien sur le canevas.
- **Neumorphisme, prune, bords renforcés** et **planche de toutes les versions** (« fais une version avec renforcer les bords je les comparerais toutes ») : contour `#9A8C96` à 3,0:1 sur les éléments à toucher ; planche de comparaison à 10 rangées. Rien sur le canevas.

**26/12, 10 h : séance PR-3.7** (tâche planifiée ; document `propositions/2026-12-26-pr-3-7-controle-final/controle-final.md`)
- **R1 et R3** : le canevas se lit, en version `1798272815-bd1c`, changée sans qu'aucun fichier change. Les 259 fichiers sont identiques au dépôt par empreinte, et aucun commentaire n'est nouveau.
- **Contrôle final** : outil `outils/verification/controle-final.mjs`, 221 planches, trois rendus chacune (normal, texte à 200 %, mouvement réduit), plus une passe d'accessibilité.
  - Mots interdits, contrastes, mouvement réduit, liens : rien à corriger.
  - Zones à toucher : 401 sous 48 px.
  - Texte agrandi : 3.6d toujours là, et la carte du produit coupe sa dernière ligne sur 13 planches.
  - Copies : « Type à préciser » est resté dans 11 planches, lexique compris. **L'écart précédait le lot 8** (vérifié dans l'historique git) : `E5-Historique-TypeAPreciser` portait déjà « Type du produit à préciser », les autres copies « Type à préciser » (décision 156). Le lot 8 a corrigé la forme relevée par CT-3.2 là où elle était, sans voir que les autres copies disaient autre chose. Une première explication, écrite trop vite dans ce journal, a été corrigée avant l'envoi.
- **Skills de design** :
  - cas limites : une contenance longue écrase le nom dans les listes (21 planches) ;
  - critique : la figue de l'onglet « Menu » est visible près des verdicts, sans décision qui la couvre ;
  - textes : 7 propositions.
- **Fausses alertes écartées en route**, dites pour mémoire :
  - « 4 produits » : message réservé aux lecteurs d'écran ;
  - interrupteurs des réglages : ils sont nommés par `aria-labelledby` ;
  - « , un changement à voir » : texte réservé aux lecteurs d'écran.
- **Rien n'est modifié** dans les planches ni sur le canevas : 9 choix attendent la porteuse.
- **Style choisi** (« version 8.9 choisie. à appliquer à tout les écrans une fois la relecture globale faite ») : lu comme la rangée 8 de la planche de comparaison, « 9 · Claymorphisme, couleurs du prototype ». À appliquer après la relecture globale, en même temps que le passage à 48 px (proposition), avec un premier lot montré d'abord en captures. Rien n'est modifié pour l'instant.
- **Tes choix sur les 9 points** (questions de la séance) :
  - **faits** : « Type de produit à préciser » partout, le titre de la question du type, et les textes validés (47 planches) ;
  - **avec le style** : 48 px, contenance sous la marque, texte agrandi, 15 et 112 ;
  - **gardés et tracés** : la figue du Menu (écart à D-115, à inscrire au registre) et « interdit » (avocats) ;
  - « Voir l'historique » est posé au lieu de « Voir dans l'historique », pour s'aligner sur les trois autres alertes : à inverser si tu le veux ;
  - **deux erreurs d'application, corrigées avant l'enregistrement** : bouton Android non remplacé ; deux planches sans verdict abîmées par une fausse correction, revenues à l'identique.
- **Sur le canevas** : version `1798282405-5b2f` ; 47 planches envoyées (13 préparées) ; vérifié par empreinte, les 259 fichiers sont identiques au dépôt.
- **« Voir l'historique » confirmé** (« Garder Voir l'historique ») : rien ne change, ni dans le dépôt ni sur le canevas.
- **28/12 : tes avis sur les 11 styles de référence (26/12, 02 h 05), retrouvés en préparant la passation**, consignés dans `propositions/2026-12-26-styles-ecran-produit/LISEZ-MOI.md`. Ils n'avaient pas été relevés : le message suivant, sans avis, avait servi.
- **28/12 : note de passation** `prototype/Ficolia_Note_Passation_Prototype_28_12_2026.md` (conversation du 03 au 28/12), deux relectures faites. `CLAUDE.md` et le §0 de `A-FAIRE.md` y renvoient. Une erreur de chiffre corrigée au passage dans `controle-final.md` : « Zone de tétée évaluée en partie » est dans 32 planches (49 occurrences), et non dans 49 planches.

## 28/12, séance suivante : ouverture, relevé de `PR-3.14`, commentaires du test (`PR-2.5`)

- **R1, R3** : version `1798282405-5b2f`, 259 fichiers identiques par empreinte. Sept ressources du dépôt ne sont pas dans les fichiers du canevas : elles sont dans sa réserve (`blobs.json`), comme prévu.
- **`PR-3.14`** : fichiers de travail lus à l'archive Drive ; relevé dans `propositions/2026-12-28-pr-3-14-ecarts/ecarts.md`. Trouvé : `TE24-D1` (23/12, pas d'e-mail d'avertissement au lancement) n'était connue d'aucun fichier du dépôt, et le lot 5 comme les textes du 26/12 la contredisent. Typologie : décision prise dans une autre conversation, non relue avant de dessiner.
- **`PR-2.5`** : export anonymisé hors du dépôt par script (identifiants, heures, noms). Aucun testeur n'avait mis son code T1 à T5. Cause trouvée pour l'onglet qui « ramène au scanner » : les bulles d'aide de la décision 279 s'affichent sur l'écran du scanner.
- **L'e-mail de la contribution retiré** (« ok ») : `TE24-D1` appliquée par script, depuis le commit `3d35ec8`, avec un contrôle qui refuse tout reste. `E3-AvisService` ajoutée en route : le relevé ne l'avait pas vue, sa phrase ne nommant ni « Recevoir » ni « Annuler ». R3 avant : version `1798446023-61f6`, aucun fichier changé ; je l'avais d'abord prise pour une passe de la porteuse, c'était une mise à jour du moteur.
- **Contrôles** : 28 rendus sans erreur ; sept écarts au pixel, quatre voulus, trois dus au rendu (l'état d'avant rendu de nouveau est identique à l'état d'après) ; liens et gestionnaires sains ; parcours joués.
- **Sur le canevas** (« Mettre à jour le canevas », en réponse à la question qui nommait les trois planches) : version `1798447529-8a0a` ; 28 fichiers envoyés, 3 supprimés ; 256 fichiers identiques au dépôt par empreinte. `noms.json` garde les deux titres retirés : il sert à relire les anciens exports. `E0-Trace-6` garde sa ligne « Avertissement par courriel », trace du registre.
- **Cinq points de `PR-3.14` en captures** (« montre en capture ») : seize écrans, copies des planches, dans `propositions/2026-12-28-pr-3-14-maquettes/`. « La juriste » : abandonné (« oublie »). Le premier repère dessiné, une étiquette, ressemblait à la vignette de la liste d'ingrédients : remplacé par une boîte. Rien dans les sources, rien sur le canevas.
- **Les cinq points appliqués dans le dépôt** (« À la liste d'ingrédients déjà recopiés, ça veut dire quoi? Le reste. Ok pour le reste. ») : 81 planches modifiées, 6 nouvelles, par script depuis le commit `b534d81`. La phrase non comprise est récrite.
- **Corrigé avant l'enregistrement** : l'étape du code-barres s'ajoutait aussi aux photos d'un signalement ; « Allaitement » passait sous la barre du bas sur `E3-Produit-AutreVersion` ; la teinte choisie se perdait au retour des ingrédients ; un réglage de niveau pouvait contredire le détail de la palette.
- **La confirmation raccourcie** : « Vos photos seront effacées. Si » cité, puis « on garde que ca. », lu comme « Vos photos seront effacées. » seul. 11 planches (gabarits de l'historique).
- **Sur le canevas** (« met à jour le canevas ») : version `1798449210-6d84` ; 88 fichiers envoyés, tous conformes ; 262 fichiers identiques au dépôt par empreinte. R3 avant : 256 identiques sur `1798447529-8a0a`. Une version `1798449148-afa3` s'est intercalée une minute avant l'envoi. Elle n'est pas lisible après coup ; tout indique une mise à jour du moteur : hors de l'envoi, seuls des fichiers du moteur ont changé, et l'outil refuse un envoi si une planche a changé entre-temps.
- **L'écran d'avant l'envoi des photos, en captures** (« Montrer les captures ») : pistes A et B, plus les photos d'un signalement, dans `propositions/2026-12-28-avant-envoi-photos/`. Une première version de B, trop chargée, coupait son encadré : resserrée avant d'être montrée. Rien dans les sources, rien sur le canevas.
- **Piste B appliquée dans le dépôt** (« ok », à « Je te conseille la B ») : 13 planches de photo, 19 de signalement. Trouvé en jouant les parcours, puis corrigé : l'autorisation manquait pour l'ingrédient absent, dont les photos ne passent pas par le réglage « jointes ». Rien sur le canevas.
- **Sur le canevas** (« Mettre à jour le canevas ») : version `1798487111-2236`, 32 planches envoyées, toutes conformes ; 262 fichiers identiques au dépôt par empreinte. R3 avant : 262 identiques sur `1798449210-6d84`. Rien de supprimé.
- **Palette de verdict plus vive, à l'essai** (demande de la porteuse, quatre couleurs données) : quatre verdicts en captures. Mesuré : l'ordre des niveaux 1 et 2 s'inverse en deutéranopie, contre `VERROU-4` ; un vert éclairci (`#96F7C5`) le rétablit. Rien dans les sources.
- **Les sept corrections de `PR-2.5`, en captures** (« ok ») : `propositions/2026-12-28-pr-2-5-corrections/`. Rien dans les sources, rien sur le canevas.
- **Nouvelle palette de verdict** (« Vert éclairci ») : `#96F7C5` · `#FFCC00` · `#FF7A1A` · `#C4002F`, texte `#1A1A1A`, blanc au niveau 4. Remplace la « Retenue » des 28 et 30/09, gardée au réglage. 75 planches dans le dépôt ; les sept « CADUC » ne changent pas. À numéroter à l'étape 8, avec la correction de `D-107`. Rien sur le canevas.
- **Corrections 2, 3, 5, 6 et 7 de `PR-2.5` appliquées dans le dépôt** (« 2. ok 3. ok 5. ok 6. ok 7. ok ») : 74 planches. La bulle d'aide s'affiche sur l'écran demandé (révise la décision 279). 1 (« phrase à réecrire ») et 4 (« toute la phrase à changer ») : trois phrases proposées pour chacune. Rien sur le canevas.
- **Phrases 1 et 4 mises de côté** (« non toujours pas, on Laisse de côté, on continuera plus tard. Ces deux tâches. Continue sur les autres. ») : les phrases écartées et leurs motifs sont notés dans `propositions/2026-12-28-pr-2-5-corrections/`.
- **Six textes restants de `PR-3.14`, en captures** : `propositions/2026-12-28-textes-restants/`. L'IA dans « Qui évalue » contredit `D-83` : à trancher.
- **Contrôle intermédiaire** sur les 224 planches : aucune erreur, aucun échec de contraste avec la nouvelle palette. À 200 %, « Commencer » sortait de l'écran de départ des photos, allongé le jour même : corrigé, avec deux débordements mineurs. Rien sur le canevas.
- **Séance des textes ouverte dans une session à part** (« ouvre une sous-session texte ») : l'accroche, la raison du verdict, les six textes restants. Branche `claude/seance-textes` ; le canevas et la branche du prototype restent à la session principale (R5).
- **Sur le canevas** (« Mettre à jour le canevas ») : version `1798490651-67b9`, 162 planches envoyées (nouvelle palette, cinq corrections, texte agrandi), toutes conformes ; 262 fichiers identiques au dépôt par empreinte. R3 avant : version `1798487111-2236` inchangée. Rien de supprimé.
- **Relecture pas encore finie** ; le style argile montré sur douze écrans réels (« montre le rendu ») : `propositions/2026-12-28-style-argile-premier-lot/`. Rien dans les sources, rien sur le canevas.
- **Style, deuxième essai** (« trop bombé, trop d'ombre […] Propose ») : trois versions plus calmes en captures, relief réservé à la carte du verdict (A et B) ou absent (C), carte du produit d'un seul tenant. Rien dans les sources.
- **Style retenu : version A** (« a ») : relief sur la carte du verdict seulement, le reste à plat avec un trait fin. Remplace « version 8.9 » du 26/12. Vérifiée sur 22 écrans en captures ; à appliquer après la relecture. À numéroter à l'étape 8.
- **Version B rendue sur les mêmes écrans** (« fais la version b »), avec une comparaison A / B. Choix du style rouvert jusqu'à la réponse de la porteuse.
- **Session « écrans de l'architecture » ouverte à part** (« cree une sous-session qui permettra d'ajouter des écrans au fur et à mesure que l'architecture technique est en train de finaliser côté théorie. ») : branche `claude/ecrans-architecture`, ni canevas ni planches existantes ; l'intégration reste à la session principale (R5).
- **29/12, trois écrans de pause intégrés** (« Intégrer les trois ») : produit absent du catalogue, première ouverture sans catalogue, la même après un scan (`TE28-D35`, `TE212-E9`). Révise les décisions 78 et 54 pour cet écran. À numéroter à l'étape 8. Détail : `propositions/2026-12-29-ecrans-de-pause/`.
- **29/12, cinq sujets de l'architecture intégrés et trois planches retirées** (« Intégrer et retirer ») : « Vos envois », numéros d'aide, recherche sans catalogue, coloration en kit, première ouverture sans réseau ; retrait des trois recherches « sans connexion » (révise les décisions 113 et 296). « Annuler » gardé dans « Effacer l'historique ? ». À numéroter à l'étape 8. Détail : `propositions/2026-12-29-integration-architecture/`.
- **Numéros d'aide en boutons de 48 px, puis canevas mis à jour** (« Boutons puis canevas ») : 100 fichiers, 3 planches retirées ; version `1798557731-a6e1`. Les 23 planches des formulaires ne sont plus coupées en texte à 200 %.
- **29/12 au soir, trois lots appliqués** (« Oui ») : copie de l'historique et réglages en court ; écran d'avant les photos en court ; quinze textes de la séance des textes. 129 planches, dépôt et canevas (version `1798573085-f6bc`). Révise CT34-D2/P3, CT32-D32, `D-780` et des textes validés le 17/10. À numéroter à l'étape 8. Détail : `propositions/2026-12-29-textes-choisis/` et le carnet de `claude/ecrans-architecture`, §6 et §8.
- **29/12, 21 h 30, dernier lot de l'architecture intégré** (« Intégrer ce lot ») : le premier catalogue ne s'installe pas (`TE212-E3`, deux planches) ; « En savoir plus sur vos données et vos droits », même lien à quatre endroits ; texte du signalement en court. 234 planches. À numéroter à l'étape 8.
- **01/01/2027, dernier lot de `PR-3.14`** (« Valider et intégrer ») : numéros d'aide dans un volet, avec le 3919 et le 119 ; « Ne désinstallez pas l'application avant. » ; allaitement d'une palette et d'une coloration (quatre planches). 238 planches. Remplace les trois boutons du 29/12. À numéroter à l'étape 8.
- **01/01/2027, rangements et retouches de la porteuse sur le canevas** : page « Ecrans caducs » (19 planches) ; cinq planches aux textes raccourcis ou corrigés à la main. Détail en tête de `prototype/A-FAIRE.md`.
- **01/01/2027, relecture, lots 1 et 2** (« Lots 1 et 2 validés », « Transmets tout ») : consignes photo plus claires, encadrés de données réduits à « Vos données et vos droits », « Numéros d'urgence », « Réaction à un produit » en deux temps, « Nous écrire » réagencé. 40 planches. Détail : `propositions/2027-01-01-relecture/remarques.md`, branche `claude/relecture-prototype`.
- **01/01/2027, relecture, lot 3** (« Lot 3 et canevas, oui ») : réglages, « Vos envois » et « Effacer l'historique ? » plus courts ; la copie sur le compte Google n'est plus dite que dans la politique de confidentialité. 25 planches.
- **01/01/2027, relecture, lot 4** : « type de produit inconnu » et « Inconnu de Ficolia » validés ; les autres textes des états sans verdict sont des propositions, en ligne pour être retouchées par la porteuse. 32 planches.
- **01/01/2027, liste collée hors du lancement** (porteuse), à ajouter parmi les premières fonctionnalités ensuite. Sept planches rangées dans « Après le lancement ». Revient sur les décisions 271, 272 et 287.
- **01/01/2027, relecture, remarques 1, 3, 4 et 5** : limites de la liste en méthode, derrière un lien ; le « i » est gardé, avec un titre qui dit son sujet ; voile gris derrière les bulles de prise en main ; recherche sans résultat redessinée (ébauche animée, à confirmer).
- **01/01/2027, relecture, lots 5 et 7** : caméra, palette, historique vide, « Source », bulle « Crevasses » ; liste collée mise au propre pour plus tard. Consigne de la porteuse : publier sans redemander ce qui n'attend pas un choix d'elle.
- **01/01/2027, relecture, lot 8** : caméra refusée, voile de la bulle « Crevasses », restes du lot 4. La porteuse retire à la main le lien « Ce que la liste ne dit pas » de `E1-Ingredients` ; les 16 autres listes attendent sa réponse.
- **01/01/2027, question du type de produit** : hors du lancement, avec la liste collée (remarque 14). Huit planches rangées dans « Après le lancement », liens retirés de 38 planches. Lot 9 : le lien « Ce que la liste ne dit pas » quitte toutes les listes.
- **01/01/2027, relecture, lots 10 à 12** : un écran par teinte et par produit de la coloration (8 planches créées), « Verdict à mettre à jour » expliqué selon la connexion, ingrédients « pas évalués » dans le bandeau.
- **01/01/2027, relecture, lot 13** : « Signaler une erreur » défile d'un seul tenant, sans bas d'écran fixe. Deux consignes de photo réécrites par la porteuse, étendues au parcours entier.
- **01/01/2027, relecture, lots 14 à 17** : photos qui se chevauchent, « Réaction à un produit » sans intertitres, phrase sur la lecture des messages hors du volet d'urgence, « Vos données et vos droits » sous « Envoyer ».
- **01/01/2027, relecture, lot 18** : la bulle du « i » passe sous le « i », qui garde sa couleur.
- **01/01/2027, relecture, lot 20** : « Devant du produit » devient « Face avant du produit ». Réaction à un produit, lien sur les données et bulle du « i » validés par la porteuse.
- **01/01/2027, relecture, lots 21 et 22** : lien sur les données sous le bouton (photos, « Nous écrire ») ; « Jamais le nom d'un produit. » retiré des réglages. Schémas des fiches : plus tard, en session dédiée.
- **01/01/2027, relecture, lot 23** : « Nous écrire » en trois temps, numéros d'urgence en haut ; « e-mail » partout.
- **01/01/2027, relecture, lot 24** : panneau d'un ingrédient repris, sur le baume seulement, à juger sur le canevas.
- **01/01/2027, relecture, lot 25** : « Nous écrire » validé ; même construction pour le signalement, numéros d'urgence en haut.
- **01/01/2027, relecture, lot 26** : « Méthode », dans le volet du « i », devient une ligne avec une flèche.
- **01/01/2027, relecture, lot 27** : au signalement, « Numéros d'urgence » passe sous « Envoyer » ; la carte du haut coupait le formulaire.
- **01/01/2027, relecture, lot 28** : la photo d'emballage gardée est dite dans la politique de confidentialité. « Nous écrire » garde ses numéros d'urgence en haut, par choix.
- **01/01/2027, relecture, lot 29** : « pour la tétée », jugé confus, disparaît de trois phrases de l'allaitement. R3 : les deux voies du panneau du soin des mamelons renommées par la porteuse.
- **01/01/2027, relecture, lot 30** : les détails retirés de « Nous écrire » et de « Retirer cet envoi ? » entrent dans la politique de confidentialité.
- **01/01/2027, relecture, lot 31** : dans les réglages, « Vos produits n'y figurent pas. » remplace « Jamais le nom d'un produit. ».
- **01/01/2027** : les deux voies de l'allaitement s'appellent partout « Pendant la tétée, par le lait maternel » et « Pendant la tétée, par la bouche » (porteuse : « Mettre partout »).
- **01/01/2027, relecture, lot 32** : « Retirer cet envoi ? » mène à la politique de confidentialité par « Vos données et vos droits ».
- **01/01/2027, relecture, lots 33 et 34** : la ligne avec une flèche remplace le lien souligné sur cinq autres liens ; « avant d'effacer l'historique » précise quand retirer un envoi.
- **01/01/2027, relecture, lots 35 et 36** : le « i » du verdict ouvre « Les quatre niveaux », celui du produit mis en avant ; dans les réglages, « s'arrête ou ne répond plus » remplace « se bloque ».
- **01/01/2027, relecture, lot 37** : la bulle d'aide de l'échelle, au deuxième verdict, est retirée ; son écran est rangé dans « Ecrans caducs ».
- **01/01/2027** : la porteuse a terminé sa relecture du prototype (37 lots en ligne). Essai du panneau d'ingrédient sur les seize autres listes, à lui montrer.
- **01/01/2027, relecture, lot 38** : le 15 et le 112 deviennent des boutons dans « Réaction à un produit » et dans la fiche « J'ai déjà utilisé ce produit ».
- **01/01/2027, relecture, lot 39** : une teinte de palette reprend la fin de phrase de la palette, aux niveaux 2 et 3.
- **01/01/2027** : nouvelles couleurs de verdict choisies par la porteuse : vert `#5CC46A`, jaune `#FFE100`, orange `#FF8126`, rouge inchangé. Exception à `VERROU-4` acceptée par elle.
- **01/01/2027** : style A choisi par la porteuse (relief sur la carte du verdict seulement). Le lot du style suivra les libellés.
- **02/01/2027** : le panneau d'ingrédient du soin des mamelons (remarque 49) est étendu à toutes les listes, grossesse et allaitement.
- **02/01/2027** : nouveaux libellés de verdict choisis par la porteuse : à signal faible, modéré, élevé, critique.
- **02/01/2027** : contrôle de cohérence de tout le prototype, à la demande de la porteuse ; 39 planches corrigées, surtout le lexique.
