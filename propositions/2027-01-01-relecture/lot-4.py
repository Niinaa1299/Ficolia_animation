#!/usr/bin/env python3
"""Lot 4 de la relecture : les états sans verdict et les messages des verdicts. Remarques 13, 15, 16, 17, 18, 23, 47, 48. Porteuse, 01/01 :
« ok pour 17 et 15 », « publie tout sur le canevas pour que je puisse modifier directement ». Depuis la racine du dépôt :
  python3 -I propositions/2027-01-01-relecture/lot-4.py <dossier-des-planches> [--ecrire]
Essai par défaut ; rien n'est écrit si un seul compte ne correspond pas. Les planches rangées dans « Ecrans caducs » ne sont pas touchées."""
import glob, os, re, sys
CADUC = re.compile(r'-[a-z][0-9][a-z][0-9]\.dc\.html$')
INCONNU = "Ficolia ne connaît pas un ingrédient de la liste. Sans lui, elle ne peut pas donner de verdict."
TETEE = "Un ingrédient n'est pas évalué pour la tétée."
# (ancien, nouveau, nombre de planches, nombre total)
T = [
 ('Type indiqué par vous : ', 'Type choisi : ', 3, 3),                                                                                     # 13
 ('line-height: 1.3">Non reconnu</span>', 'line-height: 1.3">Inconnu de Ficolia</span>', 3, 3),                                            # 15
 ("'Évaluation incomplète · ingrédient non reconnu'", "'Évaluation incomplète · ingrédient inconnu'", 3, 3),
 ("\"Cet ingrédient n'a pas été reconnu : sans lui, Ficolia ne peut pas donner de verdict.\"", "'Ficolia ne connaît pas cet ingrédient. Sans lui, elle ne peut pas donner de verdict.'", 3, 3),
 ("Un ingrédient de la liste n'a pas été reconnu. Sans lui, Ficolia ne peut pas donner de verdict.", INCONNU, None, None),
 ("'Évaluation incomplète · type de produit non précisé'", "'Évaluation incomplète · type de produit inconnu'", 3, 3),                     # 17
 ("\"Verdict non affiché pour l'instant\"][ev]", "'Verdict à mettre à jour'][ev]", 3, 3),                                                  # 16
 ("\"Le type de ce produit n'a pas été précisé : ses ingrédients sont listés sans évaluation.\"", "'Ingrédients sans évaluation'", 3, 3),         # 16 et 17 (D-113, B3)
 ("\"Ce verdict n'a pas été mis à jour par le téléphone depuis trop longtemps : les ingrédients sont listés sans évaluation.\"", "'Ingrédients sans évaluation'", 3, 3),
 (">Verdict non affiché pour l'instant</h2>", '>Verdict à mettre à jour</h2>', 9, 9),                                                       # 23
 ("Ce verdict n'a pas été mis à jour par le téléphone depuis trop longtemps pour être affiché. La mise à jour demande une connexion internet.", 'Connectez-vous à internet.', 9, 9),
 ('color: #321C31">Phrase de la porteuse (09/12)</span>', 'color: #321C31">Proposition</span>', 9, 9),
 ("etatA: 'évaluation incomplète', texte:", "etatA: '', texte:", 16, 16),                                                                    # 47
 ("'Ingrédient non évalué', sujet: 'Tétée', etat: 'évaluation incomplète', sujetA: 'Produit présent à la tétée'", "'Ingrédient non évalué', sujet: 'Tétée', etat: 'évaluation incomplète', sujetA: \"Un ingrédient n'est pas évalué pour la tétée\"", 16, 16),
 ("zoneInc ? '[Raison propre à la zone de tétée — à rédiger]' : '[Raison — à rédiger]'", 'zoneInc ? "' + TETEE + ' Ficolia ne peut donc pas donner de verdict." : "' + INCONNU + '"', 16, 16),  # 48
 ('>Raison à rédiger (G5.1)</span>', '>Proposition, à relire (G5.1)</span>', 16, 16),
 ("Nos verdicts portent sur la plus récente que nous connaissons. Pour savoir si c'est la vôtre, comparez la liste d'ingrédients avec celle de votre emballage. Si elles sont différentes, ces verdicts ne valent pas pour votre produit.",
  "Nos verdicts portent sur la plus récente que nous connaissons. Si la liste d'ingrédients de votre emballage est différente, ils ne valent pas pour votre produit.", 1, 1),  # 18
]
def main():
    F = [f for f in sorted(glob.glob(sys.argv[1] + '/*.dc.html')) if not CADUC.search(f)]
    src = {f: open(f, encoding='utf-8', newline='').read() for f in F}; neuf, err = dict(src), []
    for a, b, np, nt in T:
        H = [f for f in F if a in neuf[f]]; n = sum(neuf[f].count(a) for f in H)
        if (np is not None and (len(H), n) != (np, nt)) or not H: err.append(f'{len(H)} planches, {n} fois au lieu de {np}, {nt} : {a[:80]}')
        for f in H: neuf[f] = neuf[f].replace(a, b)
    ch = [f for f in F if neuf[f] != src[f]]
    print(len(ch), 'planches prêtes ;', len(err), 'refus'); print('\n'.join(err))
    if err: sys.exit(1)
    if '--liste' in sys.argv: print(' '.join(os.path.basename(f)[:-8] for f in ch))
    if '--ecrire' in sys.argv:
        for f in ch: open(f, 'w', encoding='utf-8', newline='').write(neuf[f])
        print('écrit')
main()
