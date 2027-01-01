#!/usr/bin/env python3
"""Lot 11, remarque 23 : « Verdict à mettre à jour » dit pourquoi et quoi faire, selon la connexion.

Usage : python3 -I lot-11.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 9 planches (même code).
Textes : PROPOSITION. « E3-Verdict-Actualiser » (avec connexion) devient le cas de la connexion lente.
"""
import sys
from pathlib import Path

D = Path(sys.argv[1])
NOMS = ['E3-Verdict-Actualiser', 'E3-Verdict-ActualiserHorsLigne', 'E3-Verdict-Incomplet', 'E3-Verdict-Rappel',
        'E3-Verdict-TypeNonPrecise', 'E3-Verdict-TypeNonPrisEnCharge', 'E5-Verdict-Reevalue', 'E5-Verdict-Reevalue-N3',
        'E5-Verdict-Reevalue-N4']
CH = [('>La mise à jour se fait toute seule.<',
       '>Il est trop ancien pour être affiché. La connexion est lente : il se mettra à jour dès que possible.<'),
      ('>Connectez-vous à internet.<',
       '>Il est trop ancien pour être affiché. Connectez-vous à internet pour le mettre à jour.<')]
refus, sortie = [], {}
for n in NOMS:
    t = (D / f'{n}.dc.html').read_text(encoding='utf-8')
    for a, b in CH:
        if t.count(a) != 1:
            refus.append(f'{n} : {t.count(a)} fois : {a}')
        t = t.replace(a, b)
    sortie[n] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for n, t in sortie.items():
        (D / f'{n}.dc.html').write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
