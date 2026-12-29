#!/usr/bin/env python3
"""La copie de l'historique (PR-3.14, tâche 17) : textes de la porteuse, 29/12, provisoires ; ils remplacent ceux de JU-7.9 (version 4, §19.8).
  python3 -I .../copie.py adapter <dossier> [--ecrire]   historique (12 planches) et réglages (4)
S'applique avant ou après envois.py. Interrupteur allumé au départ (décidé le 29/12) ; éteint, et sans code de verrouillage, par les réglages du prototype."""
import glob, os, re, sys
Q = '&quot;'
def un(s, a, b, n=1):
    if s.count(a) != n: raise ValueError(f'{s.count(a)} fois au lieu de {n} : {a[:80]}')
    return s.replace(a, b)
AIDE = '<span style="font-size: 15px; line-height: 1.4; color: #6E5A6B">%s</span>'
# court (porteuse, 29/12 : « donner trop d'informations, c'est suspect et c'est lourd ») ; le détail va dans la politique de confidentialité
SV1 = ["Elle permet de retrouver l'historique si votre téléphone est perdu, volé ou cassé. Elle va sur votre compte Google."]
LIEN = '<a href="E5-Reglages.dc.html" style="align-self: flex-start; min-height: 48px; display: flex; align-items: center; font-size: 15px; font-weight: 700; color: #321C31; text-decoration: underline; text-underline-offset: 3px">%s</a>'
def ligne(texte, lien): return '<p style="margin: 0; font-size: 15px; line-height: 1.4; color: #6E5A6B">%s</p>\n%s' % (texte, LIEN % lien)
SANS = "Votre téléphone n'a pas de code de verrouillage : aucune copie n'est faite."
VERROU = f'{Q}verrou{Q}:{{{Q}editor{Q}:{Q}enum{Q},{Q}options{Q}:[{Q}Avec un code{Q},{Q}Sans code{Q}],{Q}default{Q}:{Q}Avec un code{Q},{Q}section{Q}:{Q}Code de verrouillage du téléphone (prototype){Q}}},'
def historique(s):
    i = s.index('<ul aria-label="Produits de l\'historique"'); j = s.index('</ul>', i) + 5
    s = s[:j] + ('\n<!-- La copie de l\'historique (JU-7.9, §19.8 ; textes donnés par la porteuse, 29/12) : la ligne dit où est l\'historique, et mène au réglage. -->\n<div style="padding: 14px 8px 0 8px; display: flex; flex-direction: column">\n'
        '<sc-if value="{{copieOff}}" hint-placeholder-val="{{ false }}">\n' + ligne('Cet historique reste sur votre téléphone.', 'En garder une copie') + '\n</sc-if>\n'
        '<sc-if value="{{copieOn}}" hint-placeholder-val="{{ true }}">\n' + ligne('La copie de l\'historique est activée.', 'Modifier ce réglage') + '\n</sc-if>\n'
        '<sc-if value="{{copieSansCode}}" hint-placeholder-val="{{ false }}">\n' + ligne(SANS, 'Voir ce réglage') + '\n</sc-if>\n</div>') + s[j:]
    v = 'text-wrap: balance">Les produits consultés apparaîtront ici.</p>'
    s = un(s, v, v + '\n<p style="margin: 0; font-size: 15px; line-height: 1.45; text-align: center; text-wrap: pretty; color: #6E5A6B">Vous avez changé de téléphone ? Scannez à nouveau les produits que vous utilisez. À l\'ouverture, Ficolia signale ceux de l\'historique qui sont réévalués.</p>\n'
        '<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}">\n<span style="padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Texte provisoire</span>\n</sc-if>')
    s = un(s, f'{Q}photos{Q}:{{', f'{Q}copie{Q}:{{{Q}editor{Q}:{Q}enum{Q},{Q}options{Q}:[{Q}Activée{Q},{Q}Désactivée{Q}],{Q}default{Q}:{Q}Activée{Q},{Q}section{Q}:{Q}Copie de l\'historique (prototype){Q}}},' + VERROU + f'{Q}photos{Q}:{{')
    return un(s, '      voletOn: ', "      copieOff: this.props.copie === 'Désactivée', copieOn: this.props.copie !== 'Désactivée' && this.props.verrou !== 'Sans code', copieSansCode: this.props.copie !== 'Désactivée' && this.props.verrou === 'Sans code',\n      voletOn: ")
def reglages(s):
    s = un(s, 'line-height: 1.3">Copier l\'historique dans la sauvegarde</span>', 'line-height: 1.3">Garder une copie de l\'historique</span>')
    s, n = re.subn(r'<span id="e5-copie-aide" style="[^"]*">.*?</span>', lambda m: '<div id="e5-copie-aide" style="display: flex; flex-direction: column; gap: 6px">\n' + '\n'.join(AIDE % x for x in SV1) + '\n<sc-if value="{{copieSansCode}}" hint-placeholder-val="{{ false }}">\n<span style="font-size: 15px; font-weight: 700; line-height: 1.4; color: #321C31">' + SANS + '</span>\n</sc-if>\n</div>', s)
    if n != 1: raise ValueError('aide')
    s = un(s, 'Proposition · copie : règle décidée le 03/12, texte à relire', 'Copie : texte provisoire')
    s = un(s, "cet interrupteur l'en retire tout à fait (dossier jamais sauvegardé), ce qui coupe aussi le transfert direct d'un téléphone à l'autre, et doit le dire. Activé par défaut. Textes : Proposition (PR-3.13, 23/12). -->",
      "cet interrupteur ne commande que cette copie : le transfert direct d'un téléphone à l'autre reste possible (porteuse, 29/12). Allumé au départ (porteuse, 29/12). L'application ne sait pas si la copie est faite : aucun écran ne le dit. « Google » : autre texte à prévoir sur iPhone. Textes de la porteuse (29/12), provisoires. -->")
    # statistiques et rapport d'erreur en court (porteuse, 29/12 : « Toute la page en court ») ; un seul lien, sous les deux
    s = un(s, "Ficolia reçoit des totaux, comme le nombre de scans et les niveaux affichés. Ils servent à mesurer le bon fonctionnement de l'application et à repérer les difficultés d'usage. Jamais le nom d'un produit, ce que vous écrivez ni votre historique.", "Des totaux, comme le nombre de scans. Jamais le nom d'un produit.")
    s = un(s, "Si l'application rencontre une erreur, Ficolia reçoit sa description technique, la version du système et le modèle du téléphone. Jamais le nom d'un produit, ce que vous écrivez ni votre historique.", "Pour nous aider à la corriger. Jamais le nom d'un produit.")
    k = s.index('Le détail des totaux, dans la politique de confidentialité</a>'); i = s.rindex('<a ', 0, k); j = s.index('</a>', k) + 5
    lien = s[i:j].replace('Le détail des totaux, dans la politique de confidentialité', 'En savoir plus').replace('min-height: 44px', 'min-height: 48px'); s = s[:i] + s[j:]
    f = '</button>\n</div>\n'; i = s.index(f, s.index('id="e5-rapport-nom"')) + len(f); s = s[:i] + lien + s[i:]
    s = un(s, f'{Q}rapport{Q}:{{', VERROU + f'{Q}rapport{Q}:{{')
    # « Effacer l'historique ? » : la phrase ne vient que si l'interrupteur est allumé
    k = s.index('<p id="e5-effacer-texte"'); m = s.index('<sc-if value="{{showStatus}}"', k)
    s = s[:m] + '<sc-if value="{{copieAllumee}}" hint-placeholder-val="{{ true }}">\n<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">La copie s\'efface à la prochaine sauvegarde du téléphone.</p>\n</sc-if>\n' + s[m:]
    return un(s, "      copieChecked: copie ? 'true' : 'false',", "      copieChecked: copie ? 'true' : 'false', copieAllumee: copie && this.props.verrou !== 'Sans code', copieSansCode: copie && this.props.verrou === 'Sans code',")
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
