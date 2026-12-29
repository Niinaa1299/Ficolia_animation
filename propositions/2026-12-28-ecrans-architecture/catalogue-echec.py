#!/usr/bin/env python3
"""Le premier catalogue ne s'installe pas (TE212-E3, proposé). Depuis la racine du dépôt :
  python3 -I .../catalogue-echec.py creer <dossier>       E3-SansVerdict-CatalogueEchec, E3-SansVerdict-CatalogueEchecAttente
  python3 -I .../catalogue-echec.py recherche <dossier>   E2-Recherche-SansCatalogue dit la même raison (à passer par la session principale)
  python3 -I .../catalogue-echec.py captures <dossier-temporaire>
Deux raisons, dites chacune (T-512) : pas assez de place, catalogue mal arrivé. Le scan est gardé (D-528). Pas de figue animée (brief, §2)."""
import os, subprocess, sys
SRC = 'prototype/sources/project/'; MODELE = 'E3-SansVerdict-CatalogueAttente'; Q = '&quot;'
OUV, ATT = 'E3-SansVerdict-CatalogueEchec', 'E3-SansVerdict-CatalogueEchecAttente'
def un(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def si(nom, corps, vu='false'): return '<sc-if value="{{%s}}" hint-placeholder-val="{{ %s }}">\n%s\n</sc-if>\n' % (nom, vu, corps)
H1 = '<h1 style="margin: 0; font-size: 30px; font-weight: 700; line-height: 1.15; text-align: center; text-wrap: balance">%s</h1>'
P17 = '<p role="status" style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">%s</p>'
NOTE = '<a href="%s" style="display: block; padding: 14px 16px; border: 1.5px dashed #6E5A6B; border-radius: 16px; font-size: 15px; line-height: 1.4; color: #6E5A6B">[Prototype : %s]</a>'
BOUTON = '<div style="flex-shrink: 0; padding: 20px 20px 0 20px"><a href="E1-Scan.dc.html" style="min-height: 56px; box-sizing: border-box; padding: 0 20px; border-radius: 999px; background: #4C2944; color: #FFFFFF; display: flex; align-items: center; justify-content: center; font-size: 17px; font-weight: 700">Réessayer l\'installation</a></div>'
def planche(nom):
    scan = nom == ATT
    s = open(SRC + MODELE + '.dc.html', encoding='utf-8').read()
    s = s.replace(MODELE + '.dc.html', nom + '.dc.html').replace('fxv-' + MODELE.lower(), 'fxv-' + nom.lower())
    s = un(s, 'data-label="Attente du premier catalogue · scan en attente"', 'data-label="Le catalogue ne s\'installe pas · %s"' % ('scan en attente' if scan else 'première ouverture'))
    if not scan:  # à l'ouverture, il n'y a pas d'écran derrière
        i = s.index('<a href="E1-Scan.dc.html" aria-label="Retour au scan"'); j = s.index('</a>', i) + 4
        s = s[:i] + '<span aria-hidden="true" style="height: 44px"></span>' + s[j:]
    i = s.index('<sc-if value="{{isCatalogue}}"'); j = s.index('<sc-if value="{{generic}}"', i); b = s[i:j]
    b = un(b, H1 % 'Ficolia installe son catalogue', si('ePlace', H1 % 'Pas assez de place' + '\n' + P17 % 'Ficolia ne peut pas installer son catalogue. Libérez un peu de place sur votre téléphone, puis réessayez.', 'true')
           + si('eFichier', H1 % "Le catalogue n'est pas installé" + '\n' + P17 % 'Il est mal arrivé sur votre téléphone. Ficolia réessaie toute seule.').rstrip())
    b = un(b, 'Proposition · texte à écrire en séance (TE212-E1)', 'Proposition')
    # après le texte (et la carte du scan) : le bouton, seulement quand la personne a quelque chose à faire
    k = b.rindex('<sc-if value="{{showStatus}}"'); m = b.index('>', b.index('<div', k)) + 1; fin = b.index('</sc-if>', b.rindex('{{catAttente}}')) + 9
    notes = '\n' + ('' if scan else NOTE % (ATT + '.dc.html', 'un produit est scanné') + '\n') + NOTE % ('E1-Scan.dc.html', "le catalogue s'installe enfin") + '\n'
    b = b[:k] + si('ePlace', BOUTON, 'true') + b[k:m] + notes + b[fin:]
    s = s[:i] + b + s[j:]
    s = un(s, 'catAttente: i === 11,', "catAttente: i === 11 && %s,\n      // Le premier catalogue ne s'installe pas (TE212-E3) : la raison se dit ; le scan est gardé (D-528).\n      ePlace: this.props.raison !== 'Catalogue mal arrivé', eFichier: this.props.raison === 'Catalogue mal arrivé'," % ('true' if scan else 'false'))
    # l'onglet « Rechercher » donne la même raison que cet écran
    s = un(s, '''/^(Installation du catalogue|Catalogue ·)/.test(this.props.etat) ? "Le catalogue s'installe"''', "/^(Installation du catalogue|Catalogue ·)/.test(this.props.etat) ? (this.props.raison === 'Catalogue mal arrivé' ? 'Catalogue mal arrivé' : 'Pas assez de place')")
    a = f'{Q}cause{Q}:{{'
    return un(s, a, f'{Q}raison{Q}:{{{Q}editor{Q}:{Q}enum{Q},{Q}options{Q}:[{Q}Pas assez de place{Q},{Q}Catalogue mal arrivé{Q}],{Q}default{Q}:{Q}Pas assez de place{Q},{Q}section{Q}:{Q}Installation ratée : raison{Q}}},' + a)
def recherche(s):
    s = un(s, f"{Q}Le catalogue s'installe{Q},{Q}Pas de connexion{Q},{Q}Ficolia fait une pause{Q}]", f"{Q}Le catalogue s'installe{Q},{Q}Pas de connexion{Q},{Q}Ficolia fait une pause{Q},{Q}Pas assez de place{Q},{Q}Catalogue mal arrivé{Q}]")
    return un(s, '''        : "Ficolia installe son catalogue. La recherche''', '''        : raison === 'Pas assez de place' ? "Pas assez de place sur votre téléphone. Ficolia doit encore installer son catalogue : la recherche par nom sera possible ensuite."
        : raison === 'Catalogue mal arrivé' ? "Le catalogue est mal arrivé. Ficolia réessaie toute seule : la recherche par nom sera possible ensuite."
        : "Ficolia installe son catalogue. La recherche''')
def fichier(s): return un(s, f'{Q}default{Q}:{Q}Pas assez de place{Q}', f'{Q}default{Q}:{Q}Catalogue mal arrivé{Q}')
if sys.argv[1] == 'creer':
    for n in (OUV, ATT): open(f'{sys.argv[2]}/{n}.dc.html', 'w', encoding='utf-8').write(planche(n)); print('créée :', n)
elif sys.argv[1] == 'recherche':
    f = sys.argv[2] + '/E2-Recherche-SansCatalogue.dc.html'; t = recherche(open(f, encoding='utf-8', newline='').read()); open(f, 'w', encoding='utf-8', newline='').write(t); print('recherche : à jour')
else:
    from PIL import Image, ImageDraw, ImageFont
    T = os.path.abspath(sys.argv[2]); os.makedirs(T, exist_ok=True)
    if not os.path.exists(T + '/assets'): os.symlink(os.path.abspath(SRC + 'assets'), T + '/assets')
    o, a = planche(OUV), planche(ATT)
    B = [('p1', o, "Plus de place : à l'ouverture"), ('p2', a, 'Plus de place : après un scan'), ('f1', fichier(o), "Mal arrivé : à l'ouverture"), ('f2', fichier(a), 'Mal arrivé : après un scan')]
    for n, s, _ in B: open(f'{T}/{n}.dc.html', 'w', encoding='utf-8').write(s)
    pr = [subprocess.Popen(['node', 'outils/rendre.mjs', T + '/png', f'{T}/{n}.dc.html'], stdout=subprocess.PIPE, text=True) for n, *_ in B]
    print(sum(p.communicate()[0].count('erreurs : 0') for p in pr), 'rendus sans erreur sur 4')
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28); w = Image.new('RGB', (40 + 820 * 4, 1828), '#E9E4DE'); d = ImageDraw.Draw(w)
    for i, (n, _, t) in enumerate(B): w.paste(Image.open(f'{T}/png/{n}.png').convert('RGB'), (40 + i * 820, 100)); d.text((40 + i * 820, 34), t, fill='#321C31', font=f)
    w.save('propositions/2026-12-28-ecrans-architecture/catalogue-echec.png', optimize=True)
