#!/usr/bin/env python3
"""Lot 5 de la relecture, publié à la demande de la porteuse (01/01 : « publie tout sur le canevas pour que je puisse modifier directement »).
Remarques 1, 3, 12, 20, 21, 22, 33, 44, 46, 50. Depuis la racine du dépôt :
  python3 -I propositions/2027-01-01-relecture/lot-5.py <dossier-des-planches> [--ecrire] [--liste]
Essai par défaut ; rien n'est écrit si un seul compte ne correspond pas. Les planches de « Ecrans caducs » ne sont pas touchées."""
import glob, os, re, sys
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
ETIQ = '<span style="align-self: {0}; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">{1}</span>\n'
LIEN = '<span style="align-self: flex-start; min-height: 48px; display: flex; align-items: center; font-size: 17px; font-weight: 700; text-decoration: underline; text-underline-offset: 3px">{0}</span>\n'
CARTES = ('<svg width="230" height="190" viewBox="0 0 230 190" fill="none" aria-hidden="true" style="display: block">'
 '<ellipse cx="115" cy="178" rx="74" ry="6" fill="#F1EAEE"></ellipse>'
 '<g transform="rotate(-13 70 160)"><rect x="34" y="34" width="92" height="124" rx="18" fill="#E6DAE2"></rect><rect x="62" y="86" width="36" height="46" rx="9" fill="#F5F0F3"></rect><rect x="58" y="74" width="44" height="14" rx="5" fill="#B9A3B3"></rect></g>'
 '<g transform="rotate(13 160 160)"><rect x="104" y="34" width="92" height="124" rx="18" fill="#CDBCC8"></rect><path d="M134 66h32a3 3 0 0 1 3 3.300l-4 48h-30l-4-48a3 3 0 0 1 3-3.300z" fill="#EDE4EA"></path><rect x="139" y="117" width="22" height="12" rx="4" fill="#8F7288"></rect></g>'
 '<rect x="66" y="22" width="98" height="134" rx="20" fill="#FFFFFF" stroke="#E7DDE4" stroke-width="1.5"></rect>'
 '<path d="M113 48h17a4 4 0 0 1 4 4v1h-13v7h-8z" fill="#4C2944"></path><rect x="106" y="59" width="19" height="9" rx="3.500" fill="#4C2944"></rect><rect x="95" y="68" width="40" height="66" rx="12" fill="#8F7288"></rect><rect x="102" y="86" width="26" height="28" rx="5" fill="#F5F0F3"></rect></svg>\n')
B2 = ('<div style="min-height: 100%; padding: 0 20px 24px 20px; box-sizing: border-box; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 26px">\n' + CARTES +
 '<p style="margin: 0; font-size: 24px; font-weight: 700; line-height: 1.25; letter-spacing: -0.3px; text-align: center; text-wrap: balance">Les produits consultés apparaîtront ici.</p>\n'
 '<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}">\n' + ETIQ.format('center', 'Texte provisoire') + '</sc-if>\n</div>\n')
P = lambda t: '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">' + t + '</p>\n'
def un(s, a, b):
    if s.count(a) != 1: raise ValueError(f'{s.count(a)} fois au lieu de 1 : {a[:70]}')
    return s.replace(a, b)
def coupe(s, a, z, neuf, inclus=True):
    if s.count(a) != 1: raise ValueError('bloc introuvable : ' + a[:60])
    k = s.index(a); f = s.find(z, k)
    if f < 0: raise ValueError('fin introuvable : ' + a[:60])
    return s[:k] + neuf + s[f + (len(z) if inclus else 0):]
# 1 : sous la liste, un lien discret ; les deux phrases, mot pour mot, dans la méthode
LIMITES = "<!-- CT-3.4, CT34-D2 (23/12) : deux limites"
LISTE = ('<!-- CT34-P1 et CT34-P2 sont dans « À propos et méthode » ; ici, un lien discret (remarque 1 ; porteuse, 01/01). À signaler à l\'avocat. -->\n'
  '<a href="E6-Methode.dc.html" style="flex-shrink: 0; align-self: flex-start; margin: 8px 24px 0 24px; min-height: 48px; display: flex; align-items: center; font-size: 14px; line-height: 1.35; color: #6E5A6B; text-decoration: underline; text-underline-offset: 3px">Ce que la liste ne dit pas</a>\n')
def liste(s): return coupe(s, LIMITES, '</section>\n', LISTE)
AUTRES = '[Autres limites de la méthode — à rédiger]</div>\n'
def methode(s): return un(s, AUTRES, AUTRES + '<h3 style="margin: 4px 0 0 0; font-size: 17px; font-weight: 700; line-height: 1.3">Ce que la liste ne dit pas</h3>\n'
  + P("La liste des ingrédients ne dit pas en quelle quantité chacun est présent. Le verdict n'en tient donc pas compte.") + P('Une formule peut changer sans que le code-barres change. Le verdict porte sur la liste relevée par Ficolia.'))
# 3 : le titre du volet du « i » dit son sujet
TITRE = 'titre: LIB[i],'
def info(s): return un(s, TITRE, """titre: i === 3 ? "D'où vient ce niveau" : 'Pourquoi ce niveau dépend du produit',""")
TITRE_A = "titre: incomplet ? '' : LABELS[lvl],"
def info_allaitement(s): return un(s, TITRE_A, """titre: incomplet ? '' : (lvl === 3 ? "D'où vient ce niveau" : 'Pourquoi ce niveau dépend du produit'),""")
# 12 : la question du type sur une ligne
Q = '<h1 style="margin: 0; font-size: 22px; font-weight: 700; line-height: 1.25; text-wrap: balance">De quel type de produit'
def question(s): return un(s, Q, Q.replace('22px', '19px'))
# 20 et 21 : la phrase passe de l'écran au volet du « i »
HAUT = re.compile(r'<p style="[^"]*">Le niveau affiché en haut est celui de la liste la plus défavorable\.</p>\n')
def palette(s, f):
    s, n = HAUT.subn('', s)
    if n != 1: raise ValueError('phrase du haut introuvable')
    a = '<p style="margin: 0; font-size: {{fs.row}}; line-height: 1.45; text-wrap: pretty">{{volet.intro}}</p>\n'
    return un(s, a, a.replace('{{volet.intro}}', 'Ce niveau est celui de la teinte la plus défavorable.' if 'Palette' in f else "Ce niveau est celui de l'élément le plus défavorable.") + a)
# 22 : la caméra, avant la demande d'Android
CAM = '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">Ficolia utilise la caméra pour lire le code-barres'
def camera(s): return coupe(s, CAM, "Votre téléphone va ensuite vous demander l'autorisation.</p>\n", P("L'image reste sur votre téléphone. Si Ficolia ne connaît pas le produit, son code est envoyé à Ficolia."))
# 33 : historique vide
VIDE = '<sc-if value="{{isEmpty}}"'
def vide(s): return coupe(s, VIDE, '<sc-if value="{{hasRows}}"', VIDE + ' hint-placeholder-val="{{ false }}">\n' + B2 + '</sc-if>\n', False)
# 44 : l'objet de l'e-mail
OBJET = '<p style="margin: 0; font-size: 15px; line-height: 1.45; color: #6E5A6B; text-wrap: pretty">L\'e-mail aura pour objet « Réponse à votre message ».</p>\n'
def objet(s): return un(s, OBJET, '')
# 46 : la bulle du renvoi
ROND = 'Touchez ce rond pour lire la fiche « {{ficheNom}} ».'
NOM = "ficheNom: renvoiSavon ? 'Toilette des seins' : 'Crevasses',"
def rond(s):
    s = un(s, NOM, NOM + " ficheSujet: renvoiSavon ? 'la toilette des seins' : 'les crevasses',")
    s = s.replace('aria-label="{{ficheNom}} : fiche de bonnes pratiques"', 'aria-label="{{ficheNom}} : ce que disent les recommandations"').replace('>Lire la fiche<', '>Lire les recommandations<')
    return un(s, ROND, 'Touchez ici pour lire ce que disent les recommandations sur {{ficheSujet}}.')
# 50 : le volet « Source »
CHAMPS = '<sc-if value="{{srcChamps}}"'
def source(s):
    k = s.find(CHAMPS, s.find('« {{src.about}} »')); f = s.find('<sc-if value="{{srcPhrase}}"', k)
    if k < 0 or f < 0: raise ValueError('volet Source introuvable')
    return s[:k] + '<div style="display: flex; flex-direction: column; gap: 4px">\n' + P('Études publiées par Schaal et Marlier en [année].') + LIEN.format("[Lien vers l'étude]") + '</div>\n' + s[f:]
REGLES = [(LIMITES, 17, liste), (AUTRES, 6, methode), (TITRE, 32, info), (TITRE_A, 16, info_allaitement), (Q, 3, question), ('Le niveau affiché en haut est celui de la liste', 4, palette), (CAM, 1, camera),
  (VIDE, 12, vide), (OBJET, 4, objet), (ROND, 16, rond), ("srcChamps: this.props", 1, source)]
def main():
    F = [f for f in sorted(glob.glob(sys.argv[1] + '/*.dc.html')) if not CADUC.search(f)]
    src = {f: open(f, encoding='utf-8', newline='').read() for f in F}; neuf, err = dict(src), []
    for cle, n, regle in REGLES:
        H = [f for f in F if cle in src[f]]; print(regle.__name__, len(H))
        # Remarque 1 déjà appliquée par la session principale (90b0392) : la règle est sautée.
        if (regle is liste and not H or regle is methode) and sum('Ce que la liste ne dit pas</' in src[f] for f in F) == 23: print('  déjà fait'); continue
        if not H or (n is not None and len(H) != n): err.append(f'{regle.__name__} : {len(H)} planches au lieu de {n}')
        for f in H:
            try: neuf[f] = regle(neuf[f], f) if regle is palette else regle(neuf[f])
            except ValueError as e: err.append(f'{os.path.basename(f)} : {e}')
    ch = [f for f in F if neuf[f] != src[f]]
    print(len(ch), 'planches prêtes ;', len(err), 'refus'); print('\n'.join(err))
    if err: sys.exit(1)
    if '--liste' in sys.argv: print(' '.join(os.path.basename(f)[:-8] for f in ch))
    if '--ecrire' in sys.argv:
        for f in ch: open(f, 'w', encoding='utf-8', newline='').write(neuf[f])
        print('écrit')
main()
