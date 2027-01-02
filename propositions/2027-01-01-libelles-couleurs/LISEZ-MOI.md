# Libellés et couleurs du verdict (remarques 2 et 6 de la relecture)

01/01/2027 (UTC). **Couleurs et libellés choisis, scripts transmis à la session principale (voir « Couleurs retenues » et « Libellés retenus »).** Cette session ne modifie ni planche, ni canevas, ni registre. Les couleurs d'abord, puis les libellés (ordre demandé par la porteuse).

## 1. Libellés : trois jeux (PROPOSITIONS)

| Niveau | Aujourd'hui (`D-103`) | Jeu 1 (conseillé) | Jeu 2 | Jeu 3 |
| --- | --- | --- | --- | --- |
| 1 | Composition sans signal identifié | Composition peu préoccupante | Composition à signal faible | Composition sans grande réserve |
| 2 | Composition à signal modéré | Composition mitigée | Composition à signal modéré (inchangé) | Composition avec réserves |
| 3 | Composition préoccupante | Composition préoccupante (inchangé) | Composition à signal élevé | Composition préoccupante (inchangé) |
| 4 | Composition incompatible | Composition très préoccupante | Composition à signal critique | Composition incompatible (inchangé) |

Captures : `libelles-jeu-1.png`, `libelles-jeu-2.png`, `libelles-jeu-3.png`. Script : `libelles.mjs` (copies en mémoire, les sources ne changent pas).

### Constats
- **La contradiction du niveau 1 est vérifiée** sur `E1-Verdict-Gel` : « Composition sans signal identifié », puis « Au moins un ingrédient de ce produit appelle l'attention ». Les trois jeux la lèvent.
- **Mesuré** sur cinq planches grossesse, à côté du « i » : une ligne à 390 et à 360 px de large ; deux lignes en texte à 200 % (390 px), rien de coupé. Le plus long, « Composition sans grande réserve », prend 292 px sur 300 : il reste peu de marge.
- « Composition sans réserve majeure » écarté : 302 px, donc deux lignes.

### Limites
- **Jeu 1** : « peu préoccupante » est un peu sévère quand aucun ingrédient n'est signalé ; entre les niveaux 3 et 4, seul « très » change, la marche est moins nette qu'avec « incompatible ».
- **Jeu 2** : garde « signal », mot technique ; au niveau 1, annonce un signal même quand il n'y en a pas ; au niveau 3, « élevé » s'accorde mal avec « signalé par précaution ».
- **Jeu 3** : tournure un peu administrative ; « incompatible » ne dit pas avec quoi, et sa formulation absolue est déjà une question ouverte (`O-22`).
- Aucun jeu n'a été testé avec des personnes (`T-541`).
- Les écrans d'allaitement, la liste des ingrédients, le lexique et la bulle de l'échelle n'ont pas été rendus avec ces jeux : à contrôler avec le script d'application.

### Après le choix
Script d'application pour la session principale ; les définitions du lexique et les phrases qui citent un libellé à relire ; relecture par la toxicologue et la juriste ; retour sur `D-103` à tracer.

## 2. Couleurs : trois jeux (PROPOSITIONS)

La porteuse a demandé les couleurs avant les libellés (01/01) : « le vert est trop fluo / menthe pas joli ca ne ressemble pas à un vert = rien à signaler / jaune trop fade, ocre pas joli / orange , rouge ca va ». L'orange `#FF7A1A` et le rouge `#C4002F` ne bougent donc pas.

| | Actuel | Jeu 1 | Jeu 2 (conseillé, avec une exception) | Jeu 3 |
| --- | --- | --- | --- | --- |
| Vert | `#96F7C5` | `#BDF0A8` | `#7ED67A` | `#4DBD63` |
| Jaune | `#FFCC00` | `#FFD60A` | `#FFDD00` | `#FFDD00` |
| Contraste du texte, vert et jaune | 13,6 · 11,5 | 13,4 · 12,3 | 9,8 · 12,9 | 7,3 · 12,9 |
| Chaque niveau plus foncé que le précédent (`VERROU-4`) | oui | oui, de très peu en deutéranopie | **non** : le vert est plus foncé que le jaune | **non** : de même, et plus foncé que l'orange en deutéranopie |
| Plus petit écart entre deux niveaux, deutéranopie (ΔE 2000) | 11,6 (jaune, orange) | 13,1 (jaune, orange) | 12,1 (vert, orange) | 11,8 (vert, orange) |
| Écart du vert avec la pistache de la marque (ΔE 2000) | 20,4 | 13,9 | 10,6 | 12,5 |

Captures : `couleurs-jeux.png` (les verdicts), `couleurs-volet.png` (le volet du « i », lot 35, où les quatre couleurs se voient ensemble). Scripts : `couleurs.mjs`, `mesurer-jeux.py`.

- **Le dilemme** : un jaune vif est très clair. Avec la règle de `VERROU-4`, le vert doit l'être encore plus, donc pâle. Un vert franc demande une exception à ce verrou de publication, que seule la porteuse peut décider.
- **Limites** : les daltonismes sont simulés par calcul (Machado et al., 2009), pas testés avec des personnes. Le niveau reste écrit sur chaque carte. Seuls quatre verdicts grossesse ont été rendus, pas les listes d'ingrédients ni l'allaitement.
- Revient sur `D-107` et sur le choix du 28/12 : à tracer.

### Deuxième série : les teintes relevées par la porteuse

Elle a relevé trois verts et trois jaunes, et demandé « montre un exemple de chaque ». Associés par colonne ; les mélanges restent possibles.

| | Jeu A | Jeu B | Jeu C |
| --- | --- | --- | --- |
| Vert · jaune | `#5CC46A` · `#FFDD00` | `#3DB85A` · `#FFE100` | `#34A853` · `#FFE53B` |
| Contraste du texte, vert | 7,9 | 6,8 | 5,7 |
| `VERROU-4` | non | non | non, et le vert est plus foncé que l'orange même en vision courante |
| Écart vert-orange, deutéranopie · protanopie (ΔE 2000) | 11,5 · 13,3 | 11,7 · 9,7 | 14,9 · 7,3 |

Repère : aujourd'hui, le plus petit écart entre deux niveaux est de 11,6. Captures : `couleurs-jeux-2.png`, `couleurs-volet-2.png` (`couleurs.mjs <dossier> 2`).

### Choix des teintes, et script prêt

La porteuse a désigné le jeu B (« #3DB85A, façon feu vert / #FFE100, presque le même »), après les mesures d'accessibilité, puis demandé à voir d'abord (« montre d'abord »). **Son accord sur les captures est attendu : script non transmis.**

- `couleurs-verdict.py` (alors réglé sur `#3DB85A`) : essai sur une copie, 76 planches, 0 refus, 76 rendues sans erreur ; un second passage est refusé. Treize regardées une par une ou en planche de contact, les autres non.
- Capture : `couleurs-jeu-b-ecrans.png`.
- Le script ne change ni `design/tokens.json` ni le registre : à reprendre avec l'accord de la porteuse.

### Puis le vert `#5CC46A`

Après ces captures, la porteuse a désigné un autre vert : « #5CC46A, franc et doux / lui ». Le jaune `#FFE100`, son dernier choix, est gardé : elle ne l'a pas redit, à confirmer.

- Mesures : texte 7,9 sur le vert, 13,3 sur le jaune ; le vert reste plus foncé que le jaune (`VERROU-4` non respecté) ; plus petit écart 11,5 (vert et orange, deutéranopie simulée), contre 9,7 avec `#3DB85A` et 11,6 aujourd'hui (jaune et orange).
- `couleurs-verdict.py`, réglé sur ces deux teintes : 76 planches, 0 refus, 76 rendues sans erreur sur une copie. Huit regardées : `couleurs-retenues-ecrans.png`.
- **Accord pour appliquer attendu : script non transmis.**

### L'orange, à peine plus clair

« on change le orange on n'éclarcit très très legerment ». Trois nuances montrées, avec `#5CC46A` et `#FFE100` : `couleurs-orange.png`, mesures par `mesurer-orange.py`. Choix attendu ; conseil : la nuance 1.

| | Actuel `#FF7A1A` | 1 `#FF8126` | 2 `#FF8832` | 3 `#FF903F` |
| --- | --- | --- | --- | --- |
| Texte | 6,7 | 7,0 | 7,3 | 7,7 |
| Plus petit écart vert-orange, daltonismes simulés (ΔE 2000) | 11,5 | 11,0 | 9,8 | 7,7 |

Plus l'orange est clair, plus il se rapproche du vert en daltonisme. Après le choix : régler l'orange et sa teinte pâle dans `couleurs-verdict.py`.

### Couleurs retenues

« Appliquer la nuance 1 » (porteuse, 01/01), en réponse à la question qui nommait les quatre couleurs et disait que l'accord valait pour l'exception à la règle.

| Niveau | Couleur | Teinte pâle de la jauge | Texte |
| --- | --- | --- | --- |
| 1 | `#5CC46A` | `#C6EACB` | `#1A1A1A`, 7,9:1 |
| 2 | `#FFE100` | `#FFF4A6` | `#1A1A1A`, 13,3:1 |
| 3 | `#FF8126` | `#FFD3B3` | `#1A1A1A`, 7,0:1 |
| 4 | `#C4002F` (inchangé) | `#EAA6B6` | blanc, 6,2:1 |

- **Script** : `couleurs-verdict.py`. 76 planches, 0 refus, 76 rendues sans erreur sur une copie. Capture : `couleurs-finales.png`.
- **Exception à `VERROU-4`** : le vert est plus foncé que le jaune ; en deutéranopie simulée, il est aussi un peu plus foncé que l'orange (0,41 contre 0,43). Plus petit écart : 11,0, entre le vert et l'orange, contre 11,6 entre le jaune et l'orange auparavant. Calcul, pas un test avec des personnes : à tester avant la sortie.
- **À tracer, avec l'accord de la porteuse** : `D-107`, `VERROU-4`, `design/tokens.json`. Non modifiés.
- Les planches « Ecrans caducs » gardent les anciennes couleurs.

## 3. Libellés retenus : le jeu 2

« jeu 2 » (porteuse, 01/01). Textes toujours en PROPOSITION, à relire par la toxicologue et la juriste.

1 · Composition à signal faible — 2 · Composition à signal modéré — 3 · Composition à signal élevé — 4 · Composition à signal critique.

- **Script** : `libelles-verdict.py`. 76 planches, 0 refus, 76 rendues sans erreur sur une copie. Capture : `libelles-finaux.png`.
- **Contrôle** (`controle-libelles.mjs`) : une ligne à 390 px (volet du « i » ouvert) et à 360 px sur 74 planches ; deux lignes à 200 % sur les 56 planches qui ont ce réglage ; aucun débordement.
- **Changé aussi** : la phrase de la bulle de l'échelle, « de « signal faible » à « signal critique » » (PROPOSITION).
- **Laissé** : « Aucun signal identifié », l'état d'un ingrédient ; les définitions du lexique.
- **Limites à faire relire** : au niveau 1, quand aucun ingrédient n'est signalé, le libellé annonce un signal « faible » et la phrase dit « sans effet nocif connu » ; au niveau 3, « élevé » côtoie « signalé par précaution » ; aucun test avec des personnes (`T-541`).
- **À tracer, avec l'accord de la porteuse** : `D-103`, `O-22` (la question à la juriste portait sur « incompatible »). Non modifiés.

### Le niveau 1, chemin par chemin (02/01, vérification de la séance des textes)

Source : `propositions/2026-12-28-seance-textes/niveau-1-chemins.md`, branche `claude/seance-textes`. Elle porte sur l'ancien libellé. Avec « Composition à signal faible », d'après cette même lecture :
- dès qu'un ingrédient est signalé (G1a', G1b, A1a', A1b, parfois A1c), le libellé ne contredit plus la situation ;
- quand toutes les notes sont à 0 (G1a, A1a), c'est l'inverse : le libellé annonce un signal que la phrase « sans effet nocif connu » dément ;
- inchangé par le libellé : sur G1a' et A1a' (ex. crème visage parfumée), la phrase affichée par défaut, « sans effet nocif connu », n'est pas vraie. Il manque une phrase : du ressort de la séance des textes et de la toxicologue.

Limites : lecture d'après CT-1.1 v2, moteur non recalculé, chemins provisoires.
