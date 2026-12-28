# Écrans de l'architecture : carnet de passage

Tenu par la session « écrans de l'architecture », branche `claude/ecrans-architecture`. À lire par la session principale. **Au 28/12/2026 : au §1, une modification (cas 2) et deux planches nouvelles (cas 3) prêtes à intégrer. Aucune planche existante n'est modifiée sur cette branche.**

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

**Ouvert** : garder le scan du cas 3 (`TE212-P14`) : accepté à l'écran, à confirmer côté architecture (TE-2.13) ; les envois pendant une pause (`TE212-O23`, TE-2.13) ; ce que montre l'historique sans catalogue (`TE212-E4`).

**Limites** : rendu local, animation figée ; texte agrandi et lecteur d'écran non essayés ; le bouton « Retour » du gabarit reste à 44 px (lot des 48 px).

## 2. Repéré le 28/12 au soir, pas encore traité

Décidé, dans le fichier de fin de TE-2.12 :
- **La recherche par nom sur le téléphone** (`TE28-D36`, `TE212-E11`) : `E2-Recherche-HorsLigneCatalogue` montre déjà ce comportement ; `E2-Recherche-HorsLigne` et `E5-Recherche-HorsLigne` seraient à reprendre. La recherche sans catalogue (`TE212-E5`) peut être dessinée.
- **Le coffret** (`TE28-D34`, `TE212-E10`) : `E3-Produit-Coffret` suit la règle pour un coffret. Il montre aussi la coloration avec un verdict par élément, alors qu'un kit dont les éléments s'emploient ensemble suit désormais la règle de la palette : la couleur la plus défavorable, puis le détail.
- **La question du type de produit** sort du lancement (`TE28-D37`) : les planches `E3-Question*` restent, pour après. Leurs liens depuis la recherche sont à revoir.

Captures refaites par `generer-pause.py`.
