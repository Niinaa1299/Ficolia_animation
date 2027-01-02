#!/usr/bin/env python3
"""Seconde passe de PR-3.7 : les copies d'un même gabarit sont-elles identiques ? Compare la partie affichée, sans les liens, l'onglet actif ni les états de départ.
Usage : python3 -I copies.py <dossier des sources>"""
import sys,re,json,os,collections,difflib
D=sys.argv[1]; c=json.load(open(os.path.join(D,"canvas.json"),encoding="utf-8"))["boards"]
def n(f):
    s=open(os.path.join(D,f),encoding="utf-8").read(); s=s[s.index("</helmet>"):s.index("</x-dc>")]
    s=re.sub(r"<!--.*?-->\n?","",s,flags=re.S); s=re.sub(r'<nav aria-label="Navigation principale".*?</nav>',"<nav/>",s,flags=re.S); s=re.sub(r' (href|hint-placeholder-val|hint-placeholder-count|aria-label|data-[\w-]+)="[^"]*"',"",s); s=re.sub(r"fxv-e[\w-]+|fxo-[a-z]+(?= )|titre\d-[a-z]+","*",s).replace("sc-camel-view-box","viewBox").replace("sc-camel-on-click","onClick"); return re.sub(r"\n\s*\n+","\n",s)
B={f:n(f) for f in c if c[f].get("page") not in("etape-0","apres-lancement","page-n250lu")}; G=[]
for f in sorted(B):
    for g in G:
        r=difflib.SequenceMatcher(None,B[f].split("\n"),B[g[0]].split("\n"),autojunk=False)
        if r.real_quick_ratio()>.9 and r.quick_ratio()>.9 and r.ratio()>.9: g.append(f); break
    else: G.append([f])
fam=[g for g in G if len(g)>1]; print(len(B),"écrans ·",len(fam),"familles de copies ·",sum(map(len,fam)),"écrans")
for g in fam:
    V=collections.defaultdict(list)
    for f in g: V[B[f]].append(f[:-8])
    ref=max(V,key=lambda k:len(V[k])); print(f"\n{len(g)} copies de {V[ref][0]} : {len(V)} version(s)")
    for k,v in V.items():
        if k==ref or not k: continue
        d=[l for l in difflib.unified_diff(ref.split("\n"),k.split("\n"),lineterm="",n=0) if l[:1] in "+-" and l[:3] not in("+++","---")]
        print("   ",", ".join(v[:4]),"·",len(d),"lignes :"," | ".join(re.sub(r'style="[^"]*"',"",x)[:110] for x in d[:4]))
