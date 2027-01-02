#!/usr/bin/env python3
"""La planche « Fondations » suit le style A. Usage : python3 -I fondations.py <E0-Fondations.dc.html>"""
import sys,re
def L(h): v=[int(h[i:i+2],16)/255 for i in(1,3,5)]; v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]; return .2126*v[0]+.7152*v[1]+.0722*v[2]
def K(a,b): x,y=sorted((L(a),L(b)),reverse=True); return ("%.1f"%((x+.05)/(y+.05))).replace(".",",")+":1"
def K2(a,b): x,y=sorted((L(a),L(b)),reverse=True); return ("%.2f"%((x+.05)/(y+.05))).replace(".",",")+":1"
p=sys.argv[1]; s=open(p,encoding="utf-8").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
carte=re.search(r'<div style="[^"]*"><span style="[^"]*background: #FFFFFF; border: 1px solid #D6CEC6"></span><span style="[^"]*"><span style="font-weight: 700">Fond · #FFFFFF</span><span>Fond de tous les écrans\.</span></span></div>\n',s).group(0)
def c(coul,nom,txt): return carte.replace('background: #FFFFFF; border: 1px solid #D6CEC6','background: %s; border: 1px solid #D6CEC6'%coul).replace("Fond · #FFFFFF",nom+" · "+coul).replace("Fond de tous les écrans.",txt)
vieux=re.search(re.escape(carte)+r'<div [^\n]*Cadre · #FAF8F4[^\n]*\n<div [^\n]*Bordure · #E7E1DA[^\n]*\n',s).group(0)
s=s.replace(vieux,c("#FAF8F4","Fond","Tous les écrans, sauf ceux de la figue, qui restent blancs : ses images sont sur du blanc. Style A, 02/01/2027.")
 +c("#FFFFFF","Cadre","Cartes, rangées, champs, barre d'onglets. Se distingue du fond par sa bordure (%s sans elle)."%K2("#FFFFFF","#FAF8F4"))
 +c("#E7E1DA","Bordure","Contour des cadres. Décor : ne porte aucune information.")
 +c("#9A8C96","Contour","Champs, boutons bordés, évaluation incomplète. %s sur blanc, %s sur le fond crème."%(K("#9A8C96","#FFFFFF"),K("#9A8C96","#FAF8F4")))
 +c("#F5F1EB","Vignette","Fond des petites images de produit. Décor."))
r("Couleurs d'interface — séance du 28/09","Couleurs d'interface — séance du 28/09, fond et cadres inversés par le style A (02/01/2027)")
r("Bouton rond, 44 px","Bouton rond, 48 px")
r("width: 44px; height: 44px; box-sizing: border-box; padding: 0; border-radius: 999px; border: 1px solid #E7E1DA; background: #FAF8F4","width: 48px; height: 48px; box-sizing: border-box; padding: 0; border-radius: 999px; border: 1px solid #E7E1DA; background: #FFFFFF",3)
r("border-radius: 6px; background: #FAF8F4","border-radius: 20px; background: #FFFFFF")
r('min-height: 44px; display: flex; align-items: center; gap: 8px; font-size: 14px','min-height: 48px; display: flex; align-items: center; gap: 8px; font-size: 14px')
r("border-radius: 20px; background: #FAF8F4; display: flex; align-items: center; gap: 12px\"><span style=\"width: 44px; height: 44px; flex-shrink: 0; border-radius: 12px; background: #FFFFFF; border: 1px solid #E7E1DA","border-radius: 20px; background: #FFFFFF; display: flex; align-items: center; gap: 12px\"><span style=\"width: 44px; height: 44px; flex-shrink: 0; border-radius: 12px; background: #F5F1EB; border: 0")
r("Les écrans y passent avec le lot du style.","Appliqué à tous les écrans avec le style A (02/01/2027).")
ligne='<div style="border-top: 1px solid #E7E1DA; display: grid; grid-template-columns: 200px minmax(0, 1fr); column-gap: 20px; padding: 14px 0; font-size: 16px; line-height: 1.5"><span style="font-weight: 700">%s</span><span>%s</span></div>\n'
m=re.search(r'<div [^\n]*<span style="font-weight: 700">Taille du texte</span>[^\n]*\n',s).group(0)
r(m,m+ligne%("Texte très grand","À 200 %, la photo du produit laisse la place au texte sur l'écran de verdict."))
m=re.search(r'<div style="border-top[^\n]*<span style="font-weight: 700">Réservation</span>[^\n]*\n',s)
m=m.group(0) if m else re.search(r'<div [^\n]*>Réservation</span>[^\n]*\n',s).group(0)
r(m,m+re.sub(r'>Réservation</span><span>.*?</span>',">Relief</span><span>Sur la carte du verdict seulement (style A, porteuse, 28/12 et 01/01) : une ombre douce, des bords un peu plus clairs en haut et plus foncés en bas ; le centre, sous le texte, garde la couleur exacte. « Évaluation incomplète » reste à plat, ce n'est pas un résultat.</span>",m))
open(p,"w",encoding="utf-8").write(s); print("fondations à jour")
