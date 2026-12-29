#!/usr/bin/env python3
"""Captures de la copie de l'historique. Usage : python3 -I .../generer-copie.py <planches-adaptées> <dossier-temporaire>"""
import os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
N, V = map(os.path.abspath, sys.argv[1:3]); A = os.path.abspath('prototype/sources/project'); D = os.path.abspath('propositions/2026-12-28-ecrans-architecture'); os.makedirs(V, exist_ok=True)
if not os.path.exists(V + '/assets'): os.symlink(A + '/assets', V + '/assets')
L = lambda d, n: open(f'{d}/{n}.dc.html', encoding='utf-8').read()
def reg(s, **k):
    for c, v in k.items():
        s, n = re.subn(r'(&quot;' + c + r'&quot;:\{.*?&quot;default&quot;:)&quot;.*?&quot;', lambda m: m.group(1) + '&quot;' + v + '&quot;', s, count=1); assert n, c
    return s
def h(s, x): return s.replace('height: 844px; box-sizing', f'height: {x}px; box-sizing', 1).replace('&quot;height&quot;:844', f'&quot;height&quot;:{x}')
G = {'copie-1-reglages': [('r0', h(L(A, 'E5-Reglages'), 980), "Aujourd'hui"), ('r1', h(reg(L(N, 'E5-Reglages'), copie='Désactivée'), 980), 'Interrupteur éteint'), ('r2', h(L(N, 'E5-Reglages'), 980), 'Interrupteur allumé')],
     'copie-2-historique': [('h1', h(reg(L(N, 'E5-Historique'), copie='Désactivée'), 940), 'Interrupteur éteint'), ('h2', h(L(N, 'E5-Historique'), 940), 'Interrupteur allumé'), ('h3', L(N, 'E5-Historique-Vide'), 'Historique vide')],
     'copie-3-effacer': [('e1', L(N, 'E5-Reglages-Confirmer'), 'Allumé, il reste un envoi'), ('e2', reg(L(N, 'E5-Reglages-Confirmer'), envois='Aucun'), 'Allumé, aucun envoi'), ('e3', reg(L(N, 'E5-Reglages-Confirmer'), envois='Aucun', copie='Désactivée'), 'Éteint, aucun envoi')],
     'copie-5-sans-code': [('k1', h(reg(L(N, 'E5-Reglages'), verrou='Sans code'), 1040), 'Réglages, sans code'), ('k2', h(reg(L(N, 'E5-Historique'), verrou='Sans code'), 960), 'Historique, sans code'), ('k3', reg(L(N, 'E5-Reglages-Confirmer'), verrou='Sans code', envois='Aucun'), 'Effacer, sans code')]}
pr = []
for g in G.values():
    for n, s, _ in g: open(f'{V}/{n}.dc.html', 'w', encoding='utf-8').write(s)
    pr.append(subprocess.Popen(['node', 'outils/rendre.mjs', V + '/png'] + [f'{V}/{n}.dc.html' for n, _, _ in g], stdout=subprocess.PIPE, text=True))
print(sum(p.communicate()[0].count('erreurs : 0') for p in pr), 'rendus sans erreur sur 12')
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
for nom, g in G.items():
    I = [Image.open(f'{V}/png/{n}.png').convert('RGB') for n, _, _ in g]; w = Image.new('RGB', (40 + 820 * len(g), 140 + max(i.height for i in I)), '#E9E4DE'); d = ImageDraw.Draw(w)
    for k, (_, _, t) in enumerate(g): w.paste(I[k], (40 + 820 * k, 100)); d.text((40 + 820 * k, 34), t, fill='#321C31', font=f)
    w.save(f'{D}/{nom}.png', optimize=True)

# « Réglages » en court : avant, après (étiquettes de travail masquées)
g = [('p1', L(A, 'E5-Reglages'), "Dans le prototype aujourd'hui"), ('p2', L(N, 'E5-Reglages'), 'En court')]
g = [(n, h(s, 1560).replace('showStatus: ', 'showStatus: false && ', 1), t) for n, s, t in g]
for n, s, _ in g: open(f'{V}/{n}.dc.html', 'w', encoding='utf-8').write(s)
print(subprocess.run(['node', 'outils/rendre.mjs', V + '/png'] + [f'{V}/{n}.dc.html' for n, _, _ in g], capture_output=True, text=True).stdout.count('erreurs : 0'), 'rendus sans erreur sur 2')
I = [Image.open(f'{V}/png/{n}.png').convert('RGB') for n, _, _ in g]; w = Image.new('RGB', (40 + 820 * 2, 140 + max(x.height for x in I)), '#E9E4DE'); d = ImageDraw.Draw(w)
for k, (_, _, t) in enumerate(g): w.paste(I[k], (40 + 820 * k, 100)); d.text((40 + 820 * k, 34), t, fill='#321C31', font=f)
w.save(f'{D}/copie-4-reglages-courts.png', optimize=True)
