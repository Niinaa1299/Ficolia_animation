#!/usr/bin/env python3
"""Contrôle de cohérence du 02/01/2027, demandé par la porteuse après la relecture : les mots restés à l'ancienne version.

1. Lexique (E6-Methode-Lexique) : les termes redeviennent ceux des écrans (verdict à mettre à jour, panneau d'ingrédient, cases de l'allaitement).
2. Case « mamelon » des verdicts d'allaitement : les mots retouchés par la porteuse sur EA-Verdict-Spray, sur les autres planches.
3. Ingrédient d'exemple : « inconnu », comme à l'écran, au lieu de « non reconnu » (textes entre crochets seulement).
4. Fondations : zones à toucher de 48 px (porteuse, 25/12/2026).
Usage : python3 -I coherence.py <dossier project> [--ecrire]. Essai par défaut ; refuse tout au premier écart. « Ecrans caducs » laissés.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
LEX = [('Verdict à actualiser</dt>', 'Verdict à mettre à jour</dt>'), ("Il s'affichera après une actualisation.", "Il s'affichera après une mise à jour."),
       ('Ce qui est en cause</dt>', 'Pourquoi est-il signalé ?</dt>'), ("Source de l'évaluation</dt>", 'Source</dt>'),
       ('Zone de tétée non évaluée</dt>', "L'application du produit sur le mamelon n'est pas prise en compte</dt>"),
       ('Zone de tétée évaluée</dt>', 'Produit présent à la tétée pris en compte</dt>'),
       ('Inhalation du produit par le bébé non évaluée</dt>', "Inhalation du produit par le bébé n'est pas prise en compte</dt>"),
       ('Contact rapproché non évalué</dt>', "Dépôt du produit sur la peau du bébé n'est pas pris en compte</dt>")]
FOND = [('Au moins 44 × 44 px.', 'Au moins 48 × 48 px (porteuse, 25/12/2026 ; 44 px auparavant). Les écrans y passent avec le lot du style.')]
MAM = ("sujetA: 'Application du produit sur le mamelon'", "sujetA: 'L\\'application du produit sur le mamelon'")
EX = re.compile(r"\[(Ingrédient non reconnu — exemple|Fonctions — inconnues : ingrédient non reconnu|Aucune source : ingrédient non reconnu)\]")
refus, sortie, nb = [], {}, {'lexique': 0, 'mamelon': 0, 'exemple': 0, 'fondations': 0}
for f in sorted(D.glob('*.dc.html')):
    if CADUC.search(f.name):
        continue
    o = t = f.read_bytes().decode('utf-8')
    for nom, paires, cle in (('E6-Methode-Lexique', LEX, 'lexique'), ('E0-Fondations', FOND, 'fondations')):
        if f.name == nom + '.dc.html':
            for a, b in paires:
                if t.count(a) != 1:
                    refus.append(f'{f.name} : {t.count(a)} × {a}')
                t = t.replace(a, b); nb[cle] += 1
    n = t.count(MAM[0])
    if n:
        t = t.replace(*MAM); nb['mamelon'] += 1
    if EX.search(t):
        t = EX.sub(lambda m: m[0].replace('non reconnu', 'inconnu'), t); nb['exemple'] += 1
    if t != o:
        sortie[f] = t
print(len(sortie), 'planches,', len(refus), 'refus', nb)
for r in refus:
    print('  refus :', r)
if refus:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_bytes(t.encode('utf-8'))
    print('écrit')
