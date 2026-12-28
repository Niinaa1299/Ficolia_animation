#!/usr/bin/env python3
"""Maquettes de PR-3.14 (28/12) : cinq points, seize écrans, à partir de copies des planches. Rien n'est écrit dans les sources.
Usage, depuis la racine du dépôt : python3 -I propositions/2026-12-28-pr-3-14-maquettes/generer.py <dossier-temporaire>
Puis : node outils/rendre.mjs <sortie> <dossier-temporaire>/*.dc.html
"""
import os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(os.path.dirname(ICI))
SRC = os.path.join(RACINE, "prototype", "sources", "project"); SORTIE = os.path.abspath(sys.argv[1])
os.makedirs(SORTIE, exist_ok=True)
lien = os.path.join(SORTIE, "assets")
if not os.path.islink(lien): os.symlink(os.path.join(SRC, "assets"), lien)
def lire(n): return open(os.path.join(SRC, n + ".dc.html"), encoding="utf-8").read()
def ecrire(n, s): open(os.path.join(SORTIE, n + ".dc.html"), "w", encoding="utf-8").write(s)
def un(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:100]); return s.replace(a, b)
def bloc(s, nom, dans=0):
    """bornes du contenu de <sc-if value="{{nom}}">"""
    i = s.index('<sc-if value="{{%s}}"' % nom, dans); d = 0
    for m in re.finditer(r"<sc-if\b|</sc-if>", s[i:]):
        d += 1 if m.group(0) != "</sc-if>" else -1
        if d == 0: return s.index(">", i) + 1, i + m.start()
PROP = '<span style="%spadding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">Proposition</span>'
MANQUE = "Contenance non indiquée"

# 1. Contenance : sous la marque (choix du 26/12), et la mention quand elle manque (TE24-D9)
def contenance(s, idv):
    vieux = '<span style="flex-shrink: 0; font-size: 17px; font-weight: 700; line-height: 1.3; white-space: nowrap">{{item.contenance}}</span>\n'
    assert s.count(vieux) == 2; s = s.replace(vieux, "")
    m = '<span style="font-size: 15px; line-height: 1.3; color: #6E5A6B">{{item.marque}}</span>\n'; assert s.count(m) == 2
    s = s.replace(m, m + '<span style="font-size: 15px; font-weight: {{item.cPoids}}; line-height: 1.3; color: {{item.cCouleur}}">{{item.contenance}}</span>\n')
    s, k = re.subn(r"contenance: p\.contenance,", "contenance: p.contenance || '%s', cPoids: p.contenance ? 700 : 400, cCouleur: p.contenance ? '#321C31' : '#6E5A6B'," % MANQUE, s); assert k >= 1
    s, k = re.subn(r"(\{ id: '%s',[^}]*?contenance: )'[^']*'" % idv, r"\1''", s); assert k == 1, k
    return s
s = lire("E1-Produit")
s = un(s, '<p style="margin: 0; font-size: 16px; color: #6E5A6B">Marque exemple · 250 ml</p>\n', '<p style="margin: 0; font-size: 16px; line-height: 1.4; color: #6E5A6B">Marque exemple<br>%s</p>\n%s\n' % (MANQUE, PROP % "margin-top: 4px; "))
ecrire("1a-contenance-produit", s)
r = lire("E2-Recherche-Resultats"); idr = re.findall(r"\{ id: '(\w+)', nom: 'Lait corps nourrissant', marque: 'Marque témoin'", r)[0]
ecrire("1b-contenance-recherche", contenance(r, idr)); ecrire("1c-contenance-historique", contenance(lire("E5-Historique"), "p9"))

# 2. Photographier aussi le code-barres (TE24-D3)
BARRES = "".join('<rect x="%s" y="0" width="%s" height="60"></rect>' % (x, w) for x, w in ((0, 3), (6, 2), (11, 5), (19, 2), (24, 3), (30, 6), (39, 2), (44, 4), (51, 2), (56, 5), (64, 3), (70, 2), (75, 6), (84, 2), (89, 3), (95, 5), (103, 2), (108, 4), (115, 3)))
def codebarres(l, h): return '<svg %s width="%d" height="%d" sc-camel-view-box="0 0 158 104"><rect x="1" y="1" width="156" height="102" rx="8" fill="#FFFFFF" stroke="#AEB1B3" stroke-width="1.5"></rect><g fill="#4A4D4F" transform="translate(20 14)">%s</g><rect x="34" y="84" width="90" height="6" rx="3" fill="#AEB1B3"></rect></svg>' % ('aria-hidden="true"' if l < 60 else 'role="img" aria-label="Code-barres sur l\'emballage (illustration du prototype)"', l, h, BARRES)
s = lire("E4-Photo-Ingredients"); a, b = bloc(s, "isListe"); v = s[a:b]
v = un(v, ">Liste d'ingrédients</h1>", ">Code-barres</h1>"); v = re.sub(r'<svg role="img" aria-label="Liste d\'ingrédients.*?</svg>', codebarres(250, 165), v, flags=re.S); assert "Code-barres sur" in v
v = un(v, "Toute la liste, lisible. Si elle fait le tour du flacon, prenez plusieurs photos qui se recouvrent.", "Photographiez aussi le code-barres. Il ne se voit pas sur vos photos.")
v = re.sub(r'<p [^>]*>\{\{shotsLabel\}\}</p>', '<span style="flex-shrink: 0; align-self: center; margin-top: 10px; padding: 3px 10px; border: 1px dashed #FFF7F0; border-radius: 999px; font-size: 13px; line-height: 1.3">Proposition</span>', v)
i, j = bloc(v, "hasShots"); v = v[:i] + v[j:]; ecrire("2a-code-barres-photo", s[:a] + v + s[b:])
s = lire("E4-Photo-Relecture")
i = s.index('<button type="button" sc-camel-on-click="{{voirListe}}"'); i = s.rindex('<div style="min-height: 84px;', 0, i); j = s.index("{{redoListe}}", i); j = s.index("</div>\n", j) + 7
rang = s[i:j]; n = re.sub(r"<svg.*?</svg>", codebarres(52, 34), rang, count=1, flags=re.S)
n = un(n, ">Liste d'ingrédients<", ">Code-barres<"); n = un(n, "{{shotsLabel}}", "1 photo"); n = un(n, "Voir en grand la photo de la liste d'ingrédients", "Voir en grand la photo du code-barres")
s = s[:j] + n + s[j:]; s = un(s, "Textes provisoires</span>\n</sc-if>\n</div>\n<div style=\"flex-shrink: 0; padding: 12px 20px 34px 20px; display: flex; flex-direction: column; gap: 10px\">\n<sc-if value=\"{{failed}}\"", "Proposition</span>\n</sc-if>\n@@</div>\n<div style=\"flex-shrink: 0; padding: 12px 20px 34px 20px; display: flex; flex-direction: column; gap: 10px\">\n<sc-if value=\"{{failed}}\"")
ecrire("2b-code-barres-relecture", s.replace("@@", ""))
AVIS = '''<div role="status" style="flex-shrink: 0; margin: 16px 20px 0 20px; padding: 14px 16px; border: 1.5px solid #2B5C8F; border-radius: 16px; background: #E3EDF8; display: flex; flex-direction: column; gap: 6px">
<p style="margin: 0; font-size: 17px; font-weight: 700; line-height: 1.35">Ce n'est pas le même code. Vérifiez le produit.</p>
<p style="margin: 0; font-size: 15px; line-height: 1.45">Code scanné : 0 000000 000000<br>Code photographié : 0 111111 111111</p>
</div>
'''
t = s.replace("@@", AVIS); i, j = bloc(t, "readyAlone")
B1 = "min-height: 56px; box-sizing: border-box; padding: 0 20px; border-radius: 999px; background: #4C2944; color: #FFF7F0; display: flex; align-items: center; justify-content: center; font-size: 17px; font-weight: 700; border: 0; width: 100%; font-family: inherit; cursor: pointer"
B2 = B1.replace("background: #4C2944; color: #FFF7F0", "background: #FFFFFF; color: #321C31").replace("border: 0", "border: 1px solid #6E5A6B")
t = t[:i] + '\n<button type="button" style="%s">Reprendre la photo du code-barres</button>\n<button type="button" style="%s">Envoyer quand même</button>\n' % (B1, B2) + t[j:]
ecrire("2c-code-barres-different", t)

# 3. « Retirer cet envoi » (TE24-D5)
h = lire("E5-Historique-PhotosAReprendre")
h = un(h, 'border: 1.5px solid #2B5C8F; border-radius: 999px; background: #E3EDF8; color: #321C31; font-size: 14px; font-weight: 700; line-height: 1.3">Photos à reprendre<', 'border: 1px solid #6E5A6B; border-radius: 999px; background: #FFFFFF; color: #6E5A6B; font-size: 14px; line-height: 1.3">Photos envoyées<')
ecrire("3a-retirer-liste", h)
P1 = '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">%s</p>\n'
def volet(titre, corps, fermer):
    s = h; a, b = bloc(s, "vReprise"); s = s[:a] + "\n" + corps + s[b:]
    s = un(s, "    var volet = st.volet || null;\n", "    var volet = 'reprise';\n"); s = un(s, "voletTitre: volet === 'reprise' ? 'Photos à reprendre' : ''", "voletTitre: %r" % titre)
    s = un(s, "voletStatut: 'Proposition · textes à relire (JU-7.2)'", "voletStatut: 'Proposition'"); return un(s, "vFermer: volet === 'reprise'", "vFermer: %s" % fermer)
ecrire("3b-retirer-volet", volet("Photos envoyées", P1 % "Vous avez envoyé des photos de ce produit. Il n'est pas encore évalué." + '<button type="button" style="margin-top: 6px; %s">Retirer cet envoi</button>\n' % B2, "true"))
ecrire("3c-retirer-confirmer", volet("Retirer cet envoi ?", P1 % "Vos photos seront effacées de nos serveurs." + P1 % "La liste d'ingrédients déjà recopiée est gardée : elle ne dit rien de vous." + '<button type="button" style="margin-top: 6px; %s">Retirer cet envoi</button>\n<button type="button" style="%s">Garder cet envoi</button>\n' % (B1, B2), "false"))
f = volet("Envoi retiré", P1 % "C'est fait. Vos photos sont effacées de nos serveurs.", "true"); f = un(f, ">Photos envoyées<", ">Envoi retiré<"); ecrire("3d-retirer-fait", f)

# 4. Repère d'un produit sans image (TE24-D7)
p = lire("E1-Produit"); p, k = re.subn(r"hasPhoto: [^,\n]+,", "hasPhoto: false,", p); assert k == 1; p, k = re.subn(r"noPhoto: [^,\n]+,", "noPhoto: true,", p); assert k == 1
ecrire("4a-repere-actuel", p)
def boite(l, h, t): return '<svg aria-hidden="true" width="%d" height="%d" sc-camel-view-box="0 0 48 50" fill="none" stroke="#8C8F91" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"><path d="M24 4l19 10v22L24 46 5 36V14z" fill="#FFFFFF"></path><path d="M5 14l19 10 19-10"></path><path d="M24 24v22"></path></svg>' % (l, h, t)
a, b = bloc(p, "noPhoto"); q = p[a:b]; q = re.sub(r"<svg.*?</svg>", boite(66, 69, 2), q, count=1, flags=re.S); q = un(q, ">Photo indisponible<", ">Pas de photo de ce produit<"); q = un(q, "height: 132px", "height: 184px")
q = q.replace("</div>\n", "%s\n</div>\n" % (PROP % ""), 1); ecrire("4b-repere-propose", p[:a] + q + p[b:])
s = lire("E5-Historique"); k = 0
while True:
    i = s.find('<sc-if value="{{item.thumbAbsent}}"', k)
    if i < 0: break
    a, b = bloc(s, "item.thumbAbsent", i); q = re.sub(r"<svg.*?</svg>", boite(29, 30, 2.6), s[a:b], count=1, flags=re.S); assert q != s[a:b]; s = s[:a] + q + s[b:]; k = a + len(q)
ecrire("4c-repere-liste", s)

# 5. Produit à plusieurs listes, une palette (TE28-D19, TE212-E8)
PAL = '<svg role="img" aria-label="Photo du produit (illustration du prototype)" width="%s" height="%s"%s sc-camel-view-box="0 0 220 150"><rect x="6" y="6" width="208" height="138" rx="18" fill="#FFFFFF" stroke="#AEB1B3" stroke-width="2"></rect><rect x="20" y="22" width="52" height="106" rx="9" fill="#E6E8E9"></rect><rect x="84" y="22" width="52" height="106" rx="9" fill="#C9CCCE"></rect><rect x="148" y="22" width="52" height="106" rx="9" fill="#AEB1B3"></rect></svg>'
NOM, IDENT = "Palette yeux trois teintes", "Marque exemple · 6 g"
s = lire("E1-Produit"); s = re.sub(r'<svg role="img" aria-label="Photo du produit.*?</svg>', PAL % ("176", "120", ""), s, count=1, flags=re.S)
s = un(s, '<h1 style="margin: 0; font-size: 26px; font-weight: 700; line-height: 1.2; text-wrap: balance">Lait corps nourrissant</h1>', '<h1 style="margin: 0; font-size: 26px; font-weight: 700; line-height: 1.2; text-wrap: balance">%s</h1>' % NOM); s = un(s, ">Marque exemple · 250 ml<", ">%s<" % IDENT)
ecrire("5a-palette-produit", s)
FL = '<svg width="22" height="22" sc-camel-view-box="0 0 24 24" fill="none" stroke="#6E5A6B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink: 0"><path d="M9 5l7 7-7 7"></path></svg>'
def ligne(nom, coul, lib, prem): return '<a href="#" style="min-height: 60px; box-sizing: border-box; padding: 8px 12px 8px 14px; display: flex; align-items: center; gap: 12px; color: #321C31%s"><span aria-hidden="true" style="flex-shrink: 0; width: 24px; height: 24px; box-sizing: border-box; border-radius: 999px; border: 1px solid rgba(0,0,0,0.3); background: %s"></span><span style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 1px"><span style="font-size: 16px; font-weight: 700; line-height: 1.3">%s</span><span style="font-size: 14px; line-height: 1.3">%s</span></span>%s</a>\n' % ("" if prem else "; border-top: 1px solid #E7E1DA", coul, nom, lib, FL)
s = lire("E2-Verdict-N3"); assert s.count("Lait corps nourrissant</span>") == 1
s = s.replace("Lait corps nourrissant</span>", NOM + "</span>"); s = un(s, ">Marque exemple · 250 ml<", ">%s<" % IDENT)
s = re.sub(r'<svg role="img" aria-label="Photo du produit.*?</svg>', PAL % ("150", "102", ' style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); max-height: 62%"'), s, count=1, flags=re.S)
u = un(s, "Marque exemple · 6 g</span>", "Marque exemple · 6 g</span>\n<span style=\"font-size: {{fs.small}}; font-weight: 700; line-height: 1.3\">Liste « Teinte 2 »</span>"); ecrire("5c-palette-une-liste", u)
i = s.index('<div style="flex-shrink: 0; margin: auto 20px 0 20px; padding-top: 24px'); j = s.index("</a>\n</div>\n", i) + 12
L = '''<div style="flex-shrink: 0; margin: 16px 20px 0 20px; display: flex; flex-direction: column; gap: 8px">
<h2 style="margin: 0; font-size: 16px; font-weight: 700; line-height: 1.3">3 listes d'ingrédients sur cet emballage</h2>
<p style="margin: 0; font-size: 15px; line-height: 1.4; color: #6E5A6B; text-wrap: pretty">Le niveau affiché en haut est celui de la liste la plus défavorable.</p>
''' + PROP % "align-self: flex-start; " + '''
<div style="border: 1px solid #E7E1DA; border-radius: 16px; background: #FAF8F4; display: flex; flex-direction: column; overflow: hidden">
''' + ligne("« Teinte 1 »", "#CADCA4", "Composition sans signal identifié", True) + ligne("« Teinte 2 »", "#E27A46", "Composition préoccupante", False) + ligne("« Teinte 3 »", "#E7B93F", "Composition à signal modéré", False) + "</div>\n</div>\n"
s = s[:i] + L + s[j:]; s = un(s, "minH: '210px', maxH: '300px'", "minH: '146px', maxH: '146px'"); ecrire("5b-palette-verdict", s)
print(len([f for f in os.listdir(SORTIE) if f.endswith(".html")]), "maquettes écrites")
