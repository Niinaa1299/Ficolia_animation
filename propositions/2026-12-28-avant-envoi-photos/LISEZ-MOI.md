# L'écran d'avant l'envoi des photos : deux pistes en captures (28/12)

**Ton choix** (28/12) : « ok », à « Je te conseille la B ». **La piste B est dans les planches du dépôt** (13 `E4-Photo*`, 19 `E4-Signalement*`) et sur le canevas, version `1798487111-2236`. Ces captures restent la trace de ce qui a été montré.

**Ta demande** (28/12) : « Montrer les captures ». À ce moment, rien n'était changé dans `prototype/sources/` ni sur le canevas. Tous les textes sont des **Propositions**.

**Pourquoi** : l'avocat demande que la personne soit informée au moment où elle envoie, et qu'elle autorise l'usage de ses photos (`T-5`). L'écran d'aujourd'hui ne dit ni l'un ni l'autre en entier.

| Capture | Ce qu'elle montre |
| --- | --- |
| `capture-1-piste-a.png` | l'écran d'aujourd'hui, puis la piste A : tout est dit au départ, d'après le texte du document d'architecture (§9.2.2) |
| `capture-2-piste-b.png` | la piste B : l'usage et la durée au départ ; l'autorisation et le retrait au-dessus d'« Envoyer » |
| `capture-3-signalement.png` | la piste B pour les photos jointes à un signalement |

**Ma recommandation : B.** L'autorisation se lit au moment du geste (`cap-onboarding.md` §3, question 4), et l'écran de départ reste court.

## Changé par rapport au texte du document d'architecture

- « effacées une fois le produit ajouté » n'est pas repris : cela laisse croire que le produit sera ajouté (`T-81`). Reste « au plus tard au bout de [60] jours ».
- « jamais montrées à d'autres utilisatrices » devient « pas montrées dans l'application » (A), et passe derrière « En savoir plus » (B).

## Ce que les captures ne montraient pas

- Un signalement **sans photo** affiche aussi la durée : « Il est effacé au plus tard au bout de [90] jours. », à la place de « [durée à fixer avec la juriste] ».
- L'autorisation s'affiche aussi pour l'ingrédient absent, dont la liste est photographiée. Elle disparaît si on change l'objet du signalement, avec les photos.
- Après un échec d'envoi, « Réessayer » ne la répète pas : elle a été donnée au premier « Envoyer ».
- « Photographier la liste » (produit connu, sans liste) garde « servent à ajouter ce produit », comme avant. À revoir : le produit est déjà là.
- `E6-Ecrire*` garde « [durée à fixer avec la juriste] » : ce n'est pas un envoi de photos.

**Contrôles** : 32 rendus sans erreur, 16 parcours joués, aucun lien ni bouton cassé.

## Ouvert

- **[60] et [90] jours** sont des hypothèses, à fixer avec les durées de conservation (`JU-7.4`). C'est pourquoi ils restent entre crochets.
- **L'avocat** doit relire ces phrases. La base juridique de l'envoi n'est pas choisie.
- **« En savoir plus »** ouvre la politique de confidentialité, qui reste à écrire. Elle devra dire aussi que la liste d'ingrédients lue reste au catalogue.
- **Si une IA d'un prestataire lit les photos**, il faudra le dire ici.
- **Signalement** : la durée affichée au formulaire est la plus longue des deux (90 jours pour le texte, 60 pour les photos). Son retrait depuis l'historique n'est pas dessiné : il n'est donc pas annoncé.
- Non vérifié : petit téléphone, texte agrandi, lecteur d'écran.

## Refaire

Le script part des planches du commit `d521a84` : sur celles d'aujourd'hui, il s'arrête.

`python3 -I propositions/2026-12-28-avant-envoi-photos/generer.py <dossier-temporaire>`, puis `node outils/rendre.mjs <sortie> <dossier-temporaire>/*.dc.html`.
