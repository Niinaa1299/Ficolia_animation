# L'écran d'avant l'envoi des photos : deux pistes en captures (28/12)

**Ta demande** (28/12) : « Montrer les captures ». Ce sont des brouillons : rien n'est changé dans `prototype/sources/` ni sur le canevas. Tous les textes sont des **Propositions**.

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

## Ouvert

- **[60] et [90] jours** sont des hypothèses, à fixer avec les durées de conservation (`JU-7.4`). C'est pourquoi ils restent entre crochets.
- **L'avocat** doit relire ces phrases. La base juridique de l'envoi n'est pas choisie.
- **« En savoir plus »** ouvre la politique de confidentialité, qui reste à écrire. Elle devra dire aussi que la liste d'ingrédients lue reste au catalogue.
- **Si une IA d'un prestataire lit les photos**, il faudra le dire ici.
- **Signalement** : la durée affichée au formulaire est la plus longue des deux (90 jours pour le texte, 60 pour les photos). Son retrait depuis l'historique n'est pas dessiné : il n'est donc pas annoncé.
- Non vérifié : petit téléphone, texte agrandi, lecteur d'écran.

## Refaire

`python3 -I propositions/2026-12-28-avant-envoi-photos/generer.py <dossier-temporaire>`, puis `node outils/rendre.mjs <sortie> <dossier-temporaire>/*.dc.html`.
