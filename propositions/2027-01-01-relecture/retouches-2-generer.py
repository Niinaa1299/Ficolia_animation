#!/usr/bin/env python3
"""Deuxièmes versions, d'après les retours de la porteuse du 01/01 sur les captures : remarques 50 (source), 49 (panneau d'un ingrédient),
33 (historique vide) et 5 (aucun résultat, version C animée). N'écrit que des copies.
Usage : python3 -I retouches-2-generer.py <dossier-des-planches> <dossier-de-sortie>"""
import re, subprocess, sys, os
D, O = sys.argv[1:3]
ICI = os.path.dirname(os.path.abspath(__file__))
lit = lambda n: open(f'{D}/{n}.dc.html', encoding='utf-8').read()
def ecrit(n, s): open(f'{O}/{n}.dc.html', 'w', encoding='utf-8').write(s)
def un(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
ETIQ = '<span style="align-self: {0}; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">{1}</span>\n'
LIEN = '<span style="align-self: flex-start; min-height: 48px; display: flex; align-items: center; font-size: 17px; font-weight: 700; text-decoration: underline; text-underline-offset: 3px">{0}</span>\n'

# 50 : « Source », la phrase citée, une ligne, le lien
s = lit('EA-Verdict-Gel-Source')
a = s.index('<sc-if value="{{srcChamps}}"', s.index('« {{src.about}} »')); b = s.index('<sc-if value="{{srcPhrase}}"', a)
s2 = s[:a] + ('<div style="display: flex; flex-direction: column; gap: 4px">\n<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">Études publiées par Schaal et Marlier en [année].</p>\n'
  + LIEN.format('[Lien vers l\'étude]') + '</div>\n') + s[b:]
ecrit('source-avant', s); ecrit('source-v2', s2)

# 49 : le panneau d'un ingrédient
s = lit('EA-Ingredients-Baume'); i = s.index('aria-label="Détail de l\'ingrédient"')
p0 = s.index('<div style="display: flex; flex-direction: column; gap: 4px">\n<h3', i)
p3 = s.index('<sc-if value="{{showStatus}}"', s.index("Source de l'évaluation", i))
haut = un(s[i:p0], '{{sel.inci}}</h2>\n', '{{sel.inci}}</h2>\n<p style="margin: -4px 0 0 0; font-size: 14px; line-height: 1.35; color: #6E5A6B">[nom courant]</p>\n')
haut = un(haut, 'font-size: 21px; font-weight: 700; line-height: 1.2; overflow-wrap: anywhere', 'font-size: 24px; font-weight: 700; line-height: 1.2; letter-spacing: -0.3px; overflow-wrap: anywhere')
haut = un(haut, 'flex-direction: column; gap: 14px">', 'flex-direction: column; gap: 18px">')
ligne = lambda t, r, f: f'<div style="display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px; line-height: 1.35; color: #6E5A6B">{t}</span><span style="font-size: 17px; font-weight: 700; line-height: 1.4">{r}</span></div>\n'
corps = ('<p style="margin: 0; font-size: 17px; line-height: 1.5; text-wrap: pretty">[Exemple : il adoucit la peau et l\'aide à rester souple.]</p>\n'
 '<div style="padding: 16px 18px; border-radius: 18px; background: #FAF8F4; border: 1px solid #E7E1DA; display: flex; flex-direction: column; gap: 14px">\n'
 '<h3 style="margin: 0; font-size: 18px; font-weight: 700; line-height: 1.3">Pour le bébé</h3>\n'
 + ligne('Dans le lait maternel', 'Aucun signal identifié', 0) + ligne("S'il en avale en tétant", 'Signalé par précaution', 0) + '</div>\n' + LIEN.format('Voir la source'))
ecrit('panneau-avant', s)
ecrit('panneau-v2', s[:i] + haut + corps + s[p3:].replace('>Textes provisoires<', '>Proposition<', 1))

# 33 : historique vide, version B, autre dessin, sans le message du bas
s = lit('E5-Historique-Vide'); i = s.index('<sc-if value="{{isEmpty}}"'); j = s.index('<sc-if value="{{hasRows}}"', i)
CARTES = ('<svg width="230" height="190" viewBox="0 0 230 190" fill="none" aria-hidden="true" style="display: block">'
 '<ellipse cx="115" cy="178" rx="74" ry="6" fill="#F1EAEE"></ellipse>'
 '<g transform="rotate(-13 70 160)"><rect x="34" y="34" width="92" height="124" rx="18" fill="#E6DAE2"></rect><rect x="62" y="86" width="36" height="46" rx="9" fill="#F5F0F3"></rect><rect x="58" y="74" width="44" height="14" rx="5" fill="#B9A3B3"></rect></g>'
 '<g transform="rotate(13 160 160)"><rect x="104" y="34" width="92" height="124" rx="18" fill="#CDBCC8"></rect><path d="M134 66h32a3 3 0 0 1 3 3.300l-4 48h-30l-4-48a3 3 0 0 1 3-3.300z" fill="#EDE4EA"></path><rect x="139" y="117" width="22" height="12" rx="4" fill="#8F7288"></rect></g>'
 '<rect x="66" y="22" width="98" height="134" rx="20" fill="#FFFFFF" stroke="#E7DDE4" stroke-width="1.5"></rect>'
 '<path d="M113 48h17a4 4 0 0 1 4 4v1h-13v7h-8z" fill="#4C2944"></path><rect x="106" y="59" width="19" height="9" rx="3.500" fill="#4C2944"></rect><rect x="95" y="68" width="40" height="66" rx="12" fill="#8F7288"></rect><rect x="102" y="86" width="26" height="28" rx="5" fill="#F5F0F3"></rect></svg>\n')
B2 = ('<div style="min-height: 100%; padding: 0 20px 24px 20px; box-sizing: border-box; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 26px">\n' + CARTES +
 '<p style="margin: 0; font-size: 24px; font-weight: 700; line-height: 1.25; letter-spacing: -0.3px; text-align: center; text-wrap: balance">Les produits consultés apparaîtront ici.</p>\n'
 '<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}">\n' + ETIQ.format('center', 'Texte provisoire') + '</sc-if>\n</div>\n')
ecrit('vide-avant', s); ecrit('vide-v2', s[:i] + '<sc-if value="{{isEmpty}}" hint-placeholder-val="{{ true }}">\n' + B2 + '</sc-if>\n' + s[j:])

# 5 : la version C, animée une fois (2,8 s), fixe avec « réduire les animations »
subprocess.run([sys.executable, '-I', f'{ICI}/remarque-5-generer.py', D, O], check=True)
s = open(f'{O}/aucun-C.dc.html', encoding='utf-8').read()
CSS = ('.r5-p{animation:r5-pose 520ms cubic-bezier(0.22,1,0.36,1) both}.r5-2{animation-delay:90ms}.r5-4{animation-delay:180ms}'
 '.r5-vide{animation:r5-vient 600ms ease-out 480ms both}.r5-vide rect{animation:r5-tirets 2300ms cubic-bezier(0.25,0.6,0.3,1) 480ms both}'
 '@keyframes r5-pose{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}@keyframes r5-vient{from{opacity:0}to{opacity:1}}'
 '@keyframes r5-tirets{from{stroke-dashoffset:72}to{stroke-dashoffset:0}}@media (prefers-reduced-motion:reduce){.r5-p,.r5-vide,.r5-vide rect{animation:none}}\n')
k = s.index('</style>'); s = s[:k] + CSS + s[k:]
s = un(s, '<path d="M68 47h19', '<g class="r5-p"><path d="M68 47h19'); s = un(s, '<rect x="103" y="112" width="58"', '</g><g class="r5-p r5-2"><rect x="103" y="112" width="58"')
s = un(s, '<rect x="176" y="56" width="48"', '</g><g class="r5-vide"><rect x="176" y="56" width="48"'); s = un(s, '<path d="M241 62h48', '</g><g class="r5-p r5-4"><path d="M241 62h48')
s = un(s, '<rect x="257" y="95" width="16" height="4" rx="2" fill="#8F7288"></rect></svg>', '<rect x="257" y="95" width="16" height="4" rx="2" fill="#8F7288"></rect></g></svg>')
ecrit('aucun-C-anime', s)
