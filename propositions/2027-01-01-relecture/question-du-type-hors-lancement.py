#!/usr/bin/env python3
"""Remarque 14 (porteuse, 01/01/2027, fil 070299be : « plus tard = au meme moment que la liste collée : fonctionnalité a integrer la premire
mise à jour de l'app »). Aucun écran du lancement ne mène plus à la question du type de produit. Depuis la racine du dépôt :
  python3 -I propositions/2027-01-01-relecture/question-du-type-hors-lancement.py <dossier-des-planches> [--ecrire]
Essai par défaut ; rien n'est écrit si un seul compte ne correspond pas. Les listes R et D gardent leurs entrées : aucun index ne bouge.
Pour remettre la fonctionnalité : annuler le commit qui a passé ce script."""
import glob, os, re, sys
TYPE = {'E3-Question', 'E3-Question-Recherche', 'E3-QuestionSuggeree', 'E3-QuestionSuggeree-Recherche', 'E3-Produit-Type', 'E3-Produit-TypeAutre',
  'E3-Produit-TypeAPreciser', 'E5-Historique-TypeAPreciser'}
APRES = TYPE | {'E2-Recherche-ListeA', 'E2-Recherche-ListeC', 'E2-Liste-Coller', 'E2-Liste-Type',
  'E2-Liste-Produit', 'E2-Liste-Verdict', 'E2-Liste-Allaitement'}
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]$')
def un(s, a, b='', n=1):
    if s.count(a) != n: raise ValueError(f'{s.count(a)} fois au lieu de {n} : {a[:90]}')
    return s.replace(a, b)
def bloc(s, cle, n=1):
    r = re.compile(r'<sc-if value="\{\{' + cle + r'\}\}"[^>]*>\n(?:<a [^\n]*</a>\n)+</sc-if>\n')
    if len(r.findall(s)) != n: raise ValueError(f'bloc {cle} : {len(r.findall(s))}')
    return r.sub('', s)
def option(s, nom): return un(s, '&quot;' + nom + '&quot;,')
def scanner(s):
    s = bloc(bloc(s, 'toQuestion'), 'toSuggere')
    s = option(option(s, 'Produit reconnu, question du type (option b)'), 'Produit reconnu, type suggéré (piste a)')
    s = un(s, '      toQuestion: res === R[9],\n'); s = un(s, "      toSuggere: res === 'Produit reconnu, type suggéré (piste a)',\n")
    a = '    // Option (b) des produits reconnus (D-113, B1) : la question du type'
    return un(s, a, "    // La question du type sort du lancement (porteuse, 01/01, fil 070299be) : ses deux résultats ne sont plus proposés ; R garde les entrées.\n" + a)
def recherche(s):
    o = 'Catalogue évalué et produits reconnus, option (b)'
    s = bloc(s, 'selQuestion'); s = un(s, ',&quot;' + o + '&quot;]', ']')
    return un(s, '      selQuestion: !sel.ev && optB,\n')
def historique(s): return option(bloc(s, 'selTypeAP'), 'Un produit dont le type est à préciser')
def verdict(s):
    for n in ('TypeAPreciser', 'TypeAutre'):
        s = un(s, f'<a href="E3-Produit-{n}.dc.html" aria-label="Retour au produit"', '<a href="E3-Produit-Incomplet.dc.html" aria-label="Retour au produit"')
    return s
REGLES = [('toQuestion', 12, scanner), ('selQuestion', 6, recherche), ('selTypeAP', 11, historique), ('{{retTypeNP}}', 9, verdict)]
def main():
    src = {f: open(f, encoding='utf-8', newline='').read() for f in sorted(glob.glob(sys.argv[1] + '/*.dc.html'))}
    L = [f for f in src if (n := os.path.basename(f)[:-8]) not in APRES and not n.startswith('E0-') and not CADUC.search(n)]
    neuf, err = {}, []
    for cle, n, regle in REGLES:
        H = [f for f in L if cle in src[f]]; print(regle.__name__, len(H))
        if len(H) != n: err.append(f'{regle.__name__} : {len(H)} au lieu de {n}')
        for f in H:
            try: neuf[f] = regle(neuf.get(f, src[f]))
            except ValueError as e: err.append(f'{os.path.basename(f)} : {e}')
    reste = [os.path.basename(f) for f in L if re.search(r'href="(?:' + '|'.join(sorted(TYPE)) + r')\.dc\.html', neuf.get(f, src[f]))]
    print(len(neuf), 'planches prêtes ;', len(err), 'refus', err[:8], '; liens restants vers la question du type :', reste)
    if err or reste: sys.exit(1)
    if '--ecrire' in sys.argv:
        for f, s in neuf.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
main()
