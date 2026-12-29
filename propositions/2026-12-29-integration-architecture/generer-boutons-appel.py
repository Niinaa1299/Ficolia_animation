#!/usr/bin/env python3
"""Proposition (29/12) : les numéros d'aide en vrais boutons de 48 px, au-dessus du bouton d'envoi. N'écrit que des copies.
Usage : python3 -I generer-boutons-appel.py <dossier-des-planches> <dossier-de-sortie>"""
import re, sys
b = lambda n, t: (f'<a href="tel:{n}" aria-label="Appeler le {n}, {t}" style="flex: 1 1 0; min-width: min-content; min-height: 48px; box-sizing: border-box; padding: 4px; border: 1px solid #6E5A6B; '
  f'border-radius: 16px; background: #FFFFFF; color: #321C31; display: flex; flex-direction: column; align-items: center; justify-content: center"><span style="font-size: 17px; font-weight: 700; line-height: 1.15">{n}</span>'
  f'<span style="font-size: 13px; line-height: 1.2">{t}</span></a>')
NEUF = ('<div style="display: flex; flex-direction: column; gap: 8px"><p style="margin: 0 4px; font-size: 15px; line-height: 1.4; text-wrap: pretty">Les messages ne sont pas lus tout de suite. Besoin d\'aide maintenant&nbsp;? Appels gratuits, jour et nuit.</p>\n'
  '<div style="display: flex; flex-wrap: wrap; gap: 8px">' + b('15', 'urgence') + b('112', 'urgence') + b('3114', 'détresse') + '</div></div>')
for n in ('E6-Ecrire', 'E4-Signalement-ListeJointes'):
    s = open(f'{sys.argv[1]}/{n}.dc.html', encoding='utf-8').read()
    s, k = re.subn(r"<p style=\"[^\"]*\">Les messages ne sont pas lus tout de suite\..*?gratuit, jour et nuit\.</p>", lambda m: NEUF, s); assert k == 3, (n, k)
    open(f'{sys.argv[2]}/{n}.dc.html', 'w', encoding='utf-8').write(s)
