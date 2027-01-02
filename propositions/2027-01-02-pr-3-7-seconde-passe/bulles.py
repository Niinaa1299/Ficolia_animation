#!/usr/bin/env python3
"""Seconde passe de PR-3.7 : les bulles d'aide grandissent avec le texte (point 3.6d, décidé le 26/12 : « les trois corrections, avec le style »).
Usage : python3 -I bulles.py <dossier des sources>. À la taille normale, rien ne change."""
import sys,json,os
D=sys.argv[1]; c=json.load(open(os.path.join(D,"canvas.json"),encoding="utf-8"))["boards"]; n=0
def r(s,a,b): assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
P='<p style="margin: 0; font-size: 16px; line-height: 1.4; text-wrap: pretty">'; B='font-family: inherit; font-size: 15px; font-weight: 700; cursor: pointer">Compris</button>'
TAILLE="var g = parseFloat(%s.body) / 16; // bulle plus large et lettres plus grandes avec le texte du téléphone\n"
for f in("E1-Aide-Info.dc.html","E1-Aide-Echelle.dc.html"):
    p=os.path.join(D,f); s=open(p,encoding="utf-8").read()
    s=r(s,"top: {{bulle.top}}; width: 260px;","top: {{bulle.top}}; width: {{bulle.large}}px;"); s=r(s,P+"{{texteInfo}}",P.replace("16px","{{bulle.texte}}")+"{{texteInfo}}"); s=r(s,B,B.replace("15px","{{bulle.bouton}}"))
    a="    v.texteInfo = echelle ?"; s=r(s,a,"    "+TAILLE%"v.fs"+"    v.bulle.large = g >= 1.8 ? 358 : g > 1.1 ? 310 : 260; v.bulle.texte = 16 * g + 'px'; v.bulle.bouton = 15 * g + 'px';\n    if (g >= 1.8) { v.bulle.pointe = Math.max(12, v.bulle.pointe + v.bulle.right - 16); v.bulle.right = 16; }\n"+a)
    open(p,"w",encoding="utf-8").write(s); n+=1
for f in sorted(c):
    if c[f].get("page") in("etape-0","apres-lancement","page-n250lu"): continue
    p=os.path.join(D,f); s=open(p,encoding="utf-8").read(); a="top: 64px; right: 8px; width: 260px;"
    if a not in s: continue
    s=r(s,a,"top: 64px; right: 8px; width: {{conseilLarge}};"); s=r(s,P+"Touchez ici",P.replace("16px","{{fs.body}}")+"Touchez ici"); s=r(s,B,B.replace("15px","{{conseilBouton}}"))
    a="      fermerConseil: function () {"; s=r(s,a,"      conseilLarge: t[0] >= 2 ? '332px' : t[0] > 1 ? '300px' : '260px', conseilBouton: 15 * t[0] + 'px', // la bulle grandit avec le texte\n"+a)
    open(p,"w",encoding="utf-8").write(s); n+=1
print(n,"planches : bulles")
# La bulle du scanner : « Compris » passe à la ligne au lieu de dépasser, comme dans les autres bulles.
p=os.path.join(D,"E1-Aide-Scan.dc.html"); s=open(p,encoding="utf-8").read(); a='<div style="display: flex; align-items: center; justify-content: space-between; gap: 8px">'; i=s.index('role="note"'); k=s[i:].count(a)
if k: s=s[:i]+s[i:].replace(a,a.replace("display: flex;","display: flex; flex-wrap: wrap;")); b='font-weight: 700; cursor: pointer">Compris</button>'; open(p,"w",encoding="utf-8").write(s); print("E1-Aide-Scan :",k,"bulles")
