#!/usr/bin/env python3
"""Urgence et détresse, et « Nous écrire » (porteuse, 29/12). Depuis la racine du dépôt :
  python3 -I .../ecrire.py adapter <dossier> [--ecrire]   « Nous écrire » (4 planches) et signalement (19)
L'encadré « Ficolia ne peut pas répondre à une urgence… » part ; le texte décidé le 28/12 se place juste au-dessus du bouton d'envoi.
S'applique avant ou après envois.py. Rien n'est écrit si une seule planche ne correspond pas."""
import glob, os, re, sys
def un(s, a, b, n=1):
    if s.count(a) != n: raise ValueError(f'{s.count(a)} fois au lieu de {n} : {a[:80]}')
    return s.replace(a, b)
def tel(n): return '<a href="tel:%s" style="font-weight: 700; text-decoration: underline; text-underline-offset: 3px">%s</a>' % (n, n)
URGENCE = ('<p style="margin: 0 4px; font-size: 15px; line-height: 1.4; text-wrap: pretty">Les messages ne sont pas lus tout de suite. En cas d\'urgence : %s ou %s. En cas de détresse : %s, gratuit, jour et nuit.</p>\n' % tuple(map(tel, ('15', '112', '3114'))))
def urgence(s, etats):
    s, n = re.subn(r'<!-- JU-7\.2 suite, recommandation 3 (?:(?!-->).)*-->\n<div role="note" aria-label="Aide en cas d\'urgence".*?\n</div>\n', '', s, count=1, flags=re.S)
    if n != 1 or 'ne peut pas répondre à une urgence' in s: raise ValueError('encadré')
    i = s.index('<sc-if value="{{failed}}"')
    s = s[:i] + '<!-- Urgence et détresse (T-404 ; LT-K6) : texte décidé par la porteuse le 28/12, juste au-dessus du bouton d\'envoi, à la place de l\'encadré. Relectures à venir : avocat, sage-femme. -->\n' + s[i:]
    for e in etats:
        i = s.index('<sc-if value="{{%s}}"' % e); j = s.index('<button type="button"', i)
        if j - i > 1200: raise ValueError('bouton de ' + e)
        s = s[:j] + URGENCE + s[j:]
    return s
def ecrire(s):
    s = urgence(s, ('failed', 'canSend', 'cantSend'))
    s = un(s, '<p style="flex-shrink: 0; margin: 22px 24px 0 24px; font-size: 17px; line-height: 1.45; text-wrap: pretty">Ficolia vous répond par e-mail.</p>\n', '')  # déjà dit sous l'adresse (porteuse, 29/12)
    i = s.index('<input id="e6-mail"'); j = s.index('>', s.index('placeholder="nom@exemple.fr"', i)) + 1
    s = s[:j] + '\n<p id="e6-mail-aide" style="margin: 0; font-size: 15px; line-height: 1.4; color: #6E5A6B">Choisissez une adresse que personne d\'autre ne lit.</p>' + s[j:]
    s = un(s, '<input id="e6-mail" ', '<input id="e6-mail" aria-describedby="e6-mail-aide" ')
    s = un(s, 'Votre e-mail sert à vous répondre. Il est conservé [durée à fixer avec la juriste].', "Votre adresse sert à vous répondre. Ficolia l'efface, avec votre message, 30 jours après le dernier échange.")
    a = '{{emailEnvoye}}</p>'
    return un(s, a, a + '\n<p style="margin: 0; font-size: 15px; line-height: 1.45; color: #6E5A6B; text-wrap: pretty">L\'e-mail aura pour objet « Réponse à votre message ».</p>')
def main(dos, ecr):
    neuf, err = {}, []
    for p in sorted(glob.glob(dos + '/*.dc.html')):
        s = open(p, encoding='utf-8', newline='').read()
        if "Aide en cas d'urgence" not in s: continue
        try: neuf[p] = ecrire(s) if os.path.basename(p).startswith('E6-Ecrire') else urgence(s, ('failed', 'ready', 'incomplet'))
        except ValueError as e: err.append(f'{os.path.basename(p)} : {e}')
    print(len(neuf), 'planches prêtes ;', len(err), 'refusées'); print('\n'.join(err))
    if err or not neuf: sys.exit(1)
    if ecr:
        for p, s in neuf.items(): open(p, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
main(sys.argv[2], '--ecrire' in sys.argv)
