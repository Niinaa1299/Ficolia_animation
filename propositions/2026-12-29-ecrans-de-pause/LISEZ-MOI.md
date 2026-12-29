# « Ficolia fait une pause » : trois écrans intégrés (29/12/2026)

Tes réponses : « a » et « Créer les deux écrans » (28/12, session des écrans de l'architecture), puis « Intégrer les trois » (29/12, ici). Origine : `TE28-D35`, `TE212-E9` ; carnet de l'autre session : `a-integrer.md`, branche `claude/ecrans-architecture`. **Dépôt, puis canevas le 29/12** (version `1798557731-a6e1`).

| Écran | Planche | Ce qui change |
| --- | --- | --- |
| 1. Produit absent du catalogue | `E3-SansVerdict-Service` | Le scan gardé avec son code, la barre d'onglets. « Réessayer », « Voir l'historique » et « Votre historique reste consultable. » partent. |
| 2. Première ouverture sans catalogue | `E3-SansVerdict-PauseCatalogue` | Nouveau |
| 3. La même, après un scan | `E3-SansVerdict-PauseCatalogueAttente` | Nouveau |

- **Pour y arriver** : 1, réglage « Résultat du scan » du scanner, « Service indisponible » ; 2, sur l'accueil, réglage « Serveur », « En pause, sans catalogue », puis « Accepter » ; 3, par l'écran 2, ou par le scanner, « Service indisponible, première ouverture sans catalogue ».
- **30 planches touchées, et `canvas.json`** : 11 portent le même gabarit « sans verdict » (une seule change à l'ouverture), 12 du scanner et 4 de l'accueil et de l'ouverture (un réglage de plus), le plan, 2 nouvelles. Total : 226 planches, 225 écrans au plan.
- **Décision révisée** : 78 (07/10), pas de barre d'onglets sur cet écran. L'application n'est plus bloquée pendant une pause. Décision 54 (« Réessayer », « Voir l'historique ») aussi.
- **Vérifié** : rendu sans erreur ; aucun lien cassé ; parcours joués, chemins existants inchangés ; hors du bloc « pause », les planches du gabarit sont identiques ; contraste, mouvement réduit et texte doublé sans défaut sur les trois écrans.

**Reste ouvert**
- « Ficolia est indisponible » (cause inconnue) prend la même disposition : montrée le 29/12, dans `capture-ecrans-de-pause.png`, à regarder.
- Une phrase nouvelle, PROPOSITION : « Ficolia doit encore installer son catalogue. L'installation se fera toute seule, dès que le service reviendra. »
- Le scan gardé avant le premier catalogue est à confirmer côté architecture (`TE212-P14`, TE-2.13).
- **Défaut ancien, trouvé en passant** : quand on revient vers un écran « sans verdict », le bouton Retour s'annonce « Retour au verdict » aux lecteurs d'écran, alors qu'il n'y a pas de verdict. Le code est commun à presque toutes les planches : à corriger avec le lot du style.
- Limites : rendu local ; lecteur d'écran réel non essayé ; le bouton Retour de l'écran 1 reste à 44 px (lot des 48 px).
