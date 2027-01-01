#!/usr/bin/env python3
"""Lot 2 : « Nous écrire » (43), les numéros d'urgence (32) et la réaction à un produit (31), avec 24 et 46 là où elles passent.
N'écrit que des copies, pour les captures. Usage : python3 -I lot-2-generer.py <dossier-des-planches> <dossier-de-sortie>"""
import sys
D, O = sys.argv[1:3]
lit = lambda n: open(f'{D}/{n}.dc.html', encoding='utf-8').read()
def ecrit(n, s): open(f'{O}/{n}.dc.html', 'w', encoding='utf-8').write(s)
def tous(s, a, b, n):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
ETIQ = '<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}">\n<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Proposition</span>\n</sc-if>\n'
LIEN = '<a href="E6-Confidentialite.dc.html" style="align-self: flex-start; min-height: 48px; display: flex; align-items: center; font-size: 14px; line-height: 1.35; font-weight: 700; color: #321C31; text-decoration: underline; text-underline-offset: 3px">Vos données et vos droits</a>\n'
# 43 : « Nous écrire »
s = lit('E6-Ecrire')
k = s.index('<div style="flex-shrink: 0; margin: 18px 20px 0 20px; padding: 12px 14px; border: 1.5px solid #2B5C8F')
f = s.index('</sc-if>\n</div>\n</div>\n', k) + len('</sc-if>\n</div>\n</div>\n')
s = s[:k] + '<div style="flex-shrink: 0; margin: 14px 20px 0 20px; display: flex; flex-direction: column">\n<p style="margin: 0; font-size: 15px; line-height: 1.4; color: #6E5A6B">Votre adresse sert à vous répondre.</p>\n' + LIEN + ETIQ + '</div>\n' + s[f:]
s = tous(s, 'depuis la fiche de verdict', 'depuis le verdict', 1)
# 32 : le lien et le titre du volet
s = tous(s, ">Besoin d'aide maintenant&nbsp;?<", ">Numéros d'urgence<", 4)
ecrit('l2-ecrire', s)
v = tous(s, 'aideOuverte: !!(this.state && this.state.aide)', 'aideOuverte: true', 1)   # volet ouvert, pour la capture seulement
v = tous(v, "line-height: 1.25\">Numéros d'urgence</h2>\n", "line-height: 1.25\">Numéros d'urgence</h2>\n<p style=\"margin: -6px 0 14px 0; font-size: 16px; line-height: 1.4; color: #6E5A6B\">Les messages ne sont pas lus tout de suite.</p>\n", 1)
ecrit('l2-volet', v)
# 31 : la réaction, en deux temps
s = lit('E4-Signalement-Reaction')
k = s.index('<h2 style="margin: 0; font-size: 17px; font-weight: 700; line-height: 1.3; text-wrap: balance">Merci de nous le dire.</h2>')
f = s.index('<a href="https://signalement.social-sante.gouv.fr/"', k)
tel = lambda n: f'<a href="tel:{n}" style="font-weight: 700; text-decoration: underline; text-underline-offset: 3px">{n}</a>'
H = lambda t: f'<h2 style="margin: 0 0 4px 0; font-size: 18px; font-weight: 700; line-height: 1.3">{t}</h2>\n'
P = lambda t: f'<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">{t}</p>\n'
s = (s[:k] + P('Nous sommes désolés que cela vous soit arrivé.')
  + '<div style="padding-top: 6px">' + H("Votre santé d'abord") + P(f'Parlez-en à un professionnel de santé. Si la réaction est importante ou ne passe pas, le {tel(15)} et le {tel(112)} répondent à toute heure.') + '</div>\n'
  + '<div style="padding: 6px 0 4px 0">' + H('Déclarer la réaction') + P('Cela se fait auprès du ministère de la Santé. Ficolia ne peut pas recevoir votre déclaration.') + '</div>\n' + s[f:])
s = s.replace('>Textes provisoires<', '>Proposition<')
ecrit('l2-reaction', s)
