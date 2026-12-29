#!/usr/bin/env python3
"""Un même lien, « En savoir plus sur vos données et vos droits », à trois endroits (porteuse, 29/12, 20 h 37 ; JU-7.9),
puis sur le formulaire de signalement ; et le texte d'avant les photos d'un signalement nomme Ficolia (porteuse, 29/12 : « Faire les deux ») ;
le formulaire de signalement dit son texte en court (« Raccourcir ce texte »). Depuis la racine du dépôt :
  python3 -I .../droits.py adapter <dossier> [--ecrire]    « Réglages » (4), avant les photos (13), « Nous écrire » (4), signalement (19)
  python3 -I .../droits.py captures <planches-adaptées> <dossier-temporaire>
Il ouvre la politique de confidentialité, pas encore écrite (T-543). Rien n'est écrit si une seule planche ne correspond pas."""
import glob, os, subprocess, sys
TEXTE = 'En savoir plus sur vos données et vos droits'
LIEN = '<a href="E6-Confidentialite.dc.html" style="align-self: flex-start; min-height: 48px; margin: 0; text-wrap: balance; display: flex; align-items: center; font-size: 15px; line-height: 1.35; font-weight: 700; color: #321C31; text-decoration: underline; text-underline-offset: 3px">' + TEXTE + '</a>'
ADRESSE = '<p style="margin: 0; font-size: 15px; line-height: 1.4">Votre adresse sert à vous répondre. Ficolia l\'efface, avec votre message, 30 jours après le dernier échange.</p>'
def combien(s, a, n):
    if s.count(a) != n: raise ValueError(f'{s.count(a)} fois au lieu de {n} : {a[:60]}')
ANCIEN = '<a href="E6-Confidentialite.dc.html" style="align-self: flex-start; min-height: 48px; margin: -6px 0; display: flex; align-items: center; font-size: 15px; font-weight: 700; color: #321C31; text-decoration: underline; text-underline-offset: 3px">En savoir plus</a>'
SIGNAL = ('Vos photos servent à corriger la fiche, puis sont effacées.', 'Ficolia utilise vos photos pour corriger la fiche, puis les efface.')
DUREE = ("Votre signalement sert à corriger la fiche. Il est effacé au bout de [durée à fixer] au plus. Vous pouvez le retirer avant, depuis l'historique.", "Ficolia utilise votre signalement pour corriger la fiche, puis l'efface.")
def signalement(s): combien(s, DUREE[0], 1); return liens(s, 1).replace(*DUREE)
def liens(s, n): combien(s, ANCIEN, n); return s.replace(ANCIEN, LIEN)
def photos(s): combien(s, SIGNAL[0], 1); return liens(s, 2).replace(*SIGNAL)
def libelle(s, n): combien(s, '>En savoir plus</a>', n); return s.replace('>En savoir plus</a>', '>' + TEXTE + '</a>')
def adapter(dossier, ecrire):
    regles = [('E5-Reglages*', lambda s: libelle(s, 1)), ('E4-Photo*', photos), ('E4-Signalement*', signalement),
              ('E6-Ecrire*', lambda s: combien(s, ADRESSE, 1) or s.replace(ADRESSE, ADRESSE + '\n' + LIEN))]
    neuf, err = {}, []
    for motif, regle in regles:
        for f in sorted(glob.glob(f'{dossier}/{motif}.dc.html')):
            s = open(f, encoding='utf-8', newline='').read()
            try:
                if TEXTE in s: raise ValueError('déjà à jour')
                neuf[f] = regle(s)
            except ValueError as e: err.append(f'{os.path.basename(f)} : {e}')
    print(len(neuf), 'planches prêtes ;', len(err), 'refusées'); print('\n'.join(err))
    if err or not neuf: sys.exit(1)
    if ecrire:
        for f, s in neuf.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
def captures(neuf, tmp):
    from PIL import Image, ImageDraw, ImageFont
    neuf, tmp = os.path.abspath(neuf), os.path.abspath(tmp); os.makedirs(tmp, exist_ok=True)
    if not os.path.exists(tmp + '/assets'): os.symlink(os.path.abspath('prototype/sources/project/assets'), tmp + '/assets')
    if len(sys.argv) > 4:  # le signalement seul
        G = [('s1', 'E4-Photo-Signalement', 844, 'Avant les photos'), ('s2', 'E4-Signalement-Verdict', 1000, 'Formulaire, sans photo'), ('s3', 'E4-Signalement-ListeJointes', 1080, 'Formulaire, avec des photos')]
    else: G = [('d1', 'E5-Reglages', 1240, 'Réglages'), ('d2', 'E4-Photo', 844, 'Avant les photos : un produit'), ('d3', 'E4-Photo-Signalement', 844, 'Avant les photos : un signalement'), ('d4', 'E6-Ecrire', 1040, 'Nous écrire')]
    for n, f, h, _ in G:
        s = open(f'{neuf}/{f}.dc.html', encoding='utf-8').read().replace('showStatus: ', 'showStatus: false && ', 1)
        open(f'{tmp}/{n}.dc.html', 'w', encoding='utf-8').write(s.replace('height: 844px; box-sizing', f'height: {h}px; box-sizing', 1).replace('&quot;height&quot;:844', f'&quot;height&quot;:{h}'))
    pr = [subprocess.Popen(['node', 'outils/rendre.mjs', tmp + '/png', f'{tmp}/{n}.dc.html'], stdout=subprocess.PIPE, text=True) for n, *_ in G]
    print(sum(p.communicate()[0].count('erreurs : 0') for p in pr), 'rendus sans erreur sur', len(G))
    police = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
    im = [Image.open(f'{tmp}/png/{n}.png').convert('RGB') for n, *_ in G]
    w = Image.new('RGB', (40 + 820 * len(G), 140 + max(x.height for x in im)), '#E9E4DE'); d = ImageDraw.Draw(w)
    for k, (*_, t) in enumerate(G): w.paste(im[k], (40 + 820 * k, 100)); d.text((40 + 820 * k, 34), t, fill='#321C31', font=police)
    w.save('propositions/2026-12-28-ecrans-architecture/droits%s.png' % ('-signalement' if len(sys.argv) > 4 else ''), optimize=True)
if sys.argv[1] == 'adapter': adapter(sys.argv[2], '--ecrire' in sys.argv)
else: captures(sys.argv[2], sys.argv[3])
