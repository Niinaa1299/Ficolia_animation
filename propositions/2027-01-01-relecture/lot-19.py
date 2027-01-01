#!/usr/bin/env python3
"""Lot 19, remarque 4 : sur la bulle du « i », toucher à côté la ferme, comme sur les autres bulles. Après le lot 18.

Usage : python3 -I lot-19.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si la planche ne correspond pas. 1 planche : E1-Aide-Info.
"""
import re
import sys
from pathlib import Path

f = Path(sys.argv[1]) / 'E1-Aide-Info.dc.html'
t = f.read_text(encoding='utf-8')
refus = []
CLIC = 'sc-camel-on-click' if 'sc-camel-on-click="{{fermerAide}}"' in t else 'onClick'
m = re.findall(r'<span aria-hidden="true" style="position: absolute; z-index: 4; left: \{\{iX\}\}px;[^\n]*pointer-events: none">(<svg[^\n]*</svg>)</span>\n', t)
if len(m) != 1 or 'Fermer le conseil' in t:
    refus.append(f'copie du « i » : {len(m)} fois')
else:
    t = re.sub(r'<span aria-hidden="true" (style="position: absolute; z-index: 4; left: \{\{iX\}\}px;[^\n]*)pointer-events: none">(<svg[^\n]*</svg>)</span>\n',
               lambda k: f'<button type="button" tabindex="-1" {CLIC}="{{{{fermerAide}}}}" aria-label="Fermer le conseil" style="position: absolute; z-index: 3; inset: 0; width: 100%; height: 100%; padding: 0; border: 0; background: transparent; cursor: pointer; transform: none"></button>\n'
               f'<button type="button" tabindex="-1" aria-hidden="true" {CLIC}="{{{{openInfo}}}}" {k[1]}padding: 0; border: 0; cursor: pointer">{k[2]}'
               '<span style="position: absolute; inset: -6px"></span></button>\n', t)
print(f'1 planche, {len(refus)} refus')
for x in refus:
    print('  refus :', x)
if refus:
    sys.exit(1)
if '--ecrire' in sys.argv:
    f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
