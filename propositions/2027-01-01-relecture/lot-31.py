#!/usr/bin/env python3
"""Lot 31, remarque 36 : la garantie revient dans les réglages, dite plus doucement : « Vos produits n'y figurent pas. »

Usage : python3 -I lot-31.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 4 planches E5-Reglages*, deux endroits chacune, après le lot 22. PROPOSITION.
"""
import sys
from pathlib import Path

D = Path(sys.argv[1])
PHRASES = ['pour repérer ce qui marche mal.', 'Ficolia reçoit une description du problème.']
SUITE = " Vos produits n'y figurent pas."
S, refus = {}, []
for f in sorted(D.glob('E5-Reglages*.dc.html')):
    t = f.read_text(encoding='utf-8')
    for p in PHRASES:
        if t.count(p + '<') != 1:
            refus.append(f'{f.name} : {t.count(p + "<")} fois : {p}')
        t = t.replace(p + '<', p + SUITE + '<')
    S[f] = t
print(f'{len(S)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(S) != 4:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in S.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
