#!/usr/bin/env python3
"""Lot 21, remarque 53 (suite) : « Vos données et vos droits » passe sous le bouton, petit et gris, comme au signalement.

Écrans : départ des photos (sous « Commencer ») et « Nous écrire » (sous « Envoyer »).
Usage : python3 -I lot-21.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 17 planches (13 E4-Photo*, 4 E6-Ecrire*).
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
ANCIEN = re.compile(r'<a href="E6-Confidentialite\.dc\.html" style="align-self: flex-start; min-height: 48px; display: flex; align-items: center; font-size: 14px; '
                    r'line-height: 1\.35; font-weight: 700; color: #321C31; text-decoration: underline; text-underline-offset: 3px">Vos données et vos droits</a>\n')
LIEN = ('<a href="E6-Confidentialite.dc.html" style="align-self: center; min-height: 48px; display: flex; align-items: center; '
        'font-size: 14px; line-height: 1.35; color: #6E5A6B; text-decoration: underline; text-underline-offset: 3px">Vos données et vos droits</a>\n')
refus, sortie = [], {}
for motif, n in (('E4-Photo*.dc.html', 2), ('E6-Ecrire*.dc.html', 1)):
    for f in sorted(D.glob(motif)):
        t, c = ANCIEN.subn('', f.read_text(encoding='utf-8'))
        if n == 2:  # sous « Commencer »
            t, d = re.subn(r'(margin-top: auto; padding: 12px 20px) 34px( 20px; display: flex; flex-direction: column)(">\n<button [^\n]*\{\{start\}\}[^\n]*</button>\n)',
                           lambda m: m[1] + ' 22px' + m[2] + '; gap: 10px' + m[3] + LIEN, t)
        else:  # sous « Envoyer » et « Réessayer »
            t, d = re.subn(r'(<button type="button" aria-disabled="true"[^\n]*>Envoyer</button>\n</sc-if>\n)(</div>\n</div>\n</sc-if>\n)', lambda m: m[1] + LIEN + m[2], t)
            t, e = re.subn(r'(<div style="flex-shrink: 0; padding: 12px 20px) 34px( 20px; display: flex; flex-direction: column; gap: 10px">\n<!-- Urgence)', r'\1 22px\2', t)
            d = d if e == 1 else -1
        if (c, d) != (n, 1):
            refus.append(f'{f.name} : {c} liens, {d} bouton')
        sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 17:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
