#!/usr/bin/env python3
"""Remarque 6 : nouveaux vert, jaune et orange de verdict, choisis par la porteuse le 01/01/2027 (jaune : « #FFE100, presque le même » ; vert : « #5CC46A, franc et doux / lui », après avoir vu #3DB85A ; orange : « on change le orange on n'éclarcit très très legerment », puis « Appliquer la nuance 1 »).

Vert #96F7C5 -> #5CC46A, jaune #FFCC00 -> #FFE100, orange #FF7A1A -> #FF8126, et leurs teintes pâles de la jauge (35 % de la couleur, 65 % de blanc). Rouge inchangé.
Écart : le vert est plus foncé que le jaune ; VERROU-4 (chaque niveau plus foncé que le précédent) n'est plus respecté. Revient sur D-107 et sur le choix du 28/12.
E0-Fondations : mesures et limites réécrites. E0-Trace-1 : l'historique garde l'ancienne palette, la nouvelle est ajoutée.
Usage : python3 -I couleurs-verdict.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 76 planches. Les planches « Ecrans caducs » sont laissées.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
COUL = {'#96F7C5': '#5CC46A', '#FFCC00': '#FFE100', '#DAFCEB': '#C6EACB', '#FFEDA6': '#FFF4A6', '#FF7A1A': '#FF8126', '#FFD0AF': '#FFD3B3'}
VIEUX = re.compile('|'.join(COUL), re.I)
ATTENDU = 76
# remplacements de texte, faits avant les couleurs ; chacun doit se trouver une seule fois
TEXTES = {
    'E0-Fondations.dc.html': [
        ('palette du 28/12 (vert éclairci)', 'palette du 01/01/2027'),
        ('Texte #1A1A1A · 13,6:1</span><span>Luminance 0,770', 'Texte #1A1A1A · 7,9:1</span><span>Luminance 0,428'),
        ('Texte #1A1A1A · 11,5:1</span><span>Luminance 0,644', 'Texte #1A1A1A · 13,3:1</span><span>Luminance 0,751'),
        ('Texte #1A1A1A · 6,7:1 (blanc : 2,6:1)</span><span>Luminance 0,353', 'Texte #1A1A1A · 7,0:1 (blanc : 2,5:1)</span><span>Luminance 0,371'),
        ('Le blanc ne tient pas sur le niveau 3 (2,6:1)', 'Le blanc ne tient pas sur le niveau 3 (2,5:1)'),
        ("Luminance strictement décroissante : 0,770 · 0,644 · 0,353 · 0,119. L'ordre est conservé en simulation de deutéranopie, de protanopie et de tritanopie (VERROU-4).",
         "Luminance : 0,428 · 0,751 · 0,371 · 0,119. Elle n'est plus décroissante : le vert est plus foncé que le jaune. VERROU-4 n'est pas respecté, par le choix de la porteuse du 01/01/2027."),
        ("1,18:1 entre 1 et 2, 1,73:1 entre 2 et 3, 2,38:1 entre 3 et 4. En deutéranopie, la paire la plus proche est 2 et 3.",
         "1,68:1 entre 1 et 2, 1,90:1 entre 2 et 3, 2,49:1 entre 3 et 4. En deutéranopie et en protanopie simulées, la paire la plus proche est 1 et 3, le vert et l'orange."),
        ("C'est sans effet de sécurité parce que le libellé porte le verdict (T-219), mais la limite est à écrire.",
         "Le libellé porte le verdict (T-219) : la couleur ne doit jamais s'afficher sans lui. À tester avec des personnes daltoniennes."),
        ('puis le 28/12 par celle-ci', 'puis le 28/12 par « Vert éclairci » (#96F7C5 · #FFCC00 · #FF7A1A · #C4002F), puis le 01/01/2027 par celle-ci'),
    ],
}
HISTO = 'N1 #96F7C5 · N2 #FFCC00 · N3 #FF7A1A · N4 #C4002F'
# passages d'historique où les anciennes valeurs restent
GARDER = {'E0-Fondations.dc.html': ['(#96F7C5 · #FFCC00 · #FF7A1A · #C4002F)'], 'E0-Trace-1.dc.html': [HISTO]}
AJOUT = {'E0-Trace-1.dc.html': (HISTO, ' (01/01/2027 : N1 devient #5CC46A, N2 devient #FFE100, N3 devient #FF8126)')}

refus, sortie = [], {}
for f in sorted(D.glob('*.dc.html')):
    if CADUC.search(f.name):
        continue
    t = f.read_bytes().decode('utf-8')
    if not VIEUX.search(t):
        continue
    for a, b in TEXTES.get(f.name, []):
        if t.count(a) != 1:
            refus.append(f'{f.name} : {t.count(a)} fois « {a[:60]} »')
        t = t.replace(a, b)
    if f.name in AJOUT:
        a, b = AJOUT[f.name]
        t = t.replace(a, a + b)
    for n, g in enumerate(GARDER.get(f.name, [])):
        if t.count(g) != 1:
            refus.append(f'{f.name} : passage à garder, {t.count(g)} fois')
        t = t.replace(g, f'\0{n}\0')
    t = VIEUX.sub(lambda m: COUL[m[0].upper()], t)
    for n, g in enumerate(GARDER.get(f.name, [])):
        t = t.replace(f'\0{n}\0', g)
    sortie[f] = t
for n in list(TEXTES) + list(AJOUT):
    if D / n not in sortie:
        refus.append(f'{n} : absente ou sans les couleurs attendues')
if len(sortie) != ATTENDU:
    refus.append(f'{len(sortie)} planches, {ATTENDU} attendues')
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_bytes(t.encode('utf-8'))
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
