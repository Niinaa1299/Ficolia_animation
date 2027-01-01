#!/usr/bin/env python3
"""Lot 7 de la relecture : la liste collée, remarques 9, 10 et 11 (porteuse, 01/01 : « ok » dans les trois fils, puis « tu attends quoi pour
modifier ? allez modifie », fil ae039afe, et « allez modifie », fil 5c2bed90). Depuis la racine du dépôt :
  python3 -I propositions/2027-01-01-relecture/lot-7.py <dossier-des-planches> [--ecrire]
Essai par défaut ; rien n'est écrit si une seule des cinq planches E2-Liste-* ne correspond pas."""
import sys
def un(s, a, b):
    if s.count(a) != 1: raise ValueError(f'{s.count(a)} fois au lieu de 1 : {a[:80]}')
    return s.replace(a, b)
L = lambda t, t2='14px': f'<span style="font-size: {t2}; line-height: 1.3; color: #6E5A6B">{t}</span>\n'
P = '<p style="margin: 0; font-size: 15px; line-height: 1.45; color: #6E5A6B; text-wrap: pretty">'
PHRASE = "Le verdict portera sur la liste telle que vous l'avez collée."
def coller(s):  # 9 : une phrase, au-dessus du bouton (à la place de la ligne vide)
    s = un(s, P + PHRASE + ' Quand vous aurez le produit en main, vous pourrez aussi le scanner.</p>\n', '')
    return un(s, P + '<br></p>\n', P + PHRASE + '</p>\n')
NOM = '<span style="font-size: 17px; font-weight: 700; line-height: 1.25">Nom indiqué : Lait corps douceur</span>\n'
def type_(s): return un(s, NOM, L('Nom indiqué') + NOM.replace('Nom indiqué : ', ''))
def produit(s):
    s = un(s, 'line-height: 1.2; text-wrap: balance">Nom indiqué : Lait corps douceur</h1>\n', 'line-height: 1.2; text-wrap: balance"><span style="display: block; margin-bottom: 4px; font-size: 14px; font-weight: 400; line-height: 1.3; color: #6E5A6B">Nom indiqué</span>Lait corps douceur</h1>\n')
    return un(s, '<p style="margin: 0; font-size: 16px; color: #6E5A6B">Marque indiquée : Marque exemple · lait corps · 7 ingrédients</p>\n',
      '<p style="margin: 0; font-size: 16px; line-height: 1.4; color: #6E5A6B">Marque indiquée : <span style="font-weight: 700; color: #321C31">Marque exemple</span></p>\n<p style="margin: 0; font-size: 16px; line-height: 1.4; color: #6E5A6B">Type choisi : <span style="font-weight: 700; color: #321C31">lait corps</span></p>\n')
LG = lambda t: '<span style="font-size: {{fs.small}}; line-height: 1.3; color: #6E5A6B">' + t + '</span>\n'
def verdict(s):
    a = '<span style="font-size: {{fs.row}}; font-weight: 700; line-height: 1.25">Nom indiqué : Lait corps douceur</span>\n'
    s = un(s, a, LG('Nom indiqué') + a.replace('Nom indiqué : ', ''))
    return un(s, LG('Marque exemple · lait corps · 7 ingrédients'), LG('Marque exemple') + LG('Type choisi : lait corps'))
def allaitement(s):
    s = un(s, "nom: 'Nom indiqué : Lait corps douceur', marque: 'Marque exemple · lait corps · 7 ingrédients'", "nom: 'Lait corps douceur', marque: 'Marque exemple'")
    a = '<span style="font-size: {{fs.row}}; font-weight: 700; line-height: 1.25">{{nom}}</span>\n'
    return un(un(s, a, LG('Nom indiqué') + a), LG('{{marque}}'), LG('{{marque}}') + LG('Type choisi : lait corps'))
def main():
    neuf, err = {}, []
    for n, r in (('Coller', coller), ('Type', type_), ('Produit', produit), ('Verdict', verdict), ('Allaitement', allaitement)):
        f = f'{sys.argv[1]}/E2-Liste-{n}.dc.html'
        try: neuf[f] = r(open(f, encoding='utf-8', newline='').read())
        except (ValueError, OSError) as e: err.append(f'{n} : {e}')
    print(len(neuf), 'planches prêtes ;', len(err), 'refus'); print('\n'.join(err))
    if err: sys.exit(1)
    if '--ecrire' in sys.argv:
        for f, s in neuf.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
main()
