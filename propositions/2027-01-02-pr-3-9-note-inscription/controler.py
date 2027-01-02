#!/usr/bin/env python3
"""Tables et contrôles de la note d'inscription PR-3.9.

  python3 -I controler.py tables                       refait les tables de la note (§2, §5) et couverture.md
  python3 -I controler.py controle --registre FICHIER [--sources DOSSIER]

Le registre v7.2 et les fichiers de l'archive ne sont pas au dépôt : on donne leur chemin.
"""
import argparse, glob, html, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(os.path.dirname(ICI))
NOTE = os.path.join(ICI, 'note-inscription.md'); COUV = os.path.join(ICI, 'couverture.md')
REPRISE = os.path.join(RACINE, 'Ficolia — note de reprise.md')
COMPL = os.path.join(RACINE, 'Ficolia — note de reprise, complément du 31-10.md')
# Remarques de la relecture (1 à 61) et choix O1 à O9 : sujets, et statut dans le suivi de la relecture.
REM = {1:'18',2:'15',3:'17',4:'11',5:'12 6',6:'2',7:'36',8:'13',9:'13',10:'13',11:'13',12:'14',13:'14',14:'13',15:'23',16:'23 18',17:'23 18',18:'26',19:'26',
 20:'26',21:'26',22:'10',23:'23',24:'29',25:'28',26:'28',27:'29',28:'28',29:'28',30:'28',31:'30',32:'31 29',33:'32',34:'32',35:'33',36:'33',37:'33',38:'33',
 39:'33',40:'33',41:'32',42:'32',43:'31',44:'31',45:'27',46:'20',47:'19',48:'19',49:'18',50:'19',51:'26',52:'29 31',53:'29 28',54:'11',55:'20',56:'31',57:'31',
 58:'35',59:'29 31',60:'32',61:'7 11'}
CHOIX = {'O1':'29','O2':'30 21','O3':'16','O4':'9','O5':'34','O6':'4','O7':'23','O8':'23','O9':'20'}
CLOS = {3, 51}                                # closes sans réponse, puis changées dans la session de PR-3.9
VALIDE = {5, 17, 19, 27, 30, 32, 36, 52, 59}  # closes sans réponse, puis validées dans la session de PR-3.9
SANS_ACCORD = {13}                            # en ligne sans mot propre

def lire(p): return open(p, encoding='utf-8').read()
def sujets(t):
    d = {}
    for m in re.finditer(r'(?ms)^### Sujet (\d+) · (.+?)$(.*?)(?=^### |^## |^---$|\Z)', t):
        d[int(m[1])] = (m[2].strip(), m[3])
    return d
def items(corps, tete):
    m = re.search(r'(?m)^- %s : (.*)$' % tete, corps)
    if not m: return []
    out = []
    for x in re.split(r' ; (?=\d)', m[1]):
        k = re.match(r'(\d+)(?: \((.*)\))?$', x.strip())
        if k: out.append((int(k[1]), k[2] or ''))
        elif not x.startswith('aucune'): print('?? ligne mal formée :', tete, x)
    return out
def decisions():
    d = {}
    for p in (REPRISE, COMPL):
        for l in lire(p).split('\n'):
            m = re.match(r'^\| (\d{1,3}) \| (.+)$', l)
            if m and 1 <= int(m[1]) <= 340 and int(m[1]) not in d: d[int(m[1])] = m[2].split(' | ')[0].strip()
            elif m and int(m[1]) >= 182: d[int(m[1])] = m[2].split(' | ')[0].strip()
    return d
def court(s, n=150):
    s = re.sub(r' « Huile essentielle de .*?10 ml', ' d\'une huile essentielle pure, produit fictif', s)  # aucun ingrédient nommé
    s = re.sub(r'\*\*|`', '', s).replace('|', '/').replace('\\', '')
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + ' …'
def annots(su):
    return [(n, m[1], m[2]) for n, (t, c) in su.items() for m in re.finditer(r'(?m)^- `([TDLOC]-\d+)` : (— ⚠ .*)$', c)]
def entree(c):
    m = re.search(r'(?m)^> (.*)$', c); return m[1] if m else None
def remplir(t, nom, contenu):
    t2, k = re.subn(r'(?s)<!--%s-->(?:.*?<!--/%s-->)?' % (nom, nom), lambda m: '<!--%s-->\n%s\n<!--/%s-->' % (nom, contenu, nom), t, count=1)
    assert k == 1, nom; return t2

def tables():
    t = lire(NOTE); su = sujets(t); an = annots(su); D = decisions()
    nb = sum(1 for n in su if entree(su[n][1]))
    v = ['%d sujets, **%d nouvelles entrées**, **%d annotations** sur %d entrées existantes, et trois entrées de synthèse (§4).' % (len(su), nb, len(an), len({r for _, r, _ in an})), '',
         '| Sujet | Action | Entrées annotées |', '| --- | --- | --- |']
    for n, (ti, c) in su.items():
        v.append('| %d · %s | %s | %s |' % (n, ti, 'nouvelle entrée' if entree(c) else ('annotations seules' if any(a[0] == n for a in an) else 'rien : déjà au registre'),
                 ', '.join('`%s`' % r for k, r, _ in an if k == n) or '—'))
    t = remplir(t, 'VUE', '\n'.join(v))
    par = {}
    for n, r, x in an: par.setdefault(r, []).append((n, re.search(r'\*\*(\d\d/\d\d)\*\* : ([^:]+?) :', x)))
    w = ['| Entrée | Annotation (sujet · date · nature) |', '| --- | --- |']
    for r in sorted(par, key=lambda r: ('DTLOC'.index(r[0]), int(r[2:]))):
        w.append('| `%s` | %s |' % (r, ' ; '.join('%d · %s · %s' % (n, m[1], m[2]) for n, m in par[r])))
    t = remplir(t, 'INDEX', '\n'.join(w)); open(NOTE, 'w', encoding='utf-8').write(t)
    ou = {}
    for n, (ti, c) in su.items():
        for tete, sort in (('Inscrites', 'inscrite'), ('Remplacées', 'remplacée ou révisée'), ('Sans effet au registre', 'sans effet au registre')):
            for k, p in items(c, tete): ou.setdefault(k, []).append((n, sort, p))
    o = ['# Couverture : où va chaque décision', '', 'Écrit par `controler.py` depuis `note-inscription.md` et `sans-numero.tsv`. « Sujet » renvoie au §3 de la note.', '',
         '**Inscrite** : ce qu\'elle décide vaut encore et figure dans le sujet, par l\'entrée, par une annotation ou par renvoi. **Remplacée ou révisée** : elle ne vaut plus, ou plus entièrement ; le sujet dit par quoi. **Sans effet au registre** : organisation ou mécanisme du prototype.', '']
    cpt = {}
    for k in ou:
        for _, s, _ in ou[k]: cpt[s] = cpt.get(s, 0) + 1
    o += ['Décisions 1 à 340 : ' + ' ; '.join('%d %s' % (cpt[s], s) for s in cpt) + ' (341 au total : la 337 a deux parties, dans deux sujets).', '', '## 1. Décisions numérotées', '', '| N° | Objet (début du texte de la source) | Sujet | Sort | Précision |', '| --- | --- | --- | --- | --- |']
    for k in range(1, 341):
        for n, s, p in ou.get(k, [('—', '**MANQUE**', '')]): o.append('| %d | %s | %s | %s | %s |' % (k, court(D.get(k, '?')), n, s, p or '—'))
    o += ['', '## 2. Décidé sans numéro, du 10/12/2026 au 02/01/2027', '', 'Dates à l\'heure de Paris. Les repères P ne servent qu\'ici.', '', '| Repère | Date | Ses mots | Objet | Sujet |', '| --- | --- | --- | --- | --- |']
    for l in lire(os.path.join(ICI, 'sans-numero.tsv')).strip().split('\n'):
        a = l.split('\t'); o.append('| %s | %s | %s | %s | %s |' % (a[0], a[1], a[2], a[3], a[4].replace(' ', ', ')))
    o += ['', '## 3. Les remarques de la relecture (01 et 02/01/2027)', '', 'Le texte de chaque remarque est dans le suivi de la relecture (branche `claude/relecture-prototype`). Les remarques fermées sans réponse ont été reposées à la porteuse le 02/01.', '', '| Remarque | Sujet | Statut |', '| --- | --- | --- |']
    for k, s in REM.items(): o.append('| %d | %s | %s |' % (k, s.replace(' ', ', '), 'lien validé (« OK »), le reste validé ensuite' if k == 53 else 'changée le 02/01 dans la session de PR-3.9' if k in CLOS or k == 61 else 'validée dans la session de PR-3.9 (« le reste est validé »)' if k in VALIDE else 'en ligne sans mot propre à cette remarque' if k in SANS_ACCORD else 'choix, accord ou report'))
    o += ['', '| Choix | Sujet |', '| --- | --- |'] + ['| %s | %s |' % (k, s.replace(' ', ', ')) for k, s in CHOIX.items()]
    open(COUV, 'w', encoding='utf-8').write('\n'.join(o) + '\n'); print('tables faites :', len(su), 'sujets,', nb, 'entrées,', len(an), 'annotations')

def norme(s):
    s = html.unescape(s).replace('\\n', ' ').replace("\\'", "'").replace('’', "'").replace('\\[', '[').replace('\\]', ']')
    return re.sub(r'[\s\u00a0\u202f]+', ' ', s)
def controle(reg, src):
    t = lire(NOTE); su = sujets(t); err = 0
    def ko(*a):
        nonlocal err; err += 1; print('KO ', *a)
    ou = {}
    for n, (ti, c) in su.items():
        for h in ('Inscrites', 'Remplacées', 'Sans effet au registre'):
            for k, p in items(c, h): ou.setdefault(k, []).append((n, h))
    for k in range(1, 341):
        if k not in ou: ko('décision absente', k)
        elif len(ou[k]) > 1 and k != 337: ko('décision en double', k, ou[k])
    for k in ou:
        if not 1 <= k <= 340: ko('numéro hors plage', k)
    if sorted(su) != list(range(1, len(su) + 1)): ko('sujets non continus', sorted(su))
    for l in lire(os.path.join(ICI, 'sans-numero.tsv')).strip().split('\n'):
        if len(l.split('\t')) != 5: ko('tsv', l)
        for n in l.split('\t')[4].split():
            if int(n) not in su: ko('sujet inconnu', l)
    if set(REM) != set(range(1, 62)): ko('remarques', set(range(1, 62)) - set(REM))
    R = {}
    for l in lire(reg).split('\n'):
        m = re.match(r'^\| *(?:⚠ *)?[*`~]*((?:[TCDLO])-\d+)[*`~]* *\|', l)
        if m: R.setdefault(m[1], l)
    tout = t + lire(COUV)
    for r in sorted(set(re.findall(r'\b[TCDLO]-\d+\b', tout))):
        if r not in R: ko('entrée inexistante en v7.2', r)
    refs_prep = set(re.findall(r'\[?PR39-D(\d+)\]?', t))
    for r in refs_prep:
        if int(r) not in su or not entree(su[int(r)][1]): ko('repère sans entrée', r)
    for n, (ti, c) in su.items():
        act = re.search(r'(?m)^\*\*Action\*\* : (.*)$', c)[1]; an = {r for _, r, _ in annots({n: (ti, c)})}
        dit = set(re.findall(r'`([TDLOC]-\d+)`', act)); mm = re.findall(r'`D-(\d+)` à `D-(\d+)`', act)
        for a, b in mm: dit |= {'D-%d' % i for i in range(int(a), int(b) + 1)}
        if an - dit: print('..  annotées, pas nommées dans « Action »', n, sorted(an - dit))
        if 'rien' not in act and dit - an: print('..  nommées, pas annotées', n, sorted(dit - an))
        e = entree(c)
        if e:
            m = re.match(r'\*\*(.+?)\*\* \((.*?)\) — (.*?) \((fichier de PR-3\.9.*)\)$', e)
            if not m: ko('entrée mal formée', n); continue
            if len(m[3]) > 480: ko('texte trop long', n, len(m[3]))
            if 'repère PR39-D%d' % n not in e: ko('repère', n)
        for k, r, x in annots({n: (ti, c)}):
            if not re.match(r'— ⚠ \*\*\d\d/\d\d\*\* : (précision|correction|remplacement|application|fermeture|clôture) : .*\(fichier de PR-3\.9, sujets? [\d et]+\)$', x): ko('annotation mal formée', n, r)
            if len(x) > 620: print('..  annotation longue', n, r, len(x))
    for x in re.findall(r'(?m)^> (\*\*PR-3\.9.*)$', t): print('..  synthèse', len(x), x[:50])
    # citations : chaque « … » doit se retrouver dans une source
    C = [norme(lire(reg))]
    for p in glob.glob(RACINE + '/*.md') + glob.glob(RACINE + '/prototype/*.md') + glob.glob(RACINE + '/propositions/**/*.md', recursive=True) + (glob.glob(src + '/**/*.md', recursive=True) if src else []):
        if not p.startswith(ICI): C.append(norme(lire(p)))
    for p in glob.glob(RACINE + '/prototype/sources/project/*.html'): C.append(norme(lire(p)) + ' ' + norme(re.sub(r'<[^>]+>', ' ', lire(p))))
    corpus = '\n'.join(C); corpus_bas = corpus.lower(); nq = 0
    for doc in (t, lire(os.path.join(ICI, 'sans-numero.tsv'))):
        for q in sorted(set(re.findall(r'« ((?:[^«»]|« [^»]* »)+?) »', norme(doc)))):
            nq += 1
            for bout in re.split(r' ?(?:\[…\]|…) ?', q):
                b = bout.strip(' .,;')
                if len(b) > 2 and b not in corpus: print('!!  citation', 'à la casse près :' if b.lower() in corpus_bas else 'introuvable :', '«', b, '»')
    for doc, nom in ((t, 'note'), (lire(COUV), 'couverture')):
        if re.search(r'[\w.]+@[\w.]+\.\w+', doc): ko('adresse e-mail', nom)
        for x in re.findall(r'\b1[A-Za-z0-9_-]{30,}\b', doc): ko('identifiant de type Drive', nom, x)
        for mot in ('Ecomundo', 'Quid_Tox'):
            if mot in doc: ko('mot exclu', nom, mot)
    print('citations contrôlées :', nq, '· entrées du registre citées :', len(set(re.findall(r'\b[TCDLO]-\d+\b', tout))), '· défauts :', err)
if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('quoi', choices=['tables', 'controle']); a.add_argument('--registre'); a.add_argument('--sources'); x = a.parse_args()
    tables() if x.quoi == 'tables' else controle(x.registre, x.sources)
