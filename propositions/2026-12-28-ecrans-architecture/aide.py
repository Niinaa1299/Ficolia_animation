#!/usr/bin/env python3
"""Quatre retouches venues de l'analyse d'impact (porteuse, 30/12 ; JU-7.9, version 10, §26). Depuis la racine du dépôt :
  python3 -I .../aide.py adapter <dossier> [--ecrire]    « Nous écrire » (4), signalement (19), réglages (4)
  python3 -I .../aide.py captures <planches-adaptées> <dossier-temporaire>
Rendu du 30/12 refusé (porteuse, 01/01 : « trop lourd »). Depuis : une phrase, un lien, et les cinq numéros dans un volet, 48 px au toucher.
« Effacer l'historique ? » : « Ne désinstallez pas l'application avant. » La phrase sur les e-mails de Ficolia est abandonnée. Rien n'est écrit si une seule planche ne correspond pas."""
import glob, os, re, subprocess, sys
CAS = {'15': 'urgence', '112': 'urgence', '3114': 'détresse', '3919': 'violences', '119': 'violences, moins de 18 ans'}
AIDE = "Besoin d'aide maintenant&nbsp;?"
# Au-dessus du bouton d'envoi : une phrase et un lien. Les numéros sont dans un volet (porteuse, 01/01 : « trop lourd »).
BLOC = ('<div style="margin: 0 4px; display: flex; flex-direction: column">\n<p style="margin: 0; font-size: 15px; line-height: 1.4; text-wrap: pretty">Les messages ne sont pas lus tout de suite.</p>\n'
    '<button type="button" sc-camel-on-click="{{ouvrirAide}}" aria-haspopup="dialog" style="align-self: flex-start; min-height: 48px; padding: 0; border: 0; background: transparent; color: #321C31; font-family: inherit; font-size: 15px; font-weight: 700; line-height: 1.35; text-align: left; text-decoration: underline; text-underline-offset: 3px; cursor: pointer">' + AIDE + '</button>\n</div>')
def num(n): return ('<a href="tel:%s" aria-label="Composer le %s, %s" style="min-width: 64px; min-height: 48px; box-sizing: border-box; padding: 0 12px; border: 1px solid #6E5A6B; border-radius: 999px; background: #FFFFFF; color: #321C31; display: flex; align-items: center; justify-content: center; font-size: 19px; font-weight: 700; line-height: 1.2">%s</a>') % (n, n, CAS[n], n)
def cas(titre, suite, *n):
    return ('<div style="padding: 12px 0; border-top: 1px solid #E7E1DA; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px 12px">\n<p style="margin: 0; flex: 1 1 130px; font-size: 17px; line-height: 1.35">' + titre
        + ('<span style="display: block; font-size: 15px; line-height: 1.4; color: #6E5A6B">%s</span>' % suite if suite else '') + '</p>\n<div style="display: flex; align-items: center; gap: 8px; font-size: 15px">' + '<span>ou</span>'.join(map(num, n)) + '</div>\n</div>\n')
VOLET = ('<sc-if value="{{aideOuverte}}" hint-placeholder-val="{{ false }}">\n<!-- Numéros d\'aide dans un volet (porteuse, 30/12 et 01/01 ; JU-7.9, §26). Un appui ouvre le téléphone, numéro déjà écrit ; l\'appel ne part pas tout seul. Relectures à venir : avocat, sage-femme. -->\n'
    '<div style="position: fixed; top: 0; left: 0; z-index: 5; width: min(100vw, 390px); height: min(100vh, 844px); display: flex; flex-direction: column; justify-content: flex-end">\n'
    '<button type="button" class="aide-voile" sc-camel-on-click="{{fermerAide}}" aria-label="Fermer" style="position: absolute; inset: 0; width: 100%; height: 100%; padding: 0; border: 0; background: rgba(30,26,30,0.38); cursor: pointer; transform: none"></button>\n'
    '<div role="dialog" aria-modal="true" aria-labelledby="aide-titre" class="aide-volet" style="position: relative; box-sizing: border-box; max-height: 82%; overflow-y: auto; padding: 10px 24px 28px 24px; border-radius: 28px 28px 0 0; background: #FFFFFF; color: #321C31; box-shadow: 0 -8px 24px rgba(0,0,0,0.18); display: flex; flex-direction: column">\n'
    '<span aria-hidden="true" style="align-self: center; flex-shrink: 0; width: 40px; height: 4px; border-radius: 999px; background: #D6CEC6"></span>\n<h2 id="aide-titre" style="margin: 20px 0 14px 0; font-size: 20px; font-weight: 700; line-height: 1.25">' + AIDE + '</h2>\n'
    + cas("En cas d'urgence", '', '15', '112') + cas('En cas de détresse', 'Gratuit, jour et nuit', '3114') + cas('En cas de violences', '119 si vous avez moins de 18 ans', '3919', '119')
    + '<button type="button" sc-camel-on-click="{{fermerAide}}" style="flex-shrink: 0; margin-top: 12px; min-height: 52px; padding: 8px 20px; border: 1px solid #6E5A6B; border-radius: 999px; background: #FFFFFF; color: #321C31; font-family: inherit; font-size: 17px; font-weight: 700; cursor: pointer">Fermer</button>\n</div>\n</div>\n</sc-if>\n')
STYLE = ('@keyframes aide-monte{from{transform:translateY(100%)}to{transform:translateY(0)}}\n@keyframes aide-fondu{from{opacity:0}to{opacity:1}}\n.aide-volet{animation:aide-monte 280ms cubic-bezier(0.32,0.72,0,1)}.aide-voile{animation:aide-fondu 200ms cubic-bezier(0.23,1,0.32,1)}\n'
    '@media (prefers-reduced-motion:reduce){.aide-volet{animation:aide-fondu 200ms ease}}\n')
ANCIEN = re.compile(r'<div style="display: flex; flex-direction: column; gap: 8px"><p style="[^"]*">Les messages ne sont pas lus tout de suite\. Besoin d\'aide maintenant&nbsp;\? Appels gratuits, jour et nuit\.</p>\n<div style="display: flex; flex-wrap: wrap; gap: 8px">(?:<a href="tel:\d+"(?:(?!</a>).)*</a>){3}</div></div>', re.S)
COPIE = "La copie s'efface à la prochaine sauvegarde du téléphone."
def un(s, a, b):
    if s.count(a) != 1: raise ValueError(f'{s.count(a)} fois au lieu de 1 : {a[:60]}')
    return s.replace(a, b)
def numeros(s):
    s, n = ANCIEN.subn(lambda m: BLOC, s)
    if n != 3 or "Appels gratuits, jour et nuit.</p>" in s: raise ValueError(f'numéros : {n} fois au lieu de 3')
    s = un(s, "Numéros en boutons de 48 px (porteuse, 29/12 : « Boutons puis canevas ») ; « Besoin d'aide maintenant ? Appels gratuits, jour et nuit. » : Proposition.",
        "Les numéros sont dans un volet, avec le 3919 et le 119 (porteuse, 30/12 et 01/01) ; « Besoin d'aide maintenant ? » : Proposition.")
    s = un(s, '</style>', STYLE + '</style>'); i = s.rindex('</div>\n</x-dc>'); s = s[:i] + VOLET + s[i:]
    return un(s, '\n    return {\n', "\n    return {\n      aideOuverte: !!(this.state && this.state.aide), ouvrirAide: function () { self.setState({ aide: true }); }, fermerAide: function () { self.setState({ aide: false }); },\n")
REGLES = [('E6-Ecrire*', numeros), ('E4-Signalement*', numeros), ('E5-Reglages*', lambda s: un(s, COPIE, COPIE + " Ne désinstallez pas l'application avant."))]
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
    G = {'aide-1-numeros': [('a0', act, 'E6-Ecrire', "Nous écrire : aujourd'hui"), ('a1', neuf, 'E6-Ecrire', 'Nous écrire'), ('a2', neuf, 'E4-Signalement-ListeJointes', 'Signalement, avec des photos'), ('av', neuf, 'E6-Ecrire', 'Le volet')],
         'aide-2-effacer': [('b1', neuf, 'E5-Reglages-Confirmer', "Effacer l'historique ?")]}
    pr = []
    for g in G.values():
        for n, d, f, _ in g:
            open(f'{tmp}/{n}.dc.html', 'w', encoding='utf-8').write(open(f'{d}/{f}.dc.html', encoding='utf-8').read().replace('showStatus: ', 'showStatus: false && ', 1).replace('aideOuverte: !!', 'aideOuverte: true || !!' if n == 'av' else 'aideOuverte: !!'))
            pr.append(subprocess.Popen(['node', 'outils/rendre.mjs', tmp + '/png', f'{tmp}/{n}.dc.html'], stdout=subprocess.PIPE, text=True))
    print(sum(p.communicate()[0].count('erreurs : 0') for p in pr), 'rendus sans erreur sur', len(pr))
    police = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
    for nom, g in G.items():
        im = [Image.open(f'{tmp}/png/{n}.png').convert('RGB') for n, *_ in g]; w = Image.new('RGB', (40 + 820 * len(g), 140 + max(x.height for x in im)), '#E9E4DE'); d = ImageDraw.Draw(w)
        for k, (*_, t) in enumerate(g): w.paste(im[k], (40 + 820 * k, 100)); d.text((40 + 820 * k, 34), t, fill='#321C31', font=police)
        w.save(f'propositions/2026-12-28-ecrans-architecture/{nom}.png', optimize=True)
if sys.argv[1] == 'adapter': adapter(sys.argv[2], '--ecrire' in sys.argv)
else: captures(sys.argv[2], sys.argv[3])
