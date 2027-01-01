#!/usr/bin/env python3
"""Remarque 49, troisième version du panneau d'un ingrédient (porteuse, 01/01 : « "pour le bébé" c'est pas clair met toi à la place de l'user »).
Le panneau répond à deux questions : à quoi sert cet ingrédient, et pourquoi est-il signalé. N'écrit que des copies.
Usage : python3 -I remarque-49-v3-generer.py <dossier-des-planches> <dossier-de-sortie>"""
import sys
D, O = sys.argv[1:3]
def un(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
s = open(f'{D}/EA-Ingredients-Baume.dc.html', encoding='utf-8').read()
i = s.index('aria-label="Détail de l\'ingrédient"')
p0 = s.index('<div style="display: flex; flex-direction: column; gap: 4px">\n<h3', i)
p3 = s.index('<sc-if value="{{showStatus}}"', s.index("Source de l'évaluation", i))
haut = un(s[i:p0], '{{sel.inci}}</h2>\n', '{{sel.inci}}</h2>\n<p style="margin: -4px 0 0 0; font-size: 14px; line-height: 1.35; color: #6E5A6B">[nom courant]</p>\n')
haut = un(haut, 'font-size: 21px; font-weight: 700; line-height: 1.2; overflow-wrap: anywhere', 'font-size: 24px; font-weight: 700; line-height: 1.2; letter-spacing: -0.3px; overflow-wrap: anywhere')
haut = un(haut, 'flex-direction: column; gap: 14px">', 'flex-direction: column; gap: 20px">')
haut = un(haut, 'width: 44px; height: 44px', 'width: 48px; height: 48px')
P = '<p style="margin: 0; font-size: 17px; line-height: 1.5; text-wrap: pretty">{0}</p>\n'
FONCTION = P.format("[Exemple : il adoucit la peau et l'aide à rester souple.]")
LIEN = '<span style="align-self: flex-start; min-height: 48px; display: flex; align-items: center; font-size: 17px; font-weight: 700; text-decoration: underline; text-underline-offset: 3px">Voir la source</span>\n'
RAISON = P.format("Par précaution : un bébé peut en avaler en tétant.") + P.format("Dans le lait maternel, aucun signal identifié.")
QUESTION = ('<div style="display: flex; flex-direction: column; gap: 8px">\n<h3 style="margin: 0; font-size: 19px; font-weight: 700; line-height: 1.3">Pourquoi est-il signalé ?</h3>\n' + RAISON + '</div>\n')
SANS = ('<div style="display: flex; flex-direction: column; gap: 8px">\n'
  + P.format("<strong>Il est signalé par précaution, car un bébé peut en avaler en tétant.</strong>") + P.format("Dans le lait maternel, aucun signal identifié.") + '</div>\n')
def planche(nom, h, corps):
    open(f'{O}/{nom}.dc.html', 'w', encoding='utf-8').write(s[:i] + h + corps + LIEN + s[p3:].replace('>Textes provisoires<', '>Proposition<', 1))
planche('v3-A', haut, FONCTION + QUESTION)
planche('v3-B', haut, FONCTION + SANS)
# Un ingrédient qui n'est pas signalé : même panneau, sans question ni étiquette de niveau
a = haut.index('<sc-if value="{{sel.isDet}}"'); b = haut.index('</sc-if>', a) + len('</sc-if>\n')
planche('v3-sans-signal', un(haut[:a] + haut[b:], '{{sel.inci}}', '[Autre ingrédient — exemple]'), FONCTION + P.format("<strong>Aucun signal identifié pour l'allaitement.</strong>"))
