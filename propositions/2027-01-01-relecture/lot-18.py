#!/usr/bin/env python3
"""Lot 18, remarque 54 : la bulle du « i » cachait le « i » ; elle passe dessous et sa pointe le vise.

Le « i » garde ses couleurs pendant que le reste est en gris. Sa place est mesurée, quel que soit le niveau. Texte inchangé.

Usage : python3 -I lot-18.py <dossier project> [--ecrire]
Essai par défaut. Refuse tout si la planche ne correspond pas. 1 planche : E1-Aide-Info.
"""
import sys
from pathlib import Path

f = Path(sys.argv[1]) / 'E1-Aide-Info.dc.html'
t = f.read_text(encoding='utf-8')
refus = []


def r(a, b, n=1):
    global t
    if t.count(a) != n:
        refus.append(f'{t.count(a)} fois au lieu de {n} : {a[:80]}')
    t = t.replace(a, b)


r('left: {{bulle.left}}px; bottom: calc({{bulle.bottom}}px + var(--vt-h, 844px) - 844px + clamp(0px, 844px - var(--vt-h, 844px), 45px)); width: 260px',
  'right: {{bulle.right}}px; top: {{bulle.top}}; width: 260px')
r('left: {{bulle.pointe}}px; bottom: -8px; width: 14px; height: 14px; box-sizing: border-box; background: #FFFFFF; border-right: 1px solid #E7E1DA; border-bottom: 1px solid #E7E1DA',
  'right: {{bulle.pointe}}px; top: -8px; width: 14px; height: 14px; box-sizing: border-box; background: #FFFFFF; border-left: 1px solid #E7E1DA; border-top: 1px solid #E7E1DA')
r('<div style="display: flex; align-items: center; justify-content: space-between; gap: 8px">\n<sc-if value="{{aideStatut}}"',
  '<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px">\n<sc-if value="{{aideStatut}}"')
# Le « i » en couleur : une copie décorative, posée sur le vrai « i », hors du gris. Elle laisse passer le toucher.
VB = 'viewBox' if ' viewBox="0 0 24 24"' in t else 'sc-camel-view-box'
r('<sc-if value="{{aideInfo}}" hint-placeholder-val="{{ true }}">\n',
  '<sc-if value="{{aideInfo}}" hint-placeholder-val="{{ true }}">\n'
  '<span aria-hidden="true" style="position: absolute; z-index: 4; left: {{iX}}px; top: {{iY}}; width: 36px; height: 36px; margin: -18px 0 0 -18px; border-radius: 999px; '
  'background: {{bg}}; box-shadow: 0 0 0 3px #FFFFFF; display: flex; align-items: center; justify-content: center; pointer-events: none">'
  f'<svg width="22" height="22" {VB}="0 0 24 24" fill="none" stroke="{{{{fg}}}}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
  '<circle cx="12" cy="12" r="10"></circle><path d="M12 16v-4"></path><path d="M12 8h.01"></path></svg></span>\n')
r('    v.bulle = echelle ? { left: 110, bottom: 555, pointe: 206 } : { left: 118, bottom: 482, pointe: 229 };\n', """    // La bulle passe sous le « i » et le vise ; le « i » garde ses couleurs (porteuse, 01/01). Sa place dépend du niveau, de la
    // taille du texte et du téléphone : elle est mesurée sur l'écran. En attendant la mesure, la place du niveau 2.
    var pos = st.iPos || { x: 354, y: 363 }, haut = st.iPos ? '0px' : 'clamp(0px, 844px - var(--vt-h, 844px), 45px)';
    v.iX = pos.x; v.iY = 'calc(' + pos.y + 'px - ' + haut + ')';
    v.bulle = { right: 12, top: 'calc(' + (pos.y + 32) + 'px - ' + haut + ')', pointe: Math.max(12, 390 - 12 - 1 - pos.x - 7) };
    if (v.aideInfo) setTimeout(function () { try {
      var note = document.querySelector('[role="note"][aria-label="Conseil"]'); if (!note) return;
      var cadre = note.offsetParent, c = cadre.getBoundingClientRect(), k = c.width / cadre.offsetWidth || 1;
      var b = [].slice.call(document.querySelectorAll('.e1-fond button[aria-label="Information sur ce niveau"]')).filter(function (x) { return x.offsetWidth; })[0]; if (!b) return;
      var q = b.getBoundingClientRect(), p = { x: Math.round((q.left + q.width / 2 - c.left) / k), y: Math.round((q.top + q.height / 2 - c.top) / k) }, a = (self.state || {}).iPos;
      if (!a || a.x !== p.x || a.y !== p.y) self.setState({ iPos: p });
    } catch (e) {} }, 60);
""")
print(f'1 planche, {len(refus)} refus')
for x in refus:
    print('  refus :', x)
if refus:
    sys.exit(1)
if '--ecrire' in sys.argv:
    f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
