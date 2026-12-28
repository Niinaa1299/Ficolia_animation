#!/usr/bin/env python3
"""Mesures des deux palettes : luminance (WCAG), contraste du texte, écart ΔE 2000, daltonismes (Machado et al., 2009, sévérité 1, en RVB linéaire)."""
import math
P = {"actuelle": [("#CADCA4", "#000000"), ("#E7B93F", "#000000"), ("#E27A46", "#000000"), ("#B8192C", "#FFFFFF")], "proposée": [("#5CF2A5", "#1A1A1A"), ("#FFCC00", "#1A1A1A"), ("#FF7A1A", "#1A1A1A"), ("#C4002F", "#FFFFFF")], "vert éclairci": [("#96F7C5", "#1A1A1A"), ("#FFCC00", "#1A1A1A"), ("#FF7A1A", "#1A1A1A"), ("#C4002F", "#FFFFFF")]}
M = {"deutéranopie": ((.367322, .860646, -.227968), (.280085, .672501, .047413), (-.011820, .042940, .968881)), "protanopie": ((.152286, 1.052583, -.204868), (.114503, .786281, .099216), (-.003882, -.048116, 1.051998)), "tritanopie": ((1.255528, -.076749, -.178779), (-.078411, .930809, .147602), (.004733, .691367, .303900))}
def lin(h): return [(lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)]
def L(c): return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def sim(c, m): return [min(1, max(0, sum(a * b for a, b in zip(r, c)))) for r in m]
def ct(a, b): a, b = max(a, b), min(a, b); return (a + .05) / (b + .05)
def lab(c):
    x = (.4124564 * c[0] + .3575761 * c[1] + .1804375 * c[2]) / .95047; y = .2126729 * c[0] + .7151522 * c[1] + .0721750 * c[2]; z = (.0193339 * c[0] + .1191920 * c[1] + .9503041 * c[2]) / 1.08883
    f = lambda t: t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116
    return 116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))
def de(p, q):
    (l1, a1, b1), (l2, a2, b2) = lab(p), lab(q); r = math.radians; C = (math.hypot(a1, b1) + math.hypot(a2, b2)) / 2; G = .5 * (1 - math.sqrt(C ** 7 / (C ** 7 + 25 ** 7))); a1 *= 1 + G; a2 *= 1 + G
    c1, c2 = math.hypot(a1, b1), math.hypot(a2, b2); h1, h2 = (math.degrees(math.atan2(b, a)) % 360 for a, b in ((a1, b1), (a2, b2))); dh = (h2 - h1 + 180) % 360 - 180; dH = 2 * math.sqrt(c1 * c2) * math.sin(r(dh / 2))
    lm, cm = (l1 + l2) / 2, (c1 + c2) / 2; hm = (h1 + h2) / 2 if abs(h1 - h2) <= 180 else (h1 + h2 + 360) / 2 % 360
    T = 1 - .17 * math.cos(r(hm - 30)) + .24 * math.cos(r(2 * hm)) + .32 * math.cos(r(3 * hm + 6)) - .2 * math.cos(r(4 * hm - 63)); Sl = 1 + .015 * (lm - 50) ** 2 / math.sqrt(20 + (lm - 50) ** 2); Sc = 1 + .045 * cm; Sh = 1 + .015 * cm * T
    Rt = -2 * math.sqrt(cm ** 7 / (cm ** 7 + 25 ** 7)) * math.sin(r(60 * math.exp(-((hm - 275) / 25) ** 2))); a, b, c = (l2 - l1) / Sl, (c2 - c1) / Sc, dH / Sh
    return math.sqrt(a * a + b * b + c * c + Rt * b * c)
if __name__ == "__main__":
    for n, p in P.items():
        C = [lin(b) for b, _ in p]; l = [L(c) for c in C]
        print("\n" + n, "| luminance", [round(x, 3) for x in l], "| voisins", [round(ct(a, b), 2) for a, b in zip(l, l[1:])], "| décroissante", all(a > b for a, b in zip(l, l[1:])))
        print("  texte", [round(ct(L(lin(t)), x), 1) for (_, t), x in zip(p, l)], "| ΔE voisins", [round(de(a, b), 1) for a, b in zip(C, C[1:])])
        for k, m in M.items():
            s = [sim(c, m) for c in C]; q = [L(x) for x in s]; print("  %s : luminance %s, décroissante %s, ΔE voisins %s" % (k, [round(x, 3) for x in q], all(a > b for a, b in zip(q, q[1:])), [round(de(a, b), 1) for a, b in zip(s, s[1:])]))
        for k, h in (("grenade", "#9F3542"), ("pistache", "#9EBE59"), ("aubergine", "#4C2944")):
            e = [(round(de(lin(h), c), 1), i + 1) for i, c in enumerate(C)]; print("  %s : ΔE %s, niveau %s" % ((k,) + min(e)), end=" ;")
        print()
