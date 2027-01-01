#!/usr/bin/env python3
"""Lot 37, remarque 61 : la bulle d'aide de l'échelle (deuxième verdict) est retirée ; le « i » montre déjà les quatre niveaux.

Le deuxième verdict mène au verdict ordinaire. La bulle du « i », au premier verdict, ne change pas. La planche E1-Aide-Echelle n'est
plus atteinte ; son rangement dans « Ecrans caducs » (canvas.json, noms.json, plan) revient à la session principale.
Usage : python3 -I lot-37.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 5 planches.
"""
import sys
from pathlib import Path

D = Path(sys.argv[1])
LIEN = [("(t === 'verdict2' ? 'E1-Aide-Echelle.dc.html' : 'E1-Verdict.dc.html'); };", "'E1-Verdict.dc.html'; };"),
        ("la bulle du « i » ; deuxième, celle de l'échelle ; ensuite, le verdict ordinaire.",
         "la bulle du « i » ; ensuite, le verdict ordinaire (bulle de l'échelle retirée, porteuse, 01/01).")]
NOTE = [("=== 'verdict1') sessionStorage.setItem('ficolia-tuto', 'verdict2')", "=== 'verdict1') sessionStorage.setItem('ficolia-tuto', 'fini')")]
PLANCHES = {n: LIEN for n in ('E1-Produit', 'E3-Produit-Kit', 'E3-Produit-Palette', 'E3-Produit-Suspendu')} | {'E1-Aide-Info': NOTE}
refus, sortie = [], {}
for nom, paires in PLANCHES.items():
    f = D / f'{nom}.dc.html'
    t = f.read_text(encoding='utf-8')
    for a, b in paires:
        if t.count(a) != 1:
            refus.append(f'{f.name} : {t.count(a)} × {a[:50]}')
        t = t.replace(a, b)
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 5:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
