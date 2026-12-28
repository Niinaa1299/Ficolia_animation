# PR-3.14 : ce qui a été décidé depuis le 14/12 et n'est pas au prototype

28/12/2026 · Claude · **relevé seulement : rien n'est modifié dans les planches ni sur le canevas.**

**Lu** à l'archive Drive, dans la version du 28/12 au matin : fichiers de travail de CT-3.1 à CT-3.4, TE-2.4 (et partie 9 de l'architecture), TE-2.5, TE-2.12 et sa suite (version 4, 9 h 16), TE-2.15, JU-1.9, JU-2.4, JU-7.2, PI-11.6, et les réponses de l'avocat du 27/12. **Comparé** aux 221 planches par script, sur leur texte. En partie seulement pour les plus longs (recherche par mots) : voir §7.

## 1. L'e-mail de la contribution : tranché le 28/12, retiré

**Ta réponse du 28/12 : « ok »**, à « On retire l'e-mail de la contribution, comme décidé le 23/12 ? ». C'est l'option A ci-dessous.
- **Fait dans le dépôt**, 26 planches modifiées : 11 du parcours photo, 8 de l'historique, 2 de l'écran produit, 4 des réglages, et `E3-AvisService`, que ce relevé avait manquée (elle citait les adresses laissées pour être prévenu).
- **3 planches retirées** : `E4-Photo-Courriel`, `E4-Photo-CourrielOk` et, après ton accord, `E5-Historique-Avertissement`. `canvas.json`, `E0-Plan` (217 écrans) et `outils/plan-du-prototype.py` suivent ; 218 planches.
- **Vérifié** : 28 rendus sans erreur ; seuls 4 écrans changent, là où c'est voulu ; parcours photo joué jusqu'au bout, « Photos à reprendre » et son retrait aussi. Capture : `capture-retrait-email.png`.
- **Sur le canevas** (ta réponse : « Mettre à jour le canevas ») : version `1798447529-8a0a`. R3 avant : `1798446023-61f6`, 259 fichiers identiques au dépôt. 28 fichiers envoyés (dont 11 préparés pour leurs ressources), 3 supprimés ; 256 fichiers en ligne, tous identiques au dépôt par empreinte.

Ce qui suit est l'état du matin, avant ta réponse.

**Deux de tes décisions se contredisent, et le prototype suit la seconde sans connaître la première.**

- **23/12, 2 h 03 (`TE24-D1`, « 1. ok »)** : au lancement, **pas d'e-mail d'avertissement**. L'application annonce elle-même, à l'ouverture, « maintenant évalué » ou « photos à reprendre ». TE-2.4 demande donc de retirer deux écrans, « Recevoir un e-mail » et « E-mail enregistré ».
- **24/12 (lot 5), puis 26/12 (tes 9 choix)** : le prototype a reçu « Annuler l'e-mail », « E-mail prévu », « Garder l'e-mail », la durée de 6 mois et « Corriger l'adresse », et tu en as validé les textes.

Le dépôt ne citait `TE24-D1` nulle part : je t'ai fait valider le 26/12 des textes sans te dire que tu avais retiré l'e-mail trois jours plus tôt. Les conversations du juridique, elles, tiennent l'e-mail pour abandonné.

| | A. Retirer l'e-mail (`TE24-D1`) | B. Le garder |
| --- | --- | --- |
| Ce que ça change | 28 planches : 13 du parcours photo (dont les 2 écrans à retirer), 9 de l'historique, 4 des réglages, 2 de l'écran produit | rien au prototype |
| Pour | aucune adresse à garder ; une étape de moins ; accord avec l'architecture et le juridique | on prévient aussi celle qui ne rouvre pas l'application |
| Contre | celle qui ne rouvre pas l'application n'apprend rien | registre des traitements, architecture et planning à reprendre ; adresse reliée à un produit |

**Je te conseille A.** « Nous écrire » garde son adresse e-mail dans les deux cas.

## 2. Déjà fait, vérifié

| Demande | État |
| --- | --- |
| Volet « i » : « Ce que ce verdict ne dit pas » (CT-3.4) | fait, 54 planches |
| Écran « Ingrédients » : quantités, formule qui change (CT-3.4) | fait, 18 planches |
| Reports de CT-3.2 | faits, sauf CT32-D13, que tu as laissé tel quel (23 et 26/12) |
| Renvoi de détresse des deux formulaires (CT-3.3) | fait, 23 planches ; avocats et sage-femme à venir |
| Lien du volet « i » vers la page méthode (CT-3.3) | présent |
| Attente du premier catalogue, `TE212-E1` | fait ; la version 3 du fichier demande la même chose que la version 2 suivie |
| « Photos à reprendre » | fait ; ta forme reste à trancher |
| Caméra Android : les deux usages, « Pas maintenant » (`JU19-O16`) | fait |

## 3. Décidé par toi, à faire

**28/12 : les points 1 à 5 sont faits**, dans le dépôt (« Ok pour le reste. ») puis sur le canevas (« met à jour le canevas ») : version `1798449210-6d84`, 87 planches et `canvas.json` envoyés, rien de supprimé, 262 fichiers identiques au dépôt par empreinte. **Le point 6 est abandonné** (« c'est pas important. oublie. »).

**Ta question** (« À la liste d'ingrédients déjà recopiés, ça veut dire quoi? ») : la phrase « La liste d'ingrédients déjà recopiée est gardée : elle ne dit rien de vous. » n'était pas claire. Récrite, puis **retirée** : « on garde que ca », sur « Vos photos seront effacées. » La confirmation ne dit donc plus que la liste lue reste au catalogue. Le sens de `TE24-D5` ne change pas ; il reste à l'écrire dans la politique de confidentialité.

**Ce qui est fait** : 81 planches modifiées, 6 nouvelles (224 planches, 223 écrans au plan).
- **Contenance** : sous la marque, sur l'écran produit, dans les listes et dans l'historique. « Contenance non indiquée » se voit sur « Baume lèvres » (recherche et historique), sur le lait corps de « Marque témoin » (recherche) et par le réglage « Contenance connue » de `E1-Produit`. Le coffret garde « 2 produits » : ce n'est pas une contenance. Le verdict garde « marque · contenance » sur une ligne.
- **Code-barres** : `E4-Photo-CodeBarres` et `E4-Photo-CodeDifferent`. L'étape ne vient que dans une contribution : `TE24-D3` ne parle pas des photos jointes à un signalement.
- **Retirer un envoi** : `E5-Historique-PhotosEnvoyees`.
- **Repère sans image** : partout où l'image barrée se trouvait, trait `#6E5A6B` (et non `#8C8F91` comme en capture), pour rester lisible.
- **Palette** : `E3-Produit-Palette`, `E3-Verdict-Palette`, `E3-Verdict-PaletteListe`.

**Contrôles** : 87 rendus sans erreur ; comparaison au pixel avec l'état d'avant (40 planches identiques à l'ouverture, 41 changées comme voulu) ; aucun lien ni bouton cassé ; 25 parcours joués, tous bons.

**Limites** : l'écran « Vérifiez vos photos » ne dit pas encore que le code-barres est envoyé (à voir avec l'écran d'avant l'envoi, §5) ; les ingrédients d'une liste de la palette sont ceux du produit d'exemple ; signaler la palette montre le repère sans image, faute de dessin ; rien n'est essayé avec un vrai lecteur d'écran.

| # | Quoi | Décision | Portée |
| --- | --- | --- | --- |
| 1 | **« Contenance non indiquée »** à la place de la contenance, quand elle manque | `TE24-D9`, 24/12, « oui » | écran produit, résultats de recherche, historique ; absente partout. À faire avec la contenance sous la marque (lot du style) |
| 2 | **Photographier aussi le code-barres**, s'il ne se voit pas sur la photo de la liste ; prévenir si les deux codes diffèrent | `TE24-D3`, 23/12, « oui » ; remplace la décision 101 | une étape du parcours photo, 13 planches |
| 3 | **« Retirer cet envoi »** dans l'historique, avec confirmation ; la liste déjà recopiée est gardée | `TE24-D5`, 23/12, « ok » | historique ; dans les réglages, la place réservée « selon les avocats » n'attend plus |
| 4 | **Un repère neutre** pour un produit sans image | `TE24-D7`, 24/12, « ok » | produit ajouté par photo ; « Photo indisponible » existe déjà : à comparer |
| 5 | **Palette, ou produit à plusieurs listes** : la couleur la plus défavorable, puis le détail par liste | `TE28-D19`, 28/12, « b ok » | écran nouveau (`TE212-E8`), sur le modèle du coffret |
| 6 | **« la juriste »** à remplacer par « l'avocat » | planning, `PR-3.14` | 103 planches hors traces ; une dizaine de textes différents. Les pages de trace gardent leurs mots |

**Rien à dessiner** pour le lot de produits identiques (`TE28-D18`). Pour la zone de tétée quand rien ne tranche (`TE28-D21`, provisoire), la phrase existe déjà ; ses mots restent à voir.

## 4. Proposé, pas décidé : à dessiner seulement si tu le veux

- **L'écran avant l'envoi des photos**, à récrire : code-barres envoyé, durée, autorisation d'utiliser les photos, retrait, « En savoir plus ». L'avocat demande cette information : **je le ferais maintenant**, avec les points 2 et 3. **28/12 : piste B choisie (« ok ») et appliquée, dépôt et canevas** (`propositions/2026-12-28-avant-envoi-photos/`) ; à relire par l'avocat, durées à fixer.
- **La phrase « sans parler de vous »** dans le signalement : tu l'as retirée le 08/10 (décision 119) ; deux conversations te conseillent de la remettre. Je suis du même avis.
- **Le motif de la caméra sur iPhone** ne parle que du code-barres. Phrase proposée : « Ficolia utilise la caméra pour lire le code-barres d'un produit et pour photographier un produit que vous ajoutez. »
- **À valider avec l'architecture (`TE-2.6`)** ; je les laisserais pour plus tard :
  - photo floue ; photos en attente de réseau, puis effacées au bout de 7 jours ; envoi de photos fermé ;
  - signalement arrivé avant ses photos ; produit déjà photographié ; « Je ne trouve pas la liste » ; code propre à un magasin ;
  - version et modèle du téléphone, que l'utilisatrice pourrait effacer ;
  - catalogue absent, `TE212-E2` à `TE212-E7` ;
  - mise à jour obligatoire : une sortie en mode réduit (`TE-2.5`) ; la phrase « à actualiser », à rendre juste dans tous les cas.

**28/12 : six textes des §4 et §5 sont montrés en captures** (`propositions/2026-12-28-textes-restants/`), en attente de ton choix.

## 5. Les réponses de l'avocat du 27/12 qui touchent un écran

Aucune n'est tranchée par toi dans ce que j'ai lu.
- **« Composition incompatible »** : dire que c'est l'évaluation propre à Ficolia, et que le produit n'est ni interdit ni non conforme. Aucune planche ne le dit. Place possible : le volet « i » du niveau 4, encore à rédiger.
- **L'IA dans la notation** : il recommande d'en informer clairement. Place possible : « Qui évalue », page méthode, encore à rédiger.
- **Deux formules sous un même code-barres** : dire que le résultat peut ne pas correspondre au produit tenu en main, et inviter à comparer la liste. `E3-Produit-AutreVersion` dit seulement que les verdicts portent sur la plus récente.

## 6. Pendant ta relecture

- **Les écrans de l'e-mail ne sont plus sur le canevas** (§1). L'écran de départ du parcours photo (`E4-Photo`) sera récrit (§4).
- **Je ne touche pas au canevas pendant ta passe** (R5). Tes retouches sur la page seront rapatriées avant tout changement (R3) ; tu peux aussi laisser des commentaires sur le canevas ou m'écrire ici.
- L'ordre que je propose ensuite : ta relecture, ce relevé, le lot du style avec les 48 px, la seconde passe du contrôle (`PR-3.7`), puis ta validation (`PR-3.8`).

## 7. Limites

- **L'archive bouge** : la suite de TE-2.12 a changé de version pendant cette lecture. Ce relevé vaut pour le 28/12 au matin.
- **Lu en partie** : CT-3.1, CT-3.2, JU-1.9, JU-7.2, TE-2.5, TE-2.15 et la partie 9 ont été lus par sections et par mots. Une demande formulée autrement a pu m'échapper.
- **Non lu** : le registre v7.2, absent du dépôt.
- **La comparaison porte sur le texte des planches** : un élément dessiné sans texte peut m'avoir échappé.
