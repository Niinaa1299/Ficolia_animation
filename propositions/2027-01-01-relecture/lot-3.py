#!/usr/bin/env python3
"""Lot 3 de la relecture : les réglages, « Vos envois » et la ligne de la copie sous l'historique. Remarques 34 à 42. Validé par la
porteuse (01/01, en conversation : « Lot 3 et canevas, oui »). Depuis la racine du dépôt :
  python3 -I propositions/2027-01-01-relecture/lot-3.py <dossier-des-planches> [--ecrire]
Essai par défaut ; rien n'est écrit si une seule planche ne correspond pas. 25 planches : E5-Reglages* (4), E5-Envois* (3), les 12 qui
portent le gabarit de l'historique et les 6 qui portent celui des politiques."""
import glob, os, sys
def un(s, a, b, n=1):
    if s.count(a) != n: raise ValueError(f'{s.count(a)} fois au lieu de {n} : {a[:70]}')
    return s.replace(a, b)
def coupe(s, debut, fin, neuf):
    if s.count(debut) != 1: raise ValueError('bloc introuvable : ' + debut[:60])
    k = s.index(debut); f = s.find(fin, k)
    if f < 0: raise ValueError('fin du bloc introuvable : ' + debut[:60])
    return s[:k] + neuf + s[f + len(fin):]
P = lambda t: '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">' + t + '</p>\n'
LIGNE = ('<a href="E5-Envois.dc.html" style="min-height: 44px; box-sizing: border-box; padding: 14px 12px 14px 16px; border: 1px solid #E7E1DA; border-radius: 16px; background: #FAF8F4; display: flex; align-items: center; gap: 10px; color: #321C31; font-family: inherit; text-align: left">\n'
  '<span style="flex: 1 1 auto; min-width: 0; display: flex; flex-direction: column; gap: 4px">\n<span style="font-size: 17px; font-weight: 700; line-height: 1.3">Vos envois</span>\n<span style="font-size: 15px; line-height: 1.4; color: #6E5A6B">Voir ou retirer ce que vous avez envoyé.</span>\n</span>\n'
  '<svg width="22" height="22" sc-camel-view-box="0 0 24 24" fill="none" stroke="#6E5A6B" stroke-width="1.6" stroke-linecap="square" aria-hidden="true" style="flex-shrink: 0"><path d="M9 5l7 7-7 7"></path></svg>\n</a>')
def reglages(s):
    s = un(s, "Elle permet de retrouver l'historique si votre téléphone est perdu, volé ou cassé. Elle va sur votre compte Google.", "Pour retrouver votre historique si vous changez ou perdez votre téléphone.")
    s = un(s, ">Envoyer des statistiques d'utilisation</span>", ">Partager des chiffres d'utilisation</span>")
    s = un(s, "Des totaux, comme le nombre de scans. Jamais le nom d'un produit.", "Par exemple, le nombre de scans, pour repérer ce qui marche mal. Jamais le nom d'un produit.")
    s = un(s, "Pour nous aider à la corriger. Jamais le nom d'un produit.", "Si l'application se bloque, Ficolia reçoit une description du problème. Jamais le nom d'un produit.")
    s = coupe(s, '<div style="padding: 12px 14px; border: 1.5px dashed #6E5A6B; border-radius: 16px; font-size: 15px; line-height: 1.4; color: #6E5A6B">[Retirer un envoi', '</div>', LIGNE)
    s = un(s, "Effacer l'historique n'efface pas vos envois de nos serveurs. Ensuite, vous ne pourrez plus les retirer depuis l'application : il faudra nous écrire.", "Ce que vous avez déjà envoyé à Ficolia n'est pas effacé. Pour retirer un envoi, <span style=\"white-space: nowrap\">faites-le</span> avant.")
    s = coupe(s, '<sc-if value="{{copieAllumee}}"', '</sc-if>\n', '')
    return un(s, "L'historique est effacé.</p>", "L'historique est effacé. Pour retirer un envoi, écrivez-nous depuis le menu.</p>")
# La copie sur le compte Google : « à retirer à placer seulement dans une des politiques » (porteuse, 01/01).
STATS = "[Statistiques d'utilisation : les totaux envoyés et la raison de chacun (25 compteurs, liste du 14/12) — à rédiger avec la politique]</div>\n"
def politique(s):
    return un(s, STATS, STATS + '<section style="display: flex; flex-direction: column; gap: 6px">\n<h2 style="margin: 0; font-size: 17px; font-weight: 700; line-height: 1.3">La copie de l\'historique</h2>\n'
      + P("La copie est gardée sur votre compte Google.") + P("Si vous effacez l'historique, la copie s'effacera à la prochaine sauvegarde du téléphone. D'ici là, gardez l'application installée.")
      + '<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Proposition</span>\n</section>\n')
def envois(s):
    SEULE = "Seule une photo de l'emballage peut être gardée."
    DIV, FIN = '<div style="display: flex; flex-direction: column; gap: 6px">\n<p id="ev-garde', '</ul>\n</div>\n'
    s = coupe(s, DIV + '"', FIN, ''); s = coupe(s, DIV + '-2"', FIN, '')
    s = un(s, 'Vos photos seront effacées de nos serveurs.', 'Vos photos seront effacées. ' + SEULE)
    s = un(s, 'Votre signalement sera effacé de nos serveurs. Si la fiche a déjà été corrigée, la correction reste.', 'Votre signalement sera effacé. Si la correction est déjà faite, elle reste.')
    s = un(s, 'Votre signalement et vos photos seront effacés de nos serveurs.', 'Votre signalement et vos photos seront effacés. ' + SEULE)
    s = un(s, """, preuve = " Une photo où l'on ne voit que l'emballage a pu être gardée comme preuve, sans lien avec vous.\"""", '')
    a = s.find('      apresTexte: rien ? '); b = s.find("' + preuve))),\n", a)
    if a < 0 or b < 0: raise ValueError("texte d'après le retrait introuvable")
    return s[:a] + """      apresTexte: rien ? "Rien n'avait été envoyé." : (!repond ? 'Votre demande partira au retour de la connexion.' : "C'est fait."),\n""" + s[b + len("' + preuve))),\n"):]
COPIE = "<!-- La copie de l'historique (JU-7.9, §19.8 ;"
def historique(s): return coupe(s, COPIE, "Voir ce réglage</a>\n</sc-if>\n</div>\n", '')
def main():
    d, neuf, err = sys.argv[1], {}, []
    H = [f for f in sorted(glob.glob(d + '/*.dc.html')) if COPIE in open(f, encoding='utf-8').read()]
    C = [f for f in sorted(glob.glob(d + '/E6-*.dc.html')) if STATS in open(f, encoding='utf-8').read()]
    for F, n, regle in ((C, 6, politique), (sorted(glob.glob(d + '/E5-Reglages*.dc.html')), 4, reglages), (sorted(glob.glob(d + '/E5-Envois*.dc.html')), 3, envois), (H, 12, historique)):
        if len(F) != n: err.append(f'{regle.__name__} : {len(F)} planches au lieu de {n}')
        for f in F:
            try: neuf[f] = regle(open(f, encoding='utf-8', newline='').read())
            except ValueError as e: err.append(f'{os.path.basename(f)} : {e}')
    print(len(neuf), 'planches prêtes ;', len(err), 'refus'); print('\n'.join(err))
    if err: sys.exit(1)
    if '--ecrire' in sys.argv:
        for f, s in neuf.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
main()
