#!/usr/bin/env python3
"""Lot 22, remarque 36 : « Jamais le nom d'un produit. » quitte les réglages (deux endroits).

La garantie reste à écrire dans la politique de confidentialité (détail des totaux et des blocages).
Usage : python3 -I lot-22.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 4 planches E5-Reglages*.
"""
import sys
from pathlib import Path

D = Path(sys.argv[1])
A = " Jamais le nom d'un produit.<"  # chiffres d'utilisation, et rapports de blocage
S = {f: f.read_text(encoding='utf-8') for f in sorted(D.glob('E5-Reglages*.dc.html'))}
refus = [f'{f.name} : {t.count(A)} fois' for f, t in S.items() if t.count(A) != 2]
print(f'{len(S)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(S) != 4:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in S.items():
        f.write_text(t.replace(A, '<'), encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
