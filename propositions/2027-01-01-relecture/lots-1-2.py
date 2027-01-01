#!/usr/bin/env python3
"""Lots 1 et 2 de la relecture (porteuse, 01/01, en conversation : « Lots 1 et 2 validés »). Depuis la racine du dépôt :
  python3 -I propositions/2027-01-01-relecture/lots-1-2.py <dossier-des-planches> [--ecrire]
Essai par défaut ; rien n'est écrit si une seule planche ne correspond pas. 40 planches : E4-Photo* (13), E4-Signalement* (19),
E6-Ecrire* (4), E5-Reglages* (4). Remarques 24, 25, 26, 27, 29, 30, 31, 32, 43, et 46 pour deux phrases de ces écrans."""
import glob, os, re, sys
COMPTE = {'E4-Photo*': 13, 'E4-Signalement*': 19, 'E6-Ecrire*': 4, 'E5-Reglages*': 4}
def un(s, a, b, n=1):
    if s.count(a) != n: raise ValueError(f'{s.count(a)} fois au lieu de {n} : {a[:70]}')
    return s.replace(a, b)
def coupe(s, debut, fin, neuf, depuis=0):
    """Remplace de « debut » (inclus) à la fin de « fin » (inclus)."""
    k = s.find(debut, depuis); f = s.find(fin, k) if k >= 0 else -1
    if f < 0: raise ValueError('bloc introuvable : ' + debut[:60])
    return s[:k] + neuf + s[f + len(fin):]
ENCADRE = '<div style="flex-shrink: 0; margin: 18px 20px 0 20px; padding: 12px 14px; border: 1.5px solid #2B5C8F'
FIN = '</sc-if>\n</div>\n</div>\n'
ETIQ = '<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}">\n<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Proposition</span>\n</sc-if>\n'
LIEN = '<a href="E6-Confidentialite.dc.html" style="align-self: flex-start; min-height: 48px; display: flex; align-items: center; font-size: 14px; line-height: 1.35; font-weight: 700; color: #321C31; text-decoration: underline; text-underline-offset: 3px">Vos données et vos droits</a>\n'
ANCIEN_LIEN, MESSAGES = '>En savoir plus sur vos données et vos droits</a>', 'Les messages ne sont pas lus tout de suite.'
ACCORD = 'En envoyant vos photos, vous autorisez Ficolia à les utiliser comme indiqué avant de les prendre.'
ACCORD2 = 'En envoyant vos photos, vous acceptez que Ficolia les utilise.'
def photo(s):
    for cle, texte in (('standalone', 'Ficolia ne donne pas de verdict à partir de ces photos. Elles servent à {{verbeProduit}} ce produit.'), ('fromSignal', 'Vos photos servent à corriger les informations du produit.')):
        depart = s.find('Posez le produit et photographiez-le seul'); k = s.find('<sc-if value="{{' + cle + '}}"', depart)
        if depart < 0 or k < 0 or s.find(ENCADRE, k) - k > 120: raise ValueError('encadré « ' + cle + ' » introuvable')
        s = coupe(s, ENCADRE, FIN, '<div style="flex-shrink: 0; margin: 10px 24px 0 24px; display: flex; flex-direction: column; gap: 2px">\n<p style="margin: 0; font-size: 16px; line-height: 1.45; text-wrap: pretty">' + texte + '</p>\n' + LIEN + ETIQ + '</div>\n', k)
    s = un(s, '>La face avant du produit<', '>Le devant du produit<'); s = un(s, '>Face avant<', '>Devant du produit<', 2)
    s = un(s, 'La face avant, bien à plat et en entier.', 'Photographiez le devant du produit, en entier.')
    s = un(s, 'Toute la liste, lisible. Si elle fait le tour du flacon, prenez plusieurs photos qui se recouvrent.', 'Photographiez toute la liste, de près. Si besoin, prenez plusieurs photos.')
    s = un(s, 'aria-label="Face avant du produit (', 'aria-label="Devant du produit ('); s = un(s, 'aria-label="Voir en grand la photo de la face avant"', 'aria-label="Voir en grand la photo du devant"')
    s = un(s, 'aria-label="Photo de la face avant (', 'aria-label="Photo du devant ('); s = un(s, "'Code-barres' : 'Face avant')", "'Code-barres' : 'Devant du produit')")
    return un(s, ACCORD, ACCORD2, 2)
def aide(s):
    s = un(s, ">Besoin d'aide maintenant&nbsp;?<", ">Numéros d'urgence<", 4); s = un(s, "« Besoin d'aide maintenant ? » : Proposition.", "« Numéros d'urgence » (porteuse, 01/01 : « ok »).")
    return un(s, "line-height: 1.25\">Numéros d'urgence</h2>\n", "line-height: 1.25\">Numéros d'urgence</h2>\n<p style=\"margin: -6px 0 14px 0; font-size: 16px; line-height: 1.4; color: #6E5A6B\">" + MESSAGES + "</p>\n")
TEL = lambda n: f'<a href="tel:{n}" style="font-weight: 700; text-decoration: underline; text-underline-offset: 3px">{n}</a>'
H = lambda t: f'<h2 style="margin: 0 0 4px 0; font-size: 18px; font-weight: 700; line-height: 1.3">{t}</h2>\n'
P = lambda t: f'<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">{t}</p>\n'
PORTAIL = '<a href="https://signalement.social-sante.gouv.fr/"'
REACTION = ('<!-- Ordre (porteuse, 04/11), en deux temps (porteuse, 01/01 : « Lots 1 et 2 validés ») : l\'écoute, la santé, puis le portail. À valider par l\'avocat et la sage-femme (T-457). -->\n'
  + P('Nous sommes désolés que cela vous soit arrivé.') + '<div style="padding-top: 6px">' + H("Votre santé d'abord") + P(f'Parlez-en à un professionnel de santé. Si la réaction est importante ou ne passe pas, le {TEL(15)} et le {TEL(112)} répondent à toute heure.')
  + '</div>\n<div style="padding: 6px 0 4px 0">' + H('Déclarer la réaction') + P('Cela se fait auprès du ministère de la Santé. Ficolia ne peut pas recevoir votre déclaration.') + '</div>\n' + PORTAIL)
def signalement(s):
    s = aide(s)
    k = s.find('{{texteDuree}}'); d = s.rfind(ENCADRE, 0, k)
    if k < 0 or d < 0 or k - d > 900: raise ValueError('encadré du signalement introuvable')
    s = coupe(s, ENCADRE, FIN, '<div style="flex-shrink: 0; margin: 8px 24px 0 24px; display: flex; flex-direction: column">\n' + LIEN + '</div>\n', d)
    s, n = re.subn(r'      // Les photos jointes ont leur propre information[^\n]*\n      texteDuree: [^\n]*\n', '', s)
    if n != 1: raise ValueError('texteDuree : ligne de code introuvable')
    s, n = re.subn(r'<p style="[^"]*">' + re.escape(MESSAGES) + r'</p>\n(?=<button type="button" sc-camel-on-click="\{\{ouvrirAide\}\}")', '', s)
    if n != 3: raise ValueError(f'phrase des messages : {n} au lieu de 3')
    s = un(s, ACCORD, ACCORD2); s = un(s, '>Face avant et liste<', '>Devant et liste<'); s = un(s, 'Dites-nous ce qui est faux sur cette fiche.', 'Dites-nous ce qui est faux.')
    return coupe(s, '<h2 style="margin: 0; font-size: 17px; font-weight: 700; line-height: 1.3; text-wrap: balance">Merci de nous le dire.</h2>', PORTAIL, REACTION)
def ecrire_nous(s):
    s = aide(s); s = un(s, 'depuis la fiche de verdict', 'depuis le verdict')
    k = s.find('Pour comprendre un problème technique'); d = s.rfind(ENCADRE, 0, k)
    if k < 0 or d < 0: raise ValueError('encadré de « Nous écrire » introuvable')
    s = coupe(s, ENCADRE, FIN, '<div style="flex-shrink: 0; margin: 2px 20px 0 20px; display: flex; flex-direction: column">\n' + LIEN + ETIQ + '</div>\n', d)
    # « Votre adresse e-mail * / agence mieux l'écran qu'il n'y ait pas d'espace akward » (porteuse, 01/01, fil e1203e47) :
    # l'astérisque des champs obligatoires, l'usage de l'adresse sous son champ, et le message qui occupe la place libre.
    ETOILE = '<span aria-hidden="true"> *</span></label>'
    s = un(s, 'Votre adresse e-mail</label>', 'Votre adresse e-mail' + ETOILE); s = un(s, 'Votre message</label>', 'Votre message' + ETOILE)
    s = un(s, '<input id="e6-mail" ', '<input id="e6-mail" required="" '); s = un(s, '<textarea id="e6-msg" ', '<textarea id="e6-msg" required="" ')
    s = un(s, "Choisissez une adresse que personne d'autre ne lit.", "Votre adresse sert à vous répondre. Choisissez une adresse que personne d'autre ne lit.")
    s = un(s, 'line-height: 1.4; color: #6E5A6B">Une erreur sur un produit', 'line-height: 1.4; color: #6E5A6B">* Champs obligatoires.<br>Une erreur sur un produit')
    k = s.index('<label for="e6-msg"'); d = s.rfind('<div style="flex-shrink: 0; margin: 18px 20px 0 20px; display: flex; flex-direction: column; gap: 8px">', 0, k)
    if d < 0: raise ValueError('bloc du message introuvable')
    s = s[:d] + s[d:].replace('<div style="flex-shrink: 0; margin: 18px', '<div style="flex: 1 0 auto; margin: 18px', 1)
    s = un(s, '<div style="margin: 0 4px; display: flex; flex-direction: column">\n<p style="margin: 0; font-size: 15px; line-height: 1.4; text-wrap: pretty">' + MESSAGES, '<div style="display: flex; flex-direction: column">\n<p style="margin: 0; font-size: 15px; line-height: 1.4; text-wrap: pretty">' + MESSAGES, 3)
    return un(s, 'height: 96px; padding: 12px 16px; font-size: 17px', 'flex: 1 0 96px; min-height: 96px; padding: 12px 16px; font-size: 17px')
REGLES = {'E4-Photo*': photo, 'E4-Signalement*': signalement, 'E6-Ecrire*': ecrire_nous, 'E5-Reglages*': lambda s: un(s, ANCIEN_LIEN, '>Vos données et vos droits</a>')}
def main():
    dossier, neuf, err = sys.argv[1], {}, []
    for motif, regle in REGLES.items():
        F = sorted(glob.glob(f'{dossier}/{motif}.dc.html'))
        if len(F) != COMPTE[motif]: err.append(f'{motif} : {len(F)} planches au lieu de {COMPTE[motif]}')
        for f in F:
            s = open(f, encoding='utf-8', newline='').read()
            try: neuf[f] = regle(s)
            except ValueError as e: err.append(f'{os.path.basename(f)} : {e}')
    print(len(neuf), 'planches prêtes ;', len(err), 'refus'); print('\n'.join(err))
    if err: sys.exit(1)
    if '--ecrire' in sys.argv:
        for f, s in neuf.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
main()
