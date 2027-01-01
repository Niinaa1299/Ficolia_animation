#!/usr/bin/env python3
"""Lot 26, remarque 58 : dans le volet du « i », « Méthode » n'est plus un mot souligné, mais une ligne avec une flèche.

Même forme que « Numéros d'urgence » (lots 23 et 25) et « Source » (lot 24).
Usage : python3 -I lot-26.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une planche qui porte ce lien ne correspond pas. Les planches « Ecrans caducs » sont laissées.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
A = ('<a href="E6-Methode.dc.html" style="align-self: flex-start; min-height: 44px; display: flex; align-items: center; font-size: {{fs.row}}; '
     'color: #321C31; text-decoration: underline; text-underline-offset: 3px">Méthode</a>')
refus, sortie = [], {}
for f in sorted(D.glob('*.dc.html')):
    if CADUC.search(f.name):
        continue
    t = f.read_text(encoding='utf-8')
    n = t.count('>Méthode</a>')
    if not n:
        continue
    if n != 1 or t.count(A) != 1:
        refus.append(f'{f.name} : {n} liens, {t.count(A)} attendus')
    vue = 'viewBox' if ' viewBox="0 0 24 24"' in t else 'sc-camel-view-box'
    B = ('<a href="E6-Methode.dc.html" style="min-height: 52px; box-sizing: border-box; padding: 8px 4px 8px 0; border-top: 1px solid #E7E1DA; display: flex; align-items: center; '
         'justify-content: space-between; gap: 12px; font-size: {{fs.row}}; font-weight: 700; line-height: 1.3; color: #321C31"><span>Méthode</span>'
         f'<svg width="20" height="20" {vue}="0 0 24 24" fill="none" stroke="#6E5A6B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink: 0"><path d="M9 5l7 7-7 7"></path></svg></a>')
    sortie[f] = t.replace(A, B)
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or not sortie:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
