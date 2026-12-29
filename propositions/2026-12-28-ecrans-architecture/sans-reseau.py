#!/usr/bin/env python3
"""Première ouverture sans réseau (TE212-E2, proposé), sur le modèle de la pause. Depuis la racine du dépôt :
  python3 -I .../sans-reseau.py creer <dossier>              E3-SansVerdict-ReseauCatalogue, E3-SansVerdict-ReseauCatalogueAttente
  python3 -I .../sans-reseau.py captures <dossier-temporaire>"""
import os, subprocess, sys
SRC = 'prototype/sources/project/'
def un(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def planche(avant, apres):
    s = open(SRC + avant + '.dc.html', encoding='utf-8').read()
    s = s.replace(avant + '.dc.html', apres + '.dc.html').replace('E3-SansVerdict-PauseCatalogueAttente.dc.html', 'E3-SansVerdict-ReseauCatalogueAttente.dc.html').replace('fxv-' + avant.lower(), 'fxv-' + apres.lower())
    s = s.replace('Ficolia — Pause, première ouverture', 'Ficolia — Pas de connexion, première ouverture').replace('Pause · première ouverture', 'Pas de connexion · première ouverture').replace('un produit est scanné pendant la pause', 'un produit est scanné sans connexion').replace('le service revient, le catalogue', 'la connexion revient, le catalogue')
    i, j = s.index('<sc-if value="{{isService}}"'), s.index('<sc-if value="{{isAttente}}"'); b = s[i:j]
    for x, y in (('fdc9c14f1986.mp4', 'e1cd8313daf7.mp4'), ('8468c63685bc.webm', '499b73a87f85.webm'), ('c382ecbe3996.png', 'e82596a7f9b7.png')): b = b.replace(x, y)
    b = b.replace('height: 207px; margin-top: 10px', 'height: 232px; margin-top: -6px').replace('height: 207px', 'height: 232px')
    k, m = b.index('<sc-if value="{{isPauseCat}}"'), b.index('<sc-if value="{{sMaint}}"'); t = b[k:m]
    t = un(t, 'Ficolia fait une pause.&nbsp;', 'Pas de connexion'); t = un(t, 'dès que le service reviendra', 'dès que la connexion reviendra', 2)
    return s[:i] + b[:k] + t + b[m:] + s[j:]
P = {'E3-SansVerdict-ReseauCatalogue': 'E3-SansVerdict-PauseCatalogue', 'E3-SansVerdict-ReseauCatalogueAttente': 'E3-SansVerdict-PauseCatalogueAttente'}
if sys.argv[1] == 'creer':
    for n, a in P.items(): open(f'{sys.argv[2]}/{n}.dc.html', 'w', encoding='utf-8').write(planche(a, n)); print('créée :', n)
else:
    from PIL import Image, ImageDraw, ImageFont
    T = os.path.abspath(sys.argv[2]); os.makedirs(T, exist_ok=True)
    if not os.path.exists(T + '/assets'): os.symlink(os.path.abspath(SRC + 'assets'), T + '/assets')
    B = {'avant': open(SRC + 'E3-SansVerdict-Attente.dc.html', encoding='utf-8').read(), **{n: planche(a, n) for n, a in P.items()}}
    for n, s in B.items(): open(f'{T}/{n}.dc.html', 'w', encoding='utf-8').write(s.replace('&quot;default&quot;:&quot;En boucle&quot;', '&quot;default&quot;:&quot;Image fixe (réduire les animations)&quot;'))
    print(subprocess.run(['node', 'outils/rendre.mjs', T + '/png'] + [f'{T}/{n}.dc.html' for n in B], capture_output=True, text=True).stdout.count('erreurs : 0'), 'rendus sans erreur')
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28); w = Image.new('RGB', (40 + 820 * 3, 1828), '#E9E4DE'); d = ImageDraw.Draw(w)
    for i, (n, t) in enumerate(zip(B, ("Aujourd'hui, après un scan", "Proposé : à l'ouverture", 'Proposé : après un scan'))):
        w.paste(Image.open(f'{T}/png/{n}.png').convert('RGB'), (40 + i * 820, 100)); d.text((40 + i * 820, 34), t, fill='#321C31', font=f)
    w.save('propositions/2026-12-28-ecrans-architecture/sans-reseau-premiere-ouverture.png', optimize=True)
