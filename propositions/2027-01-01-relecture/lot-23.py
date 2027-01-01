#!/usr/bin/env python3
"""Lot 23, remarques 56 et 57 : « Nous écrire » reconstruit en trois temps, mêmes textes.

1. Avant d'écrire : une carte dit où s'adresser pour une erreur, une question de santé ou une urgence.
2. Le formulaire : l'adresse, le message, et ce qu'il faut savoir sur chacun, sous son champ.
3. L'envoi : le bouton, puis « Vos données et vos droits ».
L'écran défile d'un seul tenant, comme le signalement (lot 13).

Usage : python3 -I lot-23.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si une seule planche ne correspond pas. 4 planches E6-Ecrire*.
Écart : « Numéros d'urgence » était juste au-dessus du bouton (porteuse, 28/12 ; T-404) ; il passe en haut.
"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
LU = "Les messages envoyés à Ficolia ne sont pas lus dans l'immédiat."
GRIS = 'font-size: 15px; line-height: 1.4; color: #6E5A6B'
refus, sortie = [], {}
for f in sorted(D.glob('E6-Ecrire*.dc.html')):
    t = f.read_text(encoding='utf-8')

    def sub(motif, neuf, quoi, n=1):
        global t
        t, c = re.subn(motif, lambda m: neuf, t, flags=re.S)
        if c != n:
            refus.append(f'{f.name} : {quoi}, {c} fois au lieu de {n}')

    clic = 'sc-camel-on-click' if 'sc-camel-on-click="{{ouvrirAide}}"' in t else 'onClick'
    vue = 'viewBox' if ' viewBox="0 0 24 24"' in t else 'sc-camel-view-box'
    # L'aide et la phrase au-dessus des trois boutons partent.
    sub(r'<div style="display: flex; flex-direction: column">\n<p style="margin: 0; font-size: 15px; line-height: 1\.4; text-wrap: pretty">' + re.escape(LU)
        + r'</p>\n<button [^\n]*>Numéros d\'urgence</button>\n</div>\n', '', 'aide au-dessus du bouton', 3)
    # La carte, avant le formulaire.
    carte = ('<!-- Avant d\'écrire : où s\'adresser sinon. « Numéros d\'urgence » est ici, visible avant de commencer (porteuse, 01/01 ; T-404). -->\n'
             '<div style="flex-shrink: 0; margin: 18px 20px 0 20px; border: 1px solid #E7E1DA; border-radius: 16px; background: #FAF8F4; display: flex; flex-direction: column; overflow: hidden">\n'
             '<p style="margin: 0; padding: 12px 16px; font-size: 15px; line-height: 1.4; text-wrap: pretty">Une erreur sur un produit se signale depuis le verdict. Pour toute question de santé, adressez-vous à un professionnel de santé.</p>\n'
             f'<button type="button" {clic}="{{{{ouvrirAide}}}}" aria-haspopup="dialog" style="min-height: 48px; box-sizing: border-box; width: 100%; padding: 8px 12px 8px 16px; border: 0; border-top: 1px solid #E7E1DA; background: transparent; color: #321C31; font-family: inherit; font-size: 15px; font-weight: 700; line-height: 1.35; text-align: left; display: flex; align-items: center; justify-content: space-between; gap: 12px; cursor: pointer"><span>Numéros d\'urgence</span>'
             f'<svg width="20" height="20" {vue}="0 0 24 24" fill="none" stroke="#6E5A6B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink: 0"><path d="M9 5l7 7-7 7"></path></svg></button>\n</div>\n')
    sub(r'<!-- Texte agrandi : si tout ne tient pas, [^\n]* -->\n<div style="flex: 1 0 300px; min-height: 0; overflow-y: auto; display: flex; flex-direction: column">\n\n?',
        '<!-- Le formulaire et l\'envoi défilent ensemble (porteuse, 01/01). -->\n<div style="flex: 1 0 auto; display: flex; flex-direction: column">\n' + carte, 'zone du formulaire')
    # « * Champs obligatoires. » sur la ligne du premier champ.
    lab = re.search(r'<label for="e6-mail"[^\n]*</label>\n', t)
    if lab and t.count(lab[0]) == 1:
        t = t.replace(lab[0], '<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 2px 12px">\n' + lab[0]
                      + '<span id="e6-oblig" style="font-size: 14px; line-height: 1.3; color: #6E5A6B">* Champs obligatoires.</span>\n</div>\n')
    else:
        refus.append(f'{f.name} : libellé de l\'adresse')
    sub(r'<p id="e6-msg-aide"[^\n]*</p>\n', f'<p id="e6-msg-aide" style="margin: 0; {GRIS}; text-wrap: pretty">{LU}</p>\n', 'aide du message')
    sub(r'(?<=padding: )12px 20px 22px 20px(?=; display: flex; flex-direction: column; gap: 10px">\n<!-- Urgence)', '20px 20px 22px 20px', 'bas')
    sub(r'<!-- Urgence et détresse \(T-404 ; LT-K6\)[^\n]* -->\n', '', 'ancien commentaire')
    # « e-mail » partout, comme « Votre adresse e-mail » (remarque 57 ; sa retouche sur la page disait « l'adresse mail »).
    sub(r">Corriger l'adresse(?: mail)?<", ">Corriger l'adresse e-mail<", 'corriger l\'adresse')
    sortie[f] = t
print(f'{len(sortie)} planches, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus or len(sortie) != 4:
    sys.exit(1)
if '--ecrire' in sys.argv:
    for f, t in sortie.items():
        f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
