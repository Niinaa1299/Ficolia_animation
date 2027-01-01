#!/usr/bin/env python3
"""Lot 6 de la relecture, remarque 4 : le même voile gris derrière les bulles de prise en main, et la bulle de l'échelle sous l'échelle, qui
reste en couleurs (porteuse, 01/01, fil 4686883d : « ok », puis « on ne retire pas le i il sera juste mieux utilisé en termes de contenu /
allez met à jour »). Depuis la racine du dépôt :
  python3 -I propositions/2027-01-01-relecture/lot-6.py <dossier-des-planches> [--ecrire]
Remarque 5 : la recherche sans résultat, « la place vide » animée (porteuse, fil 5f185199 : « et avec une animation minimaliste ? » en
conversation, puis « alors ? »), lue dans lot-6-recherche.html. Dessin à reprendre dans la phase de design.
Essai par défaut. Neuf planches : les sept du gabarit de la recherche, E1-Aide-Echelle et E1-Aide-Scan. E1-Aide-Info (gris), -Historique et -Menu (voile) le font déjà."""
import os, sys
VOILE = '<button type="button" tabindex="-1" sc-camel-on-click="{{fermerAide}}" aria-label="Fermer le conseil" style="position: absolute; z-index: 4; inset: 0; width: 100%; height: 100%; padding: 0; border: 0; background: rgba(30,26,30,0.38); cursor: pointer; transform: none"></button>\n'
def un(s, a, b):
    if s.count(a) != 1: raise ValueError(f'{s.count(a)} fois au lieu de 1 : {a[:80]}')
    return s.replace(a, b)
def echelle(s):
    BULLE = '<sc-if value="{{aideInfo}}" hint-placeholder-val="{{ true }}">\n'
    s = un(s, BULLE, BULLE + VOILE)
    # L'échelle passe au-dessus du voile, sur fond blanc ; « position: relative » et « z-index » seulement tant que la bulle est là.
    s = un(s, 'aria-label="Niveau {{rang}} sur 4" style="width: 76px; flex-shrink: 0; display: flex; justify-content: center"',
      'aria-label="Niveau {{rang}} sur 4" style="width: 76px; flex-shrink: 0; display: flex; justify-content: center; position: relative; z-index: {{echelleZ}}; border-radius: 14px; background: #FFFFFF; box-shadow: {{echelleHalo}}"')
    s = un(s, 'left: {{bulle.left}}px; bottom: calc({{bulle.bottom}}px + var(--vt-h, 844px) - 844px + clamp(0px, 844px - var(--vt-h, 844px), 45px)); width: 260px',
      'right: {{bulle.right}}px; top: calc({{bulle.top}}px - clamp(0px, 844px - var(--vt-h, 844px), 45px)); width: 260px')
    s = un(s, 'left: {{bulle.pointe}}px; bottom: -8px; width: 14px; height: 14px; box-sizing: border-box; background: #FFFFFF; border-right: 1px solid #E7E1DA; border-bottom: 1px solid #E7E1DA;',
      'right: {{bulle.pointe}}px; top: -8px; width: 14px; height: 14px; box-sizing: border-box; background: #FFFFFF; border-left: 1px solid #E7E1DA; border-top: 1px solid #E7E1DA;')
    s = un(s, '{ left: 110, bottom: 555, pointe: 206 } : { left: 118, bottom: 482, pointe: 229 };', '{ right: 20, top: 324, pointe: 40 } : { right: 12, top: 392, pointe: 17 }; // sous l\'échelle (remarque 4, 01/01)')
    L = '{{texteInfo}}</p>\n<div style="display: flex; align-items: center;'
    s = un(s, L, L.replace('display: flex;', 'display: flex; flex-wrap: wrap;'))
    a = "    v.fermerAide = function () { self.setState({ aideVue: true }); };\n"
    return un(s, a, a + "    v.echelleZ = v.aideInfo && echelle ? 5 : 'auto'; v.echelleHalo = v.aideInfo && echelle ? '0 0 0 8px #FFFFFF' : 'none';\n")
def scan(s):
    k = '<sc-if value="{{aideRech}}" hint-placeholder-val="{{ true }}">\n'
    s = un(s, k, '<sc-if value="{{aideVoile}}" hint-placeholder-val="{{ true }}">\n' + VOILE + '</sc-if>\n' + k)
    a = "    v.texteHisto = this.props.texteHisto"
    return un(s, a, "    v.aideVoile = v.aideRech || v.aideScan || v.aideHisto || v.aideMenu; // remarque 4, 01/01\n" + a)
RECHERCHE = ['E2-Produit', 'E2-Recherche', 'E2-Recherche-Aucun', 'E2-Recherche-ListeA', 'E2-Recherche-ListeC', 'E2-Recherche-Resultats', 'E2-Recherche-SansCatalogue']
CSS, BLOC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lot-6-recherche.html'), encoding='utf-8').read().split('@@@\n')
def recherche(s):
    a, z = '<sc-if value="{{noResults}}"', '<sc-if value="{{fgChaud}}"'
    if s.count(a) != 1 or s.count(z) != 1 or '.r5-p{' in s: raise ValueError('repères de la recherche introuvables, ou déjà fait')
    s = s[:s.index(a)] + BLOC + s[s.index(z):]
    k = s.index('</style>'); s = s[:k] + CSS + s[k:]
    return un(s, '« Scanner » : s', '«\u00a0Scanner\u00a0»\u00a0: s')
def main():
    neuf, err = {}, []
    for n, r in [('E1-Aide-Echelle', echelle), ('E1-Aide-Scan', scan)] + [(n, recherche) for n in RECHERCHE]:
        f = f'{sys.argv[1]}/{n}.dc.html'
        try: neuf[f] = r(open(f, encoding='utf-8', newline='').read())
        except (ValueError, OSError) as e: err.append(f'{n} : {e}')
    print(len(neuf), 'planches prêtes ;', len(err), 'refus'); print('\n'.join(err))
    if err: sys.exit(1)
    if '--ecrire' in sys.argv:
        for f, s in neuf.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
main()
