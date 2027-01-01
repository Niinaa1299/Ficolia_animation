#!/usr/bin/env python3
"""Lot 39, choix O3 : une teinte de palette aux niveaux 2 et 3 reprend la fin de phrase de l'écran de la palette (produit qui ne se rince pas).

L'étiquette de ces niveaux devient « Proposition, à relire par la toxicologue ». La coloration (KitListe, qui se rince) ne change pas.
Usage : python3 -I lot-39.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 6 planches (E3-Verdict-PaletteListe*, E3-Allaitement-PaletteListe*).
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
PAIRES = [("de cette liste est signalé par précaution. De plus, ce type de produit en accentue les effets.</p>",
           "de cette liste est signalé par précaution. Et comme ce produit ne se rince pas, la peau reste plus longtemps en contact avec ses ingrédients.</p>"),
          ("dont la composition exacte n'est pas déclarée. De plus, ce type de produit augmente l'exposition aux ingrédients.</p>",
           "dont la composition exacte n'est pas déclarée. Et comme ce produit ne se rince pas, la peau reste plus longtemps en contact avec ses ingrédients.</p>"),
          ("statusText: 'Proposition : phrase validée, dite de la liste',",
           "statusText: i === 1 || i === 2 ? 'Proposition, à relire par la toxicologue' : 'Proposition : phrase validée, dite de la liste',")]
refus, sortie = [], {}
for f in sorted([*D.glob('E3-Verdict-PaletteListe*.dc.html'), *D.glob('E3-Allaitement-PaletteListe*.dc.html')]):
    if CADUC.search(f.name):
        continue
    t = f.read_text(encoding='utf-8')
    for a, b in PAIRES:
        if t.count(a) != 1:
            refus.append(f'{f.name} : {t.count(a)} × {a[:40]}')
        t = t.replace(a, b)
    if 'var i = OPTS' not in t:
        refus.append(f'{f.name} : niveau « i » introuvable')
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 6:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
