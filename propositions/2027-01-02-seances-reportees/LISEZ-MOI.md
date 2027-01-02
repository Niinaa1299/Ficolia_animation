# Les deux séances reportées : textes, design et animations

**Décidé le 02/01/2027** (porteuse, session principale) : « les textes auront leur seance dédiée prévu en février ou en mars / tout comme le design des animations ». Aucune date n'est fixée. D'ici là, les écrans restent comme ils sont.

Ce fichier dit par où reprendre, pour ne rien rechercher ce jour-là.

## 1. La séance des textes

**À lire d'abord** : branche `claude/seance-textes`, dossier `propositions/2026-12-28-seance-textes/` (`textes-choisis.md` : ce qui est choisi, et les formules écartées à ne pas reproposer ; `niveau-1-chemins.md`). Elle n'est pas fusionnée.

### À traiter en premier

**Au niveau 1, il manque une phrase juste.** Un produit qui ne se rince pas et dont un ingrédient est noté 1 (par exemple une crème visage parfumée) arrive au niveau 1. Aucune phrase n'est prévue pour lui ; celle qui s'afficherait par défaut dit « Les ingrédients de ce produit sont sans effet nocif connu », ce qui est faux dans ce cas.
- Le cas est fréquent : le parfum figure dans 20 des 35 produits vérifiés (`D-298`).
- Pour le parfum seul, une phrase est adoptée (décision 308, 08/12), mais posée sur aucune planche, et elle emploie « exposition », qu'une testeuse n'a pas compris.
- Même manque pour l'allaitement.
- Le prototype ne montre pas ce cas. **Il doit être réglé avant que l'application calcule de vrais verdicts.**

### Les autres textes

| Texte | Où | État |
| --- | --- | --- |
| L'accroche de l'ouverture | `E1-Ouverture-Arbre` | avec le choix du nom (`PR-6`, prévu la semaine du 18/01) : elle vient donc après |
| « Qui évalue » | `E6-Methode` | il manque un fait : ce que la toxicologue relira avant la sortie. Sans parler d'intelligence artificielle (`D-83`) |
| La bulle du « i » | `E1-Aide-Info` | « Touchez « i » pour comprendre ce niveau. », alors que le volet mène à « Méthode » |
| « interdit dans les cosmétiques » | verdicts, lexique | attend les avocats |
| La raison d'une coloration | `E3-Verdict-Kit`, `E3-Allaitement-Kit` | « ce type de produit en accentue les effets », alors qu'elle se rince : toxicologue |
| L'écran d'après la mise à jour : titre, phrase, bouton | `E3-MiseAJour-Faite` | à écrire |
| Produit à la frontière du cosmétique | `E3-SansVerdict-Frontiere` | phrase de refus à écrire |
| « J'ai déjà utilisé ce produit », les deux lignes | `E6-Fiche-DejaUtilise` | à écrire, toxicologue et avocat |
| Qui finance, engagement sur les données, limites de la méthode | `E6-Methode` | à écrire |
| Conditions, confidentialité, mentions légales | `E6-CGU`, `E6-Confidentialite`, `E6-MentionsLegales` | avec l'avocat |
| Lexique : « Fonction cosmétique », « Nom courant » | `E6-Methode-Lexique` | à revoir : ces titres ne sont plus dans le panneau |
| Les fiches, et leurs schémas | `E6-BonnesPratiques-Themes`, `E6-Fiche-*` | à décider ensemble ; relecture par la sage-femme et la toxicologue |

Tout texte marqué « Proposition » ou « Texte provisoire » reste ouvert.

## 2. La séance design et animations

La session « Ficolia · design et animations » n'a rien construit : ses idées n'existaient que dans sa conversation. Elles sont reprises ici. Détail des remarques 5, 7, 28 et 33 : `propositions/2027-01-01-relecture/remarques.md`, branche `claude/relecture-prototype`, non fusionnée.

**Le cadre, dans ses mots** : « toutes les icones / animations repasseront par une hase de design plus fine » (porteuse, 01/01). Ce qui est en ligne pour les points b, c et d est donc une ébauche.

### a. « Ficolia installe son catalogue » (`E2-Recherche-SansCatalogue`, `E3-SansVerdict-Catalogue*`)

Demande : « ajouter une animation afin de faire patienter l'user : animation en nuances de gris ou en couleur » (01/01).
- **Idée 1, la couleur** : la figue beige se colore au fil de l'installation. On voit où on en est.
- **Idée 2, les cent pas** : la figue va et vient. Plus drôle, mais ne dit pas si ça avance.
- **Conseil de Claude : les réunir.** Elle fait les cent pas une fois (4 secondes), revient au centre, puis prend ses couleurs : le contour, les nervures, les graines. Sans connexion ou sans place, elle reste beige et immobile.
- **À savoir** : ce serait un septième état du récit, au-delà des six du brief (§2) ; elle ne doit ni grossir ni changer de forme (§4) ; l'application doit connaître le vrai avancement, sinon on ne fait pas semblant.
- **Son retour** : « j'aime bien les deux à traiter en session dédiée de design animation » (01/01). Reste à choisir : les deux réunies, ou une seule.

### b. L'historique vide (`E5-Historique-Vide`)

La disposition est choisie (« je préfère b mais l'icone fait cheap », 01/01), sans message en bas. Reste à redessiner les trois cartes, à partir d'idées montrées d'abord.

### c. La recherche sans résultat (`E2-Recherche-Aucun`)

Des produits dessinés et une place vide, animés une fois (2,8 s). En ligne depuis le 01/01 ; remarque close sans accord mot pour mot.

### d. La caméra refusée (`E4-Photo-CameraRefusee`), et toutes les icônes

Le dessin est à reprendre avec le reste.

### e. Le récit de la figue (`PASSATION.md`, §3)

- l'écran de chargement court des lancements suivants : forme et durée à proposer (une seconde au plus, d'après Android) ;
- la chair de la figue jusqu'à la queue : à étendre aux autres écrans, ou non.

## 3. Ce qui n'attend pas ces séances

L'inscription de la note de `PR-3.9` au registre ; la note des avocats ; le retour de la toxicologue ; le choix du nom (`PR-6`).
