#!/usr/bin/env python3
"""Les sept corrections tirées des tests (PR-2.5), en brouillons : copies modifiées des planches, les sources ne changent pas.
Usage, depuis la racine du dépôt : python3 -I propositions/2026-12-28-pr-2-5-corrections/generer.py <dossier-temporaire>"""
import os, re, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); P = os.path.join(R, "prototype", "sources", "project"); T = sys.argv[1]
def lire(n): return open(os.path.join(P, n + ".dc.html"), encoding="utf-8").read()
def ecrire(n, s): open(os.path.join(T, n + ".dc.html"), "w", encoding="utf-8").write(s)
def un(s, a, b, n=1): assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
# 1. la raison du verdict
s = lire("E1-Verdict"); s = un(s, "De plus, ce type de produit augmente l'exposition aux ingrédients.", "De plus, ce produit reste sur la peau."); s = un(s, "'Phrase validée (CT-1.3, le seul parfum)'", "'Proposition'"); ecrire("1-Verdict", s)
# 2. la bulle d'aide sur l'écran demandé
a = lire("E1-Aide-Historique"); i = a.index('<div role="note"', a.index('value="{{aideHisto}}"')); j = a.index("</sc-if>\n</div>\n</x-dc>".split("\n")[0], a.index("left: 215px", i)); bulle = a[i:j]
bulle = un(bulle, "{{texteHisto}}", "Retrouvez ici les produits que vous avez consultés."); bulle = re.sub(r"<sc-if[^>]*>\n|</sc-if>\n?", "", bulle).replace("Textes provisoires", "Proposition"); bulle = un(bulle, 'sc-camel-on-click="{{fermerAide}}" ', "")
s = lire("E5-Historique"); f = s.rindex("</div>\n</x-dc>"); ecrire("2-Historique", s[:f] + '<div aria-hidden="true" style="position: absolute; inset: 0; z-index: 4; background: rgba(30,26,30,0.38)"></div>\n' + bulle + s[f:])
# 3. le menu sans « Revoir le tutoriel »
s = lire("E6-Menu"); i = s.index("Revoir le tutoriel de prise en main"); i = s.rindex("<a ", 0, i); j = s.index("</a>", i) + 4; av = s[:i].rstrip(); fin = s[j:].lstrip("\n"); ecrire("3-Menu", av + "\n" + fin)
# 4. l'accroche
ecrire("4-Ouverture", un(lire("E1-Ouverture-Arbre"), "sans vérifier ses flacons dix fois.", "sans vérifier ses cosmétiques dix fois."))
# 5. changer l'objet du signalement : la ligne entière se touche
s = lire("E4-Signalement-Produit"); s = un(s, 'color: #6E5A6B">Votre signalement</h2>', 'color: #6E5A6B">Que voulez-vous signaler ?</h2>'); i = s.index('color: #6E5A6B">Que voulez-vous signaler ?</h2>'); i = s.index("<div ", i); k = s.index("Modifier</button>\n</div>", i); b = s[i:k + len("Modifier</button>\n</div>")]
o = b.index(">") + 1; m = b.rindex("<button")
s = s.replace(b, '<button type="button" sc-camel-on-click="{{toMenu}}" style="width: 100%; min-height: 60px; box-sizing: border-box; padding: 8px 12px 8px 16px; border: 1px solid #6E5A6B; border-radius: 16px; background: #FFFFFF; color: #321C31; font-family: inherit; text-align: left; display: flex; align-items: center; justify-content: space-between; gap: 8px; cursor: pointer">' + b[o:m] + '<span style="flex-shrink: 0; display: flex; align-items: center; gap: 2px; font-size: 15px; font-weight: 700"><span style="text-decoration: underline; text-underline-offset: 3px">Changer</span><svg width="22" height="22" sc-camel-view-box="0 0 24 24" fill="none" stroke="#321C31" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"></path></svg></span>\n</button>'); ecrire("5-Signalement", s)
# 6. une seule formule pour « ce n'est pas le bon produit »
ecrire("6-Produit", un(lire("E1-Produit"), ">Ce n'est pas ce produit<", ">Ce n'est pas le bon produit<"))
# 7. la lampe : icône redessinée, avec son nom ; le son suit la même forme
s = lire("E1-Scan"); PIL = "height: 48px; box-sizing: border-box; padding: 0 16px 0 12px; border-radius: 999px; border: none; background: %s; color: %s; display: flex; align-items: center; justify-content: center; gap: 8px; font-family: inherit; font-size: 15px; font-weight: 700; cursor: pointer"
for h, c in (("rgba(255,247,240,0.16)", "#FFF7F0"), ("{{torchBg}}", "{{torchFg}}")):
    s = un(s, "width: 44px; height: 44px; box-sizing: border-box; padding: 0; border-radius: 999px; border: none; background: %s; display: flex; align-items: center; justify-content: center; cursor: pointer" % h, PIL % (h, c))
i = s.index("{{toggleSound}}"); j = s.index("</button>", i); s = s[:j] + "<span>Son</span>\n" + s[j:]
i = s.index("{{toggleTorch}}"); i = s.index("<svg", i); j = s.index("</svg>", i) + 6
s = s[:i] + '<svg width="26" height="26" sc-camel-view-box="0 0 24 24" fill="none" stroke="{{torchFg}}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.2 17.4l7-7 2.4 2.4-7 7a1.7 1.7 0 0 1-2.4-2.4z"></path><path d="M10.4 9.6l1.2-3.4 6.2 6.2-3.4 1.2z"></path><path d="M15 5.4l.8-2.4"></path><path d="M17.4 6.6l2.4-2.4"></path><path d="M18.6 9l2.4-.8"></path></svg>\n<span>Lampe</span>' + s[j:]; ecrire("7-Scan", s)
