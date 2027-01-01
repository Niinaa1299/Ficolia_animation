#!/usr/bin/env python3
"""Lot 15, remarque 31 (retour) : « Réaction à un produit », sans intertitres, deux paragraphes liés.

Usage : python3 -I lot-15.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 19 planches E4-Signalement* (même code).
Passe avant ou après le lot 13. Textes : PROPOSITION, à relire par l'avocat et la sage-femme.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
P = '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">'
M = re.compile(re.escape(P) + r"Nous sommes désolés que cela vous soit arrivé\.</p>\n"
               r"<div style=\"padding-top: 6px\"><h2 [^>]*>Votre santé d'abord</h2>\n" + re.escape(P) + r"(Parlez-en à un professionnel de santé\.[^\n]*)</p>\n</div>\n"
               r"<div style=\"padding: 6px 0 4px 0\"><h2 [^>]*>Déclarer la réaction</h2>\n" + re.escape(P) +
               r"Cela se fait auprès du ministère de la Santé\. Ficolia ne peut pas recevoir votre déclaration\.</p>\n</div>\n")
refus, sortie = [], {}
for f in sorted(D.glob('E4-Signalement*.dc.html')):
    t, c = M.subn(lambda m: P + 'Nous sommes désolés que cela vous soit arrivé. ' + m[1] + '</p>\n'
                  + P.replace('margin: 0;', 'margin: 0 0 6px 0;')
                  + 'Vous pouvez aussi déclarer cette réaction. Cela se fait auprès du ministère de la Santé, pas de Ficolia.</p>\n',
                  f.read_text(encoding='utf-8'))
    if c != 1:
        refus.append(f'{f.name} : {c} fois')
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 19:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
