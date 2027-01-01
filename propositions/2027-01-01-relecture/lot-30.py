#!/usr/bin/env python3
"""Lot 30, remarque 43 : ce que l'encadré de « Nous écrire » disait passe dans la politique de confidentialité.

Les phrases sont celles de l'ancien encadré (29/12), mot pour mot ; seul le titre est nouveau (PROPOSITION).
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
B = (H + 'Quand vous nous écrivez</h2>\n'
     + P + "Votre adresse sert à vous répondre. Ficolia l'efface, avec votre message, 30 jours après le dernier échange.</p>\n"
     + P + "Pour comprendre un problème technique, Ficolia reçoit la version de l'application et le modèle du téléphone.</p>\n"
     '<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Proposition</span>\n</section>\n')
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
