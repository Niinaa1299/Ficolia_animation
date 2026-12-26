# Les styles 6 (skeuomorphisme), 7 (neumorphisme) et 9 (claymorphisme), chacun seul, sur Rechercher, Réglages et Verdict.
# Chaque style garde ses couleurs de la planche des 11 ; textes complets du prototype ; couleur de verdict exacte.
import sys, os, math
OUT = sys.argv[1]
FONT = '<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;500;700&display=block" rel="stylesheet">'
BASE = """
*{box-sizing:border-box} html,body{margin:0}
body{font-family:'Atkinson Hyperlegible Next','Atkinson Hyperlegible',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.ecran{position:relative;width:390px;height:844px;overflow:hidden;display:flex;flex-direction:column}
.entete{display:flex;align-items:center;gap:12px;padding:50px 20px 0 20px}
.retour{width:52px;height:52px;display:flex;align-items:center;justify-content:center;font:inherit;flex-shrink:0;cursor:pointer}
.titre{flex:1;text-align:center;font-size:22px;font-weight:700;margin:0 64px 0 0}
.section{margin:22px 20px 10px 24px;font-size:15px;font-weight:700}
.onglets{position:absolute;left:16px;right:16px;bottom:26px;padding:8px;display:grid;grid-template-columns:repeat(4,1fr);gap:6px;z-index:5}
.onglets a{min-height:56px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:12px;text-decoration:none}
/* Rechercher */
.bandeau{padding:50px 20px 34px 20px}.bandeau h1{margin:0;font-size:32px;font-weight:700}
.bandeau label{display:block;margin:16px 0 10px 2px;font-size:17px;font-weight:700}
.champ{height:56px;display:flex;align-items:center;padding:0 8px 0 20px;font-size:18px}.champ span{flex:1}
.effacer{width:48px;height:48px;display:flex;align-items:center;justify-content:center;font:inherit}
.feuille{flex:1;margin-top:-20px;padding:18px 16px 0 16px;display:flex;flex-direction:column;gap:12px}
.res{min-height:76px;display:flex;align-items:center;gap:12px;padding:10px 16px 10px 10px;text-decoration:none}
.vignette{width:56px;height:56px;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.txt{flex:1;display:flex;flex-direction:column;gap:2px;font-size:17px;line-height:1.25}.txt span{font-size:15px}
.vol{font-weight:700;font-size:17px;align-self:flex-start;margin-top:6px}
/* Réglages */
.defile{flex:1 1 auto;overflow:hidden;margin-bottom:116px}
.carte{margin:0 20px 12px 20px;padding:16px 12px 16px 18px;display:flex;align-items:center;gap:12px}
.ct{flex:1;display:flex;flex-direction:column;gap:5px}.ct b{font-size:17px;line-height:1.3}.ct span{font-size:15px;line-height:1.4}
.inter{width:64px;height:38px;position:relative;flex-shrink:0}
.pouce{position:absolute;top:3px;left:3px;width:30px;height:30px}.inter.on .pouce{left:28px}
.grand{margin:4px 20px 0 20px;min-height:56px;display:flex;align-items:center;justify-content:center;font-size:17px;font-weight:700;text-decoration:none}
/* Verdict */
.produit{margin:14px 20px 0 20px;overflow:hidden}
.photo{margin:10px 10px 0 10px;height:150px;display:flex;align-items:center;justify-content:center}
.ident{display:flex;align-items:center;gap:10px;padding:12px 16px 14px 18px}.ident div{flex:1}.ident b{display:block;font-size:17px}.ident span{font-size:15px}
.verdict{margin:16px 12px 0 12px;padding:18px;background:#E7B93F;color:#000000}
.verdict h2{margin:0;display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:20px;line-height:1.25}
.info{width:48px;height:48px;margin:-10px -8px -10px 0;border-radius:999px;display:flex;align-items:center;justify-content:center;color:#000;border:0;background:transparent;font:inherit}
.verdict p{margin:10px 0 0 0;font-size:17px;line-height:1.45}
.ligne{margin:0 20px;min-height:60px;padding:0 16px 0 20px;display:flex;align-items:center;justify-content:space-between;font-size:18px;font-weight:700;text-decoration:none}
.signaler{margin:14px 20px 0 20px;min-height:48px;display:flex;align-items:center;gap:10px;font-size:16px;text-decoration:none}
"""
TH = {}
# 6 · Skeuomorphisme (contour foncé à #7E7973 pour atteindre 3:1)
TH['6-skeuomorphisme'] = ('Skeuomorphisme', """
body{background:#D8D4CF}.ecran{background:linear-gradient(180deg,#E9E6E2,#CFCAC4);color:#2A2628}
.releve{background:linear-gradient(180deg,#FFFFFF,#E2DED9 55%,#D2CDC7);border:1px solid #7E7973;box-shadow:0 3px 0 #A39E98,0 6px 10px rgba(0,0,0,.22),inset 0 1px 0 #fff}
.creux{background:linear-gradient(180deg,#5B4A3C,#3B2F26);border:5px solid #7A6553;box-shadow:inset 0 10px 22px rgba(0,0,0,.6)}
.retour{border-radius:999px;background:radial-gradient(circle at 35% 30%,#FFFFFF,#C9C5C0 60%,#9E9993);border:1px solid #7E7973;color:#3A3538;box-shadow:0 3px 6px rgba(0,0,0,.35),inset 0 -2px 3px rgba(0,0,0,.2)}
.section{color:#4E484B;text-shadow:0 1px 0 rgba(255,255,255,.7)}.titre{text-shadow:0 1px 0 rgba(255,255,255,.8)}
.onglets{border-radius:18px;background:linear-gradient(180deg,#3A3638,#1F1C1E);border:1px solid #111;box-shadow:inset 0 1px 0 rgba(255,255,255,.15),0 8px 18px rgba(0,0,0,.45)}
.onglets a{border-radius:12px;color:#D6D0D3;background:linear-gradient(180deg,#4A4547,#2E2A2C);box-shadow:inset 0 1px 0 rgba(255,255,255,.12),0 2px 0 #111}
.onglets a.actif{background:linear-gradient(180deg,#7A5470,#4C2944);color:#FFF7F0;box-shadow:inset 0 2px 4px rgba(0,0,0,.4)}
.bandeau{background:linear-gradient(180deg,#4A4547,#26232A);color:#FFFFFF;box-shadow:inset 0 -1px 0 rgba(255,255,255,.1)}
.champ{border-radius:12px;background:linear-gradient(180deg,#F2EFEC,#FFFFFF);border:1px solid #111;box-shadow:inset 0 3px 6px rgba(0,0,0,.35);color:#2A2628}
.effacer{border-radius:999px;color:#3A3538}
.feuille{background:transparent}
.res{border-radius:14px;color:#2A2628}.txt span{color:#4E484B}
.vignette{border-radius:10px;border-width:3px}
.carte{border-radius:14px}.ct span{color:#4E484B}
.inter{border-radius:999px;background:linear-gradient(180deg,#9A958F,#CFCAC4);border:1px solid #6E6963;box-shadow:inset 0 2px 5px rgba(0,0,0,.45)}
.inter.on{background:linear-gradient(180deg,#3A1F34,#6A4A63);border-color:#2A1226}
.pouce{border-radius:999px;background:radial-gradient(circle at 35% 30%,#FFFFFF,#D9D5D0 60%,#A39E98);border:1px solid #6E6963;box-shadow:0 2px 4px rgba(0,0,0,.45)}
.grand{border-radius:14px;color:#2A2628}
.produit{border-radius:16px}.photo{border-radius:10px}.ident span{color:#4E484B}
.verdict{border-radius:14px;border:1px solid #6E5410;box-shadow:0 3px 0 #9C7A1C,0 6px 12px rgba(0,0,0,.25)}
.ligne{border-radius:14px;color:#2A2628}.signaler{color:#4E484B}
""")
# 7 · Neumorphisme
TH['7-neumorphisme'] = ('Neumorphisme', """
body{background:#E6E9EF}.ecran{background:#E6E9EF;color:#2E2A36}
.releve{background:#E6E9EF;box-shadow:7px 7px 14px #C5C9D1,-7px -7px 14px #FFFFFF}
.creux{background:#E6E9EF;box-shadow:inset 6px 6px 12px #C8CCD4,inset -6px -6px 12px #FFFFFF}
.retour{border-radius:999px;color:#2E2A36;border:0}
.section{color:#5C5868}
.onglets{border-radius:30px;background:#E6E9EF;box-shadow:8px 8px 18px #C5C9D1,-8px -8px 18px #FFFFFF}
.onglets a{border-radius:22px;color:#5C5868}.onglets a.actif{color:#4C2944;font-weight:700;box-shadow:inset 5px 5px 10px #C5C9D1,inset -5px -5px 10px #FFFFFF}
.bandeau{background:#E6E9EF;color:#2E2A36}
.champ{border-radius:22px;color:#2E2A36}
.effacer{border-radius:999px;color:#2E2A36;border:0}
.res{border-radius:22px;color:#2E2A36}.txt span{color:#5C5868}.vignette{border-radius:16px}
.carte{border-radius:24px}.ct span{color:#5C5868}
.inter{border-radius:999px;background:#E6E9EF;box-shadow:inset 4px 4px 8px #C5C9D1,inset -4px -4px 8px #FFFFFF}
.inter.on{background:#4C2944;box-shadow:inset 4px 4px 8px rgba(0,0,0,.45),inset -3px -3px 6px rgba(255,255,255,.15)}
.pouce{border-radius:999px;background:#E6E9EF;box-shadow:3px 3px 6px #B9BDC6,-2px -2px 5px #FFFFFF}
.grand{border-radius:999px;color:#2E2A36;border:0}
.produit{border-radius:26px}.photo{border-radius:20px}.ident span{color:#5C5868}
.verdict{border-radius:24px;box-shadow:7px 7px 14px #C5C9D1,-7px -7px 14px #FFFFFF}
.ligne{border-radius:20px;color:#2E2A36}.signaler{color:#5C5868}
""")
# 9 · Claymorphisme
TH['9-claymorphisme'] = ('Claymorphisme', """
body{background:#F3E7E4}.ecran{background:#F3E7E4;color:#3A2A36}
.releve{background:#FCEFEA;box-shadow:0 10px 18px rgba(170,120,120,.22),inset 0 -8px 12px rgba(210,160,160,.25),inset 0 8px 12px rgba(255,255,255,.95)}
.creux{background:#DCE8DE;box-shadow:inset 0 6px 12px rgba(120,150,125,.35),inset 0 -6px 12px rgba(255,255,255,.7)}
.retour{border-radius:18px;color:#3A2A36;border:0}
.section{color:#62525E}
.onglets{border-radius:32px;background:#FCEFEA;box-shadow:0 12px 24px rgba(170,120,120,.25),inset 0 -8px 14px rgba(210,160,160,.25),inset 0 8px 14px rgba(255,255,255,.95)}
.onglets a{border-radius:22px;color:#62525E}.onglets a.actif{background:#4C2944;color:#FFF7F0;box-shadow:inset 0 -5px 8px rgba(0,0,0,.25),inset 0 5px 8px rgba(255,255,255,.25)}
.bandeau{background:#D9CCE8;color:#3A2A36;border-radius:0 0 34px 34px;box-shadow:inset 0 -10px 16px rgba(150,130,180,.3)}
.champ{border-radius:26px;background:#FFFFFF;color:#3A2A36;box-shadow:inset 0 4px 10px rgba(150,130,180,.35)}
.effacer{border-radius:18px;color:#3A2A36;border:0}
.feuille{margin-top:0;padding-top:20px}
.res{border-radius:26px;color:#3A2A36}.txt span{color:#62525E}.vignette{border-radius:18px}
.carte{border-radius:28px}.ct span{color:#62525E}
.inter{border-radius:999px;background:#EAD9D4;box-shadow:inset 0 4px 8px rgba(170,120,120,.35)}
.inter.on{background:#4C2944;box-shadow:inset 0 4px 8px rgba(0,0,0,.4)}
.pouce{border-radius:999px;background:#FFFFFF;box-shadow:0 4px 8px rgba(120,80,90,.3),inset 0 -4px 6px rgba(210,160,160,.3),inset 0 4px 6px rgba(255,255,255,1)}
.grand{border-radius:999px;color:#3A2A36;border:0;background:#D9CCE8;box-shadow:0 10px 18px rgba(130,110,160,.25),inset 0 -8px 12px rgba(150,130,180,.3),inset 0 8px 12px rgba(255,255,255,.85)}
.produit{border-radius:32px}.photo{border-radius:26px}.ident span{color:#62525E}
.verdict{border-radius:30px;box-shadow:0 12px 22px rgba(170,120,120,.25)}
.ligne{border-radius:26px;color:#3A2A36}.signaler{color:#62525E}
""")
BACK='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>'
CHEV='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'
IC={'Scanner':'<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16M8 8.5v7M11 8.5v7M13.5 8.5v7M16 8.5v7"/>','Rechercher':'<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4 4"/>','Historique':'<path d="M4 12a8 8 0 1 0 2.4-5.7M4 4v4h4"/><path d="M12 8v4l3 2"/>','Menu':'<path d="M12 3c1 2 4 4 5.5 7.5A6 6 0 0 1 12 20a6 6 0 0 1-5.5-9.5C8 7 11 5 12 3z"/><path d="M12 11v5M10 13.5l2 1.5 2-1.5"/>'}
def nav(actif):
    s='<nav class="onglets" aria-label="Navigation principale">'
    for k,p in IC.items():
        a=' class="actif" aria-current="true"' if k==actif else ''
        s+=f'<a href="#"{a}><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg><span>{k}</span></a>'
    return s+'</nav>'
def flacon(w,h):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 200 240" aria-hidden="true"><defs><radialGradient id="cp" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#DEDAD5"/></radialGradient></defs><rect x="92" y="16" width="62" height="14" rx="7" fill="#9DA1A4"/><rect x="88" y="20" width="20" height="32" rx="8" fill="#9DA1A4"/><rect x="72" y="44" width="52" height="26" rx="13" fill="#9DA1A4"/><rect x="48" y="62" width="100" height="162" rx="38" fill="url(#cp)" stroke="#AEB1B3" stroke-width="5"/><rect x="64" y="110" width="68" height="64" rx="20" fill="#E6E8E9"/></svg>'
PAL=[('#CADCA4','#ECF3DF'),('#E7B93F','#F7E6BC'),('#E27A46','#F5D0BE'),('#B8192C','#E6AEB5')]
def jauge():
    s='<svg width="88" height="52" viewBox="0 0 88 52" role="img" aria-label="Niveau 2 sur 4">'
    for i in range(4):
        a0=math.pi*(1-i/4)-0.03; a1=math.pi*(1-(i+1)/4)+0.03; r=34
        x0,y0=44+r*math.cos(a0),44-r*math.sin(a0); x1,y1=44+r*math.cos(a1),44-r*math.sin(a1)
        on=i==1
        if on: s+=f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" stroke="#321C31" stroke-width="19" fill="none"/>'
        s+=f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" stroke="{PAL[i][0] if on else PAL[i][1]}" stroke-width="{16 if on else 12}" fill="none"/>'
    return s+'</svg>'
def page(titre, theme_css, corps):
    return f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{titre}</title>{FONT}<style>{BASE}{theme_css}</style></head><body><div class="ecran">{corps}</div></body></html>'
RES=[('Lait corps nourrissant','Marque exemple','250 ml'),('Lait corps nourrissant','Marque exemple','400 ml'),('Lait corps nourrissant','Marque témoin','250 ml'),('Lait corps nourrissant peaux très sèches','Marque exemple','250 ml')]
def rechercher():
    items=''.join(f'<a class="res releve" href="#"><span class="vignette creux">{flacon(26,36)}</span><span class="txt"><b>{n}</b><span>{m}</span></span><span class="vol">{v}</span></a>' for n,m,v in RES)
    return ('<div class="bandeau"><h1>Rechercher</h1><label for="q">Nom du produit ou marque</label><div class="champ creux"><span id="q">lait corps</span>'
            '<button class="effacer releve" type="button" aria-label="Effacer la recherche"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div></div>'
            '<div class="feuille">'+items+'</div>'+nav('Rechercher'))
def inter(on): return f'<span class="inter{" on" if on else ""}" role="switch" aria-checked="{"true" if on else "false"}"><span class="pouce"></span></span>'
def carte(t,d,on): return f'<div class="carte releve"><div class="ct"><b>{t}</b><span>{d}</span></div>{inter(on)}</div>'
def reglages():
    return (f'<div class="entete"><button class="retour releve" type="button" aria-label="Retour">{BACK}</button><h1 class="titre">Réglages</h1></div><div class="defile"><p class="section">Historique</p>'
      + carte("Alertes de l'historique","À l'ouverture, Ficolia signale les produits de votre historique qui ont été réévalués ou qui sont maintenant évalués.",True)
      + carte("Copier l'historique dans la sauvegarde","La copie n'est faite que si la sauvegarde du téléphone est chiffrée. Sans copie, l'historique et ses alertes restent sur ce téléphone : ils ne suivent pas un changement de téléphone, même par transfert direct.",True)
      + '<a class="grand releve" href="#">Effacer l\'historique</a><p class="section">Statistiques et erreurs</p>'
      + carte("Envoyer des statistiques d'utilisation","Ficolia reçoit des totaux, comme le nombre de scans et les niveaux affichés. Ils servent à mesurer le bon fonctionnement de l'application et à repérer les difficultés d'usage. Jamais le nom d'un produit, ce que vous écrivez ni votre historique.",True)
      + '</div>' + nav('Menu'))
def verdict():
    return (f'<div class="entete"><button class="retour releve" type="button" aria-label="Retour">{BACK}</button><h1 class="titre">Grossesse</h1></div>'
      + f'<div class="produit releve"><div class="photo creux">{flacon(90,120)}</div><div class="ident"><div><b>Lait corps nourrissant</b><span>Marque exemple · 250 ml</span></div>{jauge()}</div></div>'
      + '<section class="verdict" aria-label="Verdict"><h2>Composition à signal modéré<button class="info" type="button" aria-label="Information sur ce niveau"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="M12 11v6M12 7.5v.01" stroke-linecap="round"/></svg></button></h2><p>Ce produit contient du parfum, dont la composition exacte n\'est pas déclarée. De plus, ce type de produit augmente l\'exposition aux ingrédients.</p></section>'
      + '<p class="section">Composition</p><a class="ligne releve" href="#">Ingrédients et rôle de chacun '+CHEV+'</a>'
      + '<a class="signaler" href="#"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 21V4M5 4h11l-2 4 2 4H5"/></svg>Signaler une erreur</a>'
      + nav('Scanner'))
n=0
for cle,(nom,css) in TH.items():
    for ecran,fn,ti in [('rechercher',rechercher,'Rechercher'),('reglages',reglages,'Réglages'),('verdict',verdict,'Verdict')]:
        open(os.path.join(OUT,f'style-{cle}-{ecran}.html'),'w',encoding='utf-8').write(page(f'{ti} — {nom}',css,fn())); n+=1
print(n,'maquettes')
