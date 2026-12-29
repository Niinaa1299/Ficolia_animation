#!/usr/bin/env python3
"""La coloration, un kit, sur le modèle de la palette (TE28-D34 et TE28-D19 ; TE212-E10). Depuis la racine du dépôt :
  python3 -I .../coloration.py creer <dossier>                E3-Produit-Kit, E3-Verdict-Kit, E3-Verdict-KitListe
  python3 -I .../coloration.py adapter <dossier> [--ecrire]   le coffret perd l'exemple « coloration » ; la recherche mène au kit"""
import glob, os, re, sys
SRC = 'prototype/sources/project/'
def un(s, a, b, n=1):
    if s.count(a) != n: raise ValueError(f'{s.count(a)} fois au lieu de {n} : {a[:80]}')
    return s.replace(a, b)
BOITE = ('<rect x="24" y="12" width="78" height="132" rx="8" fill="#E6E8E9" stroke="#AEB1B3" stroke-width="2"></rect><rect x="38" y="34" width="50" height="9" rx="4.5" fill="#AEB1B3"></rect><rect x="38" y="50" width="34" height="7" rx="3.5" fill="#C9CCCE"></rect>'
  '<rect x="126" y="28" width="30" height="9" rx="3" fill="#C9CCCE"></rect><path d="M127 37h28l-4 92h-20z" fill="#FFFFFF" stroke="#AEB1B3" stroke-width="2" stroke-linejoin="round"></path><rect x="129" y="129" width="24" height="15" rx="4" fill="#9DA1A4"></rect>'
  '<rect x="177" y="50" width="16" height="14" rx="4" fill="#9DA1A4"></rect><rect x="167" y="64" width="36" height="80" rx="10" fill="#FFFFFF" stroke="#AEB1B3" stroke-width="2"></rect><rect x="174" y="88" width="22" height="30" rx="4" fill="#E6E8E9"></rect>')
def creer(dos):
    for avant, apres in (('E3-Produit-Palette', 'E3-Produit-Kit'), ('E3-Verdict-Palette', 'E3-Verdict-Kit'), ('E3-Verdict-PaletteListe', 'E3-Verdict-KitListe')):
        s = open(SRC + avant + '.dc.html', encoding='utf-8').read()
        s = s.replace('E3-Produit-Palette', 'E3-Produit-Kit').replace('E3-Verdict-PaletteListe', 'E3-Verdict-KitListe').replace('E3-Verdict-Palette', 'E3-Verdict-Kit').replace("'ficolia-palette'", "'ficolia-kit'")
        s = s.replace('(palette)</title>', '(coloration)</title>').replace('Photo de la palette', 'Photo de la coloration').replace('Palette yeux trois teintes', 'Coloration crème · nuance 5').replace('Marque exemple · 6 g', 'Marque exemple · 3 éléments').replace(": '6 g', contManque", ": '3 éléments', contManque")
        s, n = re.subn(r'(<svg role="img" aria-label="Photo de la coloration[^>]*>).*?(</svg>)', lambda m: m.group(1) + BOITE + m.group(2), s, flags=re.S); assert n == 1
        s = s.replace('<!-- Article à plusieurs listes (TE28-D19, porteuse, 28/12', '<!-- Kit dont les éléments s\'emploient ensemble : traité comme un article à plusieurs listes (TE28-D34, porteuse, 28/12). Même modèle que la palette (TE28-D19, porteuse, 28/12')
        if apres == 'E3-Verdict-Kit':
            l = re.findall(r'<a href="E3-Verdict-KitListe\.dc\.html" sc-camel-on-click="\{\{teinte\d\}\}".*?</a>', s, re.S); assert len(l) == 3
            b = '; border-top: 1px solid #E7E1DA'
            nets = [x.replace(b, '', 1) for x in l]; ordre = [nets[1], nets[2].replace('color: #321C31"', 'color: #321C31' + b + '"', 1), nets[0].replace('color: #321C31"', 'color: #321C31' + b + '"', 1)]
            i, j = s.index(l[0]), s.index(l[2]) + len(l[2]); s = s[:i] + '\n'.join(ordre) + s[j:]
        for t, e in (('Teinte 1', 'Soin après-coloration'), ('Teinte 2', 'Crème colorante'), ('Teinte 3', 'Révélateur')): s = s.replace(t, e)
        if re.search('alette', re.sub(r'<!--.*?-->|this\.props\.palette|&quot;palette&quot;|//[^\n]*', '', s, flags=re.S)): print('à relire :', apres, re.findall(r'.{30}alette.{30}', re.sub(r'<!--.*?-->|//[^\n]*', '', s, flags=re.S))[:4])
        open(f'{dos}/{apres}.dc.html', 'w', encoding='utf-8').write(s); print('créée :', apres)
def adapter(dos, ecrire):
    neuf, err = {}, []
    for p in sorted(glob.glob(dos + '/*.dc.html')):
        s = open(p, encoding='utf-8', newline='').read(); n = os.path.basename(p)[:-8]
        try:
            if n == 'E3-Produit-Coffret':
                i = s.index('<sc-if value="{{isColoration}}"'); prof = 0
                for m in re.finditer(r'<sc-if |</sc-if>', s[i:]):
                    prof += 1 if m.group(0) == '<sc-if ' else -1
                    if not prof: break
                s = s[:i] + s[i + m.end():].lstrip('\n')
                s = un(s, ',&quot;Boîte de coloration (3 éléments)&quot;]', ']'); s = un(s, 'plusieurs éléments (coffret, coloration), un verdict par élément', 'coffret, un verdict par produit')
            elif "href: 'E3-Produit-Coffret.dc.html', exemple: 'Boîte de coloration (3 éléments)'" in s:
                s = un(s, "href: 'E3-Produit-Coffret.dc.html', exemple: 'Boîte de coloration (3 éléments)'", "href: 'E3-Produit-Kit.dc.html', exemple: ''")
            else: continue
            neuf[p] = s
        except ValueError as e: err.append(f'{n} : {e}')
    print(len(neuf), 'planches prêtes ;', len(err), 'refusées'); print('\n'.join(err))
    if err or not neuf: sys.exit(1)
    if ecrire:
        for p, s in neuf.items(): open(p, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
if __name__ == '__main__': creer(sys.argv[2]) if sys.argv[1] == 'creer' else adapter(sys.argv[2], '--ecrire' in sys.argv)
