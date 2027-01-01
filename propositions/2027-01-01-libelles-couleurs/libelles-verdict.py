#!/usr/bin/env python3
"""Remarque 2 : les quatre libellés de verdict, jeu 2, choisi par la porteuse le 01/01/2027 (« jeu 2 »). PROPOSITIONS, à relire par la toxicologue et la juriste.

Composition sans signal identifié -> Composition à signal faible ; à signal modéré : inchangé ; préoccupante -> à signal élevé ; incompatible -> à signal critique.
Partout où le libellé s'affiche ou sert de réglage, plus la phrase de la bulle de l'échelle (E1-Aide-Echelle, E1-Aide-Info). Revient sur D-103.
Laissés : « Aucun signal identifié » (l'état d'un ingrédient, pas un verdict) ; les définitions du lexique ; E0-Trace-2 garde l'historique et reçoit la nouvelle mention.
Usage : python3 -I libelles-verdict.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 76 planches. Les planches « Ecrans caducs » sont laissées.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
LIB = {'Composition sans signal identifié': 'Composition à signal faible', 'Composition préoccupante': 'Composition à signal élevé', 'Composition incompatible': 'Composition à signal critique'}
VIEUX = re.compile('|'.join(LIB))
BULLE = re.compile(r'«(\s)sans signal identifié(\s)»(\s)à(\s)«(\s)incompatible(\s)»')
BULLES = {'E1-Aide-Echelle.dc.html', 'E1-Aide-Info.dc.html'}
ATTENDU = 76
TRACE = 'E0-Trace-2.dc.html'
LIGNE = '<span>1 · Composition sans signal identifié — 2 · Composition à signal modéré — 3 · Composition préoccupante — 4 · Composition incompatible.'
NIV4 = '<span>« Composition incompatible » est soumis à la juriste : qualificatif absolu, y compris pour un niveau 4 obtenu par calcul.'
AJOUTS = [(LIGNE, ' 01/01/2027, choix de la porteuse, à relire par la toxicologue et la juriste : 1 · Composition à signal faible — 2 · Composition à signal modéré — 3 · Composition à signal élevé — 4 · Composition à signal critique.'),
          (NIV4, ' 01/01/2027 : remplacé par « Composition à signal critique » ; la question est à reposer sur ce libellé.')]

refus, sortie = [], {}
for f in sorted(D.glob('*.dc.html')):
    if CADUC.search(f.name):
        continue
    t = f.read_bytes().decode('utf-8')
    if not VIEUX.search(t):
        if BULLE.search(t):
            refus.append(f'{f.name} : bulle sans libellé')
        continue
    if f.name == TRACE:
        for a, b in AJOUTS:
            if t.count(a) != 1 or b in t:
                refus.append(f'{f.name} : ligne d\'historique inattendue ou déjà complétée')
            t = t.replace(a, a + b)
        sortie[f] = t
        continue
    for a in LIB:
        if a not in t:
            refus.append(f'{f.name} : « {a} » absent')
    t = VIEUX.sub(lambda m: LIB[m[0]], t)
    t, n = BULLE.subn(r'«\1signal faible\2»\3à\4«\5signal critique\6»', t)
    if (n > 0) != (f.name in BULLES):
        refus.append(f'{f.name} : {n} phrases de bulle')
    if re.search(r'(?<!Aucun )(?<!aucun )signal identifié', t) or re.search(r'«\s*incompatible', t):
        refus.append(f'{f.name} : reste un ancien libellé')
    sortie[f] = t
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
