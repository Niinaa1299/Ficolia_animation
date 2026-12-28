#!/usr/bin/env python3
"""Maquettes de l'écran d'avant l'envoi des photos (28/12) : copies modifiées des planches, écrites dans un dossier temporaire.
Usage, depuis la racine du dépôt : python3 -I propositions/2026-12-28-avant-envoi-photos/generer.py <dossier-temporaire>
puis node outils/rendre.mjs <sortie> <dossier-temporaire>/*.dc.html. Les sources ne sont pas modifiées ; un remplacement qui
ne trouve pas exactement son texte arrête le script."""
import os, sys
P = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "prototype", "sources", "project")
T = sys.argv[1]; os.makedirs(T, exist_ok=True)
if not os.path.exists(os.path.join(T, "assets")): os.symlink(os.path.join(P, "assets"), os.path.join(T, "assets"))
def lire(n): return open(os.path.join(P, n + ".dc.html"), encoding="utf-8").read()
def ecrire(n, s): open(os.path.join(T, n + ".dc.html"), "w", encoding="utf-8").write(s)
def un(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:100]); return s.replace(a, b)
L = '<p style="margin: 0; font-size: 15px; line-height: 1.4">%s</p>\n'
TAG = '<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Proposition</span>\n'
PLUS = '<a href="E6-Confidentialite.dc.html" style="align-self: flex-start; min-height: 48px; margin: -6px 0; display: flex; align-items: center; font-size: 15px; font-weight: 700; color: #321C31; text-decoration: underline; text-underline-offset: 3px">En savoir plus</a>\n'
VERDICT = "Ficolia ne donne pas de verdict à partir de ces photos : la liste doit être lue et vérifiée."
DEPART = L % VERDICT + L % "Vos photos servent à ajouter ce produit. Elles sont conservées [durée à fixer avec la juriste]."
STATUT = '<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}">\n<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Textes provisoires</span>\n</sc-if>\n'
def autorise(t): return '<p style="margin: 0 4px; font-size: 15px; line-height: 1.4; text-wrap: pretty">%s</p>\n' % t
DUREE = "Elles sont effacées au plus tard au bout de [60] jours."
RETRAIT = "Vous pouvez les retirer depuis l'historique."
VERIF = '<p style="flex-shrink: 0; margin: 18px 24px 0 24px; font-size: 16px; line-height: 1.45; text-wrap: pretty">Vérifiez que la liste se lit en entier, du premier au dernier ingrédient.</p>\n'
VTAG = '<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}">\n<span style="align-self: flex-start; margin: 12px 24px 0 24px; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Textes provisoires</span>\n</sc-if>\n'
SEND = '<sc-if value="{{readyAlone}}" hint-placeholder-val="{{ true }}">\n'
# A : tout sur l'écran de départ, avant « Commencer » (texte du document d'architecture, §9.2.2, retouché)
s = lire("E4-Photo")
A = un(s, DEPART + STATUT, "".join(L % x for x in (VERDICT, "Vos photos servent à ajouter ce produit. Son code-barres part avec elles. Elles ne sont pas montrées dans l'application.", DUREE + " " + RETRAIT, "En les envoyant, vous autorisez Ficolia à les utiliser pour cela.")) + PLUS + TAG)
ecrire("A-Depart", A)
# B : au départ, l'information en court ; l'autorisation et le retrait juste au-dessus d'« Envoyer », au moment du geste
AUT = "En envoyant ces photos, vous autorisez Ficolia à les utiliser pour ajouter ce produit. " + RETRAIT
ecrire("B-Depart", un(s, DEPART + STATUT, L % VERDICT + L % "Vos photos et le code-barres servent à ajouter ce produit. Les photos sont effacées au plus tard au bout de [60] jours." + PLUS + TAG))
ecrire("B-Relecture", un(un(lire("E4-Photo-Relecture"), "Textes provisoires</span>\n</sc-if>\n<sc-if value=\"{{diffOn}}\"", "Proposition</span>\n</sc-if>\n<sc-if value=\"{{diffOn}}\""), SEND, SEND + autorise(AUT)))
d = un(lire("E4-Photo-CodeDifferent"), VERIF + VTAG, "");  # une seule consigne à la fois : le code d'abord
k = d.rindex('<sc-if value="{{diffOn}}"'); m = d.index("\n", k) + 1; ecrire("B-CodeDifferent", d[:m] + autorise(AUT) + d[m:])
# B, photos d'un signalement : elles partent avec le formulaire ; l'autorisation est donc au-dessus de son bouton « Envoyer »
ecrire("B-SignalementDepart", un(lire("E4-Photo-SignalementProduit"), L % "Vos photos servent à corriger la fiche. Elles sont conservées [durée à fixer avec la juriste]." + STATUT, L % "Vos photos servent à corriger la fiche. Elles sont effacées au plus tard au bout de [60] jours." + PLUS + TAG))
g = lire("E4-Signalement-ProduitJointes")
g = un(g, "Votre signalement sert à corriger la fiche. Il est conservé [durée à fixer avec la juriste].", "Votre signalement et vos photos servent à corriger la fiche. Ils sont effacés au plus tard au bout de [90] jours.")
q = g.index("bout de [90] jours."); r = g.index("Textes provisoires", q); g = g[:r] + "Proposition" + g[r + len("Textes provisoires"):]
b = g.index('>Envoyer</button>'); b = g.rindex("<button", 0, b); assert 'sc-camel-on-click="{{send}}"' in g[b:b + 90]
ecrire("B-SignalementEnvoi", g[:b] + autorise("En envoyant ces photos, vous autorisez Ficolia à les utiliser pour corriger la fiche.") + g[b:])
