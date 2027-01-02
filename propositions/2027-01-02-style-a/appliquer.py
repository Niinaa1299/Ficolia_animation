#!/usr/bin/env python3
"""Applique le style A (« Appliquer le style A », porteuse, 02/01/2027) aux sources des écrans actifs.

Usage : python3 -I appliquer.py <dossier des sources>   (les pages « Étape 0 », « Après le lancement » et « Ecrans caducs » sont laissées)
Ne se rejoue pas sur une planche déjà passée : elle est reconnue à son fond crème et laissée telle quelle.
"""
import sys,re,json,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from arbre import arbre,corps
D=sys.argv[1]; HORS={"etape-0","apres-lancement","page-n250lu"}
BLANC,CREME,TRAIT,CONTOUR,VIGNETTE="#FFFFFF","#FAF8F4","#E7E1DA","#9A8C96","#F5F1EB"
OMBRE_NAV="0 4px 14px rgba(50,28,49,0.06)"
RELIEF="0 8px 18px rgba(50,28,49,0.12), inset 0 -5px 10px rgba(50,28,49,0.10), inset 0 4px 8px {{relief}}"
px=lambda v:float(v[:-2]) if re.fullmatch(r"-?[\d.]+px",v or "") else None
def marge(st):
    p=(st.get("margin") or "0").split(); p=[("0px" if x=="0" else x) for x in p]
    if not all(px(x) is not None or x=="auto" for x in p): return None
    p={1:p*4,2:p*2,3:p+[p[1]] if len(p)==3 else p,4:p}[len(p)]; return [x if x=="auto" else px(x) for x in p]
n2=lambda v:("%g"%v)+("px" if v else "")
def court(l):                                            # « -2px -2px -2px -2px » s'écrit « -2px »
    l=[x if x=="auto" else n2(x) for x in l]; return l[0] if len(set(l))==1 else l[0]+" "+l[1] if l[:2]==l[2:] else " ".join(l)
bilan=collections.Counter()
def traite(f,src):
    r=arbre(src); ed=[]; i,j=corps(src); js=src[j:]; tete=src[:i]
    def met(n,**o):
        o={k.replace("_","-"):v for k,v in o.items()}; n.neuf=getattr(n,"neuf",{}); n.neuf.update(o)
    racine=next((n for n in r.desc() if n.st.get("width")=="390px" and n.st.get("height")=="844px"),None)
    if racine is None:                                   # ouverture et accueil : le bouton de retour seulement
        a="left:20px;top:64px;width:44px;height:44px;box-sizing:border-box;border-radius:999px;border:1px solid #E7E1DA;background:#FAF8F4"
        if a not in src: return src
        bilan["bouton de retour de l'accueil"]+=1
        src=src.replace(".fxo-liens a{min-height:44px",".fxo-liens a{min-height:48px")
        return src.replace(a,"left:18px;top:62px;width:48px;height:48px;box-sizing:border-box;border-radius:999px;border:1px solid #E7E1DA;background:#FFFFFF")
    if racine.st.get("background") in(CREME,"{{fondEcran}}"): return src
    sombre=racine.st.get("background") not in(BLANC,"#FAFAFA")
    video=lambda n:any(x.tag=="video" for x in n.desc())
    # fond de l'écran : crème ; blanc quand la figue animée est là, ses images étant sur du blanc
    etats=[m.group(2) for m in re.finditer(r"\bis(Sent|Inconnu|Attente|Recherche|Service|Offline): ([^\n]*?),(?=\s*(?:\n|is[A-Z]|//))",js)] if video(racine) else []
    if sombre and not etats: fond=CREME
    elif video(racine) and etats: fond="{{fondEcran}}"
    elif video(racine): fond=BLANC
    else: fond=CREME
    if not sombre: met(racine,background=fond)
    fige=fond==BLANC
    contour=lambda n:next((c for c in(TRAIT,"#6E5A6B","#D6CEC6") if n.st.get("border") in("1px solid "+c,"1.5px solid "+c)),None)
    cartes=set()
    for n in r.desc():
        s=n.st; bg=s.get("background",s.get("background-color","")); c=contour(n); w,h,mh=px(s.get("width")),px(s.get("height")),px(s.get("min-height")); ray=px(s.get("border-radius","0px")) ; clair=bg in(BLANC,CREME); touche=n.tag in("a","button")
        if n is racine: continue
        if n.tag=="nav":
            if clair: met(n,background=BLANC,**({} if "0,0,0" in s.get("box-shadow","") else {"box_shadow":OMBRE_NAV})); bilan["barre d'onglets"]+=1
            continue
        if any(p.tag=="nav" for p in n.anc()): continue
        ver=n.tag=="section" and n.a.get("aria-label")=="Verdict"
        if ver and bg=="{{bg}}":
            p=[px(x) for x in s["padding"].split()]; assert len(p)==4,f
            met(n,border="0",padding=" ".join(n2(x+1) for x in p),box_shadow=RELIEF)
            if ray: met(n,border_radius="28px")
            bilan["carte du verdict, relief"]+=1; continue
        if ver and clair:
            met(n,background=BLANC,border="1px solid "+CONTOUR); cartes.add(n)
            if ray: met(n,border_radius="28px")
            bilan["évaluation incomplète ou à mettre à jour, à plat"]+=1; continue
        if n.tag in("input","textarea"):
            if c: met(n,border="1px solid "+CONTOUR)
            if ray==16: met(n,border_radius="20px")
            bilan["champ"]+=1; continue
        # zones à toucher de 48 px ; la place occupée ne change pas pour les boutons ronds
        rond=touche and w==h and w in(40.0,44.0) or (touche and h==44 and w and w>=44)
        if rond:
            m=marge(s); dw,dh=(48-w)/2 if w<48 else 0,(48-h)/2; assert m is not None,(f,s.get("margin"))
            met(n,height="48px",margin=court([a if a=="auto" else a-b for a,b in zip(m,(dh,dw,dh,dw))]))
            if w<48: met(n,width="48px")
            bilan["bouton rond, 48 px"]+=1
        if mh in(40.0,44.0) and (touche or n.tag=="label" or n.a.get("role")=="radio"):
            met(n,min_height="48px"); bilan["ligne ou lien, 48 px"]+=1
            m=marge(s)                                   # « Signaler une erreur », sous un verdict : 48 px sans rien déplacer
            if n.tag=="a" and mh==44 and m and m[0]==10 and "auto" not in m: met(n,margin=court([m[0]-2,m[1],m[2]-2,m[3]]))
        if rond and clair and c: met(n,background=BLANC,border="1px solid "+TRAIT); continue
        if "{{" in s.get("border","") and ray==16 and not n.tag=="span": met(n,border_radius="20px")
        if c and clair and w and h and w<=70 and h<=70 and (w>44 or not touche):
            if touche and w<=56: met(n,background=BLANC)
            else: met(n,border="0",background=VIGNETTE); bilan["vignette"]+=1
            continue
        if not c and bg==CREME and w==52 and h==52: met(n,background=VIGNETTE); bilan["vignette"]+=1; continue
        if c and clair and touche and ray==999: met(n,background=BLANC,border="1px solid "+CONTOUR); bilan["bouton bordé"]+=1; continue
        if c and clair and n.tag!="span" and n.tag!="p":
            met(n,background=BLANC); cartes.add(n)
            if c!=TRAIT: met(n,border="1px solid "+CONTOUR)
            if ray is not None: met(n,border_radius="28px" if n.tag=="section" and re.search(r"\b12px 0 12px$",s.get("margin","")) else n2(min(28,max(20,ray))))
            bilan["carte ou cadre"]+=1; continue
        if n.tag=="section" and ray==24 and s.get("margin")=="0 12px": met(n,border_radius="28px"); continue      # la place du verdict, grisée
        if ray==16 and re.match(r"1(\.5)?px solid (#2B5C8F|#5B87B0|\{\{)",s.get("border","")) and not touche: met(n,border_radius="20px"); bilan["encadré d'information"]+=1
        dans=any(p in cartes for p in n.anc())
        if bg==BLANC and not s.get("border") and not s.get("border-left"):
            if ray==999 and dans and not touche and (not n.enf or (w and w>100)): met(n,background="transparent"); bilan["rond derrière la photo, retiré"]+=1; continue
            if dans or touche: continue
            plein=s.get("border-radius")=="28px 28px 0 0" or not s.get("border-radius")
            if plein and not fige and n.tag=="div" and not (w and w<380): met(n,background=(fond if video(n) else fond if s.get("position")=="sticky" or "28px" not in s.get("border-radius","") else CREME)); bilan["volet, panneau ou pied d'écran"]+=1
    # la carte du produit : une seule surface, sans trait entre la photo et le nom
    for c0 in cartes:
        e=[x for x in c0.enf]
        for k,x in enumerate(e[:-1]):
            if any(y.a.get("aria-label","").startswith("Photo") for y in x.desc()) and not x.st.get("border-radius"):
                y=e[k+1]
                if "border-top" in y.st: met(y,border_top="0"); bilan["carte du produit d'une seule surface"]+=1
                if "border-bottom" in x.st: met(x,border_bottom="0"); bilan["carte du produit d'une seule surface"]+=1
    for n in r.desc():
        if not getattr(n,"neuf",None): continue
        bal=src[n.deb:n.fin]; m=re.search(r"(\sstyle=\")([^\"]*)(\")",bal); t=m.group(2)
        for k,v in n.neuf.items():
            if k=="background" and "background" not in n.st and "background-color" in n.st: k="background-color"
            t2,nb=re.subn(r"((?:^|;)\s*"+re.escape(k)+r"\s*:\s*)[^;]*",lambda q:q.group(1)+v,t,count=1)
            t=t2 if nb else t.rstrip().rstrip(";")+"; "+k+": "+v
        ed.append((n.deb+m.start(2),n.deb+m.end(2),t))
    for a,b,t in sorted(ed,reverse=True): src=src[:a]+t+src[b:]
    i,j=corps(src); js=src[j:]; tete=src[:i]
    if not fige: tete=re.sub(r"(body\{[^}]*background:)(?:#FFFFFF|#FAFAFA)",r"\g<1>"+CREME,tete)
    def rem(a,b,mini=1):
        nonlocal js
        k=js.count(a); assert k>=mini,(f,a); js=js.replace(a,b)
    if "{{relief}}" in src: rem("bg: c.bg, fg: c.fg,","bg: c.bg, fg: c.fg, relief: c.fg === '#FFFFFF' ? 'rgba(255,255,255,0.16)' : 'rgba(255,255,255,0.32)',")
    if fond=="{{fondEcran}}":
        m=next(re.finditer(r"\n( *)is(?:Sent|Inconnu|Attente|Recherche|Service|Offline): ",js)); cond=" || ".join("("+x+")" for x in dict.fromkeys(etats)) if len(set(etats))>1 else etats[0]
        q=re.search(r"\bhlConn: ([^,\n]*),",js)
        if q and "Offline" in js: cond="("+cond+") && "+q.group(1)          # recherche sans catalogue : la figue animée seulement sans connexion
        js=js[:m.start()]+"\n"+m.group(1)+"// Style A : fond crème ; blanc quand la figue animée est à l'écran, ses images étant sur du blanc.\n"+m.group(1)+"fondEcran: "+cond+" ? '#FFFFFF' : '#FAF8F4',"+js[m.start():]
    for a in("border: on ? '2px solid #321C31' : '1px solid ","bord: montrer ? '2px solid #4C2944' : '1px solid "): js=js.replace(a+"#6E5A6B'",a+CONTOUR+"'")
    js=js.replace("panelBorder: incomplet ? '#6E5A6B'","panelBorder: incomplet ? '"+CONTOUR+"'").replace("vRadius: carte ? '24px 24px 0 0' : '24px'","vRadius: carte ? '28px 28px 0 0' : '28px'")
    js=js.replace("minH: pres >= 3 ? '44px'","minH: pres >= 3 ? '48px'")
    # texte très grand : la photo, devenue minuscule, laisse la place au texte
    js,nb=re.subn(r"card: photo\n( *)\? \{",r"card: photo && t[0] < 2\n\1? {",js); bilan["photo masquée à 200 %"]+=nb
    return tete+src[i:j]+js
if __name__=="__main__":
    c=json.load(open(os.path.join(D,"canvas.json"),encoding="utf-8"))["boards"]; neuves={}
    for f in sorted(c):
        if c[f].get("page") in HORS: continue
        p=os.path.join(D,f); a=open(p,encoding="utf-8").read(); b=traite(f,a)
        if a!=b: neuves[p]=b
    for p,b in neuves.items(): open(p,"w",encoding="utf-8").write(b)      # rien n'est écrit si une planche fait échouer une règle
    print(len(neuves),"planches"); [print(v,k) for k,v in bilan.most_common()]
