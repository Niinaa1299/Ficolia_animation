# CT-1.4 : la mention « ce que ça change », spécifiée (`T-528`)

08/12/2026. Tâche 2.4 de `prototype/A-FAIRE.md`. Tes décisions du soir : 313 (a), (b) et (c), puis 316. Rien ici n'est validé par le toxicologue : `T-528` lui réserve le texte et le déclencheur.

## 1. Ce que la mention résout

`T-528` (27/09) : « la phrase qui lève la contradiction entre un ingrédient signalé au panneau et un produit au verdict plus bas (produit rincé, exposition faible : un shampooing à l'acide salicylique, NB = 3, sort au niveau 1) ». Sans elle, la lectrice « conclut que l'application s'est trompée ».

## 2. Ce qui était décidé avant ce soir

`D-112`, A2 (29/09), ta phrase : « L'incidence de cet ingrédient sur le verdict reste limitée, car le produit est rincé. »
- Déclencheur : NB 1 à 3 dans un produit rincé ; NB = 4 exclu.
- NB = 1 dans un produit non rincé peu exposé : rien au lancement, V2.

La mention était déjà posée dans les panneaux d'ingrédient de la ligne grossesse (12 planches).

## 3. Ce que tu as décidé le 08/12 (décision 313)

- (a) La fin de la phrase : « … car ce produit se rince. »
- (b) La même mention sur la ligne allaitement, avec le même déclencheur.
- (c) Dans ce test : une tâche sur le gel douche (§6).

Puis, le même soir (décision 316), à « ne jamais afficher la mention sur l'ingrédient qui détermine le niveau » (ma recommandation) : « oui je suis d'accord ».

## 4. La spécification

| | |
| --- | --- |
| **Texte** | « L'incidence de cet ingrédient sur le verdict reste limitée, car ce produit se rince. » Le tien ; à soumettre au toxicologue. |
| **Où** | Dans le panneau de l'ingrédient, sous « Ce qui est en cause » : après le texte de la cause sur la ligne grossesse, après les cartes des voies sur la ligne allaitement. Jamais dans la liste des ingrédients, jamais sur l'écran de verdict. |
| **Quand, pour le moteur** | Les quatre conditions ensemble : le produit est rincé (le binaire « rincé » dérivé de la catégorie, `T-14`) ; l'ingrédient est noté 1 à 3 pour la ligne consultée (NB pour la grossesse, NB_allaitement pour l'allaitement) ; il ne détermine pas le niveau du produit (décision 316) ; la ligne a un verdict établi. |
| **Jamais** | Un ingrédient noté 4. L'ingrédient qui détermine le niveau (décision 316). Un produit non rincé (au lancement). Un ingrédient à l'état « Aucun signal identifié », « Données insuffisantes » ou « Non évalué ». |
| **Évaluation incomplète** | Pas de mention : sans verdict établi, « l'incidence sur le verdict » n'a pas d'objet. **Proposition de Claude**, absente de `D-112`. La ligne allaitement l'applique. Les planches grossesse ne la montrent de toute façon pas par défaut (réglage « rincé » éteint hors du gel). |
| **Forme** | Un paragraphe de texte dans un cadre neutre (fond `#FAF8F4`, bordure `#E7E1DA`), 16 px. Aucune couleur de verdict, aucune icône ; lu à la suite du panneau par un lecteur d'écran. |

## 5. Dans le prototype

**Ligne grossesse, 12 planches**
- Réglage « Produit rincé », actif par défaut sur les deux planches du gel (`E1-Ingredients-Gel`, `E2-Ingredients-Gel`), éteint ailleurs.
- La mention paraît sur l'ingrédient signalé, jamais sur l'ingrédient qui détermine le niveau (décision 316). Jusqu'à la décision 316, elle paraissait aussi sur lui aux niveaux 2 et 3 : ce déclencheur existait avant ce soir.

**Ligne allaitement, 5 planches** (`E1-Ingredients-Allaitement-Gel`, `E1-Ingredients-Allaitement`, `E2-Ingredients-Allaitement-Gel`, `E2-Ingredients-Allaitement`, `E5-Ingredients-Allaitement`)
- La mention est liée au produit : le gel douche, le seul produit rincé du prototype. Même déclencheur que la ligne grossesse.
- La liste du gel gagne « [Ingrédient signalé — exemple] », comme la liste grossesse du même produit, pour montrer la mention.
- Le mécanisme diffère de la ligne grossesse (le produit, et non un réglage) ; à l'écran, c'est sans effet.

**Laissés tels quels**
- `E0-Trace-5` : une trace, qui cite `D-112` A2 à sa date.
- La planche « à plat » du 01/11 (`propositions/2026-11-01-idee5-a-plat/`) : une archive.
- Le registre : il est à toi, en fin de prototype (§7, point 5).

**Vérifié le 08/12**
- Les 17 planches rendues avant et après : 15 identiques au pixel près ; les 2 listes allaitement du gel gagnent leur ligne, rien d'autre ne bouge.
- Dans la version de test, la mention paraît quand on touche l'ingrédient signalé du gel : grossesse, allaitement (`E1` et `E2`). Elle ne paraît pas sur le tensioactif, ni sur le lait corps, qui ne se rince pas. L'ancienne fin de phrase ne paraît plus nulle part.
- Vérification automatique des 13 planches de la version de test concernées, sur les deux écrans (iPhone, Android) : 0 erreur. Vérification des liens : sortie identique à celle d'avant le changement.
- Captures : `mention-dans-le-test.png` (de gauche à droite : grossesse, allaitement, le tensioactif sans mention) ; `determinant-niveau-2.png` (§7, point 1 : l'état d'avant la décision 316).

**Vérifié le 08/12, après la décision 316**
- Les 17 planches, un contrôle systématique : chaque niveau (et « Évaluation incomplète » sur la ligne allaitement), l'ingrédient qui détermine le niveau et l'ingrédient signalé, « rincé » allumé ; 146 rendus avant, 146 après. 28 changements, tous attendus : l'ingrédient qui détermine le niveau perd la mention aux niveaux 2 et 3, dans les 14 planches où il l'avait. L'ingrédient signalé la garde partout où il l'avait. 0 erreur.
- Rendues avec leurs réglages par défaut, les 17 planches sont inchangées. Deux (`E1-Ingredients-Idee4`, `-Idee5`) diffèrent d'un rendu à l'autre, même sans modification : rendues à nouveau, elles sont identiques, octet pour octet, à un rendu d'avant. L'écart vient de l'outil de rendu, pas de la modification.
- Deux planches n'affichent jamais la mention, avant comme après : `E3-Ingredients-TypeNonPrecise` et `E3-Ingredients-Actualiser`. Leur panneau dit d'abord que l'ingrédient ne peut pas être évalué (type non précisé, données en cours de mise à jour) : sans verdict établi, pas de mention (§4).
- Une limite, inchangée : `E3-Ingredients-Incomplet` affiche la mention sur l'ingrédient signalé si l'on allume le réglage « rincé », éteint par défaut. La ligne grossesse n'applique pas la règle « Évaluation incomplète » du §4 ; seule la ligne allaitement l'applique.
- Capture : `determinant-sans-mention.png` (de gauche à droite : l'ingrédient qui détermine le niveau 2, grossesse puis allaitement, sans la mention ; l'ingrédient signalé, qui la garde).

## 6. Dans le test (c)

**Proposition** de tâche, à ajouter au plan (`propositions/2026-12-03-test-hors-cible/plan.md`, §5) et au parcours 5, « Un gel douche » :
- **Consigne** : sur le gel douche, ligne grossesse, ouvrir les ingrédients, toucher « [Ingrédient signalé — exemple] », lire le panneau. « Dites avec vos mots ce que vous comprenez. »
- **Critère** : la personne dit que l'ingrédient est signalé, mais qu'il pèse peu sur le verdict parce que le produit se rince. Elle ne conclut ni que l'application se trompe, ni que l'ingrédient est sans effet.
- Elle suit l'ordre de `T-540` : la reformulation « avec vos mots » d'abord.

**À observer** : le gel est au niveau 1, « Composition sans signal identifié », alors que sa liste montre un « Ingrédient signalé ». La contradiction y est plus nette qu'au niveau 2. La phrase sous le verdict du gel (G1b) la prend déjà en charge : « Au moins un ingrédient de ce produit appelle l'attention. Cependant, leurs effets sont atténués car ce produit se rince. » La nouvelle fin de la mention reprend ses mots (« car ce produit se rince »). Le test éprouve donc les deux ensemble : il dira s'ils suffisent à lever la contradiction, pas lequel des deux y parvient.

## 7. Ce qui reste ouvert

1. **L'ingrédient qui détermine le niveau**. Tranché le 08/12 (décision 316) : la mention ne s'y affiche jamais. Elle s'y affichait aux niveaux 2 et 3, à la lettre de `D-112`, et « reste limitée » à côté de « Détermine ce niveau » pouvait se lire comme une contradiction. Deux autres issues avaient été écartées : garder ; n'afficher la mention que si la note de l'ingrédient dépasse le niveau du produit, le cas exact de `T-528`. Reste à le soumettre au toxicologue, avec le déclencheur (point 4). Le test ne le montre pas : le gel y est au niveau 1, sans ingrédient déterminant. Captures : `determinant-niveau-2.png` (avant), `determinant-sans-mention.png` (après).
2. **Le parfum**, noté 1 (`D-306`, `D-307`). Dans un produit rincé, le déclencheur l'inclut à la lettre. Le prototype ne le montre pas : la liste du gel n'a pas de parfum. À trancher avec la règle du parfum (2.3).
3. **L'allaitement**. L'extension des règles des produits rincés aux colonnes allaitement (`D-144`) attend toujours le toxicologue (`T-380`). La voie « par la bouche, pendant la tétée » pose une autre question : la mention vaut-elle pour elle, si un produit rincé s'applique sur la zone de tétée ? Le gel douche du prototype n'a pas cette voie : dans le prototype, seul le baume pour les mamelons l'a, et il ne se rince pas (capture : `zone-de-tetee-deux-chemins.png`). Le cas est peut-être théorique : si la méthode ne prévoit aucun produit à la fois rincé et marqué « zone de tétée », la question tombe.
4. **Le toxicologue** : le texte et le déclencheur (`T-528`), avec les points 1 à 3.
5. **Le registre**. `D-112` A2 porte encore l'ancienne fin de phrase ; `T-528` reste « Ouverte ». À mettre à jour par toi en fin de prototype, avec les décisions 313 et 316.
6. **Le test avec la cible** (`T-540`). Son texte témoin reste la mention conditionnelle. Ce test hors cible n'en tient pas lieu : cinq personnes, hors de la cible.
