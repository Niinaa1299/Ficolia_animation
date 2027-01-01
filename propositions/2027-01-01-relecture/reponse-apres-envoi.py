#!/usr/bin/env python3
"""« Vous ne recevrez pas de réponse. » sur l'écran d'après l'envoi d'un signalement, si un message a été écrit (remarque 27 ;
porteuse, 01/01, en conversation : « Après l'envoi »). Texte existant, mot pour mot. À lancer APRÈS lots-1-2.py :
  python3 -I propositions/2027-01-01-relecture/reponse-apres-envoi.py <dossier-des-planches> [--ecrire]
Essai par défaut ; rien n'est écrit si une seule des 19 planches E4-Signalement* ne correspond pas."""
import glob, os, sys
MERCI = '<p style="margin: 0; font-size: 17px; line-height: 1.45">Merci pour votre aide.</p>\n'
NEUF = MERCI + '<sc-if value="{{sansReponse}}" hint-placeholder-val="{{ false }}">\n<p style="margin: 0; font-size: 17px; line-height: 1.45">Vous ne recevrez pas de réponse.</p>\n</sc-if>\n'
CODE = '      showMsg: this.props.message === true,\n'
# Planche « Signalement envoyé » ouverte directement : la phrase s'affiche, pour la montrer.
AJOUT = CODE + "      sansReponse: msg.trim() !== '' || (view === 'sent' && !st.view),\n"
def main():
    F, neuf, err = sorted(glob.glob(sys.argv[1] + '/E4-Signalement*.dc.html')), {}, []
    if len(F) != 19: err.append(f'{len(F)} planches au lieu de 19')
    for f in F:
        s = open(f, encoding='utf-8', newline='').read()
        if 'Vous ne recevrez pas de réponse.' in s: err.append(os.path.basename(f) + ' : phrase déjà là (lots-1-2.py pas encore appliqué, ou ce script déjà passé)')
        elif s.count(MERCI) != 1 or s.count(CODE) != 1: err.append(os.path.basename(f) + ' : repères introuvables')
        else: neuf[f] = s.replace(MERCI, NEUF).replace(CODE, AJOUT)
    print(len(neuf), 'planches prêtes ;', len(err), 'refus'); print('\n'.join(err))
    if err: sys.exit(1)
    if '--ecrire' in sys.argv:
        for f, s in neuf.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
main()
