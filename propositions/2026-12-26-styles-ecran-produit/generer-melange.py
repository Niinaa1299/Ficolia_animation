# Le mélange 6-7-9 (contours, enfoncé, moelleux), aux couleurs du prototype, sur trois écrans : Rechercher, Réglages, Verdict.
import sys, os
OUT = sys.argv[1]
CSS = """
*{box-sizing:border-box} html,body{margin:0}
body{font-family:'Atkinson Hyperlegible Next','Atkinson Hyperlegible',system-ui,sans-serif;-webkit-font-smoothing:antialiased;background:#FFFFFF;color:#321C31}
:root{--contour:#9A8C96;--cadre:#FAF8F4;--bord:#E7E1DA;--actif:#4C2944;--texte:#321C31;--texte2:#6E5A6B;
 --releve:inset 0 2px 0 rgba(255,255,255,.95),inset 0 -5px 10px rgba(50,28,49,.06),0 3px 0 #DCD3D7,0 10px 18px rgba(50,28,49,.10);
 --enfonce:inset 4px 4px 9px rgba(50,28,49,.14),inset -4px -4px 9px rgba(255,255,255,.95)}
.ecran{position:relative;width:390px;height:844px;overflow:hidden;display:flex;flex-direction:column;background:#FFFFFF}
.releve{background:var(--cadre);border:1.5px solid var(--contour);box-shadow:var(--releve);transition:box-shadow .12s ease,transform .12s ease}
.releve:active{box-shadow:var(--enfonce);transform:translateY(2px);background:#F4F0EA}
@media (prefers-reduced-motion: reduce){.releve{transition:none}.releve:active{transform:none}}
.creux{background:var(--cadre);box-shadow:var(--enfonce),inset 0 0 0 1px var(--bord)}
.entete{display:flex;align-items:center;gap:12px;padding:50px 20px 0 20px}
.retour{width:52px;height:52px;border-radius:20px;display:flex;align-items:center;justify-content:center;color:var(--actif);font:inherit;flex-shrink:0}
.titre{flex:1;text-align:center;font-size:22px;font-weight:700;margin:0 64px 0 0}
.section{margin:22px 20px 10px 24px;font-size:15px;font-weight:700;color:var(--texte2)}
.onglets{position:absolute;left:16px;right:16px;bottom:26px;padding:8px;border-radius:32px;display:grid;grid-template-columns:repeat(4,1fr);gap:6px;background:var(--cadre);border:1.5px solid var(--contour);box-shadow:inset 0 2px 0 rgba(255,255,255,.95),0 3px 0 #DCD3D7,0 12px 24px rgba(50,28,49,.12);z-index:5}
.onglets a{min-height:56px;border-radius:24px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:12px;color:var(--texte2);text-decoration:none}
.onglets a.actif{background:var(--actif);color:#FFF7F0;box-shadow:inset 3px 3px 7px rgba(0,0,0,.45),inset -2px -2px 6px rgba(255,255,255,.12)}
"""
FONT = '<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;500;700&display=block" rel="stylesheet">'
BACK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>'
CHEV = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#6E5A6B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'
IC = {'Scanner':'<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16M8 8.5v7M11 8.5v7M13.5 8.5v7M16 8.5v7"/>',
 'Rechercher':'<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4 4"/>','Historique':'<path d="M4 12a8 8 0 1 0 2.4-5.7M4 4v4h4"/><path d="M12 8v4l3 2"/>',
 'Menu':'<path d="M12 3c1 2 4 4 5.5 7.5A6 6 0 0 1 12 20a6 6 0 0 1-5.5-9.5C8 7 11 5 12 3z"/><path d="M12 11v5M10 13.5l2 1.5 2-1.5"/>'}
def nav(actif):
    s='<nav class="onglets" aria-label="Navigation principale">'
    for k,p in IC.items():
        a=' class="actif" aria-current="true"' if k==actif else ''
        s+=f'<a href="#"{a}><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg><span>{k}</span></a>'
    return s+'</nav>'
def flacon(w=26,h=36):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 200 240" aria-hidden="true"><defs><radialGradient id="cp" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#DEDAD5"/></radialGradient></defs><rect x="92" y="16" width="62" height="14" rx="7" fill="#9DA1A4"/><rect x="88" y="20" width="20" height="32" rx="8" fill="#9DA1A4"/><rect x="72" y="44" width="52" height="26" rx="13" fill="#9DA1A4"/><rect x="48" y="62" width="100" height="162" rx="38" fill="url(#cp)" stroke="#AEB1B3" stroke-width="6"/><rect x="64" y="110" width="68" height="64" rx="20" fill="#E6E8E9"/></svg>'
def page(titre, css, corps):
    return f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{titre} — mélange 6, 7 et 9</title>{FONT}<style>{CSS}{css}</style></head><body><div class="ecran">{corps}</div></body></html>'

# 1. Rechercher, avec résultats
res = [('Lait corps nourrissant','Marque exemple','250 ml'),('Lait corps nourrissant','Marque exemple','400 ml'),('Lait corps nourrissant','Marque témoin','250 ml'),('Lait corps nourrissant peaux très sèches','Marque exemple','250 ml')]
items=''.join(f'<a class="res releve" href="#"><span class="vignette creux">{flacon()}</span><span class="txt"><b>{n}</b><span>{m}</span></span><span class="vol">{v}</span></a>' for n,m,v in res)
rech = page('Rechercher', """
.bandeau{background:#4C2944;color:#FFF7F0;padding:50px 20px 34px 20px}
.bandeau h1{margin:0;font-size:32px;font-weight:700}
.bandeau label{display:block;margin:16px 0 10px 2px;font-size:17px;font-weight:700}
.champ{height:56px;border-radius:24px;background:#FFFFFF;display:flex;align-items:center;padding:0 8px 0 20px;font-size:18px;color:#321C31;
 box-shadow:inset 4px 4px 9px rgba(0,0,0,.22),inset -3px -3px 7px rgba(255,255,255,.9);border:1.5px solid #2E1129}
.champ span{flex:1}
.effacer{width:48px;height:48px;border-radius:18px;display:flex;align-items:center;justify-content:center;color:#4C2944;font:inherit}
.feuille{flex:1;margin-top:-20px;background:#FFFFFF;border-radius:28px 28px 0 0;padding:18px 16px 0 16px;display:flex;flex-direction:column;gap:12px}
.res{min-height:76px;border-radius:24px;display:flex;align-items:center;gap:12px;padding:10px 16px 10px 10px;text-decoration:none;color:#321C31}
.vignette{width:56px;height:56px;border-radius:18px;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.txt{flex:1;display:flex;flex-direction:column;gap:2px;font-size:17px;line-height:1.25}.txt span{font-size:15px;color:#6E5A6B}
.vol{font-weight:700;font-size:17px;align-self:flex-start;margin-top:6px}
""", '<div class="bandeau"><h1>Rechercher</h1><label for="q">Nom du produit ou marque</label><div class="champ"><span id="q">lait corps</span><button class="effacer releve" type="button" aria-label="Effacer la recherche"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div></div><div class="feuille">'+items+'</div>'+nav('Rechercher'))

# 2. Réglages
def interrupteur(on):
    return f'<span class="inter{" on" if on else ""}" role="switch" aria-checked="{"true" if on else "false"}"><span class="pouce"></span></span>'
def carte(t,d,on):
    return f'<div class="carte releve"><div class="ct"><b>{t}</b><span>{d}</span></div>{interrupteur(on)}</div>'
regl = page('Réglages', """
.carte{margin:0 20px 12px 20px;border-radius:26px;padding:16px 12px 16px 18px;display:flex;align-items:center;gap:12px}
.ct{flex:1;display:flex;flex-direction:column;gap:5px}.ct b{font-size:17px;line-height:1.3}.ct span{font-size:15px;line-height:1.4;color:#6E5A6B}
.inter{width:64px;height:38px;border-radius:999px;position:relative;flex-shrink:0;background:#F1ECE6;border:1.5px solid #9A8C96;box-shadow:inset 3px 3px 6px rgba(50,28,49,.18),inset -2px -2px 5px rgba(255,255,255,.9)}
.inter.on{background:#4C2944;border-color:#2E1129;box-shadow:inset 3px 3px 7px rgba(0,0,0,.45),inset -2px -2px 5px rgba(255,255,255,.12)}
.pouce{position:absolute;top:3px;left:3px;width:29px;height:29px;border-radius:999px;background:radial-gradient(circle at 35% 30%,#FFFFFF,#F3EEE9 60%,#DCD3D7);border:1px solid #9A8C96;box-shadow:0 2px 0 #CFC5C9,0 4px 8px rgba(50,28,49,.25)}
.inter.on .pouce{left:28px}
.effacer{margin:4px 20px 0 20px;min-height:56px;border-radius:999px;display:flex;align-items:center;justify-content:center;font-size:17px;font-weight:700;background:#FFFFFF;color:#321C31;text-decoration:none}
""", f'<div class="entete"><button class="retour releve" type="button" aria-label="Retour">{BACK}</button><h1 class="titre">Réglages</h1></div><p class="section">Historique</p>'
 + carte("Alertes de l'historique","À l'ouverture, Ficolia signale les produits de votre historique qui ont été réévalués ou qui sont maintenant évalués.",True)
 + carte("Copier l'historique dans la sauvegarde","La copie n'est faite que si la sauvegarde du téléphone est chiffrée.",True)
 + '<a class="effacer releve" href="#">Effacer l\'historique</a><p class="section">Statistiques et erreurs</p>'
 + carte("Envoyer un rapport en cas d'erreur","Ficolia reçoit la description technique de l'erreur. Jamais le nom d'un produit.",False)
 + nav('Menu'))

# 3. Verdict (grossesse, niveau 2). Les couleurs de verdict restent exactes ; aucun relief ne les teinte.
PAL=[('#CADCA4','#ECF3DF'),('#E7B93F','#F7E6BC'),('#E27A46','#F5D0BE'),('#B8192C','#E6AEB5')]
import math
def arc(i,actif):
    a0=math.pi*(1-i/4)-0.03; a1=math.pi*(1-(i+1)/4)+0.03; r=34; cx,cy=44,44
    x0,y0=cx+r*math.cos(a0),cy-r*math.sin(a0); x1,y1=cx+r*math.cos(a1),cy-r*math.sin(a1)
    col=PAL[i][0] if actif else PAL[i][1]
    extra=' stroke-linecap="butt"'
    s=f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" stroke="{col}" stroke-width="{16 if actif else 12}" fill="none"{extra}/>'
    if actif: s=f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" stroke="#321C31" stroke-width="19" fill="none"/>'+s
    return s
jauge='<svg width="88" height="52" viewBox="0 0 88 52" role="img" aria-label="Niveau 2 sur 4">'+''.join(arc(i,i==1) for i in range(4))+'</svg>'
verd = page('Verdict', """
.produit{margin:14px 20px 0 20px;border-radius:30px;overflow:hidden}
.photo{margin:10px 10px 0 10px;height:150px;border-radius:24px;display:flex;align-items:center;justify-content:center}
.ident{display:flex;align-items:center;gap:10px;padding:12px 16px 14px 18px}.ident div{flex:1}.ident b{display:block;font-size:17px}.ident span{font-size:15px;color:#6E5A6B}
.verdict{margin:16px 12px 0 12px;border-radius:30px;padding:18px 18px 18px 18px;background:#E7B93F;color:#000000;border:1.5px solid #8A6A12;box-shadow:0 3px 0 #B8901F,0 12px 22px rgba(50,28,49,.14)}
.verdict h2{margin:0;display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:20px;line-height:1.25}
.info{width:48px;height:48px;margin:-10px -8px -10px 0;border-radius:999px;display:flex;align-items:center;justify-content:center;color:#000;border:0;background:transparent;font:inherit}
.verdict p{margin:10px 0 0 0;font-size:17px;line-height:1.45}
.ligne{margin:0 20px;min-height:60px;padding:0 16px 0 20px;border-radius:24px;display:flex;align-items:center;justify-content:space-between;font-size:18px;font-weight:700;color:#321C31;text-decoration:none}
.signaler{margin:14px 20px 0 20px;min-height:48px;display:flex;align-items:center;gap:10px;font-size:16px;color:#6E5A6B;text-decoration:none}
""", f'<div class="entete"><button class="retour releve" type="button" aria-label="Retour">{BACK}</button><h1 class="titre">Grossesse</h1></div>'
 + f'<div class="produit releve"><div class="photo creux">{flacon(90,120)}</div><div class="ident"><div><b>Lait corps nourrissant</b><span>Marque exemple · 250 ml</span></div>{jauge}</div></div>'
 + '<section class="verdict" aria-label="Verdict"><h2>Composition à signal modéré<button class="info" type="button" aria-label="Information sur ce niveau"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="M12 11v6M12 7.5v.01" stroke-linecap="round"/></svg></button></h2><p>Ce produit contient du parfum, dont la composition exacte n\'est pas déclarée. De plus, ce type de produit augmente l\'exposition aux ingrédients.</p></section>'
 + '<p class="section">Composition</p><a class="ligne releve" href="#">Ingrédients et rôle de chacun '+CHEV+'</a>'
 + '<a class="signaler" href="#"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 21V4M5 4h11l-2 4 2 4H5"/></svg>Signaler une erreur</a>'
 + nav('Scanner'))
for nom,html in [('melange-rechercher',rech),('melange-reglages',regl),('melange-verdict',verd)]:
    open(os.path.join(OUT,nom+'.html'),'w',encoding='utf-8').write(html)
print('3 maquettes')
