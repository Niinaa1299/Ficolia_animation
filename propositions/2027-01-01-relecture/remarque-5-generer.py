#!/usr/bin/env python3
"""Remarque 5 : « Rechercher · aucun résultat », deux mises en page. Mêmes textes, mot pour mot. N'écrit que des copies.
Usage : python3 -I remarque-5-generer.py <dossier-des-planches> <dossier-de-sortie>"""
import re, sys
D, O = sys.argv[1:3]
s = open(f'{D}/E2-Recherche-Aucun.dc.html', encoding='utf-8').read()
i = s.index('<sc-if value="{{noResults}}"')
a = s.index('<sc-if value="{{fgLogo}}"', i)
b = s.index('<sc-if value="{{fgChaud}}"', a)
svg = re.search(r'<svg width="106" height="127".*?</svg>', s[a:b], re.S).group(0)
def figue(l, couleur=None):
    t = svg.replace('width="106" height="127"', f'width="{l}" height="{round(l*254/212)}"')
    return re.sub(r'fill="#[0-9A-F]{6}"', f'fill="{couleur}"', t) if couleur else t
statut = '<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}"><span style="align-self: %s; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Texte provisoire</span></sc-if>\n'
A = ('<div style="min-height: 100%; display: flex; flex-direction: column">\n'
 '<div style="padding: 20px 8px 0 8px; display: flex; flex-direction: column; gap: 12px">\n'
 '<p role="status" style="margin: 0; font-size: 26px; font-weight: 700; line-height: 1.2; letter-spacing: -0.4px; text-wrap: balance">{{aucunTexte}}</p>\n'
 '<p style="margin: 0; font-size: 17px; line-height: 1.5; color: #6E5A6B; text-wrap: pretty">{{fgTexte}}</p>\n' + statut % 'flex-start' + '</div>\n'
 '<div aria-hidden="true" style="flex: 1 0 auto; margin: 12px -16px -12px 0; display: flex; align-items: flex-end; justify-content: flex-end; overflow: hidden; pointer-events: none">\n'
 '<div style="margin: 0 -46px 10px 0">' + figue(196, '#EDE7E0') + '</div>\n</div>\n</div>\n')
CODE = '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16M8 8.5v7M11 8.5v7M13.5 8.5v7M16 8.5v7"></path>'
B = ('<div style="padding: 20px 8px 0 8px; display: flex; flex-direction: column; align-items: center; gap: 18px">\n'
 '<div aria-hidden="true" style="width: 136px; height: 136px; border-radius: 999px; background: #FAF8F4; display: flex; align-items: center; justify-content: center"><div style="opacity: 0.45; display: flex; margin-top: -6px">' + figue(74) + '</div></div>\n'
 '<p role="status" style="margin: 0; font-size: 22px; font-weight: 700; line-height: 1.25; letter-spacing: -0.3px; text-align: center; text-wrap: balance">{{aucunTexte}}</p>\n'
 '<a href="E1-Scan.dc.html" style="width: 100%; box-sizing: border-box; margin-top: 2px; padding: 16px; border: 1px solid #E7E1DA; border-radius: 20px; background: #FAF8F4; display: flex; align-items: center; gap: 14px; color: #321C31">\n'
 '<span aria-hidden="true" style="flex-shrink: 0; width: 48px; height: 48px; border-radius: 14px; background: #4C2944; display: flex; align-items: center; justify-content: center"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#FFF7F0" stroke-width="2" stroke-linecap="round">' + CODE + '</svg></span>\n'
 '<span style="flex: 1 1 0; min-width: 0; font-size: 16px; line-height: 1.45; text-wrap: pretty">{{fgTexte}}</span>\n</a>\n' + statut % 'center' + '</div>\n')
# Deuxième essai, sans la figue (porteuse, 01/01 : « ne force pas a jouter le logo coute que coute. fais un design joli et moderne »)
TITRE = '<p role="status" style="margin: 0; font-size: 26px; font-weight: 700; line-height: 1.2; letter-spacing: -0.4px; text-wrap: balance">{{aucunTexte}}</p>\n'
ETAGERE = ('<svg width="100%" viewBox="0 0 342 196" fill="none" aria-hidden="true" style="display: block">'
 '<rect width="342" height="196" rx="24" fill="#F5F0F3"></rect>'
 '<ellipse cx="171" cy="163" rx="136" ry="5" fill="#E3D8E0"></ellipse>'
 # flacon pompe
 '<path d="M68 47h19a5 5 0 0 1 5 5v1H74v8h-9V50a3 3 0 0 1 3-3z" fill="#4C2944"></path><rect x="59" y="60" width="21" height="11" rx="4" fill="#4C2944"></rect>'
 '<rect x="47" y="71" width="45" height="91" rx="13" fill="#8F7288"></rect><rect x="55" y="96" width="29" height="38" rx="6" fill="#F5F0F3"></rect>'
 # pot
 '<rect x="103" y="112" width="58" height="16" rx="6" fill="#4C2944"></rect><rect x="107" y="128" width="50" height="34" rx="10" fill="#CDBCC8"></rect>'
 # la place vide
 '<rect x="176" y="56" width="48" height="106" rx="14" fill="#FFFFFF" stroke="#8F7288" stroke-width="2" stroke-dasharray="6 6" stroke-linecap="round"></rect>'
 '<rect x="188" y="38" width="24" height="18" rx="5" fill="#FFFFFF" stroke="#8F7288" stroke-width="2" stroke-dasharray="6 6" stroke-linecap="round"></rect>'
 # tube
 '<path d="M241 62h48a3 3 0 0 1 3 3.3L285 144h-40l-7-78.700a3 3 0 0 1 3-3.300z" fill="#DDD0D9"></path><rect x="249" y="144" width="32" height="18" rx="5" fill="#4C2944"></rect><rect x="253" y="84" width="24" height="5" rx="2.500" fill="#8F7288"></rect><rect x="257" y="95" width="16" height="4" rx="2" fill="#8F7288"></rect>'
 '</svg>\n')
C = ('<div style="padding: 8px 8px 0 8px; display: flex; flex-direction: column; gap: 20px">\n' + ETAGERE +
 '<div style="display: flex; flex-direction: column; gap: 10px">\n' + TITRE +
 '<p style="margin: 0; font-size: 17px; line-height: 1.5; color: #6E5A6B; text-wrap: pretty">{{fgTexte}}</p>\n' + statut % 'flex-start' + '</div>\n</div>\n')
barres, x = '', 0
for l, e in [(6,5),(3,4),(9,6),(3,4),(3,6),(6,4),(12,6),(3,4),(6,6),(3,4),(9,5),(3,5),(6,4),(3,6),(12,5),(3,4),(6,5),(9,4),(3,0)]:
    barres += f'<rect x="{x}" y="0" width="{l}" height="66" rx="1.5"></rect>'; x += l + e
CADRE = (f'<svg width="100%" height="122" viewBox="-36 -28 {x + 72} 122" fill="none" aria-hidden="true" style="display: block">'
 f'<g fill="#4C2944">{barres}</g><g stroke="#8F7288" stroke-width="3" stroke-linecap="round">'
 f'<path d="M-30 -6v-6a10 10 0 0 1 10-10h6"></path><path d="M{x+30} -6v-6a10 10 0 0 0-10-10h-6"></path><path d="M-30 72v6a10 10 0 0 0 10 10h6"></path><path d="M{x+30} 72v6a10 10 0 0 1-10 10h-6"></path></g></svg>\n')
D2 = ('<div style="padding: 20px 8px 0 8px; display: flex; flex-direction: column; gap: 22px">\n' + TITRE +
 '<a href="E1-Scan.dc.html" style="box-sizing: border-box; padding: 24px 20px 20px 20px; border-radius: 24px; background: #F5F0F3; display: flex; flex-direction: column; gap: 20px; color: #321C31">\n' + CADRE +
 '<span style="display: flex; align-items: flex-end; gap: 14px"><span style="flex: 1 1 0; min-width: 0; font-size: 16px; line-height: 1.45; text-wrap: pretty">{{fgTexte}}</span>\n'
 '<span aria-hidden="true" style="flex-shrink: 0; width: 48px; height: 48px; border-radius: 999px; background: #4C2944; display: flex; align-items: center; justify-content: center"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#FFF7F0" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"></path></svg></span></span>\n</a>\n' + statut % 'flex-start' + '</div>\n')
for nom, bloc in {'aucun-avant': None, 'aucun-A': A, 'aucun-B': B, 'aucun-C': C, 'aucun-D': D2}.items():
    t = s if bloc is None else s[:i] + '<sc-if value="{{noResults}}" hint-placeholder-val="{{ false }}">\n' + bloc + s[b:]
    if nom in ('aucun-C', 'aucun-D'): t = t.replace('« Scanner » : s', '«\u00a0Scanner\u00a0»\u00a0: s')  # espaces insécables, mêmes mots
    open(f'{O}/{nom}.dc.html', 'w', encoding='utf-8').write(t)
