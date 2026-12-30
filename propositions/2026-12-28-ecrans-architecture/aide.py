#!/usr/bin/env python3
"""Quatre retouches venues de l'analyse d'impact (porteuse, 30/12 ; JU-7.9, version 10, §26). Depuis la racine du dépôt :
  python3 -I .../aide.py adapter <dossier> [--ecrire]    « Nous écrire » (4), signalement (19), réglages (4)
  python3 -I .../aide.py captures <planches-adaptées> <dossier-temporaire>
1 et 2, décidés : les numéros d'aide, une ligne par cas, 48 px au toucher ; 3919 et 119 en plus. 3, décidé : « Ne désinstallez pas
l'application avant. » 4, proposé : ce que Ficolia ne demande jamais. Rien n'est écrit si une seule planche ne correspond pas."""
import glob, os, re, subprocess, sys
CAS = {'15': 'urgence', '112': 'urgence', '3114': 'détresse', '3919': 'violences', '119': 'violences, moins de 18 ans'}
def num(n): return ('<a href="tel:%s" aria-label="Composer le %s, %s" style="min-width: 56px; min-height: 48px; box-sizing: border-box; display: inline-flex; vertical-align: middle; align-items: center; justify-content: center">'
    '<span style="flex: 1 1 auto; min-height: 40px; box-sizing: border-box; padding: 0 10px; border: 1px solid #6E5A6B; border-radius: 999px; background: #FFFFFF; display: flex; align-items: center; justify-content: center; font-size: 17px; font-weight: 700; line-height: 1.2">%s</span></a>') % (n, n, CAS[n], n)
def ligne(texte): return '<p style="margin: 0; font-size: 15px; line-height: 1.4">' + re.sub(r'\[(\d+)\]', lambda m: num(m.group(1)), texte) + '</p>\n'
BLOC = ('<div style="margin: 0 4px; display: flex; flex-direction: column; gap: 2px">\n<p style="margin: 0; font-size: 15px; line-height: 1.4; text-wrap: pretty">Les messages ne sont pas lus tout de suite.</p>\n'
    + ligne("En cas d'urgence&nbsp;: [15] ou [112].") + ligne('En cas de détresse&nbsp;: [3114], gratuit, jour et nuit.')
    + ligne('En cas de violences&nbsp;: [3919], ou [119] <span style="display: inline-block">si vous avez moins de 18 ans.</span>') + '</div>')
ANCIEN = re.compile(r'<div style="display: flex; flex-direction: column; gap: 8px"><p style="[^"]*">Les messages ne sont pas lus tout de suite\. Besoin d\'aide maintenant&nbsp;\? Appels gratuits, jour et nuit\.</p>\n<div style="display: flex; flex-wrap: wrap; gap: 8px">(?:<a href="tel:\d+"(?:(?!</a>).)*</a>){3}</div></div>', re.S)
COPIE = "La copie s'efface à la prochaine sauvegarde du téléphone."
OBJET = '<p style="margin: 0; font-size: 15px; line-height: 1.45; color: #6E5A6B; text-wrap: pretty">L\'e-mail aura pour objet « Réponse à votre message ».</p>'
JAMAIS = OBJET.replace("L'e-mail aura pour objet « Réponse à votre message ».", 'Dans ses e-mails, Ficolia ne demande jamais de mot de passe ni de paiement.')
def un(s, a, b):
    if s.count(a) != 1: raise ValueError(f'{s.count(a)} fois au lieu de 1 : {a[:60]}')
    return s.replace(a, b)
def numeros(s):
    s, n = ANCIEN.subn(lambda m: BLOC, s)
    if n != 3 or "Besoin d'aide maintenant&nbsp;?" in s: raise ValueError(f'numéros : {n} fois au lieu de 3')
    return un(s, "Numéros en boutons de 48 px (porteuse, 29/12 : « Boutons puis canevas ») ; « Besoin d'aide maintenant ? Appels gratuits, jour et nuit. » : Proposition.",
        "Une ligne par cas, 3919 et 119 en plus (porteuse, 30/12 ; JU-7.9, §26). Un appui ouvre le téléphone, numéro déjà écrit ; l'appel ne part pas tout seul. Zones de 48 px.")
REGLES = [('E6-Ecrire*', lambda s: un(numeros(s), OBJET, OBJET + '\n' + JAMAIS)), ('E4-Signalement*', numeros), ('E5-Reglages*', lambda s: un(s, COPIE, COPIE + " Ne désinstallez pas l'application avant."))]
def adapter(dossier, ecrire):
    neuf, err = {}, []
    for motif, regle in REGLES:
        for f in sorted(glob.glob(f'{dossier}/{motif}.dc.html')):
            try: neuf[f] = regle(open(f, encoding='utf-8', newline='').read())
            except ValueError as e: err.append(f'{os.path.basename(f)} : {e}')
    print(len(neuf), 'planches prêtes ;', len(err), 'refusées'); print('\n'.join(err))
    if err or not neuf: sys.exit(1)
    if ecrire:
        for f, s in neuf.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
def captures(neuf, tmp):
    from PIL import Image, ImageDraw, ImageFont
    act = os.path.abspath('prototype/sources/project'); neuf, tmp = os.path.abspath(neuf), os.path.abspath(tmp); os.makedirs(tmp, exist_ok=True)
    if not os.path.exists(tmp + '/assets'): os.symlink(act + '/assets', tmp + '/assets')
    G = {'aide-1-numeros': [('a0', act, 'E6-Ecrire', "Nous écrire : aujourd'hui"), ('a1', neuf, 'E6-Ecrire', 'Nous écrire'), ('a2', neuf, 'E4-Signalement-Verdict', 'Signalement'), ('a3', neuf, 'E4-Signalement-ListeJointes', 'Signalement, avec des photos')],
         'aide-2-textes': [('b1', neuf, 'E5-Reglages-Confirmer', "Effacer l'historique ?"), ('b2', neuf, 'E6-Ecrire-Envoye', 'Message envoyé')]}
    pr = []
    for g in G.values():
        for n, d, f, _ in g:
            open(f'{tmp}/{n}.dc.html', 'w', encoding='utf-8').write(open(f'{d}/{f}.dc.html', encoding='utf-8').read().replace('showStatus: ', 'showStatus: false && ', 1))
            pr.append(subprocess.Popen(['node', 'outils/rendre.mjs', tmp + '/png', f'{tmp}/{n}.dc.html'], stdout=subprocess.PIPE, text=True))
    print(sum(p.communicate()[0].count('erreurs : 0') for p in pr), 'rendus sans erreur sur', len(pr))
    police = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
    for nom, g in G.items():
        im = [Image.open(f'{tmp}/png/{n}.png').convert('RGB') for n, *_ in g]; w = Image.new('RGB', (40 + 820 * len(g), 140 + max(x.height for x in im)), '#E9E4DE'); d = ImageDraw.Draw(w)
        for k, (*_, t) in enumerate(g): w.paste(im[k], (40 + 820 * k, 100)); d.text((40 + 820 * k, 34), t, fill='#321C31', font=police)
        w.save(f'propositions/2026-12-28-ecrans-architecture/{nom}.png', optimize=True)
if sys.argv[1] == 'adapter': adapter(sys.argv[2], '--ecrire' in sys.argv)
else: captures(sys.argv[2], sys.argv[3])
