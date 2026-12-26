# Génère 11 maquettes de l'écran produit (E1-Produit), une par style. Mêmes textes, même disposition.
import sys, os
OUT = sys.argv[1]
CHEV = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'
BACK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>'
IC = {
 'Scanner': '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16M8 8.5v7M11 8.5v7M13.5 8.5v7M16 8.5v7"/>',
 'Rechercher': '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4 4"/>',
 'Historique': '<path d="M4 12a8 8 0 1 0 2.4-5.7M4 4v4h4"/><path d="M12 8v4l3 2"/>',
 'Menu': '<path d="M12 3c1 2 4 4 5.5 7.5A6 6 0 0 1 12 20a6 6 0 0 1-5.5-9.5C8 7 11 5 12 3z"/><path d="M12 11v5M10 13.5l2 1.5 2-1.5"/>',
}
def nav():
    s = '<nav class="onglets" aria-label="Navigation principale">'
    for k, p in IC.items():
        cur = ' aria-current="true" class="actif"' if k == 'Scanner' else ''
        s += f'<a href="#"{cur}><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg><span>{k}</span></a>'
    return s + '</nav>'
BASE_CSS = """
*{box-sizing:border-box} html,body{margin:0}
body{font-family:'Atkinson Hyperlegible Next','Atkinson Hyperlegible',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.ecran{position:relative;width:390px;height:844px;overflow:hidden;display:flex;flex-direction:column;padding:50px 20px 0 20px}
.retour{width:48px;height:48px;border-radius:999px;display:flex;align-items:center;justify-content:center;border:1px solid transparent;flex-shrink:0;font:inherit}
.photo{margin-top:14px;height:270px;border-radius:24px;position:relative;display:flex;align-items:center;justify-content:center;flex-shrink:0;overflow:hidden}
.nom{margin:22px 0 0 0;text-align:center;font-size:28px;line-height:1.15;font-weight:700}
.marque{margin:8px 0 0 0;text-align:center;font-size:17px}
.etiquette{margin:24px 0 8px 0;font-size:15px;font-weight:700}
.lignes{display:flex;flex-direction:column;border-radius:16px;overflow:hidden}
.ligne{min-height:60px;padding:0 18px 0 22px;display:flex;align-items:center;justify-content:space-between;font-size:19px;font-weight:500;text-decoration:none}
.bouton{margin-top:26px;min-height:56px;border-radius:999px;display:flex;align-items:center;justify-content:center;font-size:17px;font-weight:700;text-decoration:none}
.onglets{position:absolute;left:16px;right:16px;bottom:26px;padding:8px;border-radius:30px;display:grid;grid-template-columns:repeat(4,1fr);gap:4px}
.onglets a{min-height:56px;border-radius:22px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:12px;text-decoration:none}
"""
def page(titre, fonts, css, photo, extra_top='', nom_html='Lait corps nourrissant'):
    lien = f'<link href="https://fonts.googleapis.com/css2?{fonts}&display=block" rel="stylesheet">' if fonts else ''
    return f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Écran produit — {titre}</title>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;500;700&display=block" rel="stylesheet">{lien}
<style>{BASE_CSS}{css}</style></head><body><div class="ecran">{extra_top}
<button class="retour" type="button" aria-label="Retour">{BACK}</button>
<div class="photo" role="img" aria-label="Photo du produit">{photo}</div>
<h1 class="nom">{nom_html}</h1><p class="marque">Marque exemple · 250 ml</p>
<p class="etiquette">Voir le verdict</p>
<div class="lignes"><a class="ligne" href="#">Grossesse {CHEV}</a><a class="ligne" href="#">Allaitement {CHEV}</a></div>
<a class="bouton" href="#">Ce n'est pas ce produit</a>
{nav()}</div></body></html>'''

# Flacon-pompe générique (coordonnées 200 × 240)
def flacon(corps, bouchon, etiquette, trait='none', tw=0, defs='', extra='', filtre=''):
    f = f' filter="url(#{filtre})"' if filtre else ''
    return f'''<svg width="200" height="240" viewBox="0 0 200 240" aria-hidden="true"><defs>{defs}</defs><g{f}>
<rect x="92" y="18" width="62" height="11" rx="5" fill="{bouchon}" stroke="{trait}" stroke-width="{tw}"/>
<rect x="90" y="20" width="16" height="30" rx="3" fill="{bouchon}" stroke="{trait}" stroke-width="{tw}"/>
<rect x="76" y="46" width="44" height="22" rx="8" fill="{bouchon}" stroke="{trait}" stroke-width="{tw}"/>
<rect x="52" y="64" width="92" height="160" rx="26" fill="{corps}" stroke="{trait}" stroke-width="{tw}"/>
<rect x="66" y="112" width="64" height="64" rx="10" fill="{etiquette}" stroke="{trait}" stroke-width="{tw*0.6}"/>
<rect x="76" y="128" width="44" height="6" rx="3" fill="{trait if tw else 'rgba(0,0,0,0.25)'}"/><rect x="76" y="142" width="30" height="4" rx="2" fill="{trait if tw else 'rgba(0,0,0,0.18)'}" opacity="0.7"/>
{extra}</g></svg>'''

S = {}
# 1. 3D hyperréaliste
S['01-3d-hyperrealiste'] = ('3D hyperréaliste', '', """
body{background:#1C1A1E}.ecran{background:radial-gradient(120% 70% at 50% 18%,#3A3438 0%,#1C1A1E 70%);color:#F4EEF0}
.retour{background:linear-gradient(160deg,#4A4448,#2A2629);color:#F4EEF0;box-shadow:inset 0 1px 0 rgba(255,255,255,.18),0 6px 14px rgba(0,0,0,.5)}
.photo{background:radial-gradient(90% 80% at 50% 30%,#5B5458 0%,#2B272A 75%);box-shadow:inset 0 1px 0 rgba(255,255,255,.12),0 20px 40px rgba(0,0,0,.55)}
.marque{color:#C9BFC4}.etiquette{color:#C9BFC4}
.lignes{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);backdrop-filter:blur(6px);box-shadow:0 14px 30px rgba(0,0,0,.45)}
.ligne{color:#F4EEF0}.ligne+.ligne{border-top:1px solid rgba(255,255,255,.12)}
.bouton{color:#F4EEF0;border:1.5px solid rgba(244,238,240,.55)}
.onglets{background:rgba(40,36,39,.85);border:1px solid rgba(255,255,255,.12);box-shadow:0 12px 30px rgba(0,0,0,.6)}
.onglets a{color:#C9BFC4}.onglets a.actif{background:linear-gradient(160deg,#6A4A63,#4C2944);color:#FFF7F0;box-shadow:inset 0 1px 0 rgba(255,255,255,.25)}
""", flacon('url(#c1)', 'url(#b1)', 'url(#e1)', defs='''
<linearGradient id="c1" x1="0" x2="1"><stop offset="0" stop-color="#BDB6B9"/><stop offset=".22" stop-color="#FBF8F9"/><stop offset=".45" stop-color="#E9E3E6"/><stop offset=".8" stop-color="#9C9497"/><stop offset="1" stop-color="#6F686B"/></linearGradient>
<linearGradient id="b1" x1="0" x2="1"><stop offset="0" stop-color="#2A2628"/><stop offset=".3" stop-color="#8C8487"/><stop offset=".55" stop-color="#3E393C"/><stop offset="1" stop-color="#151314"/></linearGradient>
<linearGradient id="e1" x1="0" x2="1"><stop offset="0" stop-color="#D8CFD3"/><stop offset=".4" stop-color="#F6F1F3"/><stop offset="1" stop-color="#B7AEB2"/></linearGradient>
<radialGradient id="o1" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="rgba(0,0,0,.55)"/><stop offset="1" stop-color="rgba(0,0,0,0)"/></radialGradient>''',
 extra='<ellipse cx="98" cy="230" rx="62" ry="8" fill="url(#o1)"/><rect x="60" y="74" width="10" height="140" rx="5" fill="rgba(255,255,255,.75)"/>'))
# 2. Rétro
S['02-retro'] = ('Rétro', 'family=Anton', """
body{background:#EFE6D2}.ecran{background:#EFE6D2;color:#2B2422;background-image:radial-gradient(rgba(60,40,30,.10) 1px,transparent 1.2px);background-size:5px 5px}
.retour{background:#EFE6D2;border:2px solid #2B2422;border-radius:6px;color:#2B2422}
.photo{height:220px;background:#D9C9A8;border:3px solid #2B2422;border-radius:4px;box-shadow:6px 6px 0 #2B2422}
.nom{font-family:Anton,Impact,sans-serif;font-weight:400;font-size:34px;letter-spacing:.01em;text-transform:uppercase;line-height:1;color:#2B2422;margin-top:18px}
.marque{font-weight:700;letter-spacing:.12em;text-transform:uppercase;font-size:14px;color:#5A4A40}
.etiquette{letter-spacing:.14em;text-transform:uppercase;font-size:13px;color:#5A4A40}
.lignes{border:2.5px solid #2B2422;border-radius:4px;background:#F6EFDF}
.ligne{color:#2B2422;font-weight:700}.ligne+.ligne{border-top:2px dashed #2B2422}
.bouton{border-radius:4px;background:#2B2422;color:#EFE6D2;letter-spacing:.06em;text-transform:uppercase;box-shadow:4px 4px 0 #9A6B4B}
.onglets{background:#2B2422;border-radius:6px}.onglets a{color:#D9C9A8}.onglets a.actif{background:#C9734A;color:#2B2422;border-radius:4px}
""", '<svg width="330" height="220" viewBox="0 25 330 220" aria-hidden="true"><defs><pattern id="ht" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.4" fill="#2B2422" opacity=".35"/></pattern></defs><rect width="330" height="270" fill="#E5D3AE"/><circle cx="250" cy="70" r="60" fill="#C9734A"/><rect y="170" width="330" height="100" fill="#9A6B4B"/><rect width="330" height="270" fill="url(#ht)"/><g transform="translate(65,20)">'+flacon('#F3EBDA','#2B2422','#C9734A',trait='#2B2422',tw=3)[len('<svg width="200" height="240" viewBox="0 0 200 240" aria-hidden="true">'):-6]+'</g><text x="14" y="258" font-family="Anton" font-size="16" fill="#F3EBDA" letter-spacing="2">N° 250 ML</text></svg>')
# 3. Lettres en 3D (gomme)
S['03-lettres-3d-gomme'] = ('Lettres en 3D, gomme', 'family=Bagel+Fat+One', """
body{background:#F7F1F4}.ecran{background:#F7F1F4;color:#321C31}
.retour{background:#FFFFFF;border-color:#E7DCE2;color:#4C2944}
.photo{height:210px;background:linear-gradient(180deg,#FFFFFF,#F1E6EC);border:1px solid #E7DCE2}
.nom{font-family:'Bagel Fat One',system-ui,sans-serif;font-weight:400;font-size:42px;line-height:.98;color:#E86AA6;margin-bottom:8px;
 text-shadow:0 2px 0 #D2558F,0 4px 0 #BD4580,0 6px 0 #A83A72,0 10px 16px rgba(120,30,80,.35),inset 0 0 0 #fff;-webkit-text-stroke:0}
.nom span{background:linear-gradient(180deg,#FFD3E8 0%,#F27DB5 38%,#D9468E 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 6px 0 #A83A72) drop-shadow(0 12px 14px rgba(120,30,80,.35))}
.marque{color:#6E5A6B}.etiquette{color:#6E5A6B}
.lignes{background:#FFFFFF;border:1px solid #E7DCE2}.ligne{color:#321C31}.ligne+.ligne{border-top:1px solid #EFE6EB}
.bouton{border:1.5px solid #6E5A6B;color:#321C31}
.onglets{background:#FFFFFF;border:1px solid #E7DCE2;box-shadow:0 8px 24px rgba(50,28,49,.10)}.onglets a{color:#6E5A6B}.onglets a.actif{background:#4C2944;color:#FFF7F0}
""", flacon('#FFFFFF','#B9A9B3','#F6E7EF',trait='#CDBFC7',tw=2), '<span>Lait corps nourrissant</span>')
# 4. Vector art
S['04-vector-art'] = ('Vector art', '', """
body{background:#F4E6CF}.ecran{background:#F4E6CF;color:#2E2430}
.retour{background:#2E8C8A;color:#FFFFFF}
.photo{background:#F0C77E;border-radius:28px}
.marque{color:#5B4A52}.etiquette{color:#5B4A52}
.lignes{background:#FFF6E6;border-radius:18px;box-shadow:0 4px 0 #D9B98E}
.ligne{color:#2E2430;font-weight:700}.ligne+.ligne{border-top:2px solid #F0DDBF}
.bouton{background:#2E2430;color:#FFF6E6}
.onglets{background:#2E2430}.onglets a{color:#F0DDBF}.onglets a.actif{background:#2E8C8A;color:#FFFFFF}
""", '<svg width="350" height="270" viewBox="0 0 350 270" aria-hidden="true"><rect width="350" height="270" fill="#F0C77E"/><path d="M0 190 Q90 150 175 185 T350 175 V270 H0Z" fill="#2E8C8A"/><path d="M0 215 Q100 190 190 215 T350 205 V270 H0Z" fill="#1F6B6A"/><circle cx="270" cy="70" r="38" fill="#E9893F"/><path d="M175 210 L330 250 L175 250Z" fill="rgba(0,0,0,.12)"/><g transform="translate(75,10)"><rect x="92" y="18" width="62" height="11" rx="2" fill="#2E2430"/><rect x="90" y="20" width="16" height="30" fill="#2E2430"/><rect x="76" y="46" width="44" height="22" rx="4" fill="#2E2430"/><rect x="52" y="64" width="92" height="160" rx="18" fill="#FFF6E6"/><rect x="98" y="64" width="46" height="160" rx="0" fill="#F0DDBF" clip-path="inset(0 0 0 0 round 0 18px 18px 0)"/><rect x="66" y="112" width="64" height="64" rx="6" fill="#C8553D"/><rect x="76" y="130" width="44" height="6" fill="#FFF6E6"/><rect x="76" y="144" width="28" height="4" fill="#FFF6E6" opacity=".7"/></g></svg>')
# 5. Imparfait, dessiné à la main
S['05-imparfait-main'] = ('Imparfait, dessiné à la main', 'family=Gaegu:wght@700', """
body{background:#FFFDF7}.ecran{background:#FFFDF7;color:#2A2230}
.retour{border:2.5px solid #2A2230;border-radius:52% 48% 55% 45%/48% 55% 45% 52%;color:#2A2230;background:#FFFDF7}
.photo{background:#FFFDF7;border:2.5px solid #2A2230;border-radius:30px 18px 26px 22px/20px 28px 18px 30px}
.nom{font-family:Gaegu,'Comic Sans MS',cursive;font-size:38px;line-height:1;color:#2A2230;transform:rotate(-1.2deg)}
.marque{color:#5E5262}.etiquette{color:#5E5262}
.lignes{border:2.5px solid #2A2230;border-radius:18px 24px 16px 22px/22px 16px 24px 18px;background:#FFFDF7;overflow:visible}
.ligne{color:#2A2230;font-weight:700}.ligne+.ligne{border-top:2.5px solid #2A2230}
.bouton{border:2.5px solid #2A2230;border-radius:40px 30px 36px 28px/26px 34px 28px 36px;color:#2A2230;background:#FFE3D6}
.onglets{background:#FFFDF7;border:2.5px solid #2A2230;border-radius:26px 32px 24px 30px/30px 24px 32px 26px}.onglets a{color:#5E5262}.onglets a.actif{background:#2A2230;color:#FFFDF7;border-radius:20px 14px 22px 16px}
""", '<svg width="340" height="270" viewBox="0 0 340 270" aria-hidden="true"><defs><filter id="tr"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter></defs><g filter="url(#tr)"><path d="M30 60 Q60 30 95 55" stroke="#F2A541" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/><circle cx="285" cy="62" r="26" fill="#FFD35C" stroke="#2A2230" stroke-width="3"/><path d="M40 225 Q170 205 305 228" stroke="#7CC4A8" stroke-width="14" fill="none" stroke-linecap="round" opacity=".6"/><g transform="translate(70,15)">'+flacon('#FFFFFF','#2A2230','#FF8F6B',trait='#2A2230',tw=3)[len('<svg width="200" height="240" viewBox="0 0 200 240" aria-hidden="true">'):-6]+'</g><path d="M220 120 l14 -6 M226 138 l16 2 M222 156 l12 8" stroke="#2A2230" stroke-width="3" stroke-linecap="round"/></g></svg>')
# 6. Skeuomorphisme
S['06-skeuomorphisme'] = ('Skeuomorphisme', '', """
body{background:#D8D4CF}.ecran{background:linear-gradient(180deg,#E9E6E2,#CFCAC4);color:#2A2628}
.retour{background:radial-gradient(circle at 35% 30%,#FFFFFF,#C9C5C0 60%,#9E9993);border:1px solid #8C8781;color:#3A3538;box-shadow:0 3px 6px rgba(0,0,0,.35),inset 0 -2px 3px rgba(0,0,0,.2)}
.photo{background:linear-gradient(180deg,#5B4A3C,#3B2F26);border:6px solid #7A6553;border-radius:14px;box-shadow:inset 0 10px 24px rgba(0,0,0,.6),0 4px 10px rgba(0,0,0,.35)}
.marque{color:#4E484B}.etiquette{color:#4E484B;text-shadow:0 1px 0 rgba(255,255,255,.7)}
.nom{color:#2A2628;text-shadow:0 1px 0 rgba(255,255,255,.8)}
.lignes{gap:10px;overflow:visible;border-radius:0}
.ligne{border-radius:14px;background:linear-gradient(180deg,#FFFFFF,#E2DED9 55%,#D2CDC7);border:1px solid #A9A49E;color:#2A2628;box-shadow:0 3px 0 #A39E98,0 6px 10px rgba(0,0,0,.25),inset 0 1px 0 #fff}
.bouton{background:linear-gradient(180deg,#6A4A63,#4C2944);color:#FFF7F0;border:1px solid #33182E;box-shadow:0 3px 0 #2A1226,0 6px 12px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.3);text-shadow:0 -1px 0 rgba(0,0,0,.4)}
.onglets{background:linear-gradient(180deg,#3A3638,#1F1C1E);border:1px solid #111;box-shadow:inset 0 1px 0 rgba(255,255,255,.15),0 8px 18px rgba(0,0,0,.45)}
.onglets a{color:#C9C3C6;background:linear-gradient(180deg,#4A4547,#2E2A2C);box-shadow:inset 0 1px 0 rgba(255,255,255,.12),0 2px 0 #111}
.onglets a.actif{background:linear-gradient(180deg,#7A5470,#4C2944);color:#FFF7F0;box-shadow:inset 0 2px 4px rgba(0,0,0,.4)}
""", '<svg width="330" height="250" viewBox="0 0 330 250" aria-hidden="true"><defs><linearGradient id="sh" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#8A7158"/><stop offset="1" stop-color="#5E4C3B"/></linearGradient><linearGradient id="c6" x1="0" x2="1"><stop offset="0" stop-color="#D9D3CC"/><stop offset=".25" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#E6E0DA"/><stop offset="1" stop-color="#B5ADA5"/></linearGradient><linearGradient id="b6" x1="0" x2="1"><stop offset="0" stop-color="#8E8E8E"/><stop offset=".35" stop-color="#F2F2F2"/><stop offset=".6" stop-color="#A8A8A8"/><stop offset="1" stop-color="#6E6E6E"/></linearGradient></defs><rect x="0" y="212" width="330" height="38" fill="url(#sh)"/><rect x="0" y="212" width="330" height="4" fill="rgba(255,255,255,.25)"/><g transform="translate(65,-8)">'+flacon('url(#c6)','url(#b6)','#F4E9D8',trait='rgba(0,0,0,.25)',tw=1)[len('<svg width="200" height="240" viewBox="0 0 200 240" aria-hidden="true">'):-6]+'</g><ellipse cx="163" cy="216" rx="58" ry="6" fill="rgba(0,0,0,.4)"/></svg>')
# 7. Neumorphisme
S['07-neumorphisme'] = ('Neumorphisme', '', """
body{background:#E6E9EF}.ecran{background:#E6E9EF;color:#2E2A36}
.retour{background:#E6E9EF;color:#2E2A36;box-shadow:6px 6px 12px #C5C9D1,-6px -6px 12px #FFFFFF}
.photo{background:#E6E9EF;box-shadow:inset 8px 8px 16px #C8CCD4,inset -8px -8px 16px #FFFFFF}
.marque{color:#5C5868}.etiquette{color:#5C5868}
.lignes{gap:14px;overflow:visible}
.ligne{border-radius:18px;background:#E6E9EF;color:#2E2A36;box-shadow:7px 7px 14px #C5C9D1,-7px -7px 14px #FFFFFF}
.bouton{background:#E6E9EF;color:#2E2A36;box-shadow:7px 7px 14px #C5C9D1,-7px -7px 14px #FFFFFF}
.onglets{background:#E6E9EF;box-shadow:8px 8px 18px #C5C9D1,-8px -8px 18px #FFFFFF}.onglets a{color:#5C5868}.onglets a.actif{color:#4C2944;box-shadow:inset 5px 5px 10px #C5C9D1,inset -5px -5px 10px #FFFFFF}
""", '<svg width="200" height="240" viewBox="0 0 200 240" aria-hidden="true"><defs><filter id="nm" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="7" dy="7" stdDeviation="6" flood-color="#C2C6CE"/><feDropShadow dx="-7" dy="-7" stdDeviation="6" flood-color="#FFFFFF"/></filter></defs>'+flacon('#E6E9EF','#E6E9EF','#E6E9EF',filtre='nm')[len('<svg width="200" height="240" viewBox="0 0 200 240" aria-hidden="true"><defs></defs>'):])
# 8. Lettres dessinées
S['08-lettres-dessinees'] = ('Lettres dessinées', 'family=Lobster', """
body{background:#FBF4EE}.ecran{background:#FBF4EE;color:#321C31}
.retour{background:#FFFFFF;border-color:#EAD9CF;color:#4C2944}
.photo{height:220px;background:#F6E6DC;border:1px solid #EAD9CF}
.nom{font-family:Lobster,cursive;font-weight:400;font-size:46px;line-height:1.02;color:#F6B8A6;-webkit-text-stroke:2.5px #4C2944;paint-order:stroke fill;text-shadow:4px 4px 0 #4C2944;transform:rotate(-3deg);margin-top:18px}
.marque{color:#6E5A6B;margin-top:12px}.etiquette{color:#6E5A6B}
.lignes{background:#FFFFFF;border:1px solid #EAD9CF}.ligne{color:#321C31}.ligne+.ligne{border-top:1px solid #F2E6DE}
.bouton{border:1.5px solid #6E5A6B;color:#321C31}
.onglets{background:#FFFFFF;border:1px solid #EAD9CF;box-shadow:0 8px 24px rgba(50,28,49,.10)}.onglets a{color:#6E5A6B}.onglets a.actif{background:#4C2944;color:#FFF7F0}
""", flacon('#FFFFFF','#9F8C97','#F6D9CF',trait='#4C2944',tw=2.5))
# 9. Claymorphisme
S['09-claymorphisme'] = ('Claymorphisme', '', """
body{background:#F3E7E4}.ecran{background:#F3E7E4;color:#3A2A36}
.retour{background:#FCEFEA;color:#3A2A36;border-radius:18px;box-shadow:0 8px 16px rgba(160,110,110,.25),inset 0 -6px 10px rgba(200,150,150,.25),inset 0 6px 10px rgba(255,255,255,.9)}
.photo{background:#DCE8DE;border-radius:34px;box-shadow:0 14px 28px rgba(120,140,120,.25),inset 0 -12px 20px rgba(120,150,125,.25),inset 0 12px 20px rgba(255,255,255,.8)}
.marque{color:#62525E}.etiquette{color:#62525E}
.lignes{gap:12px;overflow:visible}
.ligne{border-radius:26px;background:#FCEFEA;color:#3A2A36;font-weight:700;box-shadow:0 10px 18px rgba(170,120,120,.22),inset 0 -8px 12px rgba(210,160,160,.25),inset 0 8px 12px rgba(255,255,255,.95)}
.bouton{background:#D9CCE8;color:#3A2A36;box-shadow:0 10px 18px rgba(130,110,160,.25),inset 0 -8px 12px rgba(150,130,180,.3),inset 0 8px 12px rgba(255,255,255,.85)}
.onglets{background:#FCEFEA;border-radius:32px;box-shadow:0 12px 24px rgba(170,120,120,.25),inset 0 -8px 14px rgba(210,160,160,.25),inset 0 8px 14px rgba(255,255,255,.95)}.onglets a{color:#62525E}.onglets a.actif{background:#4C2944;color:#FFF7F0;border-radius:22px;box-shadow:inset 0 -5px 8px rgba(0,0,0,.25),inset 0 5px 8px rgba(255,255,255,.25)}
""", '<svg width="200" height="240" viewBox="0 0 200 240" aria-hidden="true"><defs><radialGradient id="c9" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#FBEFEA"/><stop offset="1" stop-color="#E8C9C1"/></radialGradient><radialGradient id="b9" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#E9DDF2"/><stop offset="1" stop-color="#B8A3CC"/></radialGradient><radialGradient id="e9" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#F8D6C8"/><stop offset="1" stop-color="#E6A995"/></radialGradient></defs><ellipse cx="98" cy="228" rx="58" ry="9" fill="rgba(120,140,120,.3)"/><rect x="92" y="16" width="62" height="14" rx="7" fill="url(#b9)"/><rect x="88" y="20" width="20" height="32" rx="8" fill="url(#b9)"/><rect x="72" y="44" width="52" height="26" rx="13" fill="url(#b9)"/><rect x="48" y="62" width="100" height="164" rx="40" fill="url(#c9)"/><rect x="64" y="110" width="68" height="66" rx="22" fill="url(#e9)"/></svg>')
# 10. Réalisme doux
S['10-realisme-doux'] = ('Réalisme doux', '', """
body{background:#F5F2EE}.ecran{background:linear-gradient(180deg,#F7F4F0,#EFE9E3);color:#2F2530}
.retour{background:rgba(255,255,255,.85);color:#4C2944;box-shadow:0 6px 16px rgba(80,60,70,.15)}
.photo{background:linear-gradient(180deg,#BFD8EE 0%,#E7EEF4 70%,#F3E9E1 100%);border-radius:28px;box-shadow:0 18px 34px rgba(90,80,110,.18)}
.marque{color:#5F5260}.etiquette{color:#5F5260}
.lignes{background:rgba(255,255,255,.8);backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.9);box-shadow:0 12px 28px rgba(90,70,90,.12)}
.ligne{color:#2F2530}.ligne+.ligne{border-top:1px solid rgba(80,60,70,.10)}
.bouton{background:#FFFFFF;color:#2F2530;box-shadow:0 10px 22px rgba(90,70,90,.14)}
.onglets{background:rgba(255,255,255,.85);backdrop-filter:blur(12px);box-shadow:0 12px 30px rgba(90,70,90,.16)}.onglets a{color:#5F5260}.onglets a.actif{background:#4C2944;color:#FFF7F0}
""", '<svg width="350" height="270" viewBox="0 0 350 270" aria-hidden="true"><defs><radialGradient id="cl" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E4EBF2"/></radialGradient><linearGradient id="c10" x1="0" x2="1"><stop offset="0" stop-color="#E9E1E6"/><stop offset=".3" stop-color="#FFFFFF"/><stop offset=".75" stop-color="#F2EBEF"/><stop offset="1" stop-color="#CFC4CB"/></linearGradient><linearGradient id="b10" x1="0" x2="1"><stop offset="0" stop-color="#B9A8B5"/><stop offset=".4" stop-color="#EDE4EA"/><stop offset="1" stop-color="#9C8A98"/></linearGradient><filter id="fl"><feGaussianBlur stdDeviation="6"/></filter></defs><g fill="url(#cl)"><ellipse cx="60" cy="210" rx="70" ry="30"/><ellipse cx="120" cy="225" rx="70" ry="26"/><ellipse cx="290" cy="215" rx="80" ry="32"/><ellipse cx="230" cy="232" rx="70" ry="24"/></g><ellipse cx="175" cy="238" rx="54" ry="8" fill="rgba(90,80,110,.25)" filter="url(#fl)"/><g transform="translate(77,-2) rotate(-6 100 120)">'+flacon('url(#c10)','url(#b10)','#F4E6EC',trait='rgba(0,0,0,.08)',tw=1)[len('<svg width="200" height="240" viewBox="0 0 200 240" aria-hidden="true">'):-6]+'<rect x="62" y="76" width="9" height="130" rx="4.5" fill="rgba(255,255,255,.9)"/></g><ellipse cx="300" cy="60" rx="34" ry="14" fill="#FFFFFF" opacity=".9"/><ellipse cx="320" cy="52" rx="22" ry="12" fill="#FFFFFF" opacity=".9"/></svg>')
# 11. Organique
S['11-organique'] = ('Organique', 'family=Fraunces:opsz,wght@9..144,600', """
body{background:#F3EEE2}.ecran{background:#F3EEE2;color:#24311F}
.retour{background:#E8E1CF;color:#24311F;border-radius:46% 54% 50% 50%/55% 45% 55% 45%}
.photo{background:#DCE3C8;border-radius:120px 120px 28px 28px}
.nom{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:32px;color:#24311F;letter-spacing:-.01em}
.marque{color:#4F5B48}.etiquette{color:#4F5B48}
.lignes{background:#FBF8F0;border:1px solid #D9D2BE;border-radius:22px}.ligne{color:#24311F}.ligne+.ligne{border-top:1px solid #E6E0CE}
.bouton{background:#3E5A34;color:#F3EEE2}
.onglets{background:#FBF8F0;border:1px solid #D9D2BE;border-radius:34px}.onglets a{color:#4F5B48}.onglets a.actif{background:#3E5A34;color:#F3EEE2}
""", '<svg width="350" height="270" viewBox="0 0 350 270" aria-hidden="true"><g fill="#7E9A5C" opacity=".85"><path d="M30 270 C40 200 70 150 120 120 C90 170 80 220 82 270Z"/><path d="M320 270 C318 210 290 160 240 130 C270 180 278 225 272 270Z"/></g><g fill="none" stroke="#3E5A34" stroke-width="2.5" stroke-linecap="round"><path d="M60 270 C70 210 95 170 125 140"/><path d="M290 270 C285 215 265 175 240 150"/></g><g fill="#A9BE80"><ellipse cx="88" cy="175" rx="16" ry="7" transform="rotate(-40 88 175)"/><ellipse cx="72" cy="215" rx="16" ry="7" transform="rotate(-60 72 215)"/><ellipse cx="270" cy="190" rx="16" ry="7" transform="rotate(40 270 190)"/><ellipse cx="282" cy="228" rx="16" ry="7" transform="rotate(60 282 228)"/></g><g transform="translate(75,18)">'+flacon('#FBF8F0','#6B5B45','#E8D9BA',trait='#3E5A34',tw=2)[len('<svg width="200" height="240" viewBox="0 0 200 240" aria-hidden="true">'):-6]+'</g></svg>')

for nom, (titre, fonts, css, photo, *rest) in S.items():
    nom_html = rest[0] if rest else 'Lait corps nourrissant'
    open(os.path.join(OUT, nom + '.html'), 'w', encoding='utf-8').write(page(titre, fonts, css, photo, nom_html=nom_html))
print(len(S), 'maquettes')
