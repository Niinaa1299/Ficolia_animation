# Relecture 3 de la note PR-3.9 (second lecteur, réponses du 02/01 au matin)

02/01/2027 · Claude, agent neuf, qui n'a pas écrit la note. Je suis de la même famille de modèles que le rédacteur : un biais commun reste possible.

**Résultat : aucun constat bloquant, 7 à corriger, 9 mineurs.** Les réponses de la porteuse sont citées mot pour mot et rattachées à la bonne question. Les défauts sont des restes d'avant ses réponses et des suites oubliées.

## Périmètre

Les sujets 7, 11, 15, 17, 20, 26 et 33 ; l'en-tête, les §1, 2, 4, 4 bis, 5, 6 et 7 quand ils en dépendent ; les lignes P46 et P56 à P65 de `sans-numero.tsv` ; les lignes liées de `couverture.md` et de `controler.py`. Le reste de la note n'est pas relu.

## Méthode

- Extrait de la conversation : ses quatorze messages entre 7 h 12 et 7 h 35, dont un interrompu, et la question posée juste avant chacun. Heure de Paris = UTC + 1, minutes non arrondies.
- Comparaison de la note avant et après ces réponses (`ce83e94` et `45298f3`).
- Lecture au registre v7.2 des entrées annotées dans ces sujets ; `D-114` et `D-274`, abrégées en v7.2, lues en entier dans la v7.1.
- Recherche des mots périmés dans la note, la couverture, le script, et dans le code des planches.
- `controler.py controle`, puis `controler.py tables` sur une copie hors du dépôt.

## Constats

| N° | Sujet | Gravité | Ce qui est écrit | Ce qui est vrai, et la preuve | Correction proposée |
| --- | --- | --- | --- | --- | --- |
| 1 | §4, points ouverts | à corriger | « O12 moment des bulles de l'historique et du menu (porteuse) » | Ce point est tranché : « À la première ouverture » (7 h 33). Le sujet 11 et le §6, point 4, le disent. L'entrée `O-` inscrirait comme ouvert un point fermé. | Retirer O12, ou le remplacer par un point vraiment ouvert (constat 4), et renuméroter. |
| 2 | 17, entrée PR39-D17 | à corriger | « Le reste (quatre niveaux, limites, « Ce n'est pas un avis médical. ») est à la page méthode. » | Les quatre niveaux sont au **lexique** (`E6-Methode-Lexique`), un écran de plus. `E6-Methode` ne les montre pas. La question posée le disait : « il faut ouvrir « Méthode », puis le lexique ». | « Les limites et « Ce n'est pas un avis médical. » sont à la page méthode ; les quatre niveaux, à son lexique. » |
| 3 | 20, `D-274` et O9 | à corriger | La phrase sur le soin est à relire « par le toxicologue et la sage-femme » | Elle invite à consulter. Or `D-274` n'admet « faites-vous accompagner » que « sous réserve de la juriste » (texte entier, v7.1). L'avocat manque dans l'annotation et dans O9. | Ajouter l'avocat aux deux endroits, et au « À savoir » du sujet 20. |
| 4 | 17 et 11 | à corriger | Rien sur le titre du volet ni sur la bulle du « i » | Le volet s'appelle encore « Les quatre niveaux », qu'il ne montrera plus. Le rédacteur a écrit à la session principale que le titre « reste à proposer » ; la note ne le dit pas. La bulle dit « Touchez « i » pour comprendre ce niveau. » (`E1-Aide-Info`) : le volet n'explique plus le niveau, il y mène. | Au sujet 17 : titre à proposer, bulle à revoir. Ajouter les deux aux points ouverts du §4. |
| 5 | 33 et §4 bis | à corriger | Le §4 bis ne cite pas la phrase de l'historique vide | La note de JU-7.9 s'appuie dessus (`JU79-K22`, texte `SV-4`, §21.3) : « L'historique vide garde sa phrase », car elle tient la mesure de `D-780`. Cette phrase et celle de la bulle sont retirées : cette note est périmée sur ce point. | Ajouter au §4 bis une ligne : `JU79-K22` (`SV-4`) ; retirée le 01/01, et la bulle le 02/01 ; la politique le dira ; sujets 32 et 33. |
| 6 | 33 | à corriger | `T-543` n'est citée qu'au §4 (O11) | `T-543` est la tâche de rédaction de la politique. « Oui, dans la politique » lui ajoute un contenu obligé. Sans annotation, rien ne le rappelle à qui l'écrira. | Annoter `T-543` : la politique dit que l'historique et ses alertes ne suivent pas toujours un changement de téléphone ([PR39-D33]). Compléter O11, « Action » et les totaux. |
| 7 | 33, `D-780` | à corriger | « aucun écran ne dit plus que les alertes ne suivent pas toujours… » | Décidé, pas encore fait : la phrase est toujours dans `E1-Aide-Historique` et `E1-Aide-Scan`. La note dit ce décalage pour le « i » et « Crevasses », pas ici. La relecture 1 avait classé bloquante la même affirmation. | « aucun écran ne le dira plus, une fois les deux planches corrigées », et le dire aux sujets 11 et 33. Ajouter le renvoi [PR39-D33], absent de cette annotation, et `D-780` aux entrées liées de PR39-D33. |
| 8 | 17 et §6, point 3 | mineur | Rien sur sa première réponse | À 7 h 22, elle a répondu « Retirer le i », puis a interrompu le traitement. À 7 h 24, elle a écrit « ok on le garde […] ». La seconde l'emporte, mais la note raconte ce genre de retour pour la bulle et pas ici. | Une ligne au « À savoir » du sujet 17. |
| 9 | 17 | mineur | « Pour une palette ou une coloration, le volet dit aussi d'où vient le niveau. » | Son « ok » porte sur « La phrase et « Méthode » seulement ». Garder cette phrase en plus se déduit de « on garde le plus élevé au lieu de défavorable ». C'est raisonnable, mais non marqué. | Ajouter « (lecture de Claude) » au « À savoir ». |
| 10 | 11, entrée | mineur | « Aux niveaux 3 et 4, pas de bulle : le volet du « i » s'ouvre seul. » | Le volet ne s'ouvre seul qu'au **premier** verdict de niveau 3 ou 4 (sujet 17, décision 176). Le texte ne dit pas non plus quand vient la bulle du « i » si le tout premier verdict est de niveau 3 ou 4. | « Au premier verdict de niveau 3 ou 4, pas de bulle : … ». Noter l'autre cas comme à préciser. |
| 11 | 11 et couverture, ligne 279 | mineur | 279 : « raccourci du prototype, révisé le 28/12 », sans effet au registre | Sa règle, « oui première fois » (09/11), est celle retenue pour l'application le 02/01. Ce mot, cité avant, a disparu du sujet 11 et du §6. | « raccourci du prototype ; même règle retenue pour l'application le 02/01 », et rappeler la réponse du 09/11. |
| 12 | 11 et 26, entrées | mineur | Les mots cités en tête omettent la réponse qui fonde le texte | PR39-D11 dit « à leur première ouverture » sans citer « À la première ouverture ». PR39-D26 dit « au niveau le plus élevé » sans citer la réponse du 02/01. Ces mots ne sont que dans le « À savoir », qui n'entre pas au registre. | Ajouter les deux citations dans les parenthèses de tête : elles ne comptent pas dans les 480 caractères. |
| 13 | 15, 20 et §6 | mineur | « 7 h 18 » pour « Valider la phrase » ; « 7 h 19 » (deux fois) pour « Garder signal faible » | 06:17:50 et 06:18:57 UTC, soit **7 h 17** et **7 h 18**. Les autres heures ne sont pas arrondies. | Corriger les trois heures. |
| 14 | 7, 11, 15, 17, 20, 26, 33 | mineur | « Sources » ne cite pas la source des réponses du matin | Elles viennent de la conversation de la session PR-3.9, seulement nommée dans `sans-numero.tsv`. Elle n'est ni au dépôt ni à l'archive ; le script ne peut donc pas les retrouver. | Une phrase au §1, et « conversation de la session PR-3.9, 02/01 » dans ces « Sources ». |
| 15 | 33 | mineur | « Conséquence dite avant ta réponse : plus aucun écran ne prévient. » | Exact. Mais la même question disait « Ta décision du 10/12 », alors que Claude l'avait prise. C'est corrigé dans le message suivant, avant « Oui, dans la politique ». « on enleve » a donc été répondu sur une attribution fausse. | Le dire en une phrase ; l'ajouter aux erreurs de Claude du §4. |
| 16 | en-tête, §4, §7 | mineur | « relecture-1.md et relecture-2.md » ; « aucun second lecteur ne les a relues » | Périmé avec cette relecture. | Nommer `relecture-3.md` à l'en-tête et à l'entrée PR39-C1 ; réécrire la limite du §7. |

## Vérifié sans défaut

- **Citations** : « OK PROPOSE » a bien ouvert le travail sur la fiche ; « Valider la phrase », « Garder signal faible », « le reste est validé », « non non on ne retire pas la bulle… », « ok on le garde… », « on garde le plus élevé… », « oui », « À la première ouverture », « on enleve », « Oui, dans la politique » : mot pour mot, bonne question, bonne date. Les heures sont justes, sauf le constat 13.
- **La phrase de « Crevasses »** est celle validée, à la lettre, aux deux endroits.
- **« Neuf sur onze »** est juste : onze points posés, deux mis à part (le « i », « défavorable »). Les neuf remarques du script (`VALIDE`) et les deux changées (`CLOS`) correspondent à la liste posée.
- **La phrase courte du « i »** est bien marquée « lecture de Claude » et provisoire.
- **Mots périmés** : plus de « quatre bulles », plus de bulle retirée présentée comme valable, plus de volet aux quatre niveaux présenté comme actuel. « défavorable » ne reste que pour dire qu'il est remplacé.
- **« Quatre écrans à changer »** : exact, `E3-Verdict-Kit`, `E3-Allaitement-Kit`, `E3-Verdict-Palette`, `E3-Allaitement-Palette`. Le mot est aussi dans deux intitulés de `E0-Plan`, page interne.
- **Annotations** de `O-60`, `D-103`, `O-22`, `D-63`, `T-541`, `D-114` (C6), `D-369`, `D-923`, `D-1022`, `D-367`, `D-347`, `D-410` : elles disent vrai sur l'entrée visée. Celle de `D-1023`, au sujet 34, reste juste.
- **Format** : textes des sept entrées entre 344 et 444 caractères ; 0 défaut au script ; seules les citations du 02/01 au matin sont introuvables, comme attendu. Les tables refaites sont identiques : 38 sujets, 34 entrées, 140 annotations.
- **Dépôt public** : aucune adresse, aucun identifiant, aucun nom de personne dans ce périmètre.

## Limites

- Les autres sujets ne sont relus que par recherche de mots.
- Le registre n'est pas lu en entier. Autre entrée peut-être touchée : `O-108` (Q6), qui parle aussi du volet à soumettre aux avocats ; l'annotation de `D-369` peut suffire.
- L'analyse d'impact n'a pas été ouverte : je ne sais pas si elle compte sur la phrase retirée. La note le signale déjà.
- Les écrans sont lus dans leur code, sans les afficher. Ni canevas, ni téléphone.
- L'accord de la porteuse sur les points de détail (phrase du « i », phrases de la palette et de la coloration) est déduit de réponses courtes ; elle seule peut le confirmer.
- Je n'ai pas jugé les textes sur le fond : c'est au toxicologue, à l'avocat et à la sage-femme.
