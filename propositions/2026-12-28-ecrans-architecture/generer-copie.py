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
     'copie-3-effacer': [('e1', L(N, 'E5-Reglages-Confirmer'), 'Allumé, il reste un envoi'), ('e2', reg(L(N, 'E5-Reglages-Confirmer'), envois='Aucun'), 'Allumé, aucun envoi'), ('e3', reg(L(N, 'E5-Reglages-Confirmer'), envois='Aucun', copie='Désactivée'), 'Éteint, aucun envoi')]}
pr = []
for g in G.values():
    for n, s, _ in g: open(f'{V}/{n}.dc.html', 'w', encoding='utf-8').write(s)
    pr.append(subprocess.Popen(['node', 'outils/rendre.mjs', V + '/png'] + [f'{V}/{n}.dc.html' for n, _, _ in g], stdout=subprocess.PIPE, text=True))
print(sum(p.communicate()[0].count('erreurs : 0') for p in pr), 'rendus sans erreur sur 9')
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
for nom, g in G.items():
    I = [Image.open(f'{V}/png/{n}.png').convert('RGB') for n, _, _ in g]; w = Image.new('RGB', (40 + 820 * len(g), 140 + max(i.height for i in I)), '#E9E4DE'); d = ImageDraw.Draw(w)
    for k, (_, _, t) in enumerate(g): w.paste(I[k], (40 + 820 * k, 100)); d.text((40 + 820 * k, 34), t, fill='#321C31', font=f)
    w.save(f'{D}/{nom}.png', optimize=True)

# « Réglages » en court : avant, la copie seule, toute la page (étiquettes de travail masquées)
LONG = ["Elle permet de retrouver l'historique si votre téléphone est perdu, volé ou cassé.",
        "Elle est gardée sur votre compte Google, avec la sauvegarde de votre téléphone. Sans le code de votre téléphone, elle est illisible.",
        "Il faut un code de verrouillage, et que la sauvegarde du téléphone soit activée.",
        "Sans copie, l'historique reste sur ce téléphone. Si vous changez de téléphone, il peut suivre, à condition que l'ancien marche encore."]
b = h(L(N, 'E5-Reglages'), 1560).replace('showStatus: ', 'showStatus: false && ', 1); assert 'false && ' in b
def un(s, x, y): assert s.count(x) == 1, x; return s.replace(x, y)
SP = '<span style="font-size: 15px; line-height: 1.4; color: #6E5A6B">%s</span>'
i = b.index('<div id="e5-copie-aide"'); i = b.index('<span', i); j = b.index('</span>', i) + 7
avant = b[:i] + ''.join(SP % x for x in LONG) + b[j:]
c = un(b, "Ficolia reçoit des totaux, comme le nombre de scans et les niveaux affichés. Ils servent à mesurer le bon fonctionnement de l'application et à repérer les difficultés d'usage. Jamais le nom d'un produit, ce que vous écrivez ni votre historique.", "Des totaux, comme le nombre de scans. Jamais le nom d'un produit.")
c = un(c, "Si l'application rencontre une erreur, Ficolia reçoit sa description technique, la version du système et le modèle du téléphone. Jamais le nom d'un produit, ce que vous écrivez ni votre historique.", "Pour nous aider à la corriger. Jamais le nom d'un produit.")
c = un(c, 'Le détail des totaux, dans la politique de confidentialité', 'En savoir plus')
i = c.index('<a href="E6-Confidentialite.dc.html"'); j = c.index('</a>', i) + 4; lien = c[i:j]; c = c[:i] + c[j:]  # un seul lien, sous les deux réglages
i = c.index('</button>\n</div>', c.index('id="e5-rapport-nom"')) + 16; c = c[:i] + lien + '\n' + c[i:]
g = [('p1', avant, 'Avant'), ('p2', b, 'La copie en court'), ('p3', c, 'Toute la page en court')]
for n, s, _ in g: open(f'{V}/{n}.dc.html', 'w', encoding='utf-8').write(s)
print(subprocess.run(['node', 'outils/rendre.mjs', V + '/png'] + [f'{V}/{n}.dc.html' for n, _, _ in g], capture_output=True, text=True).stdout.count('erreurs : 0'), 'rendus sans erreur sur 3')
I = [Image.open(f'{V}/png/{n}.png').convert('RGB') for n, _, _ in g]; w = Image.new('RGB', (40 + 820 * 3, 140 + max(x.height for x in I)), '#E9E4DE'); d = ImageDraw.Draw(w)
for k, (_, _, t) in enumerate(g): w.paste(I[k], (40 + 820 * k, 100)); d.text((40 + 820 * k, 34), t, fill='#321C31', font=f)
w.save(f'{D}/copie-4-reglages-courts.png', optimize=True)
