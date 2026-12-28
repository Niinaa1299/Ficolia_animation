#!/usr/bin/env python3
"""Essai de la palette de verdict proposée le 28/12 sur les quatre verdicts grossesse : copies, les sources ne changent pas.
Usage, depuis la racine du dépôt : python3 -I propositions/2026-12-28-palette-verdict-vive/generer.py <dossier-temporaire>"""
import os, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); P = os.path.join(R, "prototype", "sources", "project")
AV = [("#CADCA4", "#000000", "#ECF3DF"), ("#E7B93F", "#000000", "#F7E6BC"), ("#E27A46", "#000000", "#F5D0BE"), ("#B8192C", "#FFFFFF", "#E6AEB5")]
AP = [("#5CF2A5", "#1A1A1A"), ("#FFCC00", "#1A1A1A"), ("#FF7A1A", "#1A1A1A"), ("#C4002F", "#FFFFFF")]
def pale(h):  # teintes pâles de la jauge : 35 % de la couleur, 65 % de blanc, comme dans la palette actuelle
    return "#" + "".join("%02X" % round(255 - (255 - int(h[i:i + 2], 16)) * .35) for i in (1, 3, 5))
AJ = [("#96F7C5", "#1A1A1A")] + AP[1:]  # vert éclairci : le plus petit changement qui garde l'ordre des niveaux (VERROU-4)
if __name__ == "__main__":
    for nom, AP, n in [("Vive", AP, n) for n in "1234"] + [("Ajustee", AJ, n) for n in "1234"]:
        s = open(os.path.join(P, "E2-Verdict-N%s.dc.html" % n), encoding="utf-8").read(); i = s.index("'Retenue': ["); j = s.index("],", i); b = s[i:j]
        for (a, t, p), (c, u) in zip(AV, AP):
            x = "{ bg: '%s', fg: '%s', tint: '%s' }" % (a, t, p); assert b.count(x) == 1, x; b = b.replace(x, "{ bg: '%s', fg: '%s', tint: '%s' }" % (c, u, pale(c)))
        open(os.path.join(sys.argv[1], "%s-N%s.dc.html" % (nom, n)), "w", encoding="utf-8").write(s[:i] + b + s[j:])
