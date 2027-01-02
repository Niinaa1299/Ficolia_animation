#!/usr/bin/env python3
"""Seconde passe de PR-3.7 : mots interdits, promesses, mots périmés, dans tout le texte des écrans actifs (états cachés compris).
Usage : python3 -I mots.py <dossier des sources>"""
import sys,re,json,os,html,collections
D=sys.argv[1]; c=json.load(open(os.path.join(D,"canvas.json"),encoding="utf-8"))["boards"]
INTERDITS=r"\bsûrs?\b|\bsûres?\b|sans danger|vérifiée?s?\b|sécurisée?s?\b|validée? par un|pour vous et votre|la seule application|utilisable|contre-indiqu|\binterdite?s?\b|ne pas utiliser|votre profil|votre grossesse|votre bébé|bientôt|disponible en v2|nous veillons|ne jamais douter|application de santé|toxicologue"
PROMESSE=r"prochainement|dès qu'il sera évalué|nous vous préviendrons|vous serez prévenu|quand le produit sera publié|à venir"
PERIMES=r"sans signal identifié(?! )|préoccupant|incompatible|Les quatre niveaux|défavorable|à actualiser|Ce qui est en cause|Source de l'évaluation|non reconnu|Besoin d'aide maintenant|suivent pas toujours"
T=collections.defaultdict(set); nb=0
for f,v in c.items():
    if v.get("page") in("etape-0","apres-lancement","page-n250lu"): continue
    s=open(os.path.join(D,f),encoding="utf-8").read(); i=s.index("<x-dc>"); j=s.index("</x-dc>"); k=s.find('data-dc-script'); g=re.sub(r"<!--.*?-->","",s[i:j],flags=re.S); g=re.sub(r"<style.*?</style>","",g,flags=re.S); nb+=1
    for m in re.finditer(r">([^<>{}]*[A-Za-zÀ-ÿ][^<>]*)<",g): T[html.unescape(m.group(1)).strip()].add(f)
    for m in re.finditer(r"(?:aria-label|placeholder|title|alt)=\"([^\"{}]*)\"",g): T[html.unescape(m.group(1)).strip()].add(f)
    js=re.sub(r"(?m)^\s*//[^\n]*|\s//\s[^\n']*$","",s[s.index("class Component",k):] if "class Component" in s[k:] else "")
    for m in re.finditer(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"",js):
        t=(m.group(1) or m.group(2) or ""); 
        if re.search(r"[a-zà-ÿ]{3,} [a-zà-ÿ]{2,}",t): T[t].add(f)
print(nb,"écrans ·",len(T),"textes")
for nom,rx in(("INTERDITS",INTERDITS),("PROMESSES",PROMESSE),("PÉRIMÉS",PERIMES)):
    print("==",nom)
    for t,fs in sorted(T.items(),key=lambda x:-len(x[1])):
        if re.search(rx,t,re.I) and not re.fullmatch(r"\[.*\]",t): print(f"  {len(fs):3} {t[:170]} · {sorted(fs)[0][:-8]}")
