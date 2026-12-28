#!/usr/bin/env python3
"""« Ficolia fait une pause », variante A (TE212-E9, cas 2 ; porteuse, 28/12 : « a »). Pour la session principale.
Modifie le gabarit « sans verdict » dans toutes les planches qui le portent. Refuse d'écrire si une seule ne correspond pas.
Usage : python3 -I appliquer-pause.py <dossier-des-planches>            (essai, n'écrit rien)
        python3 -I appliquer-pause.py <dossier-des-planches> --ecrire"""
import glob, os, re, sys

def un(s, a, b):
    if s.count(a) != 1: raise ValueError(f'{s.count(a)} fois : {a[:70]}')
    return s.replace(a, b)

def transformer(s):
    d, f = s.index('<sc-if value="{{isService}}"'), s.index('<sc-if value="{{isAttente}}"')
    b, reste = s[d:f], s[f:]
    carte = re.search(r'<section aria-label="Scan en attente".*?</section>', reste, re.S).group(0)
    if b.count(' Votre historique reste consultable.') != 2: raise ValueError('phrase « historique »')
    b = b.replace(' Votre historique reste consultable.', '')
    i = b.index('<div style="flex-shrink: 0; margin: auto 20px 34px 20px')
    b = b[:i] + carte + '\n</div>\n</sc-if>\n'
    s = s[:d] + b + reste
    s = un(s, "// Barre d'onglets partout, sauf quand l'application est indisponible (décision 78).",
           "// Barre d'onglets partout, y compris pendant une pause (porteuse, 28/12, « a » ; TE212-E9) : le téléphone répond toujours\n      // pour les produits de son catalogue (TE28-D35). Révise la décision 78 pour cet écran.")
    return un(s, 'showNav: i !== 5,', 'showNav: true,')

def main():
    neuf, erreurs = {}, []
    for p in sorted(glob.glob(os.path.join(sys.argv[1], '*.dc.html'))):
        s = open(p, encoding='utf-8', newline='').read()
        if 'Ficolia fait une pause.&nbsp;' not in s or '{{isService}}' not in s: continue
        if 'showNav: true,' in s: print('déjà à jour :', os.path.basename(p)); continue
        try: neuf[p] = transformer(s)
        except ValueError as e: erreurs.append(f'{os.path.basename(p)} : {e}')
    print(len(neuf), 'planches prêtes ;', len(erreurs), 'refusées'); print('\n'.join(erreurs))
    if erreurs or not neuf: sys.exit(1)
    if '--ecrire' in sys.argv:
        for p, s in neuf.items(): open(p, 'w', encoding='utf-8', newline='').write(s)
        print('écrit :', ' '.join(os.path.basename(p) for p in neuf))
main()
