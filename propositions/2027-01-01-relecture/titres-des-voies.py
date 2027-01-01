#!/usr/bin/env python3
"""Titres des deux voies de l'allaitement, sur toutes les listes et dans le lexique.

La porteuse les a renommés sur EA-Ingredients-Baume (page du canevas, 01/01/2027), puis : « Mettre partout ».
Usage : python3 -I titres-des-voies.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 9 planches (8 listes, le lexique) ; « Ecrans caducs » laissés.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
NOMS = [('Par le lait maternel', 'Pendant la tétée, par le lait maternel'),
        ('Par la bouche, pendant la tétée', 'Pendant la tétée, par la bouche')]
refus, sortie = [], {}
for f in sorted(D.glob('*.dc.html')):
    t = f.read_text(encoding='utf-8')
    if CADUC.search(f.name) or not any(a in t for a, _ in NOMS):
        continue
    comptes = [t.count(a) for a, _ in NOMS]
    if comptes != [1, 1]:
        refus.append(f'{f.name} : {comptes}')
    for a, b in NOMS:
        t = t.replace(a, b)
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 9:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
