#!/usr/bin/env python3
"""Lot 35, remarque 3 : le volet du « i » montre les quatre niveaux dans l'ordre, celui du produit mis en avant, puis « Méthode ».

Titre : « Les quatre niveaux » (PROPOSITION). Retirés du volet : le titre du lot 5, l'explication « Le niveau dépend des ingrédients… »,
« Ce niveau porte sur la composition… », « La liste des ingrédients indique… », et dans E7-Verdict la place réservée « [Pour une huile
essentielle pure…] ». Gardés : la phrase du coffret et de la palette (remarque 22), « Méthode », « Fermer ».
Libellés et couleurs : lus dans le code de chaque planche ; un changement (remarques 2 et 6) suivra tout seul.
Usage : python3 -I lot-35.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 56 planches. Les planches « Ecrans caducs » sont laissées.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
LISTE = ('<ol style="list-style: none; margin: 4px 0; padding: 0; display: flex; flex-direction: column; gap: 4px">\n'
         '<sc-for list="{{volet.niveaux}}" as="n" hint-placeholder-count="4">\n'
         '<li aria-current="{{n.actuel}}" style="min-height: 44px; box-sizing: border-box; padding: 8px 12px; border-radius: 14px; background: {{n.fond}}; color: {{n.encre}}; display: flex; align-items: center; gap: 12px">'
         '<span aria-hidden="true" style="flex-shrink: 0; width: 20px; height: 20px; box-sizing: border-box; border-radius: 999px; background: {{n.couleur}}; border: {{n.bord}}"></span>'
         '<span style="min-width: 0; display: flex; flex-direction: column; gap: 1px"><span style="font-size: {{fs.row}}; font-weight: {{n.graisse}}; line-height: 1.3">{{n.libelle}}</span>'
         '<sc-if value="{{n.ici}}" hint-placeholder-val="{{ false }}"><span style="font-size: {{fs.small}}; line-height: 1.3">Ce produit</span></sc-if></span></li>\n'
         '</sc-for>\n</ol>\n')
INTRO = re.compile(r'<p style="[^"]*">\{\{volet\.intro\}\}</p>\n'
                   r'<sc-if value="\{\{volet\.niveau\}\}"[^>]*>\n<p [^\n]*\{\{volet\.niveau\}\}</p>\n</sc-if>\n'
                   r'<sc-if value="\{\{volet\.liste\}\}"[^>]*>\n<p [^\n]*</p>\n</sc-if>\n')
VOLET = re.compile(r'volet: \{ intro: (?:i|lvl) === 3 \? [^\n]*\n\s*titre: [^\n]*liste: (i|lvl) >= 1 \}')
COMM = re.compile(r'( *)// La phrase du « i » \(porteuse, 29/12[^\n]*\n')
NIV = re.compile(r' *var NIV = [^\n]*\n')
refus, sortie = [], {}
for f in sorted(D.glob('*.dc.html')):
    if CADUC.search(f.name):
        continue
    t = f.read_text(encoding='utf-8')
    if '{{volet.titre}}' not in t:
        continue
    pal = 'pal' if re.search(r'var pal = ', t) else 'PAL' if re.search(r'var PAL = \[', t) else ''
    lib = 'LIB' if 'var LIB = [' in t else 'LABELS' if 'var LABELS = [' in t else ''
    t, a = INTRO.subn(lambda m: LISTE, t)

    def volet(m):
        v = m[1]
        return ("volet: { titre: " + ("incomplet ? '' : 'Les quatre niveaux'" if v == 'lvl' else "'Les quatre niveaux'") + ',\n'
                f"        niveaux: {lib}.map(function (libelle, k) {{ var l = {pal}[k], ici = k === {v}; return {{ libelle: libelle, ici: ici, actuel: ici ? 'true' : 'false', couleur: ici ? l.fg : l.bg,\n"
                "          fond: ici ? l.bg : 'transparent', encre: ici ? l.fg : '#321C31', graisse: ici ? 700 : 400, bord: ici ? '0' : '1px solid rgba(0,0,0,0.3)' }; }) }")
    t, b = VOLET.subn(volet, t)
    t, c = COMM.subn(lambda m: m[1] + "// Le « i » situe le verdict : les quatre niveaux, celui du produit mis en avant (porteuse, 01/01 : « Partez sur l'option 1 »).\n", t)
    t, d = NIV.subn('', t)
    if (a, b, c, d) != (1, 1, 1, 1) or not pal or not lib or 'NIV[' in t or re.search(r'volet\.(intro|niveau\b|liste|couleur)', t):
        refus.append(f'{f.name} : {a} {b} {c} {d} {pal} {lib}')
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 56:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
