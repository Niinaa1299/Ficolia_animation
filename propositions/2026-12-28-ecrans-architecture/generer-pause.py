#!/usr/bin/env python3
"""Captures « Ficolia fait une pause » (TE212-E9), avant et après. Ne modifie aucune planche.
Usage, depuis la racine du dépôt : python3 -I propositions/2026-12-28-ecrans-architecture/generer-pause.py <dossier-temporaire>
Les brouillons sont écrits dans le dossier temporaire ; seules les planches de captures vont dans ce dossier."""
import os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

SRC = os.path.abspath('prototype/sources/project')
ICI = os.path.abspath('propositions/2026-12-28-ecrans-architecture')
TMP = os.path.abspath(sys.argv[1]); os.makedirs(TMP, exist_ok=True)
if not os.path.exists(TMP + '/assets'): os.symlink(SRC + '/assets', TMP + '/assets')

def lire(n): return open(f'{SRC}/{n}.dc.html', encoding='utf-8').read()
def un(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
def fige(s): return s.replace('&quot;default&quot;:&quot;En boucle&quot;', '&quot;default&quot;:&quot;Image fixe (réduire les animations)&quot;')

base = fige(lire('E3-SansVerdict-Service'))
CARTE = re.search(r'<section aria-label="Scan en attente".*?</section>', base, re.S).group(0)
P = '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">%s</p>'
BOUTON = ('<div style="flex-shrink: 0; margin: auto 20px 12px 20px; padding-top: 20px"><a href="E1-Scan.dc.html" style="min-height: 56px; box-sizing: border-box; padding: 0 20px; '
          'border: 1px solid #6E5A6B; border-radius: 999px; background: #FFFFFF; color: #321C31; display: flex; align-items: center; justify-content: center; font-size: 17px; '
          'font-weight: 700">Scanner un autre produit</a></div>')

def pause(phrases, carte=True, bouton=False, retour=True):
    s = base
    d = s.index('<sc-if value="{{isService}}"'); f = s.index('<sc-if value="{{isAttente}}"')
    b = s[d:f]
    b = re.sub(r'(Ficolia fait une pause\.&nbsp;</h1>\s*)<p .*?</p>', lambda m: m.group(1) + ''.join(P % x for x in phrases), b, count=1, flags=re.S)
    b = b.replace('>Texte provisoire<', '>Proposition<')
    i = b.index('<div style="flex-shrink: 0; margin: auto 20px 34px 20px')
    b = b[:i] + (CARTE if carte else '') + (BOUTON if bouton else '') + '</div>\n</sc-if>\n'
    s = s[:d] + b + s[f:]
    s = un(s, 'showNav: i !== 5,', 'showNav: true,')
    if not retour: s = re.sub(r'<a href="E1-Scan\.dc\.html" aria-label="Retour au scan".*?</a>', '<span style="height: 44px"></span>', s, count=1, flags=re.S)
    return s

SCAN = 'Votre scan est bien enregistré. Il sera analysé dès que le service reviendra.'
CATA = 'Ficolia doit encore installer son catalogue. L\'installation se fera toute seule, dès que le service reviendra.'
B = {
  'avant': base,
  '2-A': pause([SCAN]),
  '2-B': pause([SCAN], bouton=True),
  '3-ouverture': pause([CATA], carte=False, retour=False),
  '3-scan': pause([CATA, SCAN]),
  '1-verdict': fige(lire('E1-Verdict')),
  '1-actualiser': fige(lire('E3-Verdict-Actualiser')),
}
for n, s in B.items(): open(f'{TMP}/{n}.dc.html', 'w', encoding='utf-8').write(s)
r = subprocess.run(['node', 'outils/rendre.mjs', TMP + '/png'] + [f'{TMP}/{n}.dc.html' for n in B], capture_output=True, text=True)
print(r.stdout, r.stderr)

def police(t):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(p): return ImageFont.truetype(p, t)
    return ImageFont.load_default(t)
def planche(nom, cols):
    w = Image.new('RGB', (40 + 820 * len(cols), 1828), '#E9E4DE'); d = ImageDraw.Draw(w)
    for i, (n, t) in enumerate(cols):
        w.paste(Image.open(f'{TMP}/png/{n}.png').convert('RGB'), (40 + i * 820, 100)); d.text((40 + i * 820, 34), t, fill='#321C31', font=police(28))
    w.save(f'{ICI}/{nom}.png', optimize=True)
planche('pause-cas-2-produit-absent', [('avant', 'Aujourd\'hui'), ('2-A', 'A · la barre d\'onglets suffit'), ('2-B', 'B · avec un bouton en plus')])
planche('pause-cas-3-premiere-ouverture', [('avant', 'Aujourd\'hui'), ('3-ouverture', 'À l\'ouverture'), ('3-scan', 'Après un scan')])
planche('pause-cas-1-produit-du-catalogue', [('1-verdict', 'Produit du catalogue : inchangé'), ('1-actualiser', 'Vert trop ancien : inchangé')])
