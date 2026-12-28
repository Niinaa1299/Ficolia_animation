#!/usr/bin/env python3
"""Six textes restants (PR-3.14, §4 et §5), en brouillons : copies modifiées des planches, les sources ne changent pas.
Usage, depuis la racine du dépôt : python3 -I propositions/2026-12-28-textes-restants/generer.py <dossier-temporaire>"""
import os, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); P = os.path.join(R, "prototype", "sources", "project"); T = sys.argv[1]
def lire(n): return open(os.path.join(P, n + ".dc.html"), encoding="utf-8").read()
def ecrire(n, s): open(os.path.join(T, n + ".dc.html"), "w", encoding="utf-8").write(s)
def un(s, a, b): assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
TAG = '<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Proposition</span>\n'
# 1. le message d'un signalement
s = lire("E4-Signalement-Type"); a = '<textarea id="e4-msg"'
ecrire("1-Message", un(s, a, '<p style="margin: 0; font-size: 15px; line-height: 1.4">Décrivez l\'erreur, sans parler de vous.</p>\n' + a))
# 2. la demande de la caméra
ecrire("2-Camera", un(lire("E3-Scan-Demande"), "Ficolia utilise la caméra pour lire le code-barres d'un produit.", "Ficolia utilise la caméra pour lire le code-barres d'un produit et pour photographier un produit que vous ajoutez."))
# 3. photographier la liste d'un produit déjà connu
s = lire("E4-Photo-Liste"); ecrire("3-Liste", un(s, "Vos photos et le code-barres servent à ajouter ce produit.", "Vos photos et le code-barres servent à compléter ce produit."))
# 4. le « i » du niveau 4, volet ouvert
Q = "&quot;"; O = "%svoletOuvert%s:{%seditor%s:%sboolean%s,%sdefault%s:false" % ((Q,) * 8)
s = un(lire("E2-Verdict-N4"), O, O[:-5] + "true"); ecrire("av4-Niveau4", s)
s = un(s, "'[Texte propre au niveau 4 — à rédiger avec la toxicologue]'", "'[Texte propre au niveau 4 — à rédiger avec la toxicologue]'"); a = 'Ce niveau porte sur la composition, dans ce type de produit.</p>\n'
ecrire("4-Niveau4", un(s, a, a + '<p style="margin: 0; font-size: {{fs.row}}; line-height: 1.45; text-wrap: pretty">C\'est l\'évaluation de Ficolia. À lui seul, ce niveau ne veut pas dire que le produit est interdit ou non conforme.</p>\n' + TAG))
# 5. plusieurs versions sous un même code-barres
s = lire("E3-Produit-AutreVersion"); ecrire("5-Versions", un(s, "Ce produit existe en plusieurs versions : les verdicts ci-dessous portent sur la plus récente que nous connaissons.", "Ce produit existe en plusieurs versions. Les verdicts portent sur la plus récente que nous connaissons : comparez sa liste d'ingrédients avec celle de votre emballage."))
# 6. « Qui évalue »
s = lire("E6-Methode"); a = '<div style="padding: 12px 14px; border: 1.5px dashed #6E5A6B; border-radius: 14px; font-size: 15px; line-height: 1.4; color: #6E5A6B">[Qui établit les évaluations — à rédiger]</div>'
ecrire("6-QuiEvalue", un(s, a, '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">Une intelligence artificielle prépare les notes des ingrédients, en suivant les règles d\'une toxicologue. [Relecture humaine : à préciser]</p>\n' + TAG + a))
