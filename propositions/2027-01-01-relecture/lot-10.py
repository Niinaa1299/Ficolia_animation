#!/usr/bin/env python3
"""Lot 10, remarques 19 et 51 : un écran par teinte (palette) et par élément (coloration), sans mémoire.

Constat de la porteuse, en lecture sur le canevas : chaque teinte ouvre « Teinte 1 ».
Les trois lignes menaient à une même planche, qui gardait la première teinte touchée.
Désormais : <...>Liste = 2 (inchangée au premier regard), <...>Liste1 = 1, <...>Liste3 = 3.

Usage : python3 -I lot-10.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas.
9 planches modifiées, 8 créées. Remarque 51 : « élément » laisse la place aux mots de la coloration. canvas.json, noms.json et le plan restent à faire à part.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
NIV = {'1': '1 · Composition sans signal identifié', '2': '3 · Composition préoccupante', '3': '2 · Composition à signal modéré'}
refus, sortie = [], {}


def un(nom, t, avant, apres, n=1):
    if t.count(avant) != n:
        refus.append(f'{nom} : {t.count(avant)} fois au lieu de {n} : {avant[:70]}')
    return t.replace(avant, apres)


for voie in ('Verdict', 'Allaitement'):
    for art, mot in (('Palette', 'teinte'), ('Kit', 'produit')):
        liste = f'E3-{voie}-{art}Liste'
        mere = f'E3-{voie}-{art}.dc.html'
        # 1. Les trois lignes : chacune vers son écran.
        t = (D / mere).read_text(encoding='utf-8')
        for k in '123':
            motif = re.compile(r'<a href="' + liste + r'\.dc\.html" (?:sc-camel-on-click|onClick)="\{\{teinte' + k + r'\}\}"')
            if len(motif.findall(t)) != 1:
                refus.append(f'{mere} : ligne {k} introuvable')
            t = motif.sub(f'<a href="{liste}{"" if k == "2" else k}.dc.html"', t)
            t, c = re.subn(r"\n      teinte" + k + r": function \(\) \{ try \{ sessionStorage\.setItem\('ficolia-(?:palette|kit)', '" + k + r"'\); \} catch \(e\) \{\} \},", '', t)
            if c != 1:
                refus.append(f'{mere} : mémoire {k} introuvable')
        t, c = re.subn(r"\n      // [^\n]*notée? pour l'écran suivant\.", '', t)
        if c != 1:
            refus.append(f'{mere} : commentaire introuvable')
        sortie[mere] = t
        # 2. L'écran d'une liste : sans mémoire, puis ses deux copies.
        nom = liste + '.dc.html'
        t = (D / nom).read_text(encoding='utf-8')
        t, c = re.subn(r"\n    // La liste touchée[^\n]*\n    try \{ if \(window\.__fxpTeinte[^\n]*\n    if \(window\.__fxpTeinte[^\n]*", '', t)
        if c == 0:
            t, c = re.subn(r"\n    //[^\n]*\n    try \{ if \(window\.__fxpTeinte[^\n]*\n    if \(window\.__fxpTeinte[^\n]*", '', t)
        if c != 1 or '__fxpTeinte' in t:
            refus.append(f'{nom} : mémoire introuvable')
        defaut = f'&quot;default&quot;:&quot;{NIV["2"]}&quot;'
        sortie[nom] = t
        for k in '13':
            neuf = f'{liste}{k}.dc.html'
            if (D / neuf).exists():
                refus.append(f'{neuf} existe déjà')
            u = un(nom, t, defaut, f'&quot;default&quot;:&quot;{NIV[k]}&quot;')
            u = un(nom, u, f"'{nom}'", f"'{neuf}'", 2)
            u, c = re.subn(r'(<title>[^<]*)</title>', rf'\1, {mot} {k}</title>', u)
            if c != 1:
                refus.append(f'{nom} : titre')
            sortie[neuf] = u

# 3. Remarque 51 : sur la coloration, les mots du produit au lieu d'« élément » (PROPOSITION).
for nom in ('E3-Verdict-Kit', 'E3-Allaitement-Kit', 'E3-Produit-Kit', 'E3-Verdict-KitListe', 'E3-Verdict-KitListe1',
            'E3-Verdict-KitListe3', 'E3-Allaitement-KitListe', 'E3-Allaitement-KitListe1', 'E3-Allaitement-KitListe3'):
    f = nom + '.dc.html'
    t = sortie.get(f) or (D / f).read_text(encoding='utf-8')
    t = un(f, t, '3 éléments', '3 produits')
    if nom in ('E3-Verdict-Kit', 'E3-Allaitement-Kit'):
        t = un(f, t, "Ce niveau est celui de l'élément le plus défavorable.",
               'Ce niveau est celui de la crème colorante, le produit le plus défavorable des trois.')
    sortie[f] = t

print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for n, t in sortie.items():
        (D / n).write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
