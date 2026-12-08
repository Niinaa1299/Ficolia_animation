# Le formulaire des commentaires : questions et réglages (étape 6)

Ficolia · version de test · 08/12. **Tally**, choisi par toi le 08/12 (décision 311 : « tally »), à la place de Google Forms. Tous les textes ci-dessous sont des **propositions** : à reprendre, couper ou réécrire. Le formulaire se crée dans ton compte Tally (tally.so) ; Claude ne peut pas le créer.

Le bouton « Commenter cet écran », sous chaque écran de la version de test, ouvrira ce formulaire dans un nouvel onglet. Le nom de l'écran y arrive tout seul, dans un champ caché : le testeur ne le voit pas et ne peut pas le changer.

**À savoir avant de commencer** : les pages de Tally n'ont pas pu être ouvertes depuis la session de Claude (le réseau de la session ne les atteint pas). Les étapes ci-dessous décrivent Tally tel que je le connais, sans l'avoir vérifié sur le site. Si un nom de menu diffère, fie-toi à l'écran ; l'essai sur ton téléphone (étape 9) dira si tout marche.

## 1. Titre et description

- **Titre** : Ficolia · vos commentaires sur la version de test
- **Description** : Merci de tester Ficolia. Ce formulaire recueille vos remarques sur l'écran que vous venez de quitter. Ne donnez aucune information sur votre santé ni sur celle d'un proche. Vos réponses sont enregistrées par Tally.

## 2. Les blocs, dans l'ordre

Dans l'éditeur de Tally, on ajoute un bloc en tapant « / » puis son type.

| # | Bloc | Type | Obligatoire | Texte d'aide |
| --- | --- | --- | --- | --- |
| 1 | `ecran` | Champ caché (« Hidden fields ») | — | Aucun : le testeur ne le voit pas. Nom à écrire **exactement** `ecran`, en minuscules, sans accent : Tally distingue les majuscules. |
| 2 | Votre code de testeur | Réponse courte (« Short answer ») | oui | Le code donné au début de la séance, par exemple T1. |
| 3 | Votre commentaire | Réponse longue (« Long answer ») | oui | — |
| 4 | De quoi s'agit-il ? | Cases à cocher (« Checkboxes ») : « Je ne comprends pas un texte » ; « Un mot me gêne » ; « Je ne trouve pas ce que je cherche » ; « Quelque chose ne marche pas » ; « Autre » | non | Plusieurs réponses possibles. |

Pourquoi un code plutôt qu'un prénom : il suffit pour relier un commentaire à une séance, et il ne dit rien de la personne (aucune donnée nominative chez Tally).

## 3. Les réglages à vérifier

- **Aucune question sur l'adresse e-mail** ni sur l'identité : le formulaire n'en pose pas.
- **Rien qui limite le nombre de réponses** : un testeur commente plusieurs écrans. Si un réglage « une seule réponse par personne » existe, le laisser désactivé.
- **Le bouton d'envoi** : s'il s'affiche en anglais (« Submit »), clique dessus dans l'éditeur et écris « Envoyer ».
- **La page de remerciement** : « Merci ! Fermez cet onglet pour revenir à Ficolia. » (bloc « Thank you page », ou le message de fin dans les réglages).
- **Publier** (« Publish ») : le formulaire n'est joignable qu'une fois publié.

## 4. Le lien, à m'envoyer

1. Une fois le formulaire publié, **Share** › **copier le lien** (il commence par `https://tally.so/r/`).
2. Envoie-le-moi tel quel.

J'y ajoute `?ecran=ECRAN` (par exemple `https://tally.so/r/abc123?ecran=ECRAN`). La version de test remplace `ECRAN` par le nom de chaque écran. Je reconstruis, je vérifie et je pousse (étape 7).

Pour l'essayer toi-même avant : ouvre ton lien suivi de `?ecran=essai`, envoie une réponse, puis regarde dans les réponses de Tally que la colonne `ecran` porte bien « essai ».

**Reçu le 08/12** : `https://tally.so/r/4a8E9o`. Relié le même soir : sur chaque écran de la version de test, « Commenter cet écran » ouvre, dans un nouvel onglet, `https://tally.so/r/4a8E9o?ecran=` suivi du nom de l'écran (par exemple « E1-Scan · Scanner »), vérifié dans un navigateur sur cinq écrans. **Reste à toi** : l'essai `?ecran=essai`. Lui seul prouve que le champ caché de ton formulaire s'appelle bien `ecran` (sans accent, en minuscules) ; s'il porte un autre nom, Tally ignore le nom de l'écran sans rien signaler. Je n'ai pas pu ouvrir le formulaire : le réseau de la session n'atteint pas Tally.

**Lu le 08/12, plus tard** (la session atteint désormais `tally.so` ; lecture seule, rien n'a été envoyé au formulaire) :
- **Le champ caché s'appelle bien `ecran`** : le nom de l'écran arrivera dans les réponses.
- **Conformes** : le titre ; « Votre commentaire » (obligatoire) ; « De quoi s'agit-il ? » et ses cinq cases (facultatives, « Plusieurs réponses possibles. ») ; le bouton « Envoyer » ; la page de remerciement ; aucune question sur l'adresse e-mail ni sur l'identité ; aucune limite du nombre de réponses ; formulaire ouvert, sans mot de passe.
- **Différent, sans conséquence** : la réponse courte s'intitule « Votre identifiant » (prévu : « Votre code de testeur ») ; son texte d'aide, obligatoire, est celui prévu. Un bloc de texte vide précède la page de remerciement.
- **Manque** : la description ne garde que « Ce formulaire recueille vos remarques sur l'écran que vous venez de quitter. » Les trois autres phrases prévues au §1 n'y sont pas : « Merci de tester Ficolia. », « Ne donnez aucune information sur votre santé ni sur celle d'un proche. », « Vos réponses sont enregistrées par Tally. » La consigne sur la santé n'est donc, pour l'instant, que sur la page d'accueil du test, pas dans le formulaire ; la phrase du §5 qui dit le contraire vaudra une fois la description complétée. **À toi** : les ajouter dans l'éditeur de Tally, puis republier.

## 5. Limites

- **Non vérifié par Claude** (pages de Tally inaccessibles depuis la session) : où Tally héberge les réponses, ses sous-traitants, les cookies posés chez le testeur, les limites de l'offre gratuite. À lire dans la politique de confidentialité de Tally avant le test, ou à demander à la juriste si c'est utile.
- **Ce qui ne change pas avec Tally** : les commentaires passent par un service tiers. La page d'accueil du test le dit (« un formulaire, hébergé par Tally ») et la description du formulaire aussi.
- **Le nom d'écran** est celui du canevas (par exemple « E1-Verdict · Verdict grossesse ») : il sert à l'analyse, le testeur ne le voit pas.
- **Un formulaire ouvert sans passer par la version de test** (lien copié, par exemple) arrive sans nom d'écran : la colonne `ecran` reste vide.
