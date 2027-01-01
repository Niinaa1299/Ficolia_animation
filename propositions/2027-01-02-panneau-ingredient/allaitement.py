#!/usr/bin/env python3
"""Appliqué le 02/01/2027 (heure de Paris). Le panneau du lot 24 (relecture, remarque 49), sur une autre liste d'ingrédients de l'allaitement.

Le nom, le nom courant en petit gris, l'étiquette ; la fonction en une phrase, sans titre ; puis « Pourquoi est-il signalé ? »
(seulement s'il l'est), une ligne par voie, la voie signalée d'abord, sans cadre ; la source, à un geste.
Aucun état de voie n'est perdu (D-278, G7) : s'ils sont tous identiques, ils sont dits une seule fois.

Usage : python3 -I allaitement.py <dossier project> --ecrire <planche, sans .dc.html>
Essai par défaut. Refuse tout si la planche ne correspond pas. 1 planche. Titre : PROPOSITION.
"""
import re
import sys
from pathlib import Path

f = Path(sys.argv[1]) / (sys.argv[3] + '.dc.html')
t = f.read_text(encoding='utf-8')
refus = []
CLIC = 'sc-camel-on-click' if 'sc-camel-on-click="{{closePanel}}"' in t else 'onClick'
VUE = 'viewBox' if ' viewBox="0 0 24 24"' in t else 'sc-camel-view-box'


def sub(motif, neuf, quoi):
    global t
    t, c = re.subn(motif, lambda m: neuf(m) if callable(neuf) else neuf, t, flags=re.S)
    if c != 1:
        refus.append(f'{quoi} : {c} fois')


sub(r'(<h2 [^>]*>\{\{sel\.inci\}\}</h2>\n)', lambda m: m[1] + '<sc-if value="{{sel.courantVu}}" hint-placeholder-val="{{ true }}">\n<p style="margin: -4px 0 0 0; font-size: 14px; line-height: 1.35; color: #6E5A6B">{{sel.courant}}</p>\n</sc-if>\n', 'nom courant')
corps = '''<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty; color: {{sel.fnColor}}">{{sel.fonctions}}</p>
<div style="padding-top: 14px; border-top: 1px solid #E7E1DA; display: flex; flex-direction: column; gap: 12px">
<sc-if value="{{sel.signale}}" hint-placeholder-val="{{ true }}">
<h3 style="margin: 0; font-size: 18px; font-weight: 700; line-height: 1.3">Pourquoi est-il signalé ?</h3>
</sc-if>
<sc-for list="{{ sel.routes }}" as="r" hint-placeholder-count="1">
<div style="display: flex; flex-direction: column; gap: 2px">
<sc-if value="{{ r.nom }}" hint-placeholder-val="{{ true }}">
<span style="font-size: 15px; line-height: 1.35; color: #6E5A6B">{{ r.nom }}</span>
</sc-if>
<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty; color: {{ r.color }}">{{ r.texte }}</p>
</div>
</sc-for>
<sc-if value="{{sel.showRince}}" hint-placeholder-val="{{ false }}">
<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">L'incidence de cet ingrédient sur le verdict reste limitée, car ce produit se rince.</p>
</sc-if>
</div>
<div style="border-top: 1px solid #E7E1DA; display: flex; flex-direction: column">
<button type="button" CLIC="{{basculerSource}}" aria-expanded="{{sourceOuverte}}" style="min-height: 48px; width: 100%; padding: 0; border: 0; background: transparent; color: #321C31; font-family: inherit; font-size: 16px; font-weight: 700; line-height: 1.35; text-align: left; display: flex; align-items: center; justify-content: space-between; gap: 12px; cursor: pointer"><span>Source</span><svg width="20" height="20" VUE="0 0 24 24" fill="none" stroke="#6E5A6B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink: 0; margin-right: 12px; transform: {{sourceSens}}"><path d="M5 9l7 7 7-7"></path></svg></button>
<sc-if value="{{sourceOuverte}}" hint-placeholder-val="{{ false }}">
<p style="margin: 0 0 6px 0; font-size: 17px; line-height: 1.45; text-wrap: pretty; color: #6E5A6B">[Source : nature, référence et date de publication, voie par voie]</p>
</sc-if>
</div>
'''.replace('CLIC', CLIC).replace('VUE', VUE)
sub(r'<div style="display: flex; flex-direction: column; gap: 4px">\n<h3 [^>]*>Fonction cosmétique</h3>.*?<h3 [^>]*>Source de l\'évaluation</h3>\n<p [^\n]*</p>\n</div>\n', corps, 'corps du panneau')
sub(r"(aria-label=\"Fermer\" style=\"flex-shrink: 0; )width: 44px; height: 44px(;[^\n]*>\n[^\n]*\n</button>\n</div>\n<p style=\"margin: 0; font-size: 17px; line-height: 1\.45; text-wrap: pretty; color: \{\{sel\.fnColor\}\})",
    lambda m: m[1] + 'width: 48px; height: 48px' + m[2], 'bouton Fermer')
sub(r'(showRince: key === \'Gel\' && !incomplet && it\.type === \'sig\' \};\n)', lambda m: m[1] +
    """      // La voie signalée d'abord ; un même état partout se dit une seule fois (remarque 49, 01/01).
      sel.signale = it.type === 'det' || it.type === 'sig';
      sel.courantVu = sel.courant.toLowerCase() !== sel.inci.toLowerCase();
      sel.routes = sel.routes.filter(function (r) { return r.fw !== '700'; }).concat(sel.routes.filter(function (r) { return r.fw === '700'; }));
      if (sel.routes.every(function (r) { return r.texte === sel.routes[0].texte; })) { sel.routes = [sel.routes[0]]; if (!sel.signale) sel.routes[0].nom = ''; }
""", 'ordre des voies')
sub(r'(      closePanel: function \(\) \{ self\.setState\(\{ sel: null, closed: true)( \}\); \},\n)',
    lambda m: m[1] + ', source: false' + m[2] + "      sourceOuverte: !!st.source, sourceSens: st.source ? 'rotate(180deg)' : 'none',\n"
    "      basculerSource: function () { self.setState({ source: !(self.state || {}).source }); },\n", 'geste de la source')
print(f'1 planche, {len(refus)} refus')
for r in refus:
    print('  refus :', r)
if refus:
    sys.exit(1)
if '--ecrire' in sys.argv:
    f.write_text(t, encoding='utf-8')
    print('écrit')
else:
    print('essai : rien écrit (--ecrire pour appliquer)')
