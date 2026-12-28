#!/usr/bin/env python3
"""Captures de la recherche par nom sur le téléphone (TE212-E11) et sans catalogue (TE212-E5). Ne modifie aucune planche.
Usage, depuis la racine du dépôt : python3 -I propositions/2026-12-28-ecrans-architecture/generer-recherche.py <dossier-temporaire>"""
import os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
SRC = os.path.abspath('prototype/sources/project'); ICI = os.path.abspath('propositions/2026-12-28-ecrans-architecture')
TMP = os.path.abspath(sys.argv[1]); os.makedirs(TMP, exist_ok=True)
if not os.path.exists(TMP + '/assets'): os.symlink(SRC + '/assets', TMP + '/assets')
def lire(n): return open(f'{SRC}/{n}.dc.html', encoding='utf-8').read()
def un(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
hl, cat, res = lire('E2-Recherche-HorsLigne'), lire('E2-Recherche-HorsLigneCatalogue'), lire('E2-Recherche-Resultats')
# la figue pâle du champ vide, reprise telle quelle
d = hl.index('<sc-if value="{{isIdle}}"'); FIGUE = re.search(r'<svg.*?</svg>', hl[d:], re.S).group(0)
def sans(texte, figue):
    s = un(hl, 'hlTexte: this.props.horsLigneTexte ||', 'hlTexte: "%s" ||' % texte)
    if figue:
        a = s.index('<sc-if value="{{hlGFige}}"'); b = s.index('</sc-if>', a)
        bloc = re.sub(r'<img [^>]*>', lambda m: '<div style="height: 232px; display: flex; align-items: center; justify-content: center">' + FIGUE + '</div>', s[a:b], count=1); assert bloc != s[a:b]
        s = s[:a] + bloc + s[b:]
    return s.replace('>Textes provisoires<', '>Proposition<')
B = {'r-avant': hl, 'r-message': un(cat, "'sérum' : '')", "'sérum' : 'lait corps')"), 'r-pareil': res,
     's-installe': sans("Ficolia installe son catalogue. La recherche par nom sera possible dès qu'il sera installé.", True),
     's-connexion': sans("Pas de connexion. Ficolia doit encore installer son catalogue : la recherche par nom sera possible ensuite.", False),
     's-pause': sans("Ficolia fait une pause. Son catalogue doit encore être installé : la recherche par nom sera possible ensuite.", True)}
for n, s in B.items(): open(f'{TMP}/{n}.dc.html', 'w', encoding='utf-8').write(s)
P = [subprocess.Popen(['node', 'outils/rendre.mjs', TMP + '/png'] + [f'{TMP}/{n}.dc.html' for n in g], stdout=subprocess.PIPE, text=True) for g in (list(B)[:3], list(B)[3:])]
print(''.join(p.communicate()[0] for p in P))
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
def planche(nom, cols):
    w = Image.new('RGB', (40 + 820 * len(cols), 1828), '#E9E4DE'); d = ImageDraw.Draw(w)
    for i, (n, t) in enumerate(cols):
        w.paste(Image.open(f'{TMP}/png/{n}.png').convert('RGB'), (40 + i * 820, 100)); d.text((40 + i * 820, 34), t, fill='#321C31', font=f)
    w.save(f'{ICI}/{nom}.png', optimize=True)
planche('recherche-1-sans-connexion', [('r-avant', "Aujourd'hui, sans connexion"), ('r-pareil', 'A · la même qu\'avec connexion'), ('r-message', 'B · avec un message')])
planche('recherche-2-sans-catalogue', [('s-installe', 'Le catalogue s\'installe'), ('s-connexion', 'Pas de connexion'), ('s-pause', 'Ficolia fait une pause')])
