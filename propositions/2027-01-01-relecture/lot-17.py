#!/usr/bin/env python3
"""Lot 17, remarques 53 et 16. À passer APRÈS le lot 13.

53 : dans le signalement, « Vos données et vos droits » passe sous « Envoyer », en gris, petit et sans gras (19 planches).
16 : la phrase du bandeau des ingrédients tient sur une ligne, en 15 px (3 planches).

Usage : python3 -I lot-17.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 22 planches.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
refus, sortie = [], {}
for f in sorted(D.glob('E4-Signalement*.dc.html')):
    t = f.read_text(encoding='utf-8')
    t, c = re.subn(r'<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; column-gap: 16px">\n'
                   r'(<button [^\n]*>Numéros d\'urgence</button>)\n<a href="E6-Confidentialite\.dc\.html"[^\n]*>Vos données et vos droits</a>\n</div>\n',
                   lambda m: '<div style="display: flex">\n' + m[1] + '\n</div>\n', t)
    lien = ('<a href="E6-Confidentialite.dc.html" style="align-self: center; min-height: 48px; display: flex; align-items: center; '
            'font-size: 14px; line-height: 1.35; color: #6E5A6B; text-decoration: underline; text-underline-offset: 3px">Vos données et vos droits</a>\n')
    t, d = re.subn(r'(<button type="button" aria-disabled="true"[^\n]*>Envoyer</button>\n</sc-if>\n)(</div>\n</div>\n</sc-if>\n)', lambda m: m[1] + lien + m[2], t)
    t, e = re.subn(r'(margin-top: auto; padding: 16px 20px) 34px( 20px; display: flex; flex-direction: column; gap:) 12px', r'\1 22px\2 10px', t)
    if (c, d, e) != (1, 1, 1):
        refus.append(f'{f.name} : {c}, {d}, {e}')
    sortie[f] = t
for n in ('Actualiser', 'TypeNonPrecise', 'Incomplet'):
    f = D / f'E3-Ingredients-{n}.dc.html'
    t, c = re.subn(r'font-size: 16px(; font-weight: 400; line-height: 1\.4; text-wrap: pretty">\{\{noteEvalTexte\}\})', r'font-size: 15px\1', f.read_text(encoding='utf-8'))
    if c != 1:
        refus.append(f'{f.name} : {c} fois')
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 22:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
