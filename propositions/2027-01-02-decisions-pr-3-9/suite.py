#!/usr/bin/env python3
"""Suite des décisions du 02/01/2027, session PR-3.9. Usage, à la racine : python3 -I …/suite.py"""
import re,os
D=os.getcwd()+"/prototype/sources/project/"
lit=lambda f:open(f,encoding="utf-8").read()
def ecrit(f,s): open(f,"w",encoding="utf-8").write(s)
# 6. La phrase sur le changement de téléphone quitte la bulle de l'historique (« on enleve ») ; la politique le dira (« Oui, dans la politique »).
for n in("E1-Aide-Historique","E1-Aide-Scan"):
    f=D+n+".dc.html"; s=lit(f); s,k=re.subn(r"<!-- Décision 9 du 10/12[^\n]*-->\n<p [^\n]*L'historique et ses alertes ne suivent pas toujours un changement de téléphone\.</p>\n","",s); assert k==1,n; ecrit(f,s)
n=0
for x in sorted(os.listdir(D)):
    if not x.startswith("E6-"): continue
    s=lit(D+x); i=s.find(">La copie de l'historique</h2>")
    if i<0: continue
    m=re.search(r'<p (style="[^"]*color: #6E5A6B[^"]*")>\[Pourquoi elle est gardée',s); j=s.index("<span ",i)
    s=s[:j]+"<p "+m.group(1)+">[L'historique et ses alertes ne suivent pas toujours un changement de téléphone — à rédiger avec l'avocat]</p>\n"+s[j:]; ecrit(D+x,s); n+=1
print(n,"planches : politique de confidentialité")
