#!/usr/bin/env python3
"""Remarque 49 : le panneau d'un ingrédient (allaitement), hiérarchie refaite. N'écrit que des copies.
Usage : python3 -I remarque-49-generer.py <dossier-des-planches> <dossier-de-sortie>"""
import sys
D, O = sys.argv[1:3]
s = open(f'{D}/EA-Ingredients-Baume.dc.html', encoding='utf-8').read()
i = s.index('aria-label="Détail de l\'ingrédient"')
def un(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:80]); return t.replace(a, b)
p0 = s.index('<div style="display: flex; flex-direction: column; gap: 4px">\n<h3', i)   # « Fonction cosmétique »
p1 = s.index('<div style="display: flex; flex-direction: column; gap: 8px">\n<h3', p0)   # « Ce qui est en cause »
p2 = s.index('<div style="display: flex; flex-direction: column; gap: 4px">\n<h3', p1)   # « Source de l'évaluation »
p3 = s.index('<sc-if value="{{showStatus}}"', p2)
haut = un(s[i:p0], '{{sel.inci}}</h2>\n', '{{sel.inci}}</h2>\n<p style="margin: -2px 0 0 0; font-size: 15px; line-height: 1.4; color: #6E5A6B; text-wrap: pretty">{{sel.courant}} · {{sel.fonctions}}</p>\n')
haut = un(haut, 'font-size: 21px; font-weight: 700; line-height: 1.2; overflow-wrap: anywhere', 'font-size: 24px; font-weight: 700; line-height: 1.2; letter-spacing: -0.3px; overflow-wrap: anywhere')
haut = un(haut, 'flex-direction: column; gap: 14px">', 'flex-direction: column; gap: 20px">')
cause = ('<div style="display: flex; flex-direction: column; border-top: 1px solid #E7E1DA; padding-top: 18px">\n'
 '<h3 style="margin: 0 0 2px 0; font-size: 18px; font-weight: 700; line-height: 1.3">Ce qui est en cause</h3>\n'
 '<sc-for list="{{ sel.routes }}" as="r" hint-placeholder-count="1">\n'
 '<div style="padding: 14px 0; border-bottom: 1px solid #E7E1DA; display: flex; flex-direction: column; gap: 3px">\n'
 '<span style="font-size: 15px; line-height: 1.35; color: #6E5A6B">{{ r.nom }}</span>\n'
 '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty; font-weight: {{ r.fw }}; color: {{ r.color }}">{{ r.texte }}</p>\n</div>\n</sc-for>\n')
k = s.index('<sc-if value="{{sel.showRince}}"', p1)
cause += s[k:p2]
source = ('<details style="margin-top: -14px">\n<summary style="list-style: none; min-height: 48px; display: flex; align-items: center; justify-content: space-between; gap: 12px; font-size: 16px; font-weight: 700; cursor: pointer">Source de l\'évaluation<svg width="22" height="22" sc-camel-view-box="0 0 24 24" fill="none" stroke="#6E5A6B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 9l7 7 7-7"></path></svg></summary>\n'
 '<p style="margin: 0; font-size: 16px; line-height: 1.45; color: #6E5A6B">[Source : nature, référence et date de publication, voie par voie]</p>\n</details>\n')
open(f'{O}/panneau-avant.dc.html', 'w', encoding='utf-8').write(s)
open(f'{O}/panneau-apres.dc.html', 'w', encoding='utf-8').write(s[:i] + haut + cause + source + s[p3:])
