#!/usr/bin/env python3
"""Lot 33, remarque 58 (suite) : les autres liens seuls sur leur ligne prennent la forme de « Méthode », une ligne avec une flèche.

« Voir vos envois » (4 planches), « J'ai déjà utilisé ce produit » (10), « Nous écrire » (3), « Signaler une réaction » (1), « Voir l'avis officiel » (1).
Dans un encadré (réévalué, rappel) : sans filet au-dessus. Textes et destinations inchangés.
Usage : python3 -I lot-33.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 19 planches. Les planches « Ecrans caducs » sont laissées.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
# texte : (motif des planches, nombre, filet au-dessus, couleur de la flèche)
LIENS = {
    'Voir vos envois': ('E5-Reglages*.dc.html', 4, True, '#6E5A6B'),
    "J'ai déjà utilisé ce produit": ('E[35]-*.dc.html', 10, False, '#321C31'),
    'Nous écrire': ('E5-Envois*.dc.html', 3, True, '#6E5A6B'),
    'Signaler une réaction': ('E6-Fiche-DejaUtilise.dc.html', 1, True, '#6E5A6B'),
    "Voir l'avis officiel": ('E3-Produit-Rappel.dc.html', 1, False, '{{rap.fg}}'),
}
refus, sortie = [], {}
for texte, (motif, attendu, filet, trait) in LIENS.items():
    vus = 0
    for f in sorted(D.glob(motif)):
        if CADUC.search(f.name):
            continue
        t = sortie.get(f) or f.read_text(encoding='utf-8')
        lien = re.compile(r'<a href="([^"]+)" style="([^"]*text-decoration: underline[^"]*)">' + re.escape(texte) + '</a>')
        n = len(lien.findall(t))
        if not n:
            continue
        vus += 1
        if n != 1:
            refus.append(f'{f.name} : {n} liens « {texte} »')
        vue = 'viewBox' if ' viewBox="0 0 24 24"' in t else 'sc-camel-view-box'

        def ligne(m):
            taille = re.search(r'font-size: ([^;]+);', m[2])[1]
            couleur = re.search(r'(?:^|; )color: ([^;]+);', m[2])[1]
            large = 'flex-basis: 100%; ' if 'flex-basis: 100%' in m[2] else ''
            bord = 'margin-top: 8px; border-top: 1px solid #E7E1DA; ' if filet else ''
            if texte == 'Voir vos envois':
                bord = bord.replace('margin-top: 8px; ', '')
            return (f'<a href="{m[1]}" style="{large}min-height: 52px; box-sizing: border-box; padding: 8px 4px 8px 0; {bord}display: flex; align-items: center; '
                    f'justify-content: space-between; gap: 12px; font-size: {taille}; font-weight: 700; line-height: 1.3; color: {couleur}; text-decoration: none"><span>{texte}</span>'
                    f'<svg width="20" height="20" {vue}="0 0 24 24" fill="none" stroke="{trait}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink: 0"><path d="M9 5l7 7-7 7"></path></svg></a>')
        sortie[f] = lien.sub(ligne, t)
    if vus != attendu:
        refus.append(f'« {texte} » : {vus} planches, {attendu} attendues')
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
