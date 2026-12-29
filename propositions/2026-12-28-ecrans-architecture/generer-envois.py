#!/usr/bin/env python3
"""Captures de « Retirer cet envoi ». Usage, depuis la racine : python3 -I .../generer-envois.py <dossier-de-planches-adaptées> <dossier-temporaire>
(le premier dossier est une copie de prototype/sources/project passée par envois.py creer puis adapter --ecrire)"""
import os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
SRC, TMP = map(os.path.abspath, sys.argv[1:3]); ICI = os.path.abspath('propositions/2026-12-28-ecrans-architecture'); os.makedirs(TMP, exist_ok=True)
if not os.path.exists(TMP + '/assets'): os.symlink(SRC + '/assets', TMP + '/assets')
L = lambda n: open(f'{SRC}/{n}.dc.html', encoding='utf-8').read()
def reg(s, **k):
    for c, v in k.items():
        s, n = re.subn(r'(&quot;' + c + r'&quot;:\{.*?&quot;default&quot;:)&quot;.*?&quot;', lambda m: m.group(1) + '&quot;' + v + '&quot;', s, count=1); assert n, c
    return s
def haut(s, h):
    assert 'height: 844px; box-sizing' in s; return s.replace('height: 844px; box-sizing', f'height: {h}px; box-sizing', 1).replace('&quot;height&quot;:844', f'&quot;height&quot;:{h}')
C, R = L('E5-Envois-Confirmer'), L('E5-Envois-Retire'); P = L('E4-Photo'); V = L('E4-Photo-Relecture')
# ma version courte, à côté (question c)
i = P.index('<p style="margin: 0; font-size: 15px; line-height: 1.4">Vos photos et le code-barres servent à ajouter ce produit.</p>'); j = P.index('<a href="E6-Confidentialite.dc.html"', i)
p = '<p style="margin: 0; font-size: 15px; line-height: 1.4">%s</p>\n'
COURT = P[:i] + p % "Vos photos et le code-barres servent à ajouter ce produit. Les photos sont effacées au bout de [durée à fixer] au plus. Vous pouvez les retirer avant, depuis l'historique." + \
    p % "Une exception : une photo où l'on ne voit que l'emballage peut être gardée comme preuve, sans lien avec vous. Elle ne peut plus être retirée, et peut être montrée à la marque." + P[j:]
COURT = COURT.replace('color: #6E5A6B">Texte provisoire</span>', 'color: #6E5A6B">Proposition</span>')
k = V.index('<sc-if value="{{readyAlone}}"'); k = V.index('>', k) + 1
COURT2 = V[:k] + '\n<p style="margin: 0 4px; font-size: 15px; line-height: 1.4; text-wrap: pretty">En envoyant vos photos, vous autorisez Ficolia à les utiliser pour ajouter ce produit.</p>' + V[k:]
B = {'h': L('E5-Historique'), 'l': haut(L('E5-Envois'), 1520), 'v': reg(L('E5-Envois'), depart='Page vide'),
  'c1': C, 'c2': reg(C, envoi='Signalement'), 'c3': reg(C, envoi='Signalement et photos'), 'c4': reg(C, envoi="Rien n'est encore parti"),
  'r1': R, 'r2': reg(R, envoi='Signalement'), 'r3': reg(R, envoi='Signalement et photos'), 'r4': reg(R, envoi="Rien n'est encore parti"), 'r5': reg(R, serveur='Ne répond pas'),
  'p1': P, 'p2': haut(P, 1000), 'p3': COURT, 'p4': COURT2, 's1': L('E4-Photo-Signalement'), 's2': haut(L('E4-Signalement-Verdict'), 920),
  'f1': L('E4-Photo-Envoyees'), 'f2': L('E4-Signalement-Envoye'), 'e1': L('E5-Reglages-Confirmer'), 'e2': reg(L('E5-Reglages-Confirmer'), envois='Aucun')}
for n, s in B.items(): open(f'{TMP}/{n}.dc.html', 'w', encoding='utf-8').write(s)
K = list(B); pr = [subprocess.Popen(['node', 'outils/rendre.mjs', TMP + '/png'] + [f'{TMP}/{n}.dc.html' for n in K[g::4]], stdout=subprocess.PIPE, text=True) for g in range(4)]
print(sum(x.communicate()[0].count('erreurs : 0') for x in pr), 'rendus sans erreur sur', len(B))
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 27)
def planche(nom, cols):
    im = [Image.open(f'{TMP}/png/{n}.png').convert('RGB') for n, _ in cols]; w = Image.new('RGB', (40 + 820 * len(cols), 140 + max(i.height for i in im)), '#E9E4DE'); d = ImageDraw.Draw(w)
    for i, (n, t) in enumerate(cols): w.paste(im[i], (40 + i * 820, 100)); d.text((40 + i * 820, 34), t, fill='#321C31', font=f)
    w.save(f'{ICI}/envois-{nom}.png', optimize=True)
planche('1-historique-et-page', [('h', 'Historique : « Vos envois »'), ('l', 'La page, tous les états'), ('v', 'La page vide')])
planche('2-confirmation', [('c1', 'Photos'), ('c2', 'Signalement'), ('c3', 'Signalement et photos'), ('c4', "Rien n'est encore parti")])
planche('3-apres', [('r1', 'Photos'), ('r2', 'Signalement'), ('r3', 'Signalement et photos'), ('r4', "Rien n'était parti"), ('r5', 'Le serveur ne répond pas')])
planche('4-avant-photos', [('p1', 'Ton texte, à l\'écran'), ('p2', 'Ton texte, en entier'), ('p3', 'Ma version courte : départ'), ('p4', '… et au moment d\'envoyer')])
planche('5-signalement-fin-effacer', [('s1', 'Photos d\'un signalement'), ('s2', 'Avant un signalement'), ('f1', 'Après des photos'), ('f2', 'Après un signalement'), ('e1', 'Effacer, il reste un envoi'), ('e2', 'Effacer, aucun envoi')])
