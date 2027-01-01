#!/usr/bin/env python3
"""Le verdict allaitement d'une palette et d'un kit (TE28-D19, TE28-D34), sur le modèle de leur verdict grossesse. Depuis la racine du dépôt :
  python3 -I .../allaitement-listes.py creer <dossier>                E3-Allaitement-Palette(+Liste), E3-Allaitement-Kit(+Liste)
  python3 -I .../allaitement-listes.py adapter <dossier> [--ecrire]   E3-Produit-Palette et E3-Produit-Kit y mènent
  python3 -I .../allaitement-listes.py captures <planches> <dossier-temporaire>
Niveaux d'exemple, fictifs : les mêmes qu'en grossesse. Phrases : celles de la ligne allaitement (E1-Allaitement). Une liste jaune qui
contient du parfum porte la case « Produit parfumé », comme un lait corps ; rien sur le mamelon, qui ne vaut que pour les soins du corps."""
import os, re, subprocess, sys
SRC = 'prototype/sources/project/'
def un(s, a, b, n=1):
    if s.count(a) != n: raise ValueError(f'{s.count(a)} fois au lieu de {n} : {a[:80]}')
    return s.replace(a, b)
def entre(s, a, b): i = s.index(a); return s[i:s.index(b, i)]
def morceaux():
    """L'icône, le style de la case et le texte de « Produit parfumé », repris d'E1-Allaitement."""
    e = open(SRC + 'E1-Allaitement.dc.html', encoding='utf-8').read(); cases = entre(e, '<sc-if value="{{elsCases}}"', '<sc-if value="{{showRenvoiCase}}"')
    icone = re.search(r'\{\{ el\.icParfum \}\}"[^>]*>(<svg.*?</svg>)', cases, re.S).group(1)
    bouton = re.search(r'aria-label="\{\{ el\.ariaA \}\}" style="([^"]*)"', cases).group(1)
    texte = re.search(r"texte: \"(Le parfum peut couvrir[^\"]*)\", src: 'parfum'", e).group(1)
    return icone, bouton, texte
def case():
    icone, bouton, texte = morceaux()
    bloc = ('<sc-if value="{{parfumOn}}" hint-placeholder-val="{{ false }}">\n<!-- Case « Produit parfumé » : la même que sur E1-Allaitement (verdict vert ou jaune seulement). -->\n<div style="flex-shrink: 0; margin: 16px 20px 0 20px; display: flex; flex-direction: column">\n'
      '<h2 style="margin: 0 0 8px 0; font-size: {{fs.small}}; font-weight: 700; line-height: 1.3; color: #6E5A6B">À savoir sur ce verdict</h2>\n'
      '<button type="button" sc-camel-on-click="{{openParfum}}" aria-haspopup="dialog" style="' + bouton + '">\n<span aria-hidden="true" style="width: 36px; height: 36px; flex-shrink: 0; border-radius: 999px; background: #F1ECE4; display: flex; align-items: center; justify-content: center">' + icone + '</span>\n'
      '<span style="font-size: {{fs.small}}; font-weight: 700; line-height: 1.25">Produit parfumé</span>\n</button>\n</div>\n</sc-if>\n')
    volet = ('<sc-if value="{{parfumOuvert}}" hint-placeholder-val="{{ false }}">\n<div style="position: absolute; inset: 0; display: flex; flex-direction: column; justify-content: flex-end">\n'
      '<button type="button" class="e1-voile" sc-camel-on-click="{{closeParfum}}" aria-label="Fermer" style="position: absolute; inset: 0; width: 100%; height: 100%; padding: 0; border: 0; background: rgba(30,26,30,0.38); cursor: pointer; transform: none"></button>\n'
      '<div role="dialog" aria-modal="true" aria-label="Produit parfumé" class="e1-volet" style="position: relative; box-sizing: border-box; max-height: 82%; overflow-y: auto; padding: 10px 24px 28px 24px; border-radius: 28px 28px 0 0; background: #FFFFFF; color: #321C31; box-shadow: 0 -8px 24px rgba(0,0,0,0.18); display: flex; flex-direction: column; gap: 12px">\n'
      '<span aria-hidden="true" style="align-self: center; width: 40px; height: 4px; border-radius: 999px; background: #D6CEC6"></span>\n<h2 style="margin: 8px 0 0 0; font-size: {{fs.label}}; font-weight: 700; line-height: 1.25">Produit parfumé</h2>\n'
      '<p style="margin: 0; font-size: {{fs.row}}; line-height: 1.45; text-wrap: pretty">' + texte + '</p>\n<p style="margin: 0; font-size: {{fs.small}}; line-height: 1.4; color: #6E5A6B">Source : Schaal et Marlier</p>\n'
      '<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}">\n<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Texte provisoire</span>\n</sc-if>\n'
      '<button type="button" sc-camel-on-click="{{closeParfum}}" style="min-height: 52px; padding: 8px 20px; border: 1px solid #E7E1DA; border-radius: 999px; background: #FAF8F4; color: #321C31; font-family: inherit; font-size: {{fs.row}}; font-weight: 700; cursor: pointer">Fermer</button>\n</div>\n</div>\n</sc-if>\n')
    return bloc, volet
def planche(objet, liste):
    s = open(f'{SRC}E3-Verdict-{objet}{"Liste" if liste else ""}.dc.html', encoding='utf-8').read()
    s = s.replace('E3-Verdict-' + objet, 'E3-Allaitement-' + objet)
    s = un(s, '>Grossesse</h1>', '>Allaitement</h1>'); s = s.replace('Verdict grossesse', 'Verdict allaitement')
    s = un(s, 'sans effet nocif connu pour la grossesse.', "sans effet nocif connu pour l'allaitement."); s = un(s, 'officiellement déconseillé pendant la grossesse.', "officiellement déconseillé pendant l'allaitement.")
    s = un(s, "ligne: 'grossesse'", "ligne: 'allaitement'"); s = un(s, 'href="E4-Signalement.dc.html"', 'href="E4-Signalement-Allaitement.dc.html"')
    s = s.replace("['G1a',null,'G3a','G4b']", "['A1a',null,'A3a','A4b']").replace("['G1a',null,null,'G4b']", "['A1a',null,null,'A4b']")
    if liste:
        bloc, volet = case(); s = un(s, 'href="E1-Ingredients.dc.html"', 'href="E1-Ingredients-Allaitement.dc.html"')
        i = s.rindex('<div', 0, re.search(r'<h2[^>]*>Composition</h2>', s).start()); s = s[:i] + bloc + s[i:]
        s = un(s, '<sc-if value="{{showAlert}}" hint-placeholder-val="{{ false }}">', volet + '<sc-if value="{{showAlert}}" hint-placeholder-val="{{ false }}">')
        s = un(s, '      teinte: teinte,\n', "      teinte: teinte,\n      parfumOn: i === 1, parfumOuvert: i === 1 && !!st.parfum,\n      openParfum: function () { self.setState({ parfum: true }); }, closeParfum: function () { self.setState({ parfum: false }); },\n")
    return s
NOMS = [('Palette', False), ('Palette', True), ('Kit', False), ('Kit', True)]
def adapter(dossier, ecrire):
    neuf, err = {}, []
    for o in ('Palette', 'Kit'):
        f = f'{dossier}/E3-Produit-{o}.dc.html'; s = open(f, encoding='utf-8', newline='').read()
        try:
            s = un(s, 'href="E1-Allaitement.dc.html"', f'href="E3-Allaitement-{o}.dc.html"'); s, n = re.subn(r'<span style="[^"]*">\[Prototype : la ligne allaitement mène à un exemple\]</span>\n', '', s)
            if n != 1: raise ValueError('étiquette')
            neuf[f] = s.replace(' Ligne allaitement non dessinée : même modèle.', ' La ligne allaitement suit le même modèle.')
        except ValueError as e: err.append(f'{os.path.basename(f)} : {e}')
    print(len(neuf), 'planches prêtes ;', len(err), 'refusées'); print('\n'.join(err))
    if err: sys.exit(1)
    if ecrire:
        for f, s in neuf.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
def captures(dossier, tmp):
    from PIL import Image, ImageDraw, ImageFont
    dossier, tmp = os.path.abspath(dossier), os.path.abspath(tmp); os.makedirs(tmp, exist_ok=True)
    if not os.path.exists(tmp + '/assets'): os.symlink(os.path.abspath(SRC + 'assets'), tmp + '/assets')
    L = lambda n: open(f'{dossier}/{n}.dc.html', encoding='utf-8').read()
    jaune = lambda s: un(s, '&quot;default&quot;:&quot;3 · Composition préoccupante&quot;', '&quot;default&quot;:&quot;2 · Composition à signal modéré&quot;')
    B = [('p1', L('E3-Allaitement-Palette'), 'Palette'), ('p2', jaune(L('E3-Allaitement-PaletteListe')), 'Palette : « Teinte 3 »'), ('k1', L('E3-Allaitement-Kit'), 'Coloration'), ('k2', L('E3-Allaitement-KitListe'), 'Coloration : « Crème colorante »')]
    for n, s, _ in B: open(f'{tmp}/{n}.dc.html', 'w', encoding='utf-8').write(s)
    pr = [subprocess.Popen(['node', 'outils/rendre.mjs', tmp + '/png', f'{tmp}/{n}.dc.html'], stdout=subprocess.PIPE, text=True) for n, *_ in B]
    print(sum(p.communicate()[0].count('erreurs : 0') for p in pr), 'rendus sans erreur sur 4')
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28); w = Image.new('RGB', (40 + 820 * 4, 1828), '#E9E4DE'); d = ImageDraw.Draw(w)
    for i, (n, _, t) in enumerate(B): w.paste(Image.open(f'{tmp}/png/{n}.png').convert('RGB'), (40 + i * 820, 100)); d.text((40 + i * 820, 34), t, fill='#321C31', font=f)
    w.save('propositions/2026-12-28-ecrans-architecture/allaitement-listes.png', optimize=True)
if sys.argv[1] == 'creer':
    for o, l in NOMS:
        n = f'E3-Allaitement-{o}{"Liste" if l else ""}'; open(f'{sys.argv[2]}/{n}.dc.html', 'w', encoding='utf-8').write(planche(o, l)); print('créée :', n)
elif sys.argv[1] == 'adapter': adapter(sys.argv[2], '--ecrire' in sys.argv)
else: captures(sys.argv[2], sys.argv[3])
