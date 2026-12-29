#!/usr/bin/env python3
"""La copie de l'historique : textes donnés par la porteuse le 29/12 (JU-7.9, version 4, §19.8 : SV-1, SV-2, SV-4), provisoires.
  python3 -I .../copie.py adapter <dossier> [--ecrire]   historique (12 planches) et réglages (4)
S'applique avant ou après envois.py. SV-3 (copie activée) est une PROPOSITION : sans elle, la ligne de l'historique serait fausse."""
import glob, os, re, sys
Q = '&quot;'
def un(s, a, b, n=1):
    if s.count(a) != n: raise ValueError(f'{s.count(a)} fois au lieu de {n} : {a[:80]}')
    return s.replace(a, b)
AIDE = '<span style="font-size: 15px; line-height: 1.4; color: #6E5A6B">%s</span>'
SV1 = ["Une copie chiffrée s'ajoute à la sauvegarde de votre téléphone, sur votre compte Google. Elle sert si le téléphone est perdu, volé ou cassé.",
       "Il faut que cette sauvegarde soit activée et que le téléphone se verrouille par un code.",
       "Sans copie, l'historique reste sur ce téléphone. Il peut passer sur le suivant par transfert direct."]
LIEN = '<a href="E5-Reglages.dc.html" style="align-self: flex-start; min-height: 48px; display: flex; align-items: center; font-size: 15px; font-weight: 700; color: #321C31; text-decoration: underline; text-underline-offset: 3px">%s</a>'
def ligne(texte, lien): return '<p style="margin: 0; font-size: 15px; line-height: 1.4; color: #6E5A6B">%s</p>\n%s' % (texte, LIEN % lien)
def historique(s):
    i = s.index('<ul aria-label="Produits de l\'historique"'); j = s.index('</ul>', i) + 5
    s = s[:j] + ('\n<!-- La copie de l\'historique (JU-7.9, §19.8 ; textes donnés par la porteuse, 29/12) : la ligne dit où est l\'historique, et mène au réglage. -->\n<div style="padding: 14px 8px 0 8px; display: flex; flex-direction: column">\n'
        '<sc-if value="{{copieOff}}" hint-placeholder-val="{{ true }}">\n' + ligne('Cet historique reste sur votre téléphone.', 'En garder une copie') + '\n</sc-if>\n'
        '<sc-if value="{{copieOn}}" hint-placeholder-val="{{ false }}">\n' + ligne('La copie de cet historique est activée.', 'Modifier') + '\n</sc-if>\n</div>') + s[j:]
    v = 'text-wrap: balance">Les produits consultés apparaîtront ici.</p>'
    s = un(s, v, v + '\n<p style="margin: 0; font-size: 15px; line-height: 1.45; text-align: center; text-wrap: pretty; color: #6E5A6B">Vous avez changé de téléphone ? Scannez à nouveau les produits que vous utilisez. À l\'ouverture, Ficolia signale ceux de l\'historique qui sont réévalués.</p>\n'
        '<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}">\n<span style="padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Texte provisoire</span>\n</sc-if>')
    s = un(s, f'{Q}photos{Q}:{{', f'{Q}copie{Q}:{{{Q}editor{Q}:{Q}enum{Q},{Q}options{Q}:[{Q}Désactivée{Q},{Q}Activée{Q}],{Q}default{Q}:{Q}Désactivée{Q},{Q}section{Q}:{Q}Copie de l\'historique (prototype){Q}}},{Q}photos{Q}:{{')
    return un(s, '      voletOn: ', "      copieOff: this.props.copie !== 'Activée', copieOn: this.props.copie === 'Activée',\n      voletOn: ")
def reglages(s):
    s = un(s, 'line-height: 1.3">Copier l\'historique dans la sauvegarde</span>', 'line-height: 1.3">Garder une copie de l\'historique</span>')
    s, n = re.subn(r'<span id="e5-copie-aide" style="[^"]*">.*?</span>', lambda m: '<div id="e5-copie-aide" style="display: flex; flex-direction: column; gap: 6px">\n' + '\n'.join(AIDE % x for x in SV1) + '\n</div>', s)
    if n != 1: raise ValueError('aide')
    s = un(s, 'Proposition · copie : règle décidée le 03/12, texte à relire', 'Copie : texte provisoire ; éteinte au départ, à confirmer')
    s, n = re.subn(r'(&quot;copie&quot;:\{.*?&quot;default&quot;:&quot;)Activée', r'\1Désactivée', s, count=1)
    if n != 1: raise ValueError('réglage')
    s = un(s, 'Activé par défaut. Textes : Proposition (PR-3.13, 23/12). -->', 'Le 29/12, textes de la porteuse (JU-7.9, §19.8) : éteint au départ (JU79-P1), et l\'interrupteur ne coupe plus le transfert direct (JU79-P2) ; à confirmer. -->')
    s = un(s, 'activée par défaut ; rapport', 'éteinte au départ (29/12, à confirmer) ; rapport')
    return un(s, "st.copie : this.props.copie !== 'Désactivée'", "st.copie : this.props.copie === 'Activée'")
def main(dos, ecrire):
    neuf, err = {}, []
    for p in sorted(glob.glob(dos + '/*.dc.html')):
        s = open(p, encoding='utf-8', newline='').read()
        f = historique if '<ul aria-label="Produits de l\'historique"' in s else reglages if os.path.basename(p).startswith('E5-Reglages') else None
        if not f: continue
        try: neuf[p] = f(s)
        except ValueError as e: err.append(f'{os.path.basename(p)} : {e}')
    print(len(neuf), 'planches prêtes ;', len(err), 'refusées'); print('\n'.join(err))
    if err or not neuf: sys.exit(1)
    if ecrire:
        for p, s in neuf.items(): open(p, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
main(sys.argv[2], '--ecrire' in sys.argv)
