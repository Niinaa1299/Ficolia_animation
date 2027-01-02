#!/usr/bin/env python3
"""Quatre décisions de la porteuse du 02/01/2027, prises dans la session PR-3.9. Usage, à la racine : python3 -I …/appliquer.py"""
import sys,re,json,os
R=os.getcwd()+"/"; D=R+"prototype/sources/project/"; sys.path.insert(0,R+"propositions/2027-01-02-style-a")
lit=lambda f:open(f,encoding="utf-8").read()
def ecrit(f,s): open(f,"w",encoding="utf-8").write(s)
def r(s,a,b,n=1): assert s.count(a)==n,(s.count(a),a[:90]); return s.replace(a,b)
# 1. La bulle de l'échelle revient (« non non on ne retire pas la bulle du tuto de prise en main !! ») : défait le lot 37.
cv=lit(D+"canvas.json"); i=cv.index('"E1-Aide-Echelle.dc.html": {'); j=cv.index("}",i); b=cv[i:j]
b=r(r(r(b,'"page": "page-n250lu"','"page": "etape-1"'),'"x": 3352','"x": 470'),'"y": 1006','"y": 964'); cv=cv[:i]+b+cv[j:]
f=D+"E1-Aide-Info.dc.html"; ecrit(f,r(lit(f),"=== 'verdict1') sessionStorage.setItem('ficolia-tuto', 'fini')","=== 'verdict1') sessionStorage.setItem('ficolia-tuto', 'verdict2')"))
for n in("E1-Produit","E3-Produit-Kit","E3-Produit-Palette","E3-Produit-Suspendu"):
    f=D+n+".dc.html"; s=lit(f)
    s=r(s,"la bulle du « i » ; ensuite, le verdict ordinaire (bulle de l'échelle retirée, porteuse, 01/01).","la bulle du « i » ; deuxième, celle de l'échelle ; ensuite, le verdict ordinaire.")
    s,k=re.subn(r"return t === 'verdict1' \? 'E1-Aide-Info\.dc\.html' : ('[^']*');",r"return t === 'verdict1' ? 'E1-Aide-Info.dc.html' : (t === 'verdict2' ? 'E1-Aide-Echelle.dc.html' : \1);",s); assert k==1,n; ecrit(f,s)
p=R+"outils/plan-du-prototype.py"; ecrit(p,r(r(lit(p),'"E1-Aide-Historique E1-Aide-Menu"','"E1-Aide-Echelle E1-Aide-Historique E1-Aide-Menu"'),"E7-Fiche E1-Aide-Echelle","E7-Fiche"))
sys.argv=["appliquer.py",D]; import importlib.util
sp=importlib.util.spec_from_file_location("style",R+"propositions/2027-01-02-style-a/appliquer.py"); st=importlib.util.module_from_spec(sp); sp.loader.exec_module(st)
f=D+"E1-Aide-Echelle.dc.html"; s=st.traite("E1-Aide-Echelle.dc.html",lit(f))
A="if (/Verdict|^E[0-9A]-Allaitement/.test(b)) return 'Retour au verdict';"; ecrit(f,r(s,A,"if (/SansVerdict/.test(b)) return 'Retour'; "+A))
# 2. Le volet du « i » : une phrase et « Méthode » (« ok » à « La phrase et « Méthode » seulement »).
P='<p style="margin: 0; font-size: {{fs.row}}; line-height: 1.45; text-wrap: pretty">Ce niveau est l\'un des quatre que Ficolia utilise. Découvrez ce qu\'ils veulent dire, et leurs limites.</p>'
n=0
for x in sorted(os.listdir(D)):
    if not x.endswith(".dc.html") or json.loads(cv)["boards"][x].get("page") in("etape-0","apres-lancement","page-n250lu"): continue
    s=lit(D+x)
    if "{{volet.niveaux}}" not in s: continue
    s,k=re.subn(r'<ol style="[^"]*">\n<sc-for list="\{\{volet\.niveaux\}\}".*?</sc-for>\n</ol>',lambda m:P,s,flags=re.S); assert k==1,x
    s=r(s,"      // Le « i » situe le verdict : les quatre niveaux, celui du produit mis en avant (porteuse, 01/01 : « Partez sur l'option 1 »).\n","      // Le « i » mène à « Méthode », avec une phrase courte (porteuse, 02/01 : « ok on le garde : il servira à mener à méthode avec une\n      // phrase explicative courte »). Remplace la liste des quatre niveaux (01/01). Il s'ouvre toujours seul au premier niveau 3 ou 4 (« oui »).\n")
    s,k=re.subn(r"volet: \{ titre: (incomplet \? '' : )?'Les quatre niveaux',\n.*?\}; \}\) \}",lambda m:"volet: { titre: "+(m.group(1) or "")+"'À propos de ce niveau' }",s,flags=re.S); assert k==1,x
    ecrit(D+x,s); n+=1
print(n,"planches : volet du « i »")
# 3. « défavorable » devient « le plus élevé ».
for l in("Verdict","Allaitement"):
    f=D+"E3-"+l+"-Kit.dc.html"; ecrit(f,r(lit(f),"Ce niveau est celui de la crème colorante, le produit le plus défavorable des trois.","Ce niveau est celui de la crème colorante, le plus élevé des trois produits."))
    f=D+"E3-"+l+"-Palette.dc.html"; ecrit(f,r(lit(f),"Ce niveau est celui de la teinte la plus défavorable.","Ce niveau est celui de la teinte qui a le niveau le plus élevé."))
for a,b in(("la liste la plus défavorable, puis","la liste au niveau le plus élevé, puis"),("le produit le plus défavorable, puis","le produit au niveau le plus élevé, puis")): cv=r(cv,a,b,2)
json.loads(cv); ecrit(D+"canvas.json",cv)
# 4. La fin de la fiche « Crevasses » (« Valider la phrase »).
f=D+"E6-Fiche-Crevasses.dc.html"; s=lit(f); a="avec l'aide d'un professionnel de santé.</p>"
s=r(s,a,a+'\n<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">Quel que soit le verdict d\'une crème, une crevasse se soigne. Et tout au long de l\'allaitement, dès les premières douleurs ou pour un simple doute, une sage-femme ou un médecin peut écouter, conseiller et aider à rendre les tétées plus confortables.</p>')
s=r(s,"Proposition, à relire par la toxicologue","Proposition, à relire par la toxicologue et la sage-femme"); ecrit(f,s)
print("fait")
# 5. La bulle de l'échelle suit l'échelle quand le texte grandit, comme celle du « i » (sa place est mesurée sur l'écran).
f=D+"E1-Aide-Echelle.dc.html"; s=lit(f)
s=r(s,"    v.bulle = echelle ? { right: 20, top: 324, pointe: 40 } : { right: 12, top: 392, pointe: 17 }; // sous l'échelle (remarque 4, 01/01)\n","""    // Sous l'échelle (remarque 4, 01/01). Sa place dépend de la taille du texte et du téléphone : elle est mesurée sur l'écran.
    var eBas = st.eBas;
    v.bulle = { right: echelle ? 20 : 12, pointe: echelle ? 40 : 17, top: echelle && eBas ? eBas + 20 + 'px' : 'calc(' + (echelle ? 324 : 392) + 'px - clamp(0px, 844px - var(--vt-h, 844px), 45px))' };
    if (v.aideInfo && echelle) setTimeout(function () { try {
      var note = document.querySelector('[role="note"][aria-label="Conseil"]'), e = document.querySelector('[role="img"][aria-label^="Niveau "]'); if (!note || !e) return;
      var c = note.offsetParent.getBoundingClientRect(), k = c.width / note.offsetParent.offsetWidth || 1, bas = Math.round((e.getBoundingClientRect().bottom - c.top) / k);
      if ((self.state || {}).eBas !== bas) self.setState({ eBas: bas });
    } catch (e) {} }, 60);
""")
s=r(s,"top: calc({{bulle.top}}px - clamp(0px, 844px - var(--vt-h, 844px), 45px))","top: {{bulle.top}}"); ecrit(f,s)
