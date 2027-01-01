#!/usr/bin/env python3
"""Remarque 28 : « Photo · caméra refusée », habillée comme l'écran de prise de photo. Mêmes textes et mêmes boutons. N'écrit que des copies.
Usage : python3 -I remarque-28-generer.py <dossier-des-planches> <dossier-de-sortie>"""
import re, sys
D, O = sys.argv[1:3]
s = open(f'{D}/E4-Photo-CameraRefusee.dc.html', encoding='utf-8').read()
i = s.index('<sc-if value="{{isRefus}}"'); j = s.index('<sc-if value="{{isFace}}"', i)
bloc = s[i:j]
def un(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:80])
    return t.replace(a, b)
icone = '<svg width="52" height="52" sc-camel-view-box="0 0 24 24" fill="none" stroke="#FFF7F0" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8.5A1.5 1.5 0 0 1 5.5 7h2.2l1.2-2h6.2l1.2 2h2.2A1.5 1.5 0 0 1 20 8.5v9A1.5 1.5 0 0 1 18.5 19h-13A1.5 1.5 0 0 1 4 17.5z"></path><circle cx="12" cy="13" r="3.5"></circle><path d="M3 3l18 18"></path></svg>\n'
n = un(bloc, '<div style="flex-grow: 1; min-height: 0; display: flex; flex-direction: column">', '<div style="flex-grow: 1; min-height: 0; display: flex; flex-direction: column; background: #1E1A1E; color: #FFF7F0">')
n = un(n, 'border: 1px solid #E7E1DA; background: #FAF8F4;', 'border: 1px solid rgba(255,247,240,0.45); background: transparent;')
n = un(n, 'stroke="#4C2944"', 'stroke="#FFF7F0"')
assert n.count('font-size: 19px; font-weight: 700">') == 3
n = n.replace('font-size: 19px; font-weight: 700">', 'font-size: 17px; font-weight: 700; color: #FFF7F0">')
n = un(n, '<div style="flex-shrink: 0; margin: 32px 24px 0 24px; display: flex; flex-direction: column; gap: 12px">\n',
  '<div style="flex: 1 1 auto; min-height: 0; margin: 20px 24px 0 24px; padding: 24px; border: 2px dashed rgba(255,247,240,0.45); border-radius: 28px; background: #2B262B; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; text-align: center; overflow-y: auto">\n' + icone)
n = un(n, 'font-size: 22px; font-weight: 700; line-height: 1.25', 'font-size: 21px; font-weight: 700; line-height: 1.25')
n = un(n, 'align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B', 'padding: 3px 10px; border: 1px dashed rgba(255,247,240,0.7); border-radius: 999px; font-size: 13px; line-height: 1.3; color: #FFF7F0')
n, k = re.subn(r'<p style="[^"]*">\[Prototype : le sélecteur[^<]*</p>\n', '', n); assert k == 1  # la note du prototype sort de la capture ; à garder ailleurs
n = un(n, 'margin-top: auto; padding: 12px 20px 34px 20px', 'padding: 20px 24px 34px 24px')
n = un(n, 'background: #4C2944; color: #FFF7F0;', 'background: #FFFFFF; color: #321C31;')
n = un(n, 'border: 1px solid #6E5A6B; border-radius: 999px; background: #FFFFFF; color: #321C31;', 'border: 1px solid rgba(255,247,240,0.55); border-radius: 999px; background: transparent; color: #FFF7F0;')
open(f'{O}/refus-avant.dc.html', 'w', encoding='utf-8').write(s)
open(f'{O}/refus-apres.dc.html', 'w', encoding='utf-8').write(s[:i] + n + s[j:])
