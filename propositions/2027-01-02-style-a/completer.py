#!/usr/bin/env python3
"""Après appliquer.py : deux corrections trouvées en appliquant le style A. Usage : python3 -I completer.py <dossier des sources>"""
import sys,json,os,re
D=sys.argv[1]; HORS={"etape-0","apres-lancement","page-n250lu"}
c=json.load(open(os.path.join(D,"canvas.json"),encoding="utf-8"))["boards"]; n=0
# 1. Un lecteur d'écran annonçait « Retour au verdict » en revenant à un écran sans verdict (produit inconnu, pas de connexion…).
A="if (/Verdict|^E[0-9A]-Allaitement/.test(b)) return 'Retour au verdict';"
for f in c:
    if c[f].get("page") in HORS: continue
    p=os.path.join(D,f); s=open(p,encoding="utf-8").read()
    if A in s and "/SansVerdict/" not in s: open(p,"w",encoding="utf-8").write(s.replace(A,"if (/SansVerdict/.test(b)) return 'Retour'; "+A)); n+=1
print(n,"planches : libellé du retour")
# 2. « E5-Info-Volet-N1 » était une ancienne copie du verdict : échelle en barres, « i » en bas à droite.
lit=lambda f:open(os.path.join(D,f),encoding="utf-8").read()
m,s=lit("E2-Verdict-N1.dc.html"),lit("E5-Info-Volet-N1.dc.html")
if '<rect x="1" y="14" width="12"' in s:
    bloc=lambda t:re.search(r'<div role="img" aria-label="Niveau \{\{rang\}\} sur 4".*?</svg>\n</div>',t,re.S).group(0)
    s=s.replace(bloc(s),bloc(m))
    arc=re.search(r"\n      // Arc sans aiguille.*?on \? 48 : 42, on \? 24 : 28\);",m,re.S).group(0); avant=m[:m.index(arc)].split("\n")[-1]
    assert s.count("\n"+avant+"\n")==1; s=s.replace("\n"+avant+"\n","\n"+avant+arc+"\n")
    for a,b in(("(à trancher)&quot;},&quot;infoPlace","(les quatre, retenus le 17/10)&quot;},&quot;infoPlace"),("&quot;default&quot;:&quot;Dans le cadre, en bas à droite&quot;","&quot;default&quot;:&quot;Dans le cadre, à côté du libellé&quot;"),("place (à trancher)","place (B, retenue le 17/10)")):
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(os.path.join(D,"E5-Info-Volet-N1.dc.html"),"w",encoding="utf-8").write(s); print("E5-Info-Volet-N1 réalignée")
# 3. Allaitement, texte très grand : la photo laisse la place au texte, mais le bouton « livre » (les recommandations), posé dessus, reste.
n=0
for f in c:
    if c[f].get("page") in HORS: continue
    p=os.path.join(D,f); s=open(p,encoding="utf-8").read()
    a="card: photo && t[0] < 2\n        ? { flex: '1 1 auto', minH: '190px', maxH: '300px', photo: 'block', sep: '1px solid #E7E1DA' }\n        : { flex: '0 0 auto', minH: '0px', maxH: 'none', photo: 'none', sep: 'none' },"
    if "showRenvoiPhoto: renvoi" not in s or a not in s: continue
    s=s.replace(a,"""card: photo && t[0] < 2
        ? { flex: '1 1 auto', minH: '190px', maxH: '300px', photo: 'block', dessin: 'block', haut: '0px', sep: '1px solid #E7E1DA' }
        : photo && renvoi && rForme === RFORMES[1]
        // Texte très grand : plus de photo, mais le bouton des recommandations garde sa place.
        ? { flex: '0 0 auto', minH: '0px', maxH: 'none', photo: 'block', dessin: 'none', haut: '60px', sep: 'none' }
        : { flex: '0 0 auto', minH: '0px', maxH: 'none', photo: 'none', dessin: 'none', haut: '0px', sep: 'none' },""")
    z='<div style="position: relative; flex: 1 1 auto; min-height: 0; display: {{card.photo}}">'; assert s.count(z)==1,f
    i=s.index(z); j=s.index("{{card.sep}}",i) if "{{card.sep}}" in s[i:] else s.index("border-top: 0",i)
    zone=s[i:j].replace(z,z.replace("min-height: 0;","min-height: {{card.haut}};"))
    zone,k=re.subn(r'(<svg role="img" aria-label="Photo du produit[^>]*style=")',r"\1display: {{card.dessin}}; ",zone); assert k>=1,f
    s=s[:i]+zone+s[j:]; open(p,"w",encoding="utf-8").write(s); n+=1
print(n,"planches : bouton des recommandations gardé à 200 %")
# 4. Texte doublé : les derniers écrans coupés défilent (scanner et ses demandes, « Choisir le produit », « Photos envoyées »).
n=0
for f in c:
    if c[f].get("page") in HORS: continue
    p=os.path.join(D,f); s0=s=open(p,encoding="utf-8").read()
    if "background: #1E1A1E; color: #FFF7F0" in s and f.split(".")[0].split("-")[1]=="Scan" or f=="E1-Aide-Scan.dc.html":
        a='<div style="flex-grow: 1; display: flex; flex-direction: column; align-items: center; justify-content: center">'
        if a in s:
            assert s.count(a)==1,f; s=s.replace(a,'<div style="flex: 1 1 auto; min-height: 0; overflow-y: auto; display: flex; flex-direction: column; align-items: center; justify-content: safe center">')
            b='<div style="height: 96px; box-sizing: border-box;'; assert s.count(b)==1,f; s=s.replace(b,'<div style="flex-shrink: 0; height: 96px; box-sizing: border-box;')
            s=re.sub(r'(<nav aria-label="Navigation principale" style=")(margin: 0 16px 26px 16px)',r"\1flex-shrink: 0; \2",s)
    if f=="E3-Code-DeuxProduits.dc.html": s=s.replace("flex-direction: column; overflow: hidden\">","flex-direction: column; overflow-x: hidden; overflow-y: auto\">",1)
    if f.startswith("E4-Photo") and '<sc-if value="{{isSent}}"' in s:
        i=s.index('<sc-if value="{{isSent}}"'); a='<div style="flex-grow: 1; min-height: 0; display: flex; flex-direction: column">'; j=s.find(a,i)
        b='<div style="flex-shrink: 0; margin-top: auto; padding-top: 16px">'; k=s.find(b,i)
        if 0<j-i<400 and k>0: s=s[:k]+b.replace('padding-top: 16px','padding-top: 16px; position: sticky; bottom: 0; z-index: 2; background: #FFFFFF')+s[k+len(b):]; s=s[:j]+a.replace("min-height: 0;","min-height: 0; overflow-x: hidden; overflow-y: auto;")+s[j+len(a):]
    if s!=s0: open(p,"w",encoding="utf-8").write(s); n+=1
print(n,"planches : défilement à 200 %")
# 5. « Choisir le produit » : la contenance sous la marque, comme dans l'historique et la recherche (porteuse, 26/12, rangé dans ce lot).
p=os.path.join(D,"E3-Code-DeuxProduits.dc.html"); s=open(p,encoding="utf-8").read()
s2,k=re.subn(r'</span>\n<span style="flex-shrink: 0; font-size: 17px; font-weight: 700; line-height: 1\.3; white-space: nowrap">(\d+ ml)</span>\n</a>',r'<span style="font-size: 15px; font-weight: 700; line-height: 1.3; color: #321C31">\1</span>\n</span>\n</a>',s)
if k: open(p,"w",encoding="utf-8").write(s2); print("E3-Code-DeuxProduits : contenance sous la marque,",k)
