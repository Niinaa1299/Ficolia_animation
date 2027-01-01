#!/usr/bin/env python3
"""Remarque 49, quatrième essai, repris de zéro (porteuse, 01/01 : « toujours pas bon ,déconstruit l'écran fait apel à tes skills de
design et reprend sur de bonnes bases »). Deux partis : 1, la ligne se déplie dans la liste, sans volet ; 2, un volet qui commence par la raison.
Dessins fixes, sans geste. Tous les ingrédients sont INVENTÉS (aucun ingrédient réel n'est noté). N'écrit que des copies.
Usage : python3 -I remarque-49-v4-generer.py <dossier-des-planches> <dossier-de-sortie>"""
import sys
D, O = sys.argv[1:3]
def un(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
s = open(f'{D}/EA-Ingredients-Baume.dc.html', encoding='utf-8').read()
GRIS = '#6E5A6B'
def chevron(d, t=22): return f'<svg width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke="{GRIS}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink: 0"><path d="{d}"></path></svg>'
BAS, HAUT, DROITE = 'M5 9l7 7 7-7', 'M5 15l7-7 7 7', 'M9 5l7 7-7 7'
PASTILLE = '<span style="align-self: flex-start; padding: 3px 10px; border-radius: 999px; border: 1px solid rgba(0,0,0,0.16); background: {{verdictBg}}; color: {{verdictFg}}; font-size: 14px; font-weight: 700; line-height: 1.3">Détermine ce niveau</span>'
ETIQ = f'<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed {GRIS}; border-radius: 999px; font-size: 13px; line-height: 1.3; color: {GRIS}">Proposition · ingrédients inventés</span>'
SOURCE = f'<button type="button" aria-haspopup="dialog" style="align-self: flex-start; min-height: 48px; margin: 0 0 -10px 0; padding: 0; border: 0; background: none; color: #321C31; font-family: inherit; font-size: 16px; font-weight: 700; display: flex; align-items: center; gap: 4px; cursor: pointer">Source {chevron(DROITE, 18)}</button>'
RAISON, SUITE = 'Un bébé peut en avaler en tétant.', "Ses effets sont encore mal connus, d'où cette précaution."
def ligne(nom, det=False):
    return (f'<button type="button" aria-expanded="false" style="flex-shrink: 0; margin: 0; padding: 14px 4px 14px 0; min-height: 56px; border: 0; border-bottom: 1px solid #E7E1DA; background: none; color: #321C31; font-family: inherit; text-align: left; display: flex; align-items: center; gap: 12px; cursor: pointer">'
      f'<span style="flex: 1 1 auto; display: flex; flex-direction: column; gap: 6px"><span style="font-size: 17px; line-height: 1.3">{nom}</span>{PASTILLE if det else ""}</span>{chevron(BAS)}</button>\n')
def ouverte(nom, courant, det=False, signal=''):
    raison = (f'<div style="display: flex; flex-direction: column; gap: 4px"><p style="margin: 0; font-size: 19px; font-weight: 700; line-height: 1.3; letter-spacing: -0.2px; text-wrap: balance">{RAISON}</p>'
      f'<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">{SUITE}</p></div>') if det else f'<p style="margin: 0; font-size: 17px; line-height: 1.45">{signal}</p>'
    return (f'<div style="flex-shrink: 0; margin: 10px 0; padding: 16px 12px 14px 16px; border: 1px solid #E7E1DA; border-radius: 22px; background: #FFFFFF; box-shadow: 0 6px 20px rgba(50,28,49,0.07); display: flex; flex-direction: column; gap: 16px">'
      f'<button type="button" aria-expanded="true" style="padding: 0; border: 0; background: none; color: #321C31; font-family: inherit; text-align: left; display: flex; align-items: flex-start; gap: 12px; cursor: pointer">'
      f'<span style="flex: 1 1 auto; display: flex; flex-direction: column; gap: 3px"><span style="font-size: 17px; font-weight: 700; line-height: 1.3">{nom}</span><span style="font-size: 14px; line-height: 1.35; color: {GRIS}">{courant}</span>'
      f'{PASTILLE.replace("align-self: flex-start;", "align-self: flex-start; margin-top: 6px;") if det else ""}</span>{chevron(HAUT)}</button>\n'
      f'{raison}\n{SOURCE}</div>\n')
N = ['Exemplaria Seed Oil', 'Cera Fictiva', 'Imaginaria Butter', 'Inventol']
C = ["Huile d'exemplaria, adoucit la peau", 'Cire de fictiva, épaissit le baume et protège la peau', "Beurre d'imaginaria", 'Inventol']
a = s.index('<sc-for list="{{ items }}"'); b = s.index('</sc-for>', a) + len('</sc-for>')
fin = f'<div style="flex-shrink: 0; padding: 14px 0; display: flex">{ETIQ}</div>'
base = un(s, '&quot;default&quot;:&quot;Ingrédient qui détermine le niveau&quot;', '&quot;default&quot;:&quot;Aucun&quot;')
d = len(base) - len(s)
assert base[:b] == s[:b]
def ecrit(n, t): open(f'{O}/{n}.dc.html', 'w', encoding='utf-8').write(t)
ecrit('v4-liste', base[:a] + ouverte(N[0], C[0], True) + ''.join(map(ligne, N[1:])) + fin + base[b:])
ecrit('v4-liste-autre', base[:a] + ligne(N[0], True) + ouverte(N[1], C[1], signal="Aucun signal identifié.") + ''.join(map(ligne, N[2:])) + fin + base[b:])
# 2, le volet : la raison d'abord
i = s.index('aria-label="Détail de l\'ingrédient"'); v0 = s.index('>', i) + 1
v1 = s.index('<!-- Rappel retiré du panneau', i)
fermer = s[s.index('<button type="button" sc-camel-on-click="{{closePanel}}" aria-label="Fermer" style="flex-shrink', i):]
fermer = fermer[:fermer.index('</button>') + 9].replace('width: 44px; height: 44px', 'width: 48px; height: 48px')
volet = (f'\n<span aria-hidden="true" style="align-self: center; width: 40px; height: 4px; border-radius: 999px; background: #D6CEC6"></span>\n'
  f'<div style="display: flex; align-items: flex-start; gap: 12px"><div style="flex: 1 1 auto; padding-top: 6px; display: flex; flex-direction: column; gap: 2px"><h2 style="margin: 0; font-size: 17px; font-weight: 700; line-height: 1.3">{N[0]}</h2><span style="font-size: 14px; line-height: 1.35; color: {GRIS}">{C[0]}</span></div>{fermer}</div>\n'
  f'<div style="padding: 10px 0 12px 0; display: flex; flex-direction: column; gap: 10px">{PASTILLE}<p style="margin: 0; font-size: 28px; font-weight: 700; line-height: 1.15; letter-spacing: -0.5px; text-wrap: balance">{RAISON}</p><p style="margin: 0; font-size: 18px; line-height: 1.45; text-wrap: pretty">{SUITE}</p></div>\n'
  f'<div style="padding-top: 4px; border-top: 1px solid #E7E1DA; display: flex; flex-direction: column; gap: 8px">{SOURCE}</div>\n<div style="height: 6px"></div>{ETIQ}\n')
t = s[:v0] + volet + s[v1:]
ecrit('v4-volet', t[:a] + ligne(N[0], True) + ''.join(map(ligne, N[1:])) + t[b:])
