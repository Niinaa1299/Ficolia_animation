"""Appliqué le 02/01/2027 (heure de Paris). Le panneau du lot 24 (relecture, remarque 49), adapté aux listes d'ingrédients de la grossesse.

Usage : python3 -I grossesse.py <dossier project> <planche, sans .dc.html>
"""
import re,sys
from pathlib import Path
f=Path(sys.argv[1])/(sys.argv[2]+'.dc.html'); t=f.read_text(encoding='utf-8'); refus=[]
CLIC='sc-camel-on-click' if 'sc-camel-on-click="{{closePanel}}"' in t else 'onClick'; VUE='viewBox' if ' viewBox="0 0 24 24"' in t else 'sc-camel-view-box'
def sub(m,n,q,fl=re.S):
    global t
    t,c=re.subn(m,n if callable(n) else (lambda _:n),t,flags=fl)
    if c!=1: refus.append(f'{q} : {c}')
sub(r'(<h2 [^>]*>\{\{sel\.inci\}\}</h2>\n)',lambda m:m[1]+'<sc-if value="{{sel.courantVu}}" hint-placeholder-val="{{ true }}">\n<p style="margin: -4px 0 0 0; font-size: 14px; line-height: 1.35; color: #6E5A6B">{{sel.courant}}</p>\n</sc-if>\n','nom courant')
T='<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty; color: {{sel.f3Color}}">{{sel.f3}}</p>\n'
corps='''<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty; color: {{sel.fnColor}}">{{sel.fonctions}}</p>
<div style="padding-top: 14px; border-top: 1px solid #E7E1DA; display: flex; flex-direction: column; gap: 12px">
<sc-if value="{{sel.isCause}}" hint-placeholder-val="{{ false }}">
<h3 style="margin: 0; font-size: 18px; font-weight: 700; line-height: 1.3">Pourquoi est-il signalé ?</h3>
'''+T+'''</sc-if>
<sc-if value="{{sel.isEtat}}" hint-placeholder-val="{{ false }}">
'''+T+'''</sc-if>
<sc-if value="{{sel.isTexte}}" hint-placeholder-val="{{ false }}">
'''+T+'''</sc-if>
<sc-if value="{{sel.showRince}}" hint-placeholder-val="{{ false }}">
<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">L'incidence de cet ingrédient sur le verdict reste limitée, car ce produit se rince.</p>
</sc-if>
<sc-if value="{{sel.showPhoto}}" hint-placeholder-val="{{ false }}">
<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty; color: #6E5A6B">[Constat de photosensibilité, pour les ingrédients concernés — texte de remplacement]</p>
</sc-if>
</div>
<div style="border-top: 1px solid #E7E1DA; display: flex; flex-direction: column">
<button type="button" CLIC="{{basculerSource}}" aria-expanded="{{sourceOuverte}}" style="min-height: 48px; width: 100%; padding: 0; border: 0; background: transparent; color: #321C31; font-family: inherit; font-size: 16px; font-weight: 700; line-height: 1.35; text-align: left; display: flex; align-items: center; justify-content: space-between; gap: 12px; cursor: pointer"><span>Source</span><svg width="20" height="20" VUE="0 0 24 24" fill="none" stroke="#6E5A6B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink: 0; margin-right: 12px; transform: {{sourceSens}}"><path d="M5 9l7 7 7-7"></path></svg></button>
<sc-if value="{{sourceOuverte}}" hint-placeholder-val="{{ false }}">
<p style="margin: 0 0 6px 0; font-size: 17px; line-height: 1.45; text-wrap: pretty; color: {{sel.srcColor}}">{{sel.source}}</p>
</sc-if>
</div>
'''.replace('CLIC',CLIC).replace('VUE',VUE)
sub(r'<div style="[^"]*">\n<h3 [^>]*>Fonction cosmétique</h3>.*?<h3 [^>]*>Source de l\'évaluation</h3>\n<p [^\n]*</p>\n</div>\n',corps,'corps')
sub(r'(      closePanel: function \(\) \{ self\.setState\(\{ sel: null, closed: true)( \}\); \}),?',lambda m:m[1]+', source: false'+m[2]+",\n      sourceOuverte: !!(self.state || {}).source, sourceSens: (self.state || {}).source ? 'rotate(180deg)' : 'none',\n      basculerSource: function () { self.setState({ source: !(self.state || {}).source }); }"+(',' if m[0].endswith(',') else ''),'source')
sub(r"(      sel\.inci = it\.inci; sel\.fonctions = it\.fonctions; sel\.courant = it\.courant;)",lambda m:m[1]+' sel.courantVu = it.courant.toLowerCase() !== it.inci.toLowerCase();','nom courant identique')
sub(r'(aria-label="Fermer" style="flex-shrink: 0; )width: 44px; height: 44px',lambda m:m[1]+'width: 48px; height: 48px','bouton Fermer')
print(sys.argv[2],refus or 'ok')
if not refus: f.write_text(t,encoding='utf-8')
