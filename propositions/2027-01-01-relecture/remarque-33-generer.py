#!/usr/bin/env python3
"""Remarque 33 : « Historique · vide », deux mises en page sans le logo. Mêmes textes, mot pour mot. N'écrit que des copies.
Usage : python3 -I remarque-33-generer.py <dossier-des-planches> <dossier-de-sortie>"""
import sys
D, O = sys.argv[1:3]
s = open(f'{D}/E5-Historique-Vide.dc.html', encoding='utf-8').read()
T1 = 'Les produits consultés apparaîtront ici.'
Q = 'Vous avez changé de téléphone ?'
T2 = "Scannez à nouveau les produits que vous utilisez. À l'ouverture, Ficolia signale ceux de l'historique qui sont réévalués."
assert s.count(T1) == 1 and s.count(f'{Q} {T2}') == 1
i = s.index('<sc-if value="{{isEmpty}}"'); j = s.index('<sc-if value="{{hasRows}}"', i)
st = '<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}">\n<span style="align-self: %s; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Texte provisoire</span>\n</sc-if>\n'
P = 'fill="#FFFFFF" stroke="#8F7288" stroke-width="2" stroke-dasharray="6 6" stroke-linecap="round" stroke-linejoin="round"'
VIDES = ('<svg width="100%" viewBox="0 0 342 196" fill="none" aria-hidden="true" style="display: block">'
 '<rect width="342" height="196" rx="24" fill="#F5F0F3"></rect><ellipse cx="171" cy="163" rx="132" ry="5" fill="#E3D8E0"></ellipse>'
 f'<rect x="64" y="52" width="20" height="18" rx="5" {P}></rect><rect x="50" y="70" width="48" height="92" rx="14" {P}></rect>'
 f'<path d="M248 62h44a3 3 0 0 1 3 3.300L288 144h-36l-7-78.700a3 3 0 0 1 3-3.300z" {P}></path><rect x="255" y="144" width="30" height="18" rx="5" {P}></rect>'
 '<circle cx="171" cy="106" r="45" fill="#4C2944"></circle>'
 '<g transform="translate(143 78) scale(2.35)" stroke="#FFF7F0" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3.8 12a8.2 8.2 0 1 0 2.4-5.8"></path><path d="M3.8 4.500V8h3.500"></path><path d="M12 7.500V12l3 2"></path></g></svg>\n')
carte = ('<div style="padding: 16px 18px; border: 1px solid #E7E1DA; border-radius: 20px; background: #FAF8F4; display: flex; flex-direction: column; gap: 6px; text-align: left">\n'
 f'<p style="margin: 0; font-size: 16px; font-weight: 700; line-height: 1.35">{Q}</p>\n<p style="margin: 0; font-size: 15px; line-height: 1.5; color: #6E5A6B; text-wrap: pretty">{T2}</p>\n</div>\n')
A = ('<div style="padding: 8px 8px 0 8px; display: flex; flex-direction: column; gap: 20px">\n' + VIDES +
 f'<p style="margin: 0; font-size: 26px; font-weight: 700; line-height: 1.2; letter-spacing: -0.4px; text-wrap: balance">{T1}</p>\n' + carte + st % 'flex-start' + '</div>\n')
B = ('<div style="min-height: 100%; padding: 0 8px; box-sizing: border-box; display: flex; flex-direction: column; gap: 16px">\n'
 '<div style="flex: 1 0 auto; padding: 32px 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 22px">\n'
 '<div aria-hidden="true" style="width: 112px; height: 112px; border-radius: 999px; background: #F5F0F3; display: flex; align-items: center; justify-content: center"><svg width="56" height="56" sc-camel-view-box="0 0 24 24" fill="none" stroke="#4C2944" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3.8 12a8.2 8.2 0 1 0 2.4-5.8"></path><path d="M3.8 4.5V8h3.5"></path><path d="M12 7.5V12l3 2"></path></svg></div>\n'
 f'<p style="margin: 0; font-size: 24px; font-weight: 700; line-height: 1.25; letter-spacing: -0.3px; text-align: center; text-wrap: balance">{T1}</p>\n' + st % 'center' + '</div>\n' + carte + '</div>\n')
for nom, bloc in {'vide-avant': None, 'vide-A': A, 'vide-B': B}.items():
    t = s if bloc is None else s[:i] + '<sc-if value="{{isEmpty}}" hint-placeholder-val="{{ true }}">\n' + bloc + '</sc-if>\n' + s[j:]
    open(f'{O}/{nom}.dc.html', 'w', encoding='utf-8').write(t)
