#!/usr/bin/env python3
"""Remarque 3, proposition 1 : le volet du « i » avec un titre qui dit son sujet. N'écrit que des copies.
Usage : python3 -I remarque-3-generer.py <dossier-des-planches> <dossier-de-sortie>"""
import re, sys
D, O = sys.argv[1:3]
base = open(f'{D}/E1-Verdict.dc.html', encoding='utf-8').read()
NIV = ['1 · Composition sans signal identifié', '2 · Composition à signal modéré', '3 · Composition préoccupante', '4 · Composition incompatible']
def regle(s, cle, val):
    s, k = re.subn(r'(&quot;' + cle + r'&quot;:\{[^}]*?&quot;default&quot;:)(&quot;[^&]*&quot;|true|false)', lambda m: m.group(1) + val, s, count=1)
    assert k == 1, cle
    return s
def un(s, a, b):
    assert s.count(a) == 1, (s.count(a), a)
    return s.replace(a, b)
def planche(i, titre=None):
    s = regle(regle(base, 'niveau', f'&quot;{NIV[i]}&quot;'), 'voletOuvert', 'true')
    if titre:
        s = un(s, 'titre: LIB[i],', f'titre: {titre!r},')
        j = s.index('{{volet.titre}}')
        s = s[:j] + s[j:].replace('>Texte provisoire</span>', '>Titre : Proposition</span>', 1)
    return s
T = 'Pourquoi ce niveau dépend du produit'
T4 = "D'où vient ce niveau"
for nom, s in {'n2-avant': planche(1), 'n2-apres': planche(1, T), 'n4-apres': planche(3, T4)}.items():
    open(f'{O}/{nom}.dc.html', 'w', encoding='utf-8').write(s)
