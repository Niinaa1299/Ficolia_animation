#!/usr/bin/env python3
"""Nuances d'orange, à peine plus claires, avec le vert #5CC46A et le jaune #FFE100. Calcul, pas un test avec des personnes.
Usage, depuis la racine : python3 -I propositions/2027-01-01-libelles-couleurs/mesurer-orange.py"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "2026-12-28-palette-verdict-vive"))
from mesurer import L, M, ct, de, lin, sim
for o in ("#FF7A1A", "#FF8126", "#FF8832", "#FF903F"):
    C = [lin(c) for c in ("#5CC46A", "#FFE100", o, "#C4002F")]; l = L(C[2])
    print(o, "pâle #" + "".join("%02X" % round(255 - (255 - int(o[i:i + 2], 16)) * .35) for i in (1, 3, 5)), "| luminance %.3f | texte %.1f | contraste avec le jaune %.2f, avec le rouge %.2f | écart avec l'orange actuel %.1f" % (l, ct(l, L(lin("#1A1A1A"))), ct(L(C[1]), l), ct(l, L(C[3])), de(C[2], lin("#FF7A1A"))))
    for k, m in [("courante", None)] + list(M.items()):
        s = [sim(c, m) if m else c for c in C]; print("   %-13s vert-orange %.1f · jaune-orange %.1f · orange-rouge %.1f" % (k, de(s[0], s[2]), de(s[1], s[2]), de(s[2], s[3])))
