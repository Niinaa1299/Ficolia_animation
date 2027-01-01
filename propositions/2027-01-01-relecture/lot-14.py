#!/usr/bin/env python3
"""Lot 14, remarque 30 : la consigne dit que les photos de la liste se chevauchent.

Usage : python3 -I lot-14.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. Planches E4-Photo* (même code).
"""
import sys
from pathlib import Path

D = Path(sys.argv[1])
A = 'Photographiez toute la liste, de près. Si besoin, prenez plusieurs photos.<'
B = 'Photographiez toute la liste, de près. Si besoin, prenez plusieurs photos qui se chevauchent.<'
S = {f: f.read_text(encoding='utf-8') for f in sorted(D.glob('E4-Photo*.dc.html'))}
refus = [f'{f.name} : {t.count(A)} fois' for f, t in S.items() if t.count(A) != 1]
print(f'{len(S)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(S) != 13:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in S.items():
        f.write_text(t.replace(A, B), encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
