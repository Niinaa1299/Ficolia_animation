#!/usr/bin/env python3
"""L'écran d'avant les photos, en court (porteuse, 29/12 : « Dessiner plus court »). PROPOSITION. Depuis la racine du dépôt :
  python3 -I .../photos-court.py adapter <dossier> [--ecrire]    les planches E4-Photo* (13)
  python3 -I .../photos-court.py captures <planches-adaptées> <dossier-temporaire>
Le détail (durée, retrait, preuve sans lien avec la personne) va dans la politique de confidentialité, derrière « En savoir plus ».
Rien n'est écrit si une seule planche ne correspond pas."""
import glob, os, subprocess, sys
p15 = lambda t: '<p style="margin: 0; font-size: 15px; line-height: 1.4">' + t + '</p>'
FIN = " sont effacées au bout de [durée à fixer] au plus. Vous pouvez les retirer avant, depuis l'historique."
VERDICT = 'Ficolia ne donne pas de verdict à partir de ces photos : la liste doit être lue et vérifiée.'
EXC = "Une exception : une photo où l'on ne voit que l'emballage peut être gardée comme preuve, sans lien avec vous. Elle ne peut plus être retirée, et peut être montrée à la marque."
GARDE = "Une photo où l'on ne voit que l'emballage peut être gardée et montrée à la marque, même si vous retirez votre envoi."
CHANGE = [
    (p15(VERDICT) + '\n' + p15('Vos photos et le code-barres servent à ajouter ce produit. Les photos' + FIN) + '\n' + p15(EXC),
     p15('Ficolia ne donne pas de verdict à partir de ces photos. Elles servent à ajouter ce produit, puis sont effacées.') + '\n' + p15(GARDE)),
    (p15('Vos photos servent à corriger la fiche. Elles' + FIN) + '\n' + p15(EXC),
     p15('Vos photos servent à corriger la fiche, puis sont effacées.') + '\n' + p15(GARDE))]

def adapter(dossier, ecrire):
    neuf, err = {}, []
    for f in sorted(glob.glob(dossier + '/*.dc.html')):
        s = open(f, encoding='utf-8', newline='').read()
        if EXC not in s: continue
        for a, b in CHANGE:
            if s.count(a) != 1: err.append(f'{os.path.basename(f)} : {s.count(a)} fois au lieu de 1')
            s = s.replace(a, b)
        neuf[f] = s
    print(len(neuf), 'planches prêtes ;', len(err), 'refusées'); print('\n'.join(err))
    if err or not neuf: sys.exit(1)
    if ecrire:
        for f, s in neuf.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')

def captures(neuf, tmp):
    from PIL import Image, ImageDraw, ImageFont
    act = os.path.abspath('prototype/sources/project'); ici = os.path.abspath('propositions/2026-12-28-ecrans-architecture')
    neuf, tmp = os.path.abspath(neuf), os.path.abspath(tmp); os.makedirs(tmp, exist_ok=True)
    if not os.path.exists(tmp + '/assets'): os.symlink(act + '/assets', tmp + '/assets')
    G = [('a0', act, 'E4-Photo', "Un produit : aujourd'hui"), ('a1', neuf, 'E4-Photo', 'Un produit : en court'),
         ('b0', act, 'E4-Photo-Signalement', "Un signalement : aujourd'hui"), ('b1', neuf, 'E4-Photo-Signalement', 'Un signalement : en court')]
    for n, d, f, _ in G: open(f'{tmp}/{n}.dc.html', 'w', encoding='utf-8').write(open(f'{d}/{f}.dc.html', encoding='utf-8').read())
    pr = [subprocess.Popen(['node', 'outils/rendre.mjs', tmp + '/png', f'{tmp}/{n}.dc.html'], stdout=subprocess.PIPE, text=True) for n, *_ in G]
    print(sum(p.communicate()[0].count('erreurs : 0') for p in pr), 'rendus sans erreur sur 4')
    police = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
    im = [Image.open(f'{tmp}/png/{n}.png').convert('RGB') for n, *_ in G]
    w = Image.new('RGB', (40 + 820 * 4, 140 + max(x.height for x in im)), '#E9E4DE'); d = ImageDraw.Draw(w)
    for k, (_, _, _, t) in enumerate(G): w.paste(im[k], (40 + 820 * k, 100)); d.text((40 + 820 * k, 34), t, fill='#321C31', font=police)
    w.save(ici + '/photos-court.png', optimize=True)

if sys.argv[1] == 'adapter': adapter(sys.argv[2], '--ecrire' in sys.argv)
else: captures(sys.argv[2], sys.argv[3])
