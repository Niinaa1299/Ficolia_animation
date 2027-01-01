#!/usr/bin/env python3
"""Lot 12, remarques 16 et 17 : la ligne « Ingrédients sans évaluation » quitte le vide et entre dans le bandeau.

Usage : python3 -I lot-12.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 3 planches (même code).
Texte : celui de la porteuse (fil du canevas, 01/01), à relire par la toxicologue.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
TEXTE = "Les ingrédients ci-dessous ne sont pas évalués."
refus, sortie = [], {}
for n in ('E3-Ingredients-Actualiser', 'E3-Ingredients-TypeNonPrecise', 'E3-Ingredients-Incomplet'):
    t = (D / f'{n}.dc.html').read_text(encoding='utf-8')

    def sub(motif, neuf, quoi):
        global t
        t, c = re.subn(motif, lambda m: neuf(m) if callable(neuf) else neuf, t, flags=re.S)
        if c != 1:
            refus.append(f'{n} : {quoi}, {c} fois')

    sub(r'<sc-if value="\{\{noteEval\}\}"[^>]*>\n<div [^>]*>\n<p [^>]*>\{\{noteEvalTexte\}\}</p>\n<sc-if value="\{\{showStatus\}\}"[^>]*>\n'
        r'<span [^>]*>Texte provisoire</span>\n</sc-if>\n</div>\n</sc-if>\n', '', 'ligne isolée')
    sub(r'(<div style="padding: 10px 16px; background: \{\{verdictBg\}\};[^>]*>\{\{verdictLabel\}\})</div>',
        lambda m: m[1] + '\n<sc-if value="{{noteEval}}" hint-placeholder-val="{{ true }}">\n'
        '<p style="margin: 4px 0 2px 0; font-size: 16px; font-weight: 400; line-height: 1.4; text-wrap: pretty">{{noteEvalTexte}}</p>\n'
        '</sc-if>\n</div>', 'bandeau')
    sub(r"noteEvalTexte: ev === 2 \? 'Ingrédients sans évaluation' : ev === 3 \? 'Ingrédients sans évaluation' : '',",
        f"noteEvalTexte: ev >= 2 ? '{TEXTE}' : '',", 'texte')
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
