#!/usr/bin/env python3
"""Lot 30, remarques 43 et 41 : les détails retirés de « Nous écrire » et de « Retirer cet envoi ? » passent dans la politique de confidentialité.

Les phrases sont celles des anciens écrans (29/12), mot pour mot, sauf « sur la fiche », retiré (remarque 46). Titres nouveaux (PROPOSITION).
Usage : python3 -I lot-30.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 6 planches E6-* (même code), après le lot 28. À valider par l'avocat.
"""
import sys
from pathlib import Path

D = Path(sys.argv[1])
NOMS = ['E6-CGU', 'E6-CGU-Accueil', 'E6-Confidentialite', 'E6-Confidentialite-Accueil', 'E6-MentionsLegales', 'E6-Methode']
H = '<section style="display: flex; flex-direction: column; gap: 6px">\n<h2 style="margin: 0; font-size: 17px; font-weight: 700; line-height: 1.3">'
P = '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">'
A = H + "La copie de l'historique</h2>\n"
PUCE = '<li style="font-size: 17px; line-height: 1.45">'
CHIP = '<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Proposition</span>\n</section>\n'
B = (H + 'Quand vous retirez un envoi</h2>\n'
     + P + 'Votre signalement et vos photos seront effacés de nos serveurs.</p>\n'
     + P + 'Peuvent être gardées, sans lien avec vous :</p>\n<ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 4px">\n'
     + PUCE + "la liste d'ingrédients déjà recopiée ;</li>\n" + PUCE + 'une correction déjà faite ;</li>\n'
     + PUCE + "une photo où l'on ne voit que l'emballage, si elle sert déjà de preuve.</li>\n</ul>\n" + CHIP
     + H + 'Quand vous nous écrivez</h2>\n'
     + P + "Votre adresse sert à vous répondre. Ficolia l'efface, avec votre message, 30 jours après le dernier échange.</p>\n"
     + P + "Pour comprendre un problème technique, Ficolia reçoit la version de l'application et le modèle du téléphone.</p>\n"
     + CHIP)
refus, sortie = [], {}
for n in NOMS:
    t = (D / f'{n}.dc.html').read_text(encoding='utf-8')
    if t.count(A) != 1 or 'Les photos que vous envoyez' not in t or 'Quand vous nous écrivez' in t:
        refus.append(n)
    sortie[n] = t.replace(A, B + A)
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for n, t in sortie.items():
        (D / f'{n}.dc.html').write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
