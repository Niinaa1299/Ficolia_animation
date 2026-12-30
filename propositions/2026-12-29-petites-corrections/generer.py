#!/usr/bin/env python3
"""Propositions du 29/12 : le lien « données et droits » visible sur le signalement (1 et 2), « Réaction à un produit » en boutons d'appel,
la même fin de phrase pour une liste de palette. N'écrit que des copies. Usage : python3 -I generer.py <dossier-des-planches> <dossier-de-sortie>"""
import re, sys
D, O = sys.argv[1:3]
lit = lambda n: open(f'{D}/{n}.dc.html', encoding='utf-8').read()
def ecrit(n, s): open(f'{O}/{n}.dc.html', 'w', encoding='utf-8').write(s)
def un(s, a, b, k=1): assert s.count(a) == k, (s.count(a), a[:90]); return s.replace(a, b)
def pres(s):  # 1 : le lien juste au-dessus du bouton d'envoi, l'encadré garde sa phrase
    m = re.search(r'<a href="E6-Confidentialite\.dc\.html"[^>]*>En savoir plus sur vos données et vos droits</a>\n', s); s = un(s, m.group(0), '')
    lien = '<a href="E6-Confidentialite.dc.html" style="align-self: center; min-height: 48px; margin: -8px 0; display: flex; align-items: center; font-size: 15px; line-height: 1.35; font-weight: 700; color: #321C31; text-decoration: underline; text-underline-offset: 3px">En savoir plus sur vos données et vos droits</a>\n'
    b = '<button type="button" sc-camel-on-click="{{send}}"'; assert s.count(b) == 2; return s.replace(b, lien + b)
def haut(s):  # 2 : tout l'encadré remonte, avant « Que voulez-vous signaler ? »
    i = s.index('<div style="flex-shrink: 0; margin: 18px 20px 0 20px; padding: 12px 14px; border: 1.5px solid #2B5C8F'); j = s.index('</div>\n</div>\n</div>\n', i) + len('</div>\n</div>\n'); boite = s[i:j]; s = s[:i] + s[j:]
    k = [m.start() for m in re.finditer('Que voulez-vous signaler', s[:i])][-1]; k = s.rindex('<div style="flex-shrink: 0; margin: ', 0, k); return s[:k] + boite + s[k:]
for n in ('E4-Signalement-Message', 'E4-Signalement-ListeJointes'):
    ecrit(n + '-1', pres(lit(n))); ecrit(n + '-2', haut(lit(n)))
b = lambda n: f'<a href="tel:{n}" aria-label="Appeler le {n}, urgence" style="flex: 1 1 0; min-width: min-content; min-height: 48px; box-sizing: border-box; padding: 4px; border: 1px solid #6E5A6B; border-radius: 16px; background: #FFFFFF; color: #321C31; display: flex; flex-direction: column; align-items: center; justify-content: center"><span style="font-size: 17px; font-weight: 700; line-height: 1.15">{n}</span><span style="font-size: 13px; line-height: 1.2">urgence</span></a>'
s = lit('E4-Signalement-Reaction')
s, k = re.subn(r'le <a href="tel:15"[^>]*>15</a> et le <a href="tel:112"[^>]*>112</a> répondent à toute heure\.</p>', lambda m: 'le 15 et le 112 répondent à toute heure.</p>\n<div style="display: flex; gap: 8px">' + b('15') + b('112') + '</div>', s); assert k == 1; ecrit('E4-Signalement-Reaction', s)
F = "Et comme ce produit ne se rince pas, la peau reste plus longtemps en contact avec ses ingrédients."
s = lit('E3-Verdict-PaletteListe'); s = un(s, "De plus, ce type de produit augmente l'exposition aux ingrédients.", F); s = un(s, "De plus, ce type de produit en accentue les effets.", F); ecrit('E3-Verdict-PaletteListe', s)
