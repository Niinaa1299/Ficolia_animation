#!/usr/bin/env python3
"""Lot 8 de la relecture (porteuse, 01/01, en conversation : « avance sur le canevas toutes les réponses aux commentaires qui n'attendent aucun
choix traite le »). À lancer après lot-5.py et bulle-apres-lot-5.py. Depuis la racine du dépôt :
  python3 -I propositions/2027-01-01-relecture/lot-8.py <dossier-des-planches> [--ecrire] [--liste]
Essai par défaut ; rien n'est écrit si un seul compte ne correspond pas. Les planches de « Ecrans caducs » ne sont pas touchées.
 28 : la caméra refusée, dessin validé (« ok ») ; « Autoriser la caméra » reprend la prise de photo, l'ajout n'est plus perdu (13 planches).
 30 : avec le texte agrandi, « Terminer » ne couvre plus le déclencheur (les 13 mêmes).
 15, 17, 23 : les anciens mots restés ailleurs (verdicts, 9 ; lexique).
 4 : le voile gris derrière la bulle « Crevasses » (16).
 47 : « pris en compte », la retouche de la porteuse, sur les 14 autres verdicts allaitement."""
import glob, os, re, sys
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
def verifie(v):
    if not v: raise ValueError('bloc de la caméra refusée différent')
def un(s, a, b, n=1):
    if s.count(a) != n: raise ValueError(f'{s.count(a)} fois au lieu de {n} : {a[:80]}')
    return s.replace(a, b)
START = "      start: function () { if (self.props.camera === 'Refusée') { go('refus'); } else { go(entier ? 'face' : 'liste', { shots: 0, failed: false, codePris: false, diff: false, sansCode: false }); } },\n"
GRILLE = 'display: grid; grid-template-columns: minmax(0, 1fr) 72px minmax(0, 1fr); align-items: center; gap: 12px">\n<span></span>\n'
def refus(bloc):
    icone = '<svg width="52" height="52" sc-camel-view-box="0 0 24 24" fill="none" stroke="#FFF7F0" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink: 0; margin-top: auto"><path d="M4 8.5A1.5 1.5 0 0 1 5.5 7h2.2l1.2-2h6.2l1.2 2h2.2A1.5 1.5 0 0 1 20 8.5v9A1.5 1.5 0 0 1 18.5 19h-13A1.5 1.5 0 0 1 4 17.5z"></path><circle cx="12" cy="13" r="3.5"></circle><path d="M3 3l18 18"></path></svg>\n'
    n = un(bloc, '<div style="flex-grow: 1; min-height: 0; display: flex; flex-direction: column">', '<div style="flex-grow: 1; min-height: 0; display: flex; flex-direction: column; background: #1E1A1E; color: #FFF7F0">')
    n = un(n, 'border: 1px solid #E7E1DA; background: #FAF8F4;', 'border: 1px solid rgba(255,247,240,0.45); background: transparent;')
    n = un(n, 'stroke="#4C2944"', 'stroke="#FFF7F0"')
    verifie(n.count('font-size: 19px; font-weight: 700">') == 3)
    n = n.replace('font-size: 19px; font-weight: 700">', 'font-size: 17px; font-weight: 700; color: #FFF7F0">')
    n = un(n, '<div style="flex-shrink: 0; margin: 32px 24px 0 24px; display: flex; flex-direction: column; gap: 12px">\n',
      '<div style="flex: 1 1 auto; min-height: 0; margin: 20px 24px 0 24px; padding: 24px; border: 2px dashed rgba(255,247,240,0.45); border-radius: 28px; background: #2B262B; display: flex; flex-direction: column; align-items: center; gap: 14px; text-align: center; overflow-y: auto">\n' + icone)
    n = un(n, 'font-size: 22px; font-weight: 700; line-height: 1.25', 'font-size: 21px; font-weight: 700; line-height: 1.25')
    n = un(n, 'align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B', 'padding: 3px 10px; border: 1px dashed rgba(255,247,240,0.7); border-radius: 999px; font-size: 13px; line-height: 1.3; color: #FFF7F0')
    n, k = re.subn(r'<p style="[^"]*">\[Prototype : le sélecteur[^<]*</p>\n', '', n); verifie(k == 1)  # la note du prototype sort de la capture ; à garder ailleurs
    n = un(n, 'margin-top: auto; padding: 12px 20px 34px 20px', 'padding: 20px 24px 34px 24px')
    n = un(n, 'background: #4C2944; color: #FFF7F0;', 'background: #FFFFFF; color: #321C31;')
    n = un(n, 'border: 1px solid #6E5A6B; border-radius: 999px; background: #FFFFFF; color: #321C31;', 'border: 1px solid rgba(255,247,240,0.55); border-radius: 999px; background: transparent; color: #FFF7F0;')
    n = un(n, '<a href="E3-Scan-Reglages.dc.html" style="', '<button type="button" sc-camel-on-click="{{cameraOk}}" style="width: 100%; font-family: inherit; cursor: pointer; ')
    # Centré tant que tout tient ; sinon le cadre défile depuis le haut, sans rien couper.
    n = un(n, '</sc-if>\n</div>\n<div style="flex-shrink: 0; padding: 20px 24px 34px 24px', '</sc-if>\n<span aria-hidden="true" style="margin-top: auto"></span>\n</div>\n<div style="flex-shrink: 0; padding: 20px 24px 34px 24px')
    return un(n, '>Autoriser la caméra</a>', '>Autoriser la caméra</button>')
def photo(s):
    i = s.index('<sc-if value="{{isRefus}}"'); j = s.index('<sc-if value="{{isFace}}"', i)
    s = s[:i] + '<!-- Le sélecteur de photos du téléphone ne demanderait aucune autorisation, à vérifier sur un téléphone ; ici, il mène à la relecture. « Autoriser la caméra » ouvrirait les réglages du téléphone ; ici, il simule le retour, caméra autorisée. -->\n' + refus(s[i:j]) + s[j:]
    s = un(s, START, START + "      cameraOk: function () { go(entier ? 'face' : 'liste', { shots: 0, failed: false, codePris: false, diff: false, sansCode: false }); },\n")
    m = s.count(GRILLE)
    if m < 1: raise ValueError('boutons de la photo introuvables')
    s = s.replace(GRILLE, 'display: flex; align-items: center; gap: 12px">\n<span style="flex: 1 1 0"></span>\n')
    return un(s, '<div style="display: flex; justify-content: flex-end">\n', '<div style="flex: 1 1 0; min-width: min-content; display: flex; justify-content: flex-end">\n', m)
TYPE = "Le type de ce produit n'a pas été précisé. Sans lui, Ficolia ne peut pas donner de verdict."
TYPE2 = "Ficolia ne connaît pas le type de ce produit. Sans lui, elle ne peut pas donner de verdict."
VIEUX = "Ce verdict n'a pas été mis à jour par le téléphone depuis trop longtemps pour être affiché.</p>"
def verdict(s): return un(un(s, TYPE, TYPE2), VIEUX, 'La mise à jour se fait toute seule.</p>')
LEX = "Un ingrédient n'a pas été reconnu, ou le type du produit n'a pas été précisé : sans cela, Ficolia ne peut pas donner de verdict."
def lexique(s): return un(un(s, LEX, 'Ficolia ne connaît pas un ingrédient, ou le type du produit. Sans cela, elle ne peut pas donner de verdict.'), TYPE, TYPE2)
CARTE = '<div style="margin: 12px 20px 0 20px; flex: {{card.flex}}; min-height: {{card.minH}}; max-height: {{card.maxH}};'
def voile(s):
    if s.count('z-index: {{carteZ}}') != 1: raise ValueError("bulle-apres-lot-5.py n'est pas encore passé")
    a = '{{ficheSujet}}.</p>\n<div style="display: flex; align-items: center;'
    s = un(s, a, a.replace('display: flex;', 'display: flex; flex-wrap: wrap;'))
    return un(s, CARTE, '<sc-if value="{{conseilRond}}" hint-placeholder-val="{{ false }}">\n<button type="button" tabindex="-1" sc-camel-on-click="{{fermerConseil}}" aria-label="Fermer le conseil" style="position: absolute; z-index: 2; inset: 0; width: 100%; height: 100%; padding: 0; border: 0; background: rgba(30,26,30,0.38); cursor: pointer; transform: none"></button>\n</sc-if>\n' + CARTE)
COMPTE = "etatA: 'est pris en compte'"
def compte(s): return un(s, COMPTE, "etatA: 'pris en compte'")
REGLES = [(START, 13, photo), ("Sans lui, Ficolia ne peut pas donner de verdict.</p>", 9, verdict), (LEX, 1, lexique), ('Touchez ici pour lire ce que disent les recommandations sur', 16, voile), (COMPTE, 14, compte)]
def main():
    F = [f for f in sorted(glob.glob(sys.argv[1] + '/*.dc.html')) if not CADUC.search(f)]
    src = {f: open(f, encoding='utf-8', newline='').read() for f in F}; neuf, err = dict(src), []
    for cle, n, regle in REGLES:
        H = [f for f in F if cle in src[f]]; print(regle.__name__, len(H))
        if len(H) != n: err.append(f'{regle.__name__} : {len(H)} planches au lieu de {n}')
        for f in H:
            try: neuf[f] = regle(neuf[f])
            except ValueError as e: err.append(f'{os.path.basename(f)} : {e}')
    ch = [f for f in F if neuf[f] != src[f]]
    print(len(ch), 'planches prêtes ;', len(err), 'refus'); print('\n'.join(err[:20]))
    if err: sys.exit(1)
    if '--liste' in sys.argv: print(' '.join(os.path.basename(f)[:-8] for f in ch))
    if '--ecrire' in sys.argv:
        for f in ch: open(f, 'w', encoding='utf-8', newline='').write(neuf[f])
        print('écrit')
main()
