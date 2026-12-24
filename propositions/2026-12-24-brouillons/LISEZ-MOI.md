# Brouillons du 24/12 (hors sources, rien sur le canevas)

Demandés par la porteuse le 24/12 : « au moins montre moi un brouillon » (liste collée, produit suspendu) ; « avoir un brouillon avec une durée inscrite marquée comme provisoire » (« Recevoir un e-mail »).

Ce sont des copies de planches modifiées. Elles ne sont pas dans `prototype/sources/project/`, et donc ni dans `canvas.json` ni sur le canevas. Si un brouillon est retenu, sa modification sera reportée dans les sources (R2), puis montrée et mise sur le canevas.

| Fichier | Copie de | Ce qui change | Sources |
| --- | --- | --- | --- |
| `brouillon-liste-collee.dc.html` | `E2-Liste-Verdict` | Option « une liste collée peut seulement alerter ». Sans signal relevé, ni jauge ni carte de verdict, mais un encadré neutre : « Pas de verdict rassurant pour une liste collée ». Les niveaux 2 à 4 restent affichés | CA2-D5, annotation de `D-344`, CA2-O6 (à trancher à CA-6.2) |
| `brouillon-produit-suspendu.dc.html` | `E1-Produit` | « Évaluation suspendue pour vérification » à la place des lignes grossesse et allaitement ; aucun niveau affiché | TE23-R6 (intégration acceptée, TE23-D11), TE23-O10, LT-Q17, `T-113` |
| `brouillon-recevoir-un-email.dc.html` | `E4-Photo-Courriel` | « Elle est effacée dès son envoi, et au plus tard au bout de 6 mois si le produit n'est pas publié. », avec la mention « Durée provisoire » | `T-159`, JU-7.2 suite L16 et L42, JU-7.4 |

## Limites

- **6 mois** est une valeur provisoire, sans source : aucune durée n'a encore été proposée ni décidée. Pour comparer : 90 jours pour une ligne « photos à reprendre » (décision 10 du 16/12) ; boîte de support effacée à 30 jours (10/12).
- Le produit suspendu ne montre que l'écran produit. L'historique et l'écran de verdict d'un produit suspendu ne sont pas dessinés (TE23-O10 les cite).
- La liste collée ne montre que la ligne grossesse ; la ligne allaitement (`E2-Liste-Allaitement`) suivrait la même règle.
- Pour rendre un brouillon : le copier avec un lien `assets` vers `prototype/sources/project/assets`, puis `node outils/rendre.mjs`.
