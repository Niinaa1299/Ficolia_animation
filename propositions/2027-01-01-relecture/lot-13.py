#!/usr/bin/env python3
"""Lot 13, remarque 27 (retour) : « Signaler une erreur » défile d'un seul tenant.

Avant : un bas d'écran fixe (accord photos, « Numéros d'urgence », « Envoyer ») coupait le formulaire.
Après : plus de bas fixe ; les deux liens sur une même ligne, puis l'accord photos collé au bouton.
Si le formulaire est court, ce groupe se place en bas de l'écran. Textes inchangés.

Usage : python3 -I lot-13.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 19 planches E4-Signalement* (même code).
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
refus, sortie = [], {}
for f in sorted(D.glob('E4-Signalement*.dc.html')):
    if CADUC.search(f.name):
        continue
    t = f.read_text(encoding='utf-8')

    def sub(motif, neuf, quoi, n=1):
        global t
        t, c = re.subn(motif, lambda m: neuf, t, flags=re.S)
        if c != n:
            refus.append(f'{f.name} : {quoi}, {c} fois au lieu de {n}')

    # Le formulaire n'a plus son propre défilement : c'est l'écran entier qui défile.
    sub(r'<!-- Texte agrandi : si tout ne tient pas, l\'écran entier défile et le formulaire garde au moins 300 px \(29/12\)\. -->\n'
        r'<div style="flex: 1 0 300px; min-height: 0; overflow-y: auto; display: flex; flex-direction: column">',
        '<!-- Le formulaire et l\'envoi défilent ensemble, sans bas d\'écran fixe (porteuse, 01/01). -->\n'
        '<div style="flex: 0 0 auto; display: flex; flex-direction: column">', 'zone du formulaire')
    # Les deux liens sur une ligne.
    m = re.search(r'<div style="flex-shrink: 0; margin: 8px 24px 0 24px; display: flex; flex-direction: column">\n(<a href="E6-Confidentialite\.dc\.html"[^\n]*</a>)\n</div>\n', t)
    u = re.findall(r'<div style="margin: 0 4px; display: flex; flex-direction: column">\n(<button [^\n]*>Numéros d\'urgence</button>)\n</div>\n', t)
    if not m or len(u) != 3:
        refus.append(f'{f.name} : liens introuvables ({bool(m)}, {len(u)})')
        continue
    lien = m[1].replace('align-self: flex-start; ', '').replace('font-size: 14px', 'font-size: 15px')
    urg = u[0].replace('align-self: flex-start; ', '')
    t = t.replace(m[0], '', 1)
    sub(r'<div style="margin: 0 4px; display: flex; flex-direction: column">\n<button [^\n]*>Numéros d\'urgence</button>\n</div>\n', '', 'urgence', 3)
    accord = re.search(r'<sc-if value="\{\{avecPhotos\}\}"[^\n]*>\n<p style="margin: 0 4px; font-size: 15px; line-height: 1\.4; text-wrap: pretty">([^<]*)</p>\n</sc-if>\n', t)
    if not accord:
        refus.append(f'{f.name} : accord photos introuvable')
        continue
    t = t.replace(accord[0], '', 1)
    bloc = ('<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; column-gap: 16px">\n'
            + urg + '\n' + lien + '\n</div>\n'
            + accord[0].replace('margin: 0 4px; font-size: 15px; line-height: 1.4; text-wrap: pretty', 'margin: 0; font-size: 15px; line-height: 1.4; text-align: center; text-wrap: balance'))
    # Dans l'état « non envoyé », le message reste au-dessus, « Réessayer » passe sous les liens.
    r = re.search(r'(<sc-if value="\{\{failed\}\}"[^\n]*>\n)(<div role="alert".*?\n</div>\n)(<button [^\n]*>Réessayer</button>\n</sc-if>\n)', t, flags=re.S)
    if not r:
        refus.append(f'{f.name} : état non envoyé introuvable')
        continue
    t = t.replace(r[0], r[1] + r[2] + '</sc-if>\n' + bloc + r[1] + r[3], 1)
    sub(r'<div style="flex-shrink: 0; padding: 12px 20px 34px 20px; display: flex; flex-direction: column; gap: 10px">\n(?=<!-- Urgence et détresse)',
        '<div style="flex-shrink: 0; margin-top: auto; padding: 16px 20px 34px 20px; display: flex; flex-direction: column; gap: 12px">\n', 'bas')
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 19:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
