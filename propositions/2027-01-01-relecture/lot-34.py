#!/usr/bin/env python3
"""Lot 34, remarque 39 (suite) : « faites-le avant » dit maintenant avant quoi, dans « Effacer l'historique ? ».

Usage : python3 -I lot-34.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 4 planches (E5-Reglages*).
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
A = re.compile(r'(Pour retirer un envoi, (?:<span style="white-space: nowrap">faites-le</span>|faites-le) avant)\.</p>')
refus, sortie = [], {}
for f in sorted(D.glob('E5-Reglages*.dc.html')):
    if CADUC.search(f.name):
        continue
    t, n = A.subn(r"\1 d'effacer l'historique.</p>", f.read_text(encoding='utf-8'))
    if n != 1:
        refus.append(f'{f.name} : {n} phrase')
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 4:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
