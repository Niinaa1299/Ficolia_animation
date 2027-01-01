#!/usr/bin/env python3
"""Lot 29, remarque 47 : « pour la tétée », jugé confus, disparaît de trois phrases.

Usage : python3 -I lot-29.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 25 planches (16 verdicts allaitement, 9 listes).
Textes : PROPOSITION, à relire par la toxicologue.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
AP = r"(\\?')"  # apostrophe du code, échappée ou non
REGLES = [
    (re.compile("Un ingrédient n" + AP + r"est pas évalué pour la tétée\. Ficolia"), lambda m: f'Un ingrédient qu{m[1]}un bébé peut avaler en tétant n{m[1]}est pas évalué. Ficolia'),
    (re.compile("Un ingrédient n" + AP + r"est pas évalué pour la tétée(?!\.)"), lambda m: f'Un ingrédient qu{m[1]}un bébé peut avaler n{m[1]}est\u00a0pas\u00a0évalué'),
    (re.compile('Évaluation incomplète pour la tétée'), lambda m: 'Évaluation incomplète · ingrédient non évalué'),
]
refus, sortie = [], {}
for f in sorted(D.glob('*.dc.html')):
    t = f.read_text(encoding='utf-8')
    if CADUC.search(f.name) or 'pour la tétée' not in t:
        continue
    comptes = []
    for motif, neuf in REGLES:
        t, c = motif.subn(neuf, t)
        comptes.append(c)
    if comptes not in ([1, 1, 0], [0, 0, 1]) or 'pour la tétée' in t:
        refus.append(f'{f.name} : {comptes}')
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 25:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
