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
  écran » (formulaire Tally, le nom de l'écran dans un champ caché ; décision 311) ;
- adapte l'écran au téléphone : la planche prend la largeur de l'écran et, si son cadre le permet, la hauteur
  disponible (son contenu défile comme dans l'application) ; sinon (ouverture, accueil, HAUTEUR_FIXE), elle garde
  ses 844 px, à taille réelle, calée sur le bas de l'écran (le haut se retrouve en faisant défiler la page) ;
  l'ouverture part du haut, pour la révélation, et descend avec la caméra de la vidéo (SUIVI) ;
  sur un grand écran (ordinateur, tablette), la planche entière s'affiche, réduite ou agrandie pour tenir ;
- écrit <sortie>/index.html : la page d'accueil du test, avec le bouton d'ouverture et les parcours ;
- permet le plein écran sur téléphone (décision 317, 08/12) : ajoutée à l'écran d'accueil, la version de test
  s'ouvre sans les barres du navigateur (manifeste, balises Apple, icônes d'outils/sources/version-test/) ; la
  barre du test s'écarte de la barre d'accueil d'iOS ; la page d'accueil du test dit comment faire, sur téléphone ;
- demande aux moteurs de recherche de ne pas indexer les pages (sans garantie).

Le canevas n'est pas touché. Relancer le script, puis la vérification, après chaque changement de planche.

Limites : chaque écran garde son propre état (comme sur le canevas) ; un vrai scan est impossible ; les polices
viennent de Google Fonts ; les textes de la page d'accueil et de la barre sont des propositions ; la mise à
l'échelle emploie la propriété CSS « zoom » (Safari, Chrome ; Firefox depuis 2024). Le plein écran n'a pas pu
être essayé ici (ni iOS ni Android) : il s'essaie sur un téléphone.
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

# Le lien du formulaire des commentaires, où le mot ECRAN tient la place du nom de l'écran, que chaque écran remplace par
# le sien (propositions/2026-12-08-version-de-test/formulaire.md). Google Forms : le lien prérempli, la question « Écran »
# remplie avec ECRAN. Tally : le lien de partage suivi de ?ecran=ECRAN (champ caché « ecran »). None tant qu'il n'existe pas.
# Le formulaire Tally de la porteuse, reçu le 08/12 (décision 311).
FORMULAIRE = 'https://tally.so/r/4a8E9o?ecran=ECRAN'

# Plein écran sur téléphone (porteuse, 08/12, décision 317) : la version de test, ajoutée à l'écran d'accueil, s'ouvre
# sans les barres du navigateur. Le nom sous l'icône (proposition) dit que ce n'est pas l'application. Les icônes :
# outils/icones-version-test.mjs. Barre d'état d'iOS « default » : opaque, l'écran commence sous elle.
NOM_ICONE = 'Ficolia test'
ICONES = os.path.join(RACINE, 'outils', 'sources', 'version-test')
MANIFESTE = {
    'name': 'Ficolia · version de test', 'short_name': NOM_ICONE, 'lang': 'fr', 'dir': 'ltr',
    'start_url': './', 'scope': './', 'display': 'standalone',
    'background_color': '#FFFFFF', 'theme_color': '#FFFFFF',
    'icons': [{'src': 'icone-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
              {'src': 'icone-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
              {'src': 'icone-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}],
}


def tete_plein_ecran(chemin):
    """Balises du plein écran ; chemin : de la page à la racine du site (« » ou « ../ »)."""
    return ('<meta name="apple-mobile-web-app-capable" content="yes">\n'
            '<meta name="mobile-web-app-capable" content="yes">\n'
            f'<meta name="apple-mobile-web-app-title" content="{html.escape(NOM_ICONE, quote=True)}">\n'
            '<meta name="apple-mobile-web-app-status-bar-style" content="default">\n'
            f'<link rel="manifest" href="{chemin}manifest.webmanifest">\n'
            f'<link rel="apple-touch-icon" href="{chemin}icone-180.png">\n')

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
    ("Un produit réévalué : l'alerte à l'ouverture, puis l'historique", 'E5-Scan-Alerte'),
    ("Signaler une erreur", 'E4-Signalement'),
    # Plusieurs départs : une ligne, un lien par départ (décision 312, 08/12 : un lien par niveau).
    ("Les quatre niveaux de verdict, sur le même produit pour l'exemple",
     [('Niveau 1', 'E2-Verdict-N1'), ('Niveau 2', 'E2-Verdict-N2'), ('Niveau 3', 'E2-Verdict-N3'), ('Niveau 4', 'E2-Verdict-N4')]),
]


def departs(depart):
    """Les planches de départ d'un parcours : une seule (un nom), ou plusieurs ([(libellé, nom), ...])."""
    return [depart] if isinstance(depart, str) else [d for _, d in depart]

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

# Planches à hauteur fixe dont le haut compte au début : la page y part du haut, puis descend avec la caméra, calée sur
# l'horloge de la vidéo (sélecteur, début et fin de la descente, en secondes de vidéo), et se pose en bas avant le texte ;
# dès que la planche montre un autre état (sélecteur « hors » : 1/2, 2/2, 2/2 rouvert par « Retour »), elle est calée en bas.
# L'ouverture : la révélation se fait vers y = 300 sur 844 ; calée sur le bas, un iPhone en coupait le haut de la figue.
# La caméra descend dans le feuillage de 6 à 7,75 s ; le texte commence à paraître à 7,95 s (exports/ouverture/LISEZMOI.md).
SUIVI = {'E1-Ouverture-Arbre': ('video.fxo-v1', 6.0, 7.75, '.fxo-ecran.fxo-e-un, .fxo-ecran.fxo-e-deux, .fxo-ecran.fxo-e-deuxfixe')}

LIGNE_MOTEUR = '<script src="./support.js"></script>'

# Volet du « i » du verdict : aux niveaux 2 à 4, le texte propre au niveau n'est pas encore écrit (crochets, décision 314).
# La version de test masque cette seule ligne ; le canevas la garde (porteuse, 09/12, point C de CT-1.5 : « ok » au choix 2).
CROCHETS_VOLET = ["'[Texte propre au niveau %d — à rédiger avec la toxicologue]'" % k for k in (2, 3, 4)]
LIGNE_VOLET = ('<p style="margin: 0; font-size: {{fs.row}}; line-height: 1.45; text-wrap: pretty; color: {{volet.couleur}}">'
               '{{volet.niveau}}</p>')
LIGNE_VOLET_MASQUABLE = '<sc-if value="{{volet.niveau}}" hint-placeholder-val="{{ true }}">\n' + LIGNE_VOLET + '\n</sc-if>'


def masquer_crochets_volet(texte, nom, compte):
    """Vide les textes entre crochets du volet « i » (niveaux 2 à 4) et n'affiche plus la ligne quand elle est vide."""
    if LIGNE_VOLET not in texte:
        if any(c in texte for c in CROCHETS_VOLET):
            sys.exit(f'{nom} : crochets du volet « i » sans la ligne attendue')
        return texte
    if texte.count(LIGNE_VOLET) != 1 or any(texte.count(c) != 1 for c in CROCHETS_VOLET):
        sys.exit(f'{nom} : volet « i » inattendu (ligne ou crochets absents ou multiples)')
    for c in CROCHETS_VOLET:
        texte = texte.replace(c, "''")
    compte['volet « i » sans crochets'] = compte.get('volet « i » sans crochets', 0) + 1
    # Depuis la décision 329 (09/12 : la phrase du niveau 1 retirée), les sources masquent déjà la ligne vide : ne pas l'envelopper deux fois.
    if LIGNE_VOLET_MASQUABLE in texte:
        return texte
    return texte.replace(LIGNE_VOLET, LIGNE_VOLET_MASQUABLE)


# Les fiches « Toilette des seins » et « Crevasses » (CT-2.1, CT-2.2) ne sont pas validées : la séance des textes vient après
# la relecture (décisions 327 et 335). Dans la version de test seulement, leur texte devient « [Fiche en cours de rédaction] » ;
# le titre, la rubrique « Allaitement » et le rappel général restent. Le canevas garde les fiches entières
# (porteuse, 09/12 : « ok » à l'option c de la relecture, décision 336).
FICHES_EN_REDACTION = ('E6-Fiche-ToiletteSeins', 'E6-Fiche-Crevasses')
FICHE_RUBRIQUE = ('<p style="margin: 0; font-size: 13px; font-weight: 700; line-height: 1.3; letter-spacing: 0.08em; '
                  'text-transform: uppercase; color: #6E5A6B">Allaitement</p>\n')
FICHE_RAPPEL = ('<div style="display: flex; flex-direction: column; gap: 8px">\n<p style="margin: 0; font-size: 17px; '
                'line-height: 1.45; text-wrap: pretty">Pour toute question de santé, adressez-vous à un professionnel de santé.</p>')
FICHE_CROCHET = '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">[Fiche en cours de rédaction]</p>\n'


def fiche_en_redaction(texte, nom, compte):
    """Remplace le texte d'une fiche non validée, entre la rubrique et le rappel général, par un crochet."""
    if nom not in FICHES_EN_REDACTION:
        return texte
    if texte.count(FICHE_RUBRIQUE) != 1 or texte.count(FICHE_RAPPEL) != 1:
        sys.exit(f'{nom} : rubrique ou rappel de la fiche introuvable ou multiple')
    debut = texte.index(FICHE_RUBRIQUE) + len(FICHE_RUBRIQUE)
    fin = texte.index(FICHE_RAPPEL)
    if fin <= debut or 'Source' not in texte[debut:fin]:
        sys.exit(f'{nom} : texte de la fiche inattendu')
    compte['fiche en cours de rédaction'] = compte.get('fiche en cours de rédaction', 0) + 1
    return texte[:debut] + FICHE_CROCHET + texte[fin:]


def rubriques():
    sys.dont_write_bytecode = True  # ne laisse pas de outils/__pycache__ derrière soi
    spec =importlib.util.spec_from_file_location('plan_du_prototype', os.path.join(RACINE, 'outils', 'plan-du-prototype.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.RUBRIQUES


def encoder(valeur):
    """Écrit une valeur JSON comme les sources l'écrivent dans data-props="…" (guillemets en &quot;)."""
    return json.dumps(valeur, ensure_ascii=False, separators=(',', ':')).replace('&', '&amp;').replace('"', '&quot;')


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
#vt-barre { position: fixed; left: 0; right: 0; bottom: 0; height: calc(52px + env(safe-area-inset-bottom, 0px)); box-sizing: border-box;
  padding: 4px 8px calc(4px + env(safe-area-inset-bottom, 0px)); display: flex; gap: 8px; align-items: center; justify-content: center;
  background: #321C31; font-family: 'Atkinson Hyperlegible Next', system-ui, -apple-system, sans-serif; z-index: 2147483647; }
#vt-barre a { color: #FFFFFF; font-size: 15px; font-weight: 700; line-height: 1.2; text-decoration: none; min-height: 44px;
  box-sizing: border-box; display: inline-flex; align-items: center; padding: 0 14px; border-radius: 999px; border: 1.5px solid #FFFFFF; }
#vt-barre a:focus-visible { outline: 3px solid #9EBE59; outline-offset: 2px; }
[data-vt-masque] { display: none !important; }
/* Plein écran (décision 317) : si l'écran passe sous la barre d'état, il commence sous elle. */
@media (display-mode: standalone) { html { padding-top: env(safe-area-inset-top, 0px); } }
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
  // Grand écran (ordinateur, tablette) : la planche entière, réduite ou agrandie pour tenir.
  // Téléphone : la planche prend la largeur de l'écran et la hauteur disponible ; son contenu défile.
  // Téléphone et planche à hauteur fixe (ouverture, accueil) : pleine largeur, taille réelle, calée sur le bas (le texte et
  // le bouton se voient d'emblée ; le haut du ciel sort de l'écran et se retrouve en faisant défiler la page).
  // L'ouverture (meta vt-suivi) part du haut, pour la révélation, puis descend avec la caméra, calée sur l'horloge de la
  // vidéo ; elle est en bas avant que le texte paraisse. Mouvement réduit : pas de vidéo, des fondus ; calée sur le bas
  // d'emblée, sans aucun déplacement. Vidéo absente, en erreur ou pas partie après 8,5 s : calée sur le bas.
  // Dès que la personne fait elle-même défiler la page, plus rien ne la déplace.
  var ancre = false, touche = false, suivi = null;
  var ms = document.querySelector('meta[name="vt-suivi"]');
  if (ms && !(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches)) {
    var q = ms.getAttribute('content').split('|');
    suivi = { sel: q[0], t0: +q[1], t1: +q[2], hors: q[3], debut: Date.now() };
  }
  // La barre mesure 52 px, plus la zone sûre du bas quand le téléphone en a une (barre d'accueil d'iOS, en plein écran
  // ou quand Safari replie ses barres) ; en plein écran, la page peut commencer sous la barre d'état (vt.css).
  if (window.navigator.standalone === true) document.documentElement.style.paddingTop = 'env(safe-area-inset-top, 0px)';
  function hauteurBarre() {
    var b = document.getElementById('vt-barre');
    var h = b ? b.getBoundingClientRect().height : 0;
    return h > 0 ? h : BARRE;
  }
  function ajuster() {
    var hb = hauteurBarre(), haut = parseFloat(window.getComputedStyle(document.documentElement).paddingTop) || 0;
    var vw = window.innerWidth, vh = window.innerHeight - hb - haut;
    var entiere = Math.min(vw / L, vh / H);
    var z, h;
    ancre = false;
    if (entiere >= 0.9) { z = entiere; h = H; }
    else if (fixe) { z = vw / L; h = H; ancre = true; }
    else { z = vw / L; h = Math.max(HMIN, Math.min(H, vh / z)); }
    if (!(z > 0)) { z = 1; h = H; ancre = false; }
    document.documentElement.style.setProperty('--vt-h', h + 'px');
    document.body.style.zoom = String(z);
    document.body.style.paddingBottom = ancre ? (hb / z) + 'px' : '';
    caler();
  }
  function caler() { if (ancre && !touche && !suivi) window.scrollTo(0, document.documentElement.scrollHeight); }
  function suivre() {
    if (!suivi) return;
    var v = document.querySelector(suivi.sel);
    if (document.querySelector(suivi.hors) || (v && (v.error || v.ended || v.currentTime >= suivi.t1)) || ((!v || v.currentTime === 0) && Date.now() - suivi.debut > 8500)) {
      suivi = null; caler(); return;
    }
    if (v && ancre && !touche) {
      var p = Math.max(0, Math.min(1, (v.currentTime - suivi.t0) / (suivi.t1 - suivi.t0)));
      window.scrollTo(0, p * p * (3 - 2 * p) * (document.documentElement.scrollHeight - window.innerHeight));
    }
    window.requestAnimationFrame(suivre);
  }
  if (suivi) window.requestAnimationFrame(suivre);
  // Un toucher (« Continuer ») n'est pas un défilement : seuls le glissé, la molette et les touches de défilement comptent.
  ['touchmove', 'wheel'].forEach(function (t) { window.addEventListener(t, function () { touche = true; }, { passive: true }); });
  window.addEventListener('keydown', function (e) {
    if (['ArrowDown', 'ArrowUp', 'PageDown', 'PageUp', 'Home', 'End', ' '].indexOf(e.key) >= 0) touche = true;
  });
  [300, 1000, 2000].forEach(function (d) { window.setTimeout(caler, d); });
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
      c.href = FORMULAIRE.replace('ECRAN', encodeURIComponent(ecran()));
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
  // Le conseil du petit rond sur la photo (« Touchez ce rond pour lire la fiche … ») vaut « à la première utilisation ;
  // « Compris » ou le rond le ferment » (porteuse, 30/10). La planche ne le retient que le temps de la page : au retour de
  // la fiche, il revenait. Ici, une fois fermé, il ne revient plus jusqu'au parcours suivant (la page d'accueil du test
  // vide la mémoire). Les planches ne changent pas : sur le canevas, il reste visible pour la relecture.
  var CONSEIL = 'ficolia-conseil-rond';
  function rond(n) { return /^Touchez ce rond pour lire la fiche/.test((n.textContent || '').replace(/\\s+/g, ' ').trim()); }
  function masquerConseil() {
    try { if (!sessionStorage.getItem(CONSEIL)) return; } catch (e) { return; }
    var ns = document.querySelectorAll('[role="note"][aria-label="Conseil"]:not([data-vt-masque])');
    for (var i = 0; i < ns.length; i++) if (rond(ns[i])) ns[i].setAttribute('data-vt-masque', '');
  }
  document.addEventListener('click', function (e) {
    var t = e.target && e.target.closest ? e.target : null; if (!t) return;
    var n = t.closest('[role="note"][aria-label="Conseil"]');
    if ((n && rond(n) && t.closest('button')) || t.closest('button[aria-label$=" : fiche de bonnes pratiques"]')) {
      try { sessionStorage.setItem(CONSEIL, '1'); } catch (x) {}
    }
  }, true);
  function demarrer() {
    barre(); ajuster(); masquerConseil();
    var b = document.getElementById('vt-barre');
    if (b && window.ResizeObserver) new ResizeObserver(function () { ajuster(); }).observe(b);
    if (window.MutationObserver) new MutationObserver(masquerConseil).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['data-vt-masque'] });
  }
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
__PLEIN_ECRAN__<title>Ficolia · version de test</title>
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
li a { color: #4C2944; font-weight: 700; display: block; min-height: 44px; padding: .6rem 0; box-sizing: border-box; }
li > span:first-child { display: block; padding: .6rem 0 0; }
.liens { display: flex; flex-wrap: wrap; column-gap: 1.5rem; }
.liens a { display: inline-flex; align-items: center; }
a:focus-visible { outline: 3px solid #9EBE59; outline-offset: 2px; }
.note { color: #6E5A6B; font-size: .95rem; }
.plein-ecran { display: none; margin: 1.5rem 0 1.75rem; padding: 1rem 1.1rem; border: 1.5px solid #E7E1DA; border-radius: 16px;
  background: #FAF8F4; }
.plein-ecran h2 { margin: 0 0 .6rem; }
.plein-ecran ul { padding-left: 1.2rem; margin: 0; }
.plein-ecran li { margin: 0 0 .5rem; }
@media (hover: none) and (pointer: coarse) { .plein-ecran { display: block; } }
@media (display-mode: standalone) { .plein-ecran { display: none; } }
</style>
</head>
<body>
<main>
<h1>Ficolia · version de test</h1>
<p>Ce lien ouvre le prototype de Ficolia, une application en cours de conception. Ce n'est pas l'application elle-même.</p>
<p>Sous chaque écran, « Commenter cet écran » ouvre un formulaire, hébergé par Tally. Merci de ne donner, dans vos commentaires, aucune information sur votre santé.</p>
<section class="plein-ecran" aria-labelledby="plein-ecran">
<h2 id="plein-ecran">Sur téléphone, en plein écran</h2>
<p>Pour que les écrans aient plus de place, ajoutez cette page à l'écran d'accueil de votre téléphone, puis ouvrez-la depuis l'icône « __NOM_ICONE__ » : elle s'affiche alors sans les barres du navigateur.</p>
<ul>
<li><strong>iPhone</strong>, dans Safari : touchez le bouton Partager (un carré d'où sort une flèche ; s'il n'apparaît pas, touchez d'abord « ••• »), puis « Sur l'écran d'accueil » (ou « Ajouter à l'écran d'accueil »), puis « Ajouter ».</li>
<li><strong>Android</strong>, dans Chrome : touchez ⋮, puis « Ajouter à l'écran d'accueil » ou « Installer l'application » ; si l'on vous propose « Installer », choisissez-le.</li>
</ul>
</section>
<a class="ouvrir" href="app/__DEPART__.dc.html">Ouvrir l'application</a>
<h2 id="parcours">Parcours</h2>
<ol>
__PARCOURS__
</ol>
<p class="note">Version construite le __DATE__ à partir du prototype.</p>
</main>
<script>
// Chaque parcours repart de zéro, comme une planche ouverte sur le canevas : la mémoire de session de l'application
// (clés « ficolia… » : chemin du « Retour », produit affiché, prise en main) est vidée au lancement d'un parcours.
// Ouverte depuis l'écran d'accueil d'un iPhone, la page est déjà en plein écran : la consigne n'a plus lieu d'être.
if (window.navigator.standalone === true) { var pe = document.querySelector('.plein-ecran'); if (pe) pe.style.display = 'none'; }
document.addEventListener('click', function (e) {
  var a = e.target.closest ? e.target.closest('a[href^="app/"]') : null;
  if (!a) return;
  try { Object.keys(sessionStorage).forEach(function (k) { if (k.indexOf('ficolia') === 0) sessionStorage.removeItem(k); }); } catch (x) {}
});
</script>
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
    for planche in [d for _, p in PARCOURS for d in departs(p)] + [DEPART]:
        if planche not in gardees:
            sys.exit(f'parcours vers une planche absente ou exclue : {planche}')
    if FORMULAIRE is not None and (FORMULAIRE.count('ECRAN') != 1 or not FORMULAIRE.startswith(('https://docs.google.com/forms/', 'https://tally.so/r/'))):
        sys.exit('FORMULAIRE : un lien Google Forms ou Tally, avec le mot ECRAN une seule fois, est attendu')
    for n in HAUTEUR_FIXE:
        if n not in textes:
            sys.exit(f'HAUTEUR_FIXE : planche inconnue {n}')
    for n, (sel, _, _, hors) in SUIVI.items():
        if n not in gardees or sel.split('.')[-1] not in textes[n] or '|' in sel + hors:
            sys.exit(f'SUIVI : planche absente ou vidéo introuvable : {n}')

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
                + tete_plein_ecran('../') +
                f'<meta name="vt-ecran" content="{html.escape(ecran, quote=True)}">\n'
                + ('' if variable else '<meta name="vt-hauteur-fixe" content="1">\n')
                + (f'<meta name="vt-suivi" content="{html.escape("|".join(map(str, SUIVI[n])), quote=True)}">\n' if n in SUIVI else '')
                + ''.join(f'<script src="./{f}"></script>\n' for f in MOTEUR)
                + '<link rel="stylesheet" href="./vt.css">\n<script src="./vt.js" defer></script>')
        t = t.replace(LIGNE_MOTEUR, tete)
        t = regler(t, n, compte)
        t = masquer_crochets_volet(t, n, compte)
        t = fiche_en_redaction(t, n, compte)
        ecrire(os.path.join(app, n + '.dc.html'), t)

    for n in SUIVI:
        if n not in fixes:
            sys.exit(f'SUIVI : {n} n\'est pas une planche à hauteur fixe')
    for f in MOTEUR:
        shutil.copy2(os.path.join(RUNTIME, f), os.path.join(app, f))
    shutil.copytree(os.path.join(SOURCES, 'assets'), os.path.join(app, 'assets'))
    ecrire(os.path.join(app, 'vt.css'), VT_CSS)
    ecrire(os.path.join(app, 'vt.js'), VT_JS.replace('__FORMULAIRE__', json.dumps(FORMULAIRE, ensure_ascii=False)))

    def ligne(k, t, p):
        if isinstance(p, str):
            return f'<li><a href="app/{p}.dc.html">{html.escape(t)}</a></li>'
        liens = ' '.join(f'<a href="app/{d}.dc.html" aria-describedby="parcours-{k}">{html.escape(l)}</a>' for l, d in p)
        return f'<li><span id="parcours-{k}">{html.escape(t)}</span><span class="liens">{liens}</span></li>'
    lignes = '\n'.join(ligne(k, t, p) for k, (t, p) in enumerate(PARCOURS, 1))
    ecrire(os.path.join(sortie, 'index.html'), ACCUEIL.replace('__DEPART__', DEPART).replace('__PARCOURS__', lignes)
           .replace('__PLEIN_ECRAN__', tete_plein_ecran('')).replace('__NOM_ICONE__', html.escape(NOM_ICONE))
           .replace('__DATE__', datetime.date.today().strftime('%d/%m/%Y')))
    for n in (180, 192, 512):
        shutil.copy2(os.path.join(ICONES, f'icone-{n}.png'), os.path.join(sortie, f'icone-{n}.png'))
    ecrire(os.path.join(sortie, 'manifest.webmanifest'), json.dumps(MANIFESTE, ensure_ascii=False, indent=1) + '\n')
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
