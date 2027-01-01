#!/usr/bin/env python3
"""Lot 27, remarque 59 : au signalement, « Numéros d'urgence » ne coupe plus le formulaire.

La carte du haut (lot 25) part ; le lien passe sous « Envoyer », sur la ligne de « Vos données et vos droits ».
« Nous écrire » ne change pas (accord de la porteuse, 01/01).

Usage : python3 -I lot-27.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 19 planches E4-Signalement* (même code), après le lot 25.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
refus, sortie = [], {}
for f in sorted(D.glob('E4-Signalement*.dc.html')):
    t = f.read_text(encoding='utf-8')
    clic = 'sc-camel-on-click' if 'sc-camel-on-click="{{ouvrirAide}}"' in t else 'onClick'
    t, a = re.subn(r'<!-- « Numéros d\'urgence » est ici, visible avant[^\n]* -->\n<div [^\n]*>\n<button [^\n]*>Numéros d\'urgence</span>[^\n]*</button>\n</div>\n', '', t)
    m = re.findall(r'<a href="E6-Confidentialite\.dc\.html" style="align-self: center; [^\n]*>Vos données et vos droits</a>\n', t)
    if (a, len(m)) != (1, 1):
        refus.append(f'{f.name} : carte {a}, lien {len(m)}')
        continue
    urg = (f'<button type="button" {clic}="{{{{ouvrirAide}}}}" aria-haspopup="dialog" style="min-height: 48px; padding: 0; border: 0; background: transparent; color: #321C31; font-family: inherit; '
           'font-size: 14px; font-weight: 700; line-height: 1.35; text-align: left; text-decoration: underline; text-underline-offset: 3px; cursor: pointer">Numéros d\'urgence</button>\n')
    t = t.replace(m[0], '<!-- Sous le bouton, pour ne pas couper le formulaire (porteuse, 01/01 ; T-404). -->\n'
                  '<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; column-gap: 16px">\n'
                  + urg + m[0].replace('align-self: center; ', '') + '</div>\n')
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
