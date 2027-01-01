#!/usr/bin/env python3
"""Lot 25, remarque 56 (suite) : le signalement reçoit la construction de « Nous écrire ».

En haut, le produit, puis une carte à part, « Numéros d'urgence ». Au milieu, le formulaire. En bas, l'envoi et le lien des données.
Textes inchangés. « Numéros d'urgence » quitte le dessus du bouton (porteuse, 01/01 : « ok applique ce changement aux écrans concernés »).

Usage : python3 -I lot-25.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 19 planches E4-Signalement* (même code).
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
refus, sortie = [], {}
for f in sorted(D.glob('E4-Signalement*.dc.html')):
    t = f.read_text(encoding='utf-8')
    clic = 'sc-camel-on-click' if 'sc-camel-on-click="{{ouvrirAide}}"' in t else 'onClick'
    vue = 'viewBox' if ' viewBox="0 0 24 24"' in t else 'sc-camel-view-box'
    ligne = (f'<button type="button" {clic}="{{{{ouvrirAide}}}}" aria-haspopup="dialog" style="min-height: 48px; box-sizing: border-box; width: 100%; padding: 8px 12px 8px 16px; border: 0; background: transparent; color: #321C31; font-family: inherit; font-size: 15px; font-weight: 700; line-height: 1.35; text-align: left; display: flex; align-items: center; justify-content: space-between; gap: 12px; cursor: pointer"><span>Numéros d\'urgence</span>'
             f'<svg width="20" height="20" {vue}="0 0 24 24" fill="none" stroke="#6E5A6B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink: 0"><path d="M9 5l7 7-7 7"></path></svg></button>\n')
    t, a = re.subn(r'<div style="display: flex">\n<button [^\n]*>Numéros d\'urgence</button>\n</div>\n', '', t)
    t, b = re.subn(r'<!-- Urgence et détresse \(T-404 ; LT-K6\)[^\n]* -->\n(?=<sc-if value="\{\{failed\}\}")', '', t)
    motif = re.compile(r'(<!-- Le formulaire et l\'envoi défilent ensemble[^\n]* -->\n<div style="flex: 0 0 auto; display: flex; flex-direction: column">\n)'
                       r'<div style="flex-shrink: 0; margin: 14px 20px 0 20px; display: flex; align-items: center; gap: 12px">\n(.*?<span style="[^"]*">\{\{prodLigne\}\}</span>\n</div>\n</div>\n)', re.S)
    m = motif.findall(t)
    if (a, b, len(m)) != (1, 1, 1):
        refus.append(f'{f.name} : {a}, {b}, {len(m)}')
        continue
    t = motif.sub(lambda k: k[0] + '<!-- « Numéros d\'urgence » est ici, visible avant d\'écrire, comme dans « Nous écrire » (porteuse, 01/01 ; T-404). Carte à part : collé au produit, il le ferait croire dangereux. -->\n'
                  '<div style="flex-shrink: 0; margin: 14px 20px 0 20px; border: 1px solid #E7E1DA; border-radius: 16px; background: #FAF8F4; overflow: hidden">\n' + ligne + '</div>\n', t)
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
