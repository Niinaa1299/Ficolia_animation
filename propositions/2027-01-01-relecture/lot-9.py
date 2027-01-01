#!/usr/bin/env python3
"""Lot 9 de la relecture, remarque 1 : le lien « Ce que la liste ne dit pas » quitte toutes les listes d'ingrédients ; ses deux phrases restent
dans « À propos et méthode » (porteuse, 01/01, en conversation : « ce que la liste ne dit : ou est son contenu ? j'ai supprimé la ligne elle
n'avait rien à faire la bas » ; elle l'a retiré elle-même de E1-Ingredients, sur la page). Depuis la racine du dépôt :
  python3 -I propositions/2027-01-01-relecture/lot-9.py <dossier-des-planches> [--ecrire]
Essai par défaut. 17 planches, ou 16 si sa retouche est déjà au dépôt."""
import glob, os, re, sys
LIEN = re.compile(r'(<!-- CT34-P1 et CT34-P2 sont dans[^\n]*-->\n)<a href="E6-Methode\.dc\.html"[^>]*>Ce que la liste ne dit pas</a>\n')
NOTE = "<!-- CT34-P1 et CT34-P2 sont dans « À propos et méthode », sans lien ici (porteuse, 01/01 : « elle n'avait rien à faire la bas »). À signaler à l'avocat. -->\n"
def main():
    neuf, err = {}, []
    for f in sorted(glob.glob(sys.argv[1] + '/*.dc.html')):
        s = open(f, encoding='utf-8', newline='').read()
        if 'Ce que la liste ne dit pas</a>' not in s: continue
        t, n = LIEN.subn(NOTE, s)
        if n == 1: neuf[f] = t
        else: err.append(os.path.basename(f))
    print(len(neuf), 'planches prêtes ;', len(err), 'refus', err)
    if err or len(neuf) not in (16, 17): sys.exit(1)
    if '--ecrire' in sys.argv:
        for f, s in neuf.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
main()
