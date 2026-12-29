#!/usr/bin/env python3
"""Les textes choisis par la porteuse (séance des textes, 28 et 29/12) : textes-choisis.md, lignes 1 à 15, branche claude/seance-textes.
À passer après copie.py et photos-court.py (session de l'architecture). N'écrit rien si une seule planche ne correspond pas.
Usage : python3 -I appliquer-textes.py <dossier-des-planches> [--ecrire]"""
import glob, os, re, sys
CADUC = set("EA-Verdict-Lait-Drapeau EA-Verdict-Gel-Icones EA-Verdict-Baume-RenvoiLien EA-Verdict-Renvoi-Panneau EA-Verdict-Renvoi-Rond EA-Verdict-Renvoi-Photo EA-Ingredients-Spray-Mention".split())
RINCE = {'E3-Verdict-Kit', 'E3-Verdict-KitListe'}  # coloration : elle se rince, la nouvelle phrase y serait fausse
FIN = "Et comme ce produit ne se rince pas, la peau reste plus longtemps en contact avec ses ingrédients."
P17 = '<p style="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">%s</p>\n'
SRC = '<p style="margin: 0; font-size: 14px; line-height: 1.4; color: #6E5A6B">%s</p>\n'
CHIP = ('<sc-if value="{{showStatus}}" hint-placeholder-val="{{ true }}">\n<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; '
        'font-size: 13px; line-height: 1.3; color: #6E5A6B">Proposition, à relire par la toxicologue</span>\n</sc-if>\n')
esc = lambda t: t.replace("'", "\\'")
faits = {}

def un(s, a, b, k=1):
    if s.count(a) != k: raise ValueError(f'{s.count(a)} fois au lieu de {k} : {a[:80]}')
    return s.replace(a, b)

def note(l, n): faits.setdefault(l, []).append(n)

def raisons(s, n):
    for l, debut, vieux in ((1, "Ce produit contient du parfum, dont la composition exacte n'est pas déclarée. ", "De plus, ce type de produit augmente l'exposition aux ingrédients."),
                            (2, "Au moins un ingrédient de ce produit est peu étudié pour l'allaitement. ", "De plus, ce type de produit augmente l'exposition aux ingrédients."),
                            (3, "Au moins un ingrédient de ce produit est signalé par précaution. ", "De plus, ce type de produit en accentue les effets.")):
        for f in (str, esc):
            if f(debut + vieux) in s and not (f is esc and esc(debut + vieux) == debut + vieux): s = un(s, f(debut + vieux), f(debut + FIN)); note(l, n)
    # ces phrases changent : elles ne sont plus « validées » tant que la toxicologue ne les a pas relues
    if FIN in s and 'PHR = [[' not in s:
        s = un(s, "statusText: i === 1 ? 'Phrase validée (CT-1.3, le seul parfum)' :", "statusText: i === 1 || i === 2 ? 'Proposition, à relire par la toxicologue' :")
    elif 'PHR = [[' in s:
        for d in ("Au moins un ingrédient de ce produit est peu étudié pour l'allaitement. ", "Au moins un ingrédient de ce produit est signalé par précaution. "):
            s = un(s, "t: '" + esc(d + FIN) + "'}", "t: '" + esc(d + FIN) + "', s: 'Proposition, à relire par la toxicologue'}")
    return s

def volet(s, n):
    a = "Ce niveau porte sur la composition, dans ce type de produit."
    if a not in s: return s
    s = un(s, a, '{{volet.intro}}')
    s, k = re.subn(r"var NIV = \['', '\[Texte propre au niveau 2[^\n]*\];", "var NIV = ['', '', '', '']; // plus de texte propre à un niveau (porteuse, 29/12 : « ca ne veut rien dire »)", s)
    if k != 1: raise ValueError('NIV')
    m = re.search(r"volet: \{ titre: (LIB\[i\]|incomplet \? '' : LABELS\[lvl\]),", s)
    if not m: raise ValueError('volet')
    v = 'i' if 'LIB' in m.group(1) else 'lvl'
    s = un(s, m.group(0), "// La phrase du « i » (porteuse, 29/12 : « parfait »). Le niveau 4 garde l'ancienne : un ingrédient noté 4 donne 4 dans tous les produits.\n"
      f"      volet: {{ intro: {v} === 3 ? \"{a}\" : \"Le niveau dépend des ingrédients, mais aussi du produit. Un même ingrédient compte moins dans un gel douche, qu'on rince, que dans un lait corps, qui reste sur la peau.\",\n        " + m.group(0)[len('volet: { '):])
    s, k = re.subn(r"<!-- CT-3\.4, CT34-D2.*?Ce n'est pas un avis médical\.</p>\n", "<!-- « Ce que ce verdict ne dit pas » et « Ce n'est pas un avis médical. » : passés dans « À propos et méthode » (porteuse, 29/12). Révise CT34-D2/P3 et CT32-D32 : à relire par la juriste et l'avocat. -->\n", s, flags=re.S)
    if k != 1: raise ValueError(f'bloc limites {k}')
    for l in (8, 9, 10): note(l, n)
    return s

def mamelon(s, n):
    if 'Zone de tétée évaluée en partie' not in s: return s
    t = "Pour au moins un ingrédient, notre verdict ne tient pas compte de ce qu'un bébé peut avaler en tétant."
    for a in ("Ce produit s'applique aussi sur le mamelon. Au moins un de ses ingrédients n'a pas pu être évalué pour la tétée.", "Au moins un ingrédient n'a pas pu être évalué pour cette zone."):
        s = s.replace(a, t)
    note(12, n); return s.replace('Zone de tétée évaluée en partie', 'Ingrédient non évalué')

def fiche(s, corps):
    i = s.index('color: #6E5A6B">Allaitement</p>\n') + len('color: #6E5A6B">Allaitement</p>\n')
    j = s.index('</div>\n</div>\n<sc-if value="{{fromMenu}}"', i)
    return s[:i] + corps + CHIP + s[j:]

def transformer(s, n):
    if n not in RINCE: s = raisons(s, n)
    s = volet(s, n); s = mamelon(s, n)
    a = "Ficolia utilise la caméra pour lire le code-barres d'un produit.</p>"
    if a in s: s = un(s, a, "Ficolia utilise la caméra pour lire le code-barres d'un produit et pour photographier un produit que vous ajoutez.</p>"); note(4, n)
    if n.startswith('E4-Photo'):
        s = un(s, 'Elles servent à ajouter ce produit, puis sont effacées.', 'Elles servent à {{verbeProduit}} ce produit, puis sont effacées.')
        s = un(s, "      isListe: view === 'liste',", "      // Liste absente : le produit est déjà connu, les photos le complètent (porteuse, 29/12 : « Ok »).\n      verbeProduit: this.props.origine === 'Liste absente' ? 'compléter' : 'ajouter',\n      isListe: view === 'liste',"); note(5, n)
    if n.startswith('E4-Signalement'):
        m = re.search(r'<textarea id="e4-msg" ', s)
        if not m: raise ValueError('champ du message')
        s = un(s, m.group(0), '<p id="e4-msg-aide" style="margin: 0; font-size: 15px; line-height: 1.4">Dites-nous ce qui est faux sur cette fiche.</p>\n<textarea id="e4-msg" aria-describedby="e4-msg-aide" '); note(6, n)
    a = "Ce produit existe en plusieurs versions : les verdicts ci-dessous portent sur la plus récente que nous connaissons."
    if a in s:
        s = un(s, a, "Ce produit existe en plusieurs versions. Nos verdicts portent sur la plus récente que nous connaissons. Pour savoir si c'est la vôtre, comparez la liste d'ingrédients avec celle de votre emballage. Si elles sont différentes, ces verdicts ne valent pas pour votre produit.")
        # texte plus long : la photo rétrécit pour que les deux lignes de verdict restent au-dessus de la barre d'onglets
        s = un(s, 'height: 272px; border-radius: 28px;', 'height: 128px; flex-shrink: 0; border-radius: 28px;'); s = un(s, 'width: 188px; height: 188px; border-radius: 999px;', 'width: 112px; height: 112px; border-radius: 999px;')
        s, k = re.subn(r'(<div style="width: 112px; height: 112px;[^>]*>\s*<svg [^>]*?)width="(\d+)" height="(\d+)"', lambda m: f'{m.group(1)}width="{round(int(m.group(2)) * .6)}" height="{round(int(m.group(3)) * .6)}"', s)
        if k != 1: raise ValueError('photo du produit')
        note(7, n)
    a = '<div style="padding: 12px 14px; border: 1.5px dashed #6E5A6B; border-radius: 14px; font-size: 15px; line-height: 1.4; color: #6E5A6B">[Rappel des limites de la méthode — à rédiger]</div>\n'
    if a in s: s = un(s, a, P17 % "Chaque produit est évalué seul. L'effet de plusieurs produits ensemble n'est pas évalué." + a.replace('Rappel des limites', 'Autres limites')); note(11, n)
    a = "Selon les recommandations professionnelles, la douche habituelle suffit : nettoyer les mamelons avant ou après une tétée complique inutilement l'allaitement."
    if n == 'E6-Fiche-ToiletteSeins':
        s = fiche(s, P17 % 'La douche habituelle suffit.' + P17 % 'Laver les mamelons avant ou après chaque tétée est inutile. Selon les recommandations françaises, cela semble même rendre les douleurs plus fréquentes.'
          + P17 % 'Le savon, lui, peut dessécher la peau du mamelon et la gercer.' + SRC % "Sources : ANAES, recommandations sur l'allaitement maternel, 2002 ; [source sur le savon, à choisir avec la toxicologue]"
          + P17 % 'Ce conseil est le même pour tous les produits lavants.' + P17 % 'Pour toute question de santé, adressez-vous à un professionnel de santé.'); note(13, n)
    elif a in s: s = un(s, a, 'Selon les recommandations françaises, la douche habituelle suffit. Laver les mamelons avant ou après chaque tétée est inutile, et semble rendre les douleurs plus fréquentes.'); note(15, n)
    if n == 'E6-Fiche-Crevasses':
        s = fiche(s, P17 % "Une crevasse est une fissure du mamelon. Le plus souvent, elle vient de la façon dont un bébé prend le sein : le mamelon frotte contre sa langue, ses gencives ou son palais, et la peau finit par s'abîmer. Des crèmes, des pansements et même le lait maternel ont été étudiés, mais aucun n'a clairement montré qu'il soulageait la douleur. Les recommandations françaises conseillent donc de corriger la position du bébé pendant la tétée, avec l'aide d'un professionnel de santé."
          + SRC % "Sources : ANAES, recommandations sur l'allaitement maternel, 2002 ; revue Cochrane sur les douleurs des mamelons, 2014"); note(14, n)
    return s

neuf, erreurs = {}, []
for p in sorted(glob.glob(os.path.join(sys.argv[1], '*.dc.html'))):
    n = os.path.basename(p)[:-8]
    if n in CADUC or n.startswith('E0-'): continue
    s = open(p, encoding='utf-8', newline='').read()
    try: t = transformer(s, n)
    except ValueError as e: erreurs.append(f'{n} : {e}'); continue
    if t != s: neuf[p] = t
print(len(neuf), 'planches prêtes ;', len(erreurs), 'refusées'); print('\n'.join(erreurs))
print(' | '.join(f'{l}: {len(set(v))}' for l, v in sorted(faits.items())))
if erreurs: sys.exit(1)
if '--ecrire' in sys.argv:
    for p, s in neuf.items(): open(p, 'w', encoding='utf-8', newline='').write(s)
    print('écrit')
