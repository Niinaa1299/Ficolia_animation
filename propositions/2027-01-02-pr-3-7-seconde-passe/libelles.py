#!/usr/bin/env python3
"""Seconde passe de PR-3.7 : deux libellés pour lecteurs d'écran disaient encore « à actualiser » ; l'écran dit « à mettre à jour ».
Usage : python3 -I libelles.py <dossier des sources>"""
import sys,json,os
D=sys.argv[1]; c=json.load(open(os.path.join(D,"canvas.json"),encoding="utf-8"))["boards"]; n=0
for f in c:
    if c[f].get("page") in("etape-0","apres-lancement","page-n250lu"): continue
    p=os.path.join(D,f); s=open(p,encoding="utf-8").read(); t=s.replace('aria-label="Verdict non affiché, à actualiser"','aria-label="Verdict non affiché, à mettre à jour"').replace("aria-label=\"Simuler un scan (prototype) : verdict à actualiser","aria-label=\"Simuler un scan (prototype) : verdict à mettre à jour")
    if t!=s: open(p,"w",encoding="utf-8").write(t); n+=1
print(n,"planches : libellés")
# « Photographier la liste d'ingrédients » : mots de la porteuse sur « Liste absente » (retouche du 01/01) ; les autres copies du gabarit gardaient l'ancien bouton.
n=0
for f in c:
    if "-SansVerdict-" not in f or c[f].get("page") in("etape-0","apres-lancement","page-n250lu"): continue
    p=os.path.join(D,f); s=open(p,encoding="utf-8").read(); t=s.replace(">Photographier la liste</a>",">Photographier la liste d'ingrédients</a>")
    if t!=s: open(p,"w",encoding="utf-8").write(t); n+=1
print(n,"planches : bouton de la liste absente")
