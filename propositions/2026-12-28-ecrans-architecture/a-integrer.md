# Écrans de l'architecture : carnet de passage

Tenu par la session « écrans de l'architecture », branche `claude/ecrans-architecture`. À lire par la session principale. **Au 28/12/2026 : une modification prête à intégrer, le cas 2 du §1. Aucune planche n'est modifiée sur cette branche.**

## 1. `TE212-E9` et `TE212-E7` : « Ficolia fait une pause » — cas 2 prêt à intégrer ; cas 3 en attente de l'accord de la porteuse

**Décidé** (`TE28-D35`, porteuse, 28/12, 21 h 48 : « ok a » ; hors registre) : quand le serveur est en pause, le téléphone répond toujours pour les produits de son catalogue. La pause ne touche que les codes absents du catalogue et les envois. À la première ouverture sans catalogue, l'écran de pause s'affiche et réessaie seul.

| Cas | Proposition | Capture |
| --- | --- | --- |
| 1. Produit du catalogue | Rien ne change. La phrase du verdict trop ancien (`E3-Verdict-Actualiser`) ne donne pas de cause fausse. | `pause-cas-1-produit-du-catalogue.png` |
| 2. Code absent du catalogue | Le scan en attente avec son code, « Le résultat s'affichera dans l'historique. », la barre d'onglets. « Réessayer » et « Voir l'historique » partent. **A** : sans bouton. **B** : avec « Scanner un autre produit ». | `pause-cas-2-produit-absent.png` |
| 3. Première ouverture sans catalogue | Deux états : à l'ouverture ; après un scan, qui est gardé. | `pause-cas-3-premiere-ouverture.png` |
| 4. « Votre historique reste consultable. » | Retirée : l'onglet le montre (cas 2) ; elle peut être fausse (cas 3). | |

**Accord de la porteuse** : « a » (28/12), à « Pour un produit absent du catalogue, tu préfères A ou B ? ». Il vaut pour le cas 2. Le cas 3 n'a pas encore sa réponse.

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

**Seulement si elle accepte le cas 3 (rien n'est fait)**
- Deux planches nouvelles, noms proposés `E3-SansVerdict-PauseCatalogue` et `E3-SansVerdict-PauseCatalogueAttente`. Page Étape 3 ; titres « Pause · première ouverture » et « Pause · première ouverture, scan en attente ».

**Textes** : repris mot pour mot, sauf une phrase nouvelle, PROPOSITION : « Ficolia doit encore installer son catalogue. L'installation se fera toute seule, dès que le service reviendra. »

**Ouvert** : garder le scan du cas 3 (proposition, `TE212-P14`) ; les envois pendant une pause (`TE212-O23`, TE-2.13) ; ce que montre l'historique sans catalogue (`TE212-E4`).

**Limites** : rendu local, animation figée ; texte agrandi et lecteur d'écran non essayés ; le bouton « Retour » du gabarit reste à 44 px (lot des 48 px).

## 2. Repéré le 28/12 au soir, pas encore traité

Décidé, dans le fichier de fin de TE-2.12 :
- **La recherche par nom sur le téléphone** (`TE28-D36`, `TE212-E11`) : `E2-Recherche-HorsLigneCatalogue` montre déjà ce comportement ; `E2-Recherche-HorsLigne` et `E5-Recherche-HorsLigne` seraient à reprendre. La recherche sans catalogue (`TE212-E5`) peut être dessinée.
- **Le coffret** (`TE28-D34`, `TE212-E10`) : `E3-Produit-Coffret` suit la règle pour un coffret. Il montre aussi la coloration avec un verdict par élément, alors qu'un kit dont les éléments s'emploient ensemble suit désormais la règle de la palette : la couleur la plus défavorable, puis le détail.
- **La question du type de produit** sort du lancement (`TE28-D37`) : les planches `E3-Question*` restent, pour après. Leurs liens depuis la recherche sont à revoir.

Captures refaites par `generer-pause.py`.
