#!/usr/bin/env python3
"""Lot 38, choix O2 (à valider) : « Réaction à un produit », le 15 et le 112 en boutons de 48 px sous leur phrase. Mots inchangés.

Dessin des boutons du volet « Numéros d'urgence » (validé le 01/01). Même phrase dans la fiche « J'ai déjà utilisé ce produit ».
Usage : python3 -I lot-38.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 20 planches (19 E4-Signalement*, E6-Fiche-DejaUtilise).
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
P = '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">'
N = r'<a href="tel:15" style="[^"]*">15</a> et le <a href="tel:112" style="[^"]*">112</a>'


def bouton(n):
    return (f'<a href="tel:{n}" aria-label="Composer le {n}" style="flex: 1 1 0; min-width: 64px; min-height: 48px; box-sizing: border-box; padding: 0 12px; border: 1px solid #6E5A6B; '
            f'border-radius: 999px; background: #FFFFFF; color: #321C31; display: flex; align-items: center; justify-content: center; font-size: 19px; font-weight: 700; line-height: 1.2">{n}</a>')


def boutons(marge):
    return f'<div style="display: flex; gap: 8px; margin: {marge}">' + bouton(15) + bouton(112) + '</div>\n'


SIG = re.compile(re.escape(P + "Nous sommes désolés que cela vous soit arrivé. Parlez-en à un professionnel de santé. ")
                 + "(Si la réaction est importante ou ne passe pas, le )" + N + r"( répondent à toute heure\.</p>\n)")
FIC = re.compile(re.escape(P) + "(Si une réaction est importante ou ne passe pas, le )" + N + r"( répondent à toute heure\.</p>\n)")
refus, sortie = [], {}
for f in sorted(D.glob('E4-Signalement*.dc.html')) + [D / 'E6-Fiche-DejaUtilise.dc.html']:
    if CADUC.search(f.name):
        continue
    t = f.read_text(encoding='utf-8')
    if f.name.startswith('E4'):
        t, n = SIG.subn(lambda m: P + "Nous sommes désolés que cela vous soit arrivé. Parlez-en à un professionnel de santé.</p>\n"
                        + P + m[1] + '15 et le 112' + m[2] + boutons('0 0 8px 0'), t)
    else:
        t, n = FIC.subn(lambda m: P + m[1] + '15 et le 112' + m[2] + boutons('4px 0 8px 0'), t)
    if n != 1:
        refus.append(f'{f.name} : {n} phrase')
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 20:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
