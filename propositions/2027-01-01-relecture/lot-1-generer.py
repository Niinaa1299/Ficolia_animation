#!/usr/bin/env python3
"""Lot 1, photos et signalement : remarques 25, 26, 27, 29, 30 (et 24, 32, 46 là où elles passent). N'écrit que des copies, pour les captures.
Usage : python3 -I lot-1-generer.py <dossier-des-planches> <dossier-de-sortie>"""
import re, sys
D, O = sys.argv[1:3]
lit = lambda n: open(f'{D}/{n}.dc.html', encoding='utf-8').read()
def ecrit(n, s): open(f'{O}/{n}.dc.html', 'w', encoding='utf-8').write(s)
def tous(s, a, b, n):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
ETIQ = '<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}">\n<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Proposition</span>\n</sc-if>\n'
LIEN = '<a href="E6-Confidentialite.dc.html" style="min-height: 48px; display: flex; align-items: center; font-size: 14px; line-height: 1.35; font-weight: 700; color: #321C31; text-decoration: underline; text-underline-offset: 3px">Vos données et vos droits</a>'
def photo(nom, sortie):
    s = lit(nom)
    # 25 : l'encadré devient une ligne et un lien (les deux formes du gabarit)
    def bloc(texte): return ('<div style="flex-shrink: 0; margin: 10px 24px 0 24px; display: flex; flex-direction: column; gap: 2px">\n'
        f'<p style="margin: 0; font-size: 16px; line-height: 1.45; text-wrap: pretty">{texte}</p>\n{LIEN}\n{ETIQ}</div>\n</sc-if>\n')
    for cle, texte in (('standalone', 'Ficolia ne donne pas de verdict à partir de ces photos. Elles servent à {{verbeProduit}} ce produit, puis sont effacées.'), ('fromSignal', 'Vos photos servent à corriger les informations du produit, puis sont effacées.')):
        k = s.index('<div style="flex-shrink: 0; margin: 18px 20px 0 20px; padding: 12px 14px; border: 1.5px solid #2B5C8F', s.index('{{' + cle + '}}', s.index('Posez le produit et photographiez-le seul')))
        f = s.index('</div>\n</div>\n</sc-if>\n', k) + len('</div>\n</div>\n</sc-if>\n'); s = s[:k] + bloc(texte) + s[f:]
    s = tous(s, '>La face avant du produit<', '>Le devant du produit<', s.count('>La face avant du produit<'))
    s = tous(s, '>Face avant<', '>Devant du produit<', 2)
    s = tous(s, 'La face avant, bien à plat et en entier.', 'Photographiez le devant du produit, en entier.', 1)
    s = tous(s, 'Toute la liste, lisible. Si elle fait le tour du flacon, prenez plusieurs photos qui se recouvrent.', 'Photographiez toute la liste, de près. Si besoin, prenez plusieurs photos.', 1)
    ecrit(sortie, s)
for n, o in (('E4-Photo-SignalementProduit', 'l1-avant-photos'), ('E4-Photo-Face', 'l1-devant'), ('E4-Photo-Ingredients', 'l1-liste')): photo(n, o)
# Le signalement, photos jointes
s = lit('E4-Signalement-ProduitJointes')
k = s.index('<div style="flex-shrink: 0; margin: 18px 20px 0 20px; padding: 12px 14px; border: 1.5px solid #2B5C8F', s.index('e4-msg-aide')); f = s.index('</sc-if>\n</div>\n</div>\n</div>\n', s.index('{{texteDuree}}')) + len('</sc-if>\n</div>\n</div>\n')
FIN = ("<div style=\"flex-shrink: 0; margin: 14px 24px 0 24px; display: flex; flex-direction: column\">\n<p style=\"margin: 0; font-size: 14px; line-height: 1.4; color: #6E5A6B; text-wrap: pretty\">Une photo de l'emballage seul peut être gardée, même si vous retirez votre envoi.</p>\n" + LIEN + "\n</div>\n")
s = s[:k] + FIN + s[f:]
s = tous(s, 'En envoyant vos photos, vous autorisez Ficolia à les utiliser comme indiqué avant de les prendre.', "En envoyant vos photos, vous acceptez que Ficolia les utilise.", 1)
s = re.sub(r'<p style="[^"]*">Les messages ne sont pas lus tout de suite\.</p>\n(<button type="button" sc-camel-on-click="\{\{ouvrirAide\}\}".*?</button>)',
  r'\1', s)
s = tous(s, '>Face avant et liste<', '>Devant et liste<', 1)
s = tous(s, 'Dites-nous ce qui est faux sur cette fiche.', 'Dites-nous ce qui est faux.', 1)
ecrit('l1-signalement', s)
