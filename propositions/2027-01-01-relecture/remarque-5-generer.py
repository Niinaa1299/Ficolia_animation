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
for nom, bloc in {'aucun-avant': None, 'aucun-A': A, 'aucun-B': B}.items():
    t = s if bloc is None else s[:i] + '<sc-if value="{{noResults}}" hint-placeholder-val="{{ false }}">\n' + bloc + s[b:]
    open(f'{O}/{nom}.dc.html', 'w', encoding='utf-8').write(t)
