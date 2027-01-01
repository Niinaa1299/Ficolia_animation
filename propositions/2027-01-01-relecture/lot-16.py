#!/usr/bin/env python3
"""Lot 16, remarque 52 : la phrase sur la lecture des messages quitte le volet « Numéros d'urgence ».

Nouvelle phrase, de la porteuse, à côté du champ du message (signalement) ou au-dessus d'« Envoyer » (« Nous écrire »).

Usage : python3 -I lot-16.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 23 planches (19 E4-Signalement*, 4 E6-Ecrire*).
Passe avant ou après les lots 13 et 15.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
VIEUX = 'Les messages ne sont pas lus tout de suite.'
NEUF = "Les messages envoyés à Ficolia ne sont pas lus dans l'immédiat."
VOLET = f'<p style="margin: -6px 0 14px 0; font-size: 16px; line-height: 1.4; color: #6E5A6B">{VIEUX}</p>\n'
refus, sortie = [], {}
for f in sorted([*D.glob('E4-Signalement*.dc.html'), *D.glob('E6-Ecrire*.dc.html')]):
    t = f.read_text(encoding='utf-8')
    if t.count(VOLET) != 1:
        refus.append(f'{f.name} : volet, {t.count(VOLET)} fois')
    t = t.replace(VOLET, '')
    if f.name.startswith('E6'):
        if t.count(VIEUX) != 3:
            refus.append(f'{f.name} : formulaire, {t.count(VIEUX)} fois')
        t = t.replace(VIEUX, NEUF)
    else:
        t, c = re.subn(r'(<textarea id="e4-msg" aria-describedby="e4-msg-aide)("[^\n]*</textarea>\n)',
                       lambda m: m[1] + ' e4-msg-lecture' + m[2]
                       + f'<p id="e4-msg-lecture" style="margin: 0; font-size: 15px; line-height: 1.4; color: #6E5A6B; text-wrap: pretty">{NEUF}</p>\n', t)
        if c != 1:
            refus.append(f'{f.name} : champ du message, {c} fois')
    if VIEUX in t:
        refus.append(f'{f.name} : ancienne phrase restante')
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 23:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
