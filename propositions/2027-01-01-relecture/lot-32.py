#!/usr/bin/env python3
"""Lot 32, remarque 60 : « Vos données et vos droits » sous les boutons du volet « Retirer cet envoi ? », petit et gris, comme ailleurs.

Usage : python3 -I lot-32.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 3 planches (E5-Envois*).
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
LIEN = ('<a href="E6-Confidentialite.dc.html" style="align-self: center; margin-bottom: -12px; min-height: 48px; display: flex; align-items: center; '
        'font-size: 14px; line-height: 1.35; color: #6E5A6B; text-decoration: underline; text-underline-offset: 3px">Vos données et vos droits</a>\n')
refus, sortie = [], {}
for f in sorted(D.glob('E5-Envois*.dc.html')):
    if CADUC.search(f.name):
        continue
    t = f.read_text(encoding='utf-8')
    deja = t.count('Vos données et vos droits</a>')
    t, n = re.subn(r'(<button type="button" [^\n]*>Garder cet envoi</button>\n)(</div>\n</sc-if>\n)', lambda m: m[1] + LIEN + m[2], t)
    if (deja, n) != (0, 1):
        refus.append(f'{f.name} : {deja} lien déjà là, {n} place')
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 3:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
