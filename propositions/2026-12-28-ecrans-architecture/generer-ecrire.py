#!/usr/bin/env python3
"""Captures : « Nous écrire », urgence et détresse, copie sans code. Usage : python3 -I .../generer-ecrire.py <planches-adaptées> <dossier-temporaire>"""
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
G = {'ecrire-1-nous-ecrire': [('a0', L(A, 'E6-Ecrire'), "Aujourd'hui"), ('a1', L(N, 'E6-Ecrire'), 'À l\'écran'), ('a2', h(L(N, 'E6-Ecrire'), 980), 'En entier'), ('a3', L(N, 'E6-Ecrire-Envoye'), 'Message envoyé')],
     'ecrire-2-signalement': [('b0', L(N, 'E4-Signalement'), 'Début : sans l\'encadré'), ('b1', L(N, 'E4-Signalement-Message'), 'Sans photo'), ('b2', L(N, 'E4-Signalement-ListeJointes'), 'Avec des photos'), ('b3', L(N, 'E4-Signalement-Echec'), 'Envoi impossible')],
     'copie-5-sans-code': [('c1', h(reg(L(N, 'E5-Reglages'), verrou='Sans code'), 1040), 'Réglages, sans code'), ('c2', h(reg(L(N, 'E5-Historique'), verrou='Sans code'), 960), 'Historique, sans code'), ('c3', reg(L(N, 'E5-Reglages-Confirmer'), verrou='Sans code', envois='Aucun'), 'Effacer, sans code')]}
pr = []
for g in G.values():
    for n, s, _ in g: open(f'{V}/{n}.dc.html', 'w', encoding='utf-8').write(s.replace('&quot;default&quot;:&quot;En boucle&quot;', '&quot;default&quot;:&quot;Image fixe (réduire les animations)&quot;'))
    pr.append(subprocess.Popen(['node', 'outils/rendre.mjs', V + '/png'] + [f'{V}/{n}.dc.html' for n, _, _ in g], stdout=subprocess.PIPE, text=True))
print(sum(p.communicate()[0].count('erreurs : 0') for p in pr), 'rendus sans erreur sur 11')
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
for nom, g in G.items():
    I = [Image.open(f'{V}/png/{n}.png').convert('RGB') for n, _, _ in g]; w = Image.new('RGB', (40 + 820 * len(g), 140 + max(i.height for i in I)), '#E9E4DE'); d = ImageDraw.Draw(w)
    for k, (_, _, t) in enumerate(g): w.paste(I[k], (40 + 820 * k, 100)); d.text((40 + 820 * k, 34), t, fill='#321C31', font=f)
    w.save(f'{D}/{nom}.png', optimize=True)
