#!/usr/bin/env python3
"""Lot 28, remarque 25 : la photo d'emballage gardée est dite dans la politique de confidentialité.

La phrase est celle de l'écran d'avant les photos (version courte validée le 29/12), mot pour mot.
Usage : python3 -I lot-28.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 6 planches E6-* (même code). À valider par l'avocat.
"""
import sys
from pathlib import Path

D = Path(sys.argv[1])
NOMS = ['E6-CGU', 'E6-CGU-Accueil', 'E6-Confidentialite', 'E6-Confidentialite-Accueil', 'E6-MentionsLegales', 'E6-Methode']
H = '<section style="display: flex; flex-direction: column; gap: 6px">\n<h2 style="margin: 0; font-size: 17px; font-weight: 700; line-height: 1.3">'
A = H + "La copie de l'historique</h2>\n"
B = (H + 'Les photos que vous envoyez</h2>\n'
     '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">Une photo où l\'on ne voit que l\'emballage peut être gardée et montrée à la marque, même si vous retirez votre envoi.</p>\n'
     '<p style="margin: 0; font-size: 15px; line-height: 1.4; color: #6E5A6B">[Pourquoi elle est gardée, et combien de temps — à rédiger avec l\'avocat]</p>\n'
     '<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Proposition</span>\n</section>\n')
refus, sortie = [], {}
for n in NOMS:
    t = (D / f'{n}.dc.html').read_text(encoding='utf-8')
    if t.count(A) != 1 or 'Les photos que vous envoyez' in t:
        refus.append(f'{n} : {t.count(A)} fois')
    sortie[n] = t.replace(A, B + A)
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
