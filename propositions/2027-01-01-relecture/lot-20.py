#!/usr/bin/env python3
"""Lot 20, remarque 29 : « Devant du produit » devient « Face avant du produit », et les mots voisins avec.

Usage : python3 -I lot-20.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 32 planches (13 E4-Photo*, 19 E4-Signalement*).
Restent à faire à part : « Photo · devant du produit » dans canvas.json, noms.json et le plan.
"""
import sys
from pathlib import Path

D = Path(sys.argv[1])
PHOTO = [('Devant du produit', 'Face avant du produit', 4), ('Le devant du produit', 'La face avant du produit', 1),
         ('Voir en grand la photo du devant', 'Voir en grand la photo de la face avant', 1),
         ('Photo du devant (', 'Photo de la face avant (', 1)]
refus, sortie = [], {}
for motif, regles in (('E4-Photo*.dc.html', PHOTO), ('E4-Signalement*.dc.html', [('Devant et liste', 'Face avant et liste', 1)])):
    for f in sorted(D.glob(motif)):
        t = f.read_text(encoding='utf-8')
        for a, b, n in regles:
            if t.count(a) != n:
                refus.append(f'{f.name} : {t.count(a)} fois au lieu de {n} : {a}')
            t = t.replace(a, b)
        sortie[f] = t.replace('Ficolia — Photo — devant du produit', 'Ficolia — Photo — face avant du produit')
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 32:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
