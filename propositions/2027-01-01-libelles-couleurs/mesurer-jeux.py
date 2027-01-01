#!/usr/bin/env python3
"""Mesure les jeux de couleurs du 01/01/2027 avec les fonctions de mesurer.py (28/12) : calcul, pas un test avec des personnes.
Usage, depuis la racine : python3 -I propositions/2027-01-01-libelles-couleurs/mesurer-jeux.py"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "2026-12-28-palette-verdict-vive"))
from mesurer import L, M, ct, de, lin, sim
N = "#1A1A1A"; B = "#FFFFFF"; FIN = [("#FF7A1A", N), ("#C4002F", B)]
JEUX = {"actuel": [("#96F7C5", N), ("#FFCC00", N)], "1": [("#BDF0A8", N), ("#FFD60A", N)], "2": [("#7ED67A", N), ("#FFDD00", N)], "3": [("#4DBD63", N), ("#FFDD00", N)],
        "A": [("#5CC46A", N), ("#FFDD00", N)], "B": [("#3DB85A", N), ("#FFE100", N)], "C": [("#34A853", N), ("#FFE53B", N)], "retenu": [("#5CC46A", N), ("#FFE100", N)]}
for nom, d in JEUX.items():
    p = d + ([("#FF8126", N), FIN[1]] if nom == "retenu" else FIN); C = [lin(c) for c, _ in p]
    print("\nJeu", nom, [c for c, _ in p], "| texte", [round(ct(L(lin(t)), L(c)), 1) for (_, t), c in zip(p, C)])
    for k, m in [("vision courante", None)] + list(M.items()):
        s = [sim(c, m) if m else c for c in C]; l = [L(x) for x in s]
        e = min((round(de(s[i], s[j]), 1), "%d-%d" % (i + 1, j + 1)) for i in range(4) for j in range(i))
        print("  %-16s clarté %s | de plus en plus foncé : %s | écart 1-2 : %s, 1-3 : %s | plus petit écart : %s" % (k, [round(x, 2) for x in l], all(a > b for a, b in zip(l, l[1:])), round(de(s[0], s[1]), 1), round(de(s[0], s[2]), 1), e))
    print("  marque :", ", ".join("%s %s" % (k, min((round(de(lin(h), c), 1), "niveau %d" % (i + 1)) for i, c in enumerate(C))) for k, h in (("pistache", "#9EBE59"), ("grenade", "#9F3542"), ("aubergine", "#4C2944"))))
