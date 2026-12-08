#!/usr/bin/env python3
"""Construit la version de test du prototype de Ficolia (décision 245 ; tâche PR-2.7 du planning, 2.8 de prototype/A-FAIRE.md).

Usage : python3 -I outils/construire-version-test.py [dossier-de-sortie]      (par défaut : docs/)
Puis : node outils/verifier-version-test.mjs [dossier-de-sortie]               (vérification, à chaque construction)

Ce que fait le script, à partir des sources qui font foi (prototype/sources/project/), sans les modifier :
- copie les planches de l'application dans <sortie>/app/, avec leurs ressources (assets/) et le moteur
  (outils/runtime/ : React et support.js) ; laisse de côté les fondations (E0-*), les traces « CADUC » et les
  variantes comparées hors parcours (rubriques d'outils/plan-du-prototype.py), sauf si un lien y mène ;
- règle chaque planche pour le test : « Statuts des textes » éteint ; animations lues une fois (celles qui sont
  en image fixe le restent) ; ouverture lue une seule fois ; mouvement selon le téléphone (notes du 02/11) ;
- ajoute à chaque écran une barre d'outils du test, sous l'écran : « Parcours du test » et « Commenter cet
  écran » (formulaire Google prérempli avec le nom de l'écran) ;
- adapte l'écran au téléphone : la planche prend la largeur de l'écran et, si son cadre le permet, la hauteur
  disponible (son contenu défile comme dans l'application) ; sinon (HAUTEUR_FIXE), elle est réduite pour tenir ;
- écrit <sortie>/index.html : la page d'accueil du test, avec le bouton d'ouverture et les parcours ;
- demande aux moteurs de recherche de ne pas indexer les pages (sans garantie).

Le canevas n'est pas touché. Relancer le script, puis la vérification, après chaque changement de planche.

Limites : chaque écran garde son propre état (comme sur le canevas) ; un vrai scan est impossible ; les polices
viennent de Google Fonts ; les textes de la page d'accueil et de la barre sont des propositions ; la mise à
l'échelle emploie la propriété CSS « zoom » (Safari, Chrome ; Firefox depuis 2024).
"""
import datetime
import glob
import html
import importlib.util
import json
import os
import re
import shutil
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES = os.path.join(RACINE, 'prototype', 'sources', 'project')
RUNTIME = os.path.join(RACINE, 'outils', 'runtime')
MOTEUR = ['react.production.min.js', 'react-dom.production.min.js', 'support.js']
TEMOIN = '.version-de-test'  # le script n'efface qu'un dossier qu'il a lui-même écrit

# Le lien prérempli du formulaire Google des commentaires (Google Forms › « Obtenir le lien prérempli »),
# où {ecran} prend la place de la réponse préremplie de la question « Écran ». None tant qu'il n'existe pas.
FORMULAIRE = None

# L'écran d'ouverture de l'application, et les parcours du menu (provisoires : proposition du 02/11,
# propositions/2026-11-02-version-de-test/proposition.md ; la porteuse choisit).
DEPART = 'E1-Ouverture-Arbre'
PARCOURS = [
    ("Le premier lancement : ouverture, accueil, conditions, demande de caméra", 'E1-Ouverture-Arbre'),
    ("Scanner un produit évalué, le lait corps : produit, verdict, ingrédients", 'E1-Scan'),
    ("La ligne allaitement du même produit", 'E1-Produit'),
    ("Un soin des mamelons", 'EA-Produit-Baume'),
    ("Un gel douche", 'E1-Produit-Gel'),
    ("Rechercher un produit par son nom", 'E2-Recherche'),
    ("Un produit inconnu", 'E3-SansVerdict-Inconnu'),
    ("Sans connexion : un verdict à actualiser", 'E3-Produit-ActualiserHorsLigne'),
    ("Un produit réévalué, depuis l'historique", 'E5-Historique-Reevalue'),
    ("Signaler une erreur", 'E4-Signalement'),
]

# Réglages mis en mode test : clé -> (valeur par défaut à remplacer, ou None pour toute valeur ; valeur de test).
REGLAGES = {
    'statuts': (None, False),
    'animation': ('En boucle', 'Lue une fois'),
    'lecture': (None, "Une seule fois, comme dans l'application"),
    'mouvement': ('Normal', 'Selon le téléphone'),
}

RUBRIQUES_EXCLUES = ('Variantes comparées · hors parcours', 'Traces datées · « CADUC »', 'Fondations et traçabilité')

# Le cadre d'une planche de téléphone, tel que les sources l'écrivent ; sa hauteur devient variable.
CADRE = '<div style="position: relative; width: 390px; height: 844px;'
CADRE_VARIABLE = '<div style="position: relative; width: 390px; height: var(--vt-h, 844px);'

# Planches dont le cadre garde ses 844 px (réduites pour tenir à l'écran) : celles où la vérification
# (outils/verifier-version-test.mjs) trouve un élément qui ne s'atteint plus quand la hauteur diminue.
HAUTEUR_FIXE = set()

LIGNE_MOTEUR = '<script src="./support.js"></script>'


def rubriques():
    sys.dont_write_bytecode = True  # ne laisse pas de outils/__pycache__ derrière soi
    spec =importlib.util.spec_from_file_location('plan_du_prototype', os.path.join(RACINE, 'outils', 'plan-du-prototype.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.RUBRIQUES


def encoder(valeur):
    """Écrit une valeur JSON comme les sources l'écrivent dans data-props="…" (guillemets en &quot;)."""
    return json.dumps(valeur, ensure_ascii=False).replace('&', '&amp;').replace('"', '&quot;')


def regler(texte, nom, compte):
    """Change, dans data-props, la valeur par défaut des réglages de REGLAGES ; le reste de l'attribut ne bouge pas."""
    attrs = re.findall(r'data-props="([^"]*)"', texte)
    if len(attrs) != 1:
        return texte
    attr = attrs[0]
    nouveau = attr
    for cle, (avant, apres) in REGLAGES.items():
        m = re.search(re.escape('&quot;' + cle + '&quot;:') + r'(\{[^{}]*\})', nouveau)
        if not m:
            continue
        objet = json.loads(html.unescape(m.group(1)))
        actuel = objet.get('default')
        if (avant is not None and actuel != avant) or actuel == apres:
            continue
        if objet.get('options') is not None and apres not in objet['options']:
            sys.exit(f'{nom} : « {apres} » ne fait pas partie des choix du réglage {cle}')
        objet['default'] = apres
        nouveau = nouveau[:m.start(1)] + encoder(objet) + nouveau[m.end(1):]
        compte[cle] = compte.get(cle, 0) + 1
    # contrôle : l'attribut se relit, et chaque réglage changé porte la valeur voulue
    relu = json.loads(html.unescape(nouveau))
    for cle, (avant, apres) in REGLAGES.items():
        if cle in relu and (avant is None or json.loads(html.unescape(attr))[cle].get('default') == avant):
            assert relu[cle].get('default') == apres, (nom, cle)
    return texte.replace('data-props="' + attr + '"', 'data-props="' + nouveau + '"', 1)


def ecrire(chemin, contenu):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, 'w', encoding='utf-8') as f:
        f.write(contenu)


VT_CSS = """/* Version de test (outils/construire-version-test.py) : mise à l'écran et barre d'outils, hors de l'application. */
html { background: #EDE7E0; }
body { margin: 0 auto !important; width: 390px; background: #FFFFFF; }
#vt-barre { position: fixed; left: 0; right: 0; bottom: 0; height: 52px; box-sizing: border-box; padding: 4px 8px;
  padding-bottom: max(4px, env(safe-area-inset-bottom)); display: flex; gap: 8px; align-items: center; justify-content: center;
  background: #321C31; font-family: 'Atkinson Hyperlegible Next', system-ui, -apple-system, sans-serif; z-index: 2147483647; }
#vt-barre a { color: #FFFFFF; font-size: 15px; font-weight: 700; line-height: 1.2; text-decoration: none; min-height: 44px;
  box-sizing: border-box; display: inline-flex; align-items: center; padding: 0 14px; border-radius: 999px; border: 1.5px solid #FFFFFF; }
#vt-barre a:focus-visible { outline: 3px solid #9EBE59; outline-offset: 2px; }
"""

VT_JS = """// Version de test (outils/construire-version-test.py) : mise à l'écran et barre d'outils, hors de l'application.
(function () {
  'use strict';
  var FORMULAIRE = __FORMULAIRE__;
  var L = 390, H = 844, BARRE = 52, HMIN = 560;
  var fixe = !!document.querySelector('meta[name="vt-hauteur-fixe"]');
  function ecran() {
    var m = document.querySelector('meta[name="vt-ecran"]');
    return m ? m.getAttribute('content') : document.title;
  }
  // Grand écran (ordinateur, tablette) ou planche à hauteur fixe : la planche entière, réduite ou agrandie pour tenir.
  // Téléphone : la planche prend la largeur de l'écran et la hauteur disponible ; son contenu défile.
  function ajuster() {
    var vw = window.innerWidth, vh = window.innerHeight - BARRE;
    var entiere = Math.min(vw / L, vh / H);
    var z, h;
    if (fixe || entiere >= 0.9) { z = entiere; h = H; }
    else { z = vw / L; h = Math.max(HMIN, Math.min(H, vh / z)); }
    if (!(z > 0)) { z = 1; h = H; }
    document.documentElement.style.setProperty('--vt-h', h + 'px');
    document.body.style.zoom = String(z);
  }
  function barre() {
    if (document.getElementById('vt-barre')) return;
    var b = document.createElement('nav');
    b.id = 'vt-barre';
    b.setAttribute('aria-label', 'Outils du test');
    var p = document.createElement('a');
    p.href = '../index.html#parcours';
    p.textContent = 'Parcours du test';
    var c = document.createElement('a');
    c.textContent = 'Commenter cet écran';
    if (FORMULAIRE) {
      c.href = FORMULAIRE.replace('{ecran}', encodeURIComponent(ecran()));
      c.target = '_blank';
      c.rel = 'noopener';
    } else {
      c.href = '#';
      c.addEventListener('click', function (e) {
        e.preventDefault();
        window.alert("Le formulaire de commentaires n'est pas encore relié à cette version.");
      });
    }
    b.appendChild(p);
    b.appendChild(c);
    document.documentElement.appendChild(b);
  }
  function demarrer() { ajuster(); barre(); }
  window.addEventListener('resize', ajuster);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', demarrer); else demarrer();
  window.setInterval(function () { if (!document.getElementById('vt-barre')) barre(); }, 1000);
})();
"""

ACCUEIL = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Ficolia · version de test</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;700&display=swap" rel="stylesheet">
<style>
body { margin: 0; background: #FFFFFF; color: #321C31; font-family: 'Atkinson Hyperlegible Next', system-ui, -apple-system, sans-serif; }
main { max-width: 34rem; margin: 0 auto; padding: 2rem 1.25rem 3rem; }
h1 { font-size: 1.75rem; line-height: 1.2; margin: 0 0 1rem; }
h2 { font-size: 1.25rem; margin: 2.25rem 0 .75rem; }
p { font-size: 1.0625rem; line-height: 1.5; margin: 0 0 .9rem; }
.ouvrir { display: inline-flex; align-items: center; min-height: 48px; padding: 0 1.5rem; border-radius: 999px; background: #4C2944;
  color: #FFFFFF; font-weight: 700; font-size: 1.0625rem; text-decoration: none; margin: .5rem 0 0; }
ol { padding-left: 1.4rem; margin: 0; }
li { margin: 0 0 .4rem; font-size: 1.0625rem; line-height: 1.4; }
li a { color: #4C2944; font-weight: 700; display: inline-block; min-height: 44px; padding: .6rem 0; box-sizing: border-box; }
a:focus-visible { outline: 3px solid #9EBE59; outline-offset: 2px; }
.note { color: #6E5A6B; font-size: .95rem; }
</style>
</head>
<body>
<main>
<h1>Ficolia · version de test</h1>
<p>Ce lien ouvre le prototype de Ficolia, une application en cours de conception. Ce n'est pas l'application elle-même : certains textes ne sont pas encore écrits, et certains boutons simulent une situation. Les uns et les autres apparaissent entre crochets [ ].</p>
<p>Sous chaque écran, « Commenter cet écran » ouvre un formulaire Google. Merci de ne donner, dans vos commentaires, aucune information sur votre santé.</p>
<a class="ouvrir" href="app/__DEPART__.dc.html">Ouvrir l'application</a>
<h2 id="parcours">Parcours</h2>
<ol>
__PARCOURS__
</ol>
<p class="note">Version construite le __DATE__ à partir du prototype.</p>
</main>
</body>
</html>
"""


def main():
    sortie = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(RACINE, 'docs'))
    if os.path.exists(sortie):
        if not os.path.exists(os.path.join(sortie, TEMOIN)):
            sys.exit(f"{sortie} existe et n'a pas été écrit par ce script ({TEMOIN} absent) : rien n'est effacé.")
        shutil.rmtree(sortie)
    app = os.path.join(sortie, 'app')
    os.makedirs(app)

    canevas = json.load(open(os.path.join(SOURCES, 'canvas.json'), encoding='utf-8'))
    titres = {k[:-len('.dc.html')]: (v.get('title') or '') for k, v in canevas['boards'].items()}
    toutes = sorted(os.path.basename(p)[:-len('.dc.html')] for p in glob.glob(os.path.join(SOURCES, '*.dc.html')))
    exclues = set()
    for titre, _, liste in rubriques():
        if titre in RUBRIQUES_EXCLUES:
            exclues.update(liste.split())
    exclues.update(n for n in toutes if n.startswith('E0-'))

    # Les planches gardées, plus toute planche exclue vers laquelle un lien mène (pour ne casser aucun lien).
    textes = {n: open(os.path.join(SOURCES, n + '.dc.html'), encoding='utf-8').read() for n in toutes}
    gardees = {n for n in toutes if n not in exclues}
    reprises = set()
    a_voir = sorted(gardees)
    while a_voir:
        n = a_voir.pop()
        for cible in set(re.findall(r'([A-Za-z0-9_-]+)\.dc\.html', textes[n])):
            if cible in textes and cible not in gardees and cible not in reprises:
                reprises.add(cible)
                a_voir.append(cible)
    gardees = sorted(gardees | reprises)
    for _, planche in PARCOURS + [('départ', DEPART)]:
        if planche not in gardees:
            sys.exit(f'parcours vers une planche absente ou exclue : {planche}')
    for n in HAUTEUR_FIXE:
        if n not in textes:
            sys.exit(f'HAUTEUR_FIXE : planche inconnue {n}')

    compte, variables, fixes = {}, [], []
    for n in gardees:
        t = textes[n]
        if t.count(LIGNE_MOTEUR) != 1:
            sys.exit(f'{n} : ligne du moteur absente ou multiple')
        ecran = n + (' · ' + titres[n] if titres.get(n) else '')
        variable = n not in HAUTEUR_FIXE and t.count(CADRE) >= 1
        if variable:
            t = t.replace(CADRE, CADRE_VARIABLE, 1)
            variables.append(n)
        else:
            fixes.append(n)
        tete = ('<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
                '<meta name="robots" content="noindex, nofollow">\n'
                f'<meta name="vt-ecran" content="{html.escape(ecran, quote=True)}">\n'
                + ('' if variable else '<meta name="vt-hauteur-fixe" content="1">\n')
                + ''.join(f'<script src="./{f}"></script>\n' for f in MOTEUR)
                + '<link rel="stylesheet" href="./vt.css">\n<script src="./vt.js" defer></script>')
        t = t.replace(LIGNE_MOTEUR, tete)
        t = regler(t, n, compte)
        ecrire(os.path.join(app, n + '.dc.html'), t)

    for f in MOTEUR:
        shutil.copy2(os.path.join(RUNTIME, f), os.path.join(app, f))
    shutil.copytree(os.path.join(SOURCES, 'assets'), os.path.join(app, 'assets'))
    ecrire(os.path.join(app, 'vt.css'), VT_CSS)
    ecrire(os.path.join(app, 'vt.js'), VT_JS.replace('__FORMULAIRE__', json.dumps(FORMULAIRE, ensure_ascii=False)))

    lignes = '\n'.join(f'<li><a href="app/{p}.dc.html">{html.escape(t)}</a></li>' for t, p in PARCOURS)
    ecrire(os.path.join(sortie, 'index.html'), ACCUEIL.replace('__DEPART__', DEPART).replace('__PARCOURS__', lignes)
           .replace('__DATE__', datetime.date.today().strftime('%d/%m/%Y')))
    ecrire(os.path.join(sortie, '.nojekyll'), '')
    ecrire(os.path.join(sortie, TEMOIN), "Écrit par outils/construire-version-test.py : ce dossier est effacé et réécrit à chaque construction.\n")
    ecrire(os.path.join(sortie, 'planches.json'), json.dumps({'gardees': gardees, 'reprises': sorted(reprises),
           'hauteur_variable': variables, 'hauteur_fixe': fixes, 'parcours': PARCOURS, 'depart': DEPART}, ensure_ascii=False, indent=1))

    print(f'{sortie} : {len(gardees)} planches copiées sur {len(toutes)} ; laissées de côté : {len(toutes) - len(gardees)} ; '
          f'reprises parce qu\'un lien y mène : {sorted(reprises) or "aucune"}')
    print(f'hauteur variable : {len(variables)} ; hauteur fixe : {len(fixes)} {fixes}')
    print('réglages mis en mode test : ' + ', '.join(f'{k} sur {v} planches' for k, v in sorted(compte.items())))
    print(f'formulaire : {"relié" if FORMULAIRE else "pas encore relié"} ; parcours : {len(PARCOURS)}')


if __name__ == '__main__':
    main()
