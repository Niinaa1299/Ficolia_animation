#!/usr/bin/env python3
"""Case « zone de tétée incomplète » : la formulation de la porteuse, sur les 15 autres verdicts d'allaitement.

Retouchée par elle sur EA-Verdict-Baume-ZoneIncomplete (page du canevas, 01/01/2027, après le lot 29). Ailleurs, l'état est caché.
Usage : python3 -I case-lors-de-la-tetee.py <dossier project> [--ecrire]
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
M = re.compile("Un ingrédient qu(\\\\?')un bébé peut avaler n(\\\\?')est\u00a0pas\u00a0évalué")
sortie, refus = {}, 0
for f in sorted(D.glob('*.dc.html')):
    if CADUC.search(f.name):
        continue
    t, n = M.subn(lambda m: f'Un ingrédient qu{m[1]}un bébé peut avaler lors de la tétée n{m[2]}est\u00a0pas\u00a0évalué', f.read_text(encoding='utf-8'))
    if n:
        sortie[f] = t
        refus += n != 1
print(f'{len(sortie)} planches, {refus} refus')
if refus or len(sortie) != 15:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
