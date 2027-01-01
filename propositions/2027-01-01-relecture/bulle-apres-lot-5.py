#!/usr/bin/env python3
"""Bulle du renvoi (remarque 46) : avec le texte sur trois lignes, la carte du produit coupait le bouton « Compris ».
La carte laisse dépasser la bulle tant qu'elle est ouverte. À lancer après lot-5.py :
  python3 -I bulle.py <dossier-des-planches> [--ecrire]"""
import glob, os, sys
A = 'border-radius: 24px; background: #FAF8F4; overflow: hidden; display: flex; flex-direction: column'
B = 'border-radius: 24px; background: #FAF8F4; overflow: {{carteOverflow}}; position: relative; z-index: {{carteZ}}; display: flex; flex-direction: column'
C = '      conseilRond: '
# Le bas de la carte garde ses coins arrondis quand la carte ne coupe plus.
D = 'padding: 12px 14px 12px 18px; border-top: {{card.sep}}; background: #FFFFFF; '
def main():
    err, neuf = [], {}
    for f in sorted(glob.glob(sys.argv[1] + '/*.dc.html')):
        s = open(f, encoding='utf-8', newline='').read()
        if 'Touchez ici pour lire ce que disent les recommandations sur' not in s: continue
        k = s.find(C); z = s.find(',\n', k)
        L = [l for l in s.split('\n') if 'max-height: {{card.maxH}}' in l]
        if len(L) != 1 or L[0].count(A) != 1 or s.count(C) != 1 or s.count(D) != 1 or z < 0: err.append(os.path.basename(f)); continue
        v = s[k + len(C):z]
        s = s.replace(L[0], L[0].replace(A, B)).replace(D, D + 'border-radius: 0 0 23px 23px; '); k = s.find(C)
        neuf[f] = s[:k] + f"      carteOverflow: ({v}) ? 'visible' : 'hidden', carteZ: ({v}) ? 3 : 'auto',\n" + s[k:]
    print(len(neuf), 'planches prêtes ;', len(err), 'refus', err)
    if err or len(neuf) != 16: sys.exit(1)
    if '--ecrire' in sys.argv:
        for f, s in neuf.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
main()
