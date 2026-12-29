#!/usr/bin/env python3
"""« Retirer cet envoi » (JU79-D8 ; D-1075). Deux usages, depuis la racine du dépôt :
  python3 -I .../envois.py creer <dossier>                planches nouvelles E5-Envois, E5-Envois-Confirmer, E5-Envois-Retire
  python3 -I .../envois.py adapter <dossier> [--ecrire]   planches existantes : historique, photos, signalement, réglages
« adapter » n'écrit rien si une seule planche ne correspond pas. Textes : mot pour mot ceux de la porteuse (29/12), « provisoires »."""
import glob, os, re, sys
Q = '&quot;'
def un(s, a, b, n=1):
    if s.count(a) != n: raise ValueError(f'{s.count(a)} fois au lieu de {n} : {a[:80]}')
    return s.replace(a, b)
def bloc(s, a):
    """étendue du sc-if qui commence par a (sc-if imbriqués compris)"""
    if s.count(a) != 1: raise ValueError(f'{s.count(a)} fois : {a}')
    i = s.index(a); n = 0
    for m in re.finditer(r'<sc-if |</sc-if>', s[i:]):
        n += 1 if m.group(0) == '<sc-if ' else -1
        if n == 0: return i, i + m.end()
    raise ValueError('sc-if non fermé : ' + a)
def si(v, corps, hint='false'): return '<sc-if value="{{%s}}" hint-placeholder-val="{{ %s }}">\n%s\n</sc-if>' % (v, hint, corps)
def chip(t): return si('showStatus', '<span style="align-self: flex-start; padding: 3px 10px; border: 1px dashed #6E5A6B; border-radius: 999px; font-size: 13px; line-height: 1.3; color: #6E5A6B">%s</span>' % t, 'true')
def p17(t, extra=''): return '<p %sstyle="margin: 0; font-size: 17px; line-height: 1.45; text-wrap: pretty">%s</p>' % (extra, t)
def p15(t): return '<p style="margin: 0; font-size: 15px; line-height: 1.4">%s</p>' % t
BTN = 'flex-shrink: 0; min-height: 56px; box-sizing: border-box; width: 100%; padding: 0 20px; border-radius: 999px; display: flex; align-items: center; justify-content: center; font-family: inherit; font-size: 17px; font-weight: 700; cursor: pointer; '
PLEIN, CONTOUR = BTN + 'border: 0; background: #4C2944; color: #FFF7F0', BTN + 'border: 1px solid #6E5A6B; background: #FFFFFF; color: #321C31'
SOUL = 'align-self: flex-start; min-height: 48px; display: flex; align-items: center; font-size: 17px; font-weight: 700; color: #321C31; text-decoration: underline; text-underline-offset: 3px'

# ---------- 1. planches nouvelles ----------
PREUVE = " Une photo où l'on ne voit que l'emballage a pu être gardée comme preuve, sans lien avec vous."
def creer(dos):
    r = open('prototype/sources/project/E5-Reglages-Confirmer.dc.html', encoding='utf-8').read()
    h = open('prototype/sources/project/E5-Historique.dc.html', encoding='utf-8').read()
    nav = h[h.index('<nav aria-label="Navigation principale"'):]; nav = nav[:nav.index('</nav>') + 6]
    def vign(k): i, j = bloc(h[h.index('<sc-for'):h.index('</sc-for>')].split('item.notNonEval')[0], '<sc-if value="{{item.%s}}"' % k); return h[h.index('<sc-for'):][i:j]
    figue = re.search(r'<svg width="26" height="31".*?</svg>', h, re.S).group(0)
    cube = re.search(r'<svg width="29" height="30".*?</svg>', h, re.S).group(0)
    vig = '<span aria-hidden="true" style="flex-shrink: 0; width: 52px; height: 52px; box-sizing: border-box; border-radius: 12px; border: 1px solid #E7E1DA; background: #FFFFFF; display: flex; align-items: center; justify-content: center">\n' + \
          '\n'.join([si('item.isInconnu', figue), vign('isPompe'), vign('isFlacon'), vign('isTube'), si('item.isCube', cube)]) + '\n</span>'
    carte = ('<li style="padding: 14px 16px 16px 16px; border: 1px solid #E7E1DA; border-radius: 16px; background: #FAF8F4; display: flex; flex-direction: column; gap: 12px">\n<div style="display: flex; align-items: flex-start; gap: 12px">\n' + vig +
      '\n<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 3px">\n<span style="font-size: 17px; font-weight: 700; line-height: 1.3">{{item.nom}}</span>\n<span style="font-size: 15px; line-height: 1.3; color: #6E5A6B">{{item.detail}}</span>\n'
      '<span style="margin-top: 5px; font-size: 15px; line-height: 1.4">{{item.etat}}</span>\n' + si('item.fin', '<span style="font-size: 15px; line-height: 1.4; color: #6E5A6B">Retrait possible jusqu\'au [date]</span>', 'true') + '\n</div>\n</div>\n' +
      si('item.retirable', '<button type="button" sc-camel-on-click="{{item.retirer}}" aria-label="{{item.parle}}" style="' + CONTOUR.replace('56px', '48px') + '">Retirer cet envoi</button>', 'true') + '\n</li>')
    liste2 = lambda un_: '<div style="display: flex; flex-direction: column; gap: 6px">\n' + p17('Peuvent être gardées, sans lien avec vous :', 'id="ev-garde" ') + '\n<ul aria-labelledby="ev-garde" style="margin: 0; padding: 0 0 0 22px; display: flex; flex-direction: column; gap: 4px; font-size: 17px; line-height: 1.45">\n<li>%s</li>\n<li>une photo où l\'on ne voit que l\'emballage, si elle sert déjà de preuve.</li>\n</ul>\n</div>' % un_
    volet = si('voletOn', '<div style="position: absolute; inset: 0; z-index: 30; display: flex; flex-direction: column; justify-content: flex-end">\n'
      '<button type="button" class="e1-voile" sc-camel-on-click="{{fermer}}" aria-label="{{voileParle}}" style="position: absolute; inset: 0; width: 100%; height: 100%; padding: 0; border: 0; background: rgba(30,26,30,0.38); cursor: pointer; transform: none"></button>\n'
      '<div role="dialog" aria-modal="true" aria-labelledby="ev-titre" class="e1-volet" style="position: relative; box-sizing: border-box; max-height: 88%; overflow-y: auto; padding: 10px 24px 28px 24px; border-radius: 28px 28px 0 0; background: #FFFFFF; color: #321C31; box-shadow: 0 -8px 24px rgba(0,0,0,0.18); display: flex; flex-direction: column; gap: 12px">\n'
      '<span aria-hidden="true" style="flex-shrink: 0; align-self: center; width: 40px; height: 4px; border-radius: 999px; background: #D6CEC6"></span>\n<h2 id="ev-titre" style="margin: 8px 0 0 0; font-size: 22px; font-weight: 700; line-height: 1.25">{{voletTitre}}</h2>\n' +
      '\n'.join([si('cPhotos', p17('Vos photos seront effacées de nos serveurs.') + '\n' + liste2("la liste d'ingrédients déjà recopiée ;")),
        si('cSignal', p17('Votre signalement sera effacé de nos serveurs. Si la fiche a déjà été corrigée, la correction reste.')),
        si('cDeux', p17('Votre signalement et vos photos seront effacés de nos serveurs.') + '\n' + liste2('une correction déjà faite sur la fiche ;').replace('ev-garde', 'ev-garde-2')),
        si('cRien', p17('Cet envoi est encore sur ce téléphone. Il sera effacé et ne partira pas.')),
        si('apres', p17('{{apresTexte}}', 'role="status" ')), chip('Texte provisoire'),
        si('confirme', '<div style="margin-top: 8px; display: flex; flex-direction: column; gap: 10px">\n<button type="button" sc-camel-on-click="{{valider}}" style="' + PLEIN + '">Retirer cet envoi</button>\n<button type="button" sc-camel-on-click="{{fermer}}" style="' + CONTOUR + '">Garder cet envoi</button>\n</div>'),
        si('apres', '<button type="button" sc-camel-on-click="{{terminer}}" style="margin-top: 8px; ' + PLEIN + '">Terminer</button>')]) + '\n</div>\n</div>')
    racine = r.index('<div style="position: relative; width: 390px; height: 844px'); corps0 = r[racine:r.index('\n', racine)]
    corps = corps0 + '''
<!-- « Vos envois » et « Retirer cet envoi » (D-1075 ; JU79-D8, porteuse, 29/12). Textes : ceux de la porteuse, provisoires. [date] et les durées : JU-7.4. Une photo envoyée ne se revoit jamais : la vignette est celle du catalogue. -->
<div style="flex: 1 1 auto; min-height: 0; overflow-y: auto; display: flex; flex-direction: column">
<div style="flex-shrink: 0; padding: 50px 20px 0 20px; display: grid; grid-template-columns: 48px minmax(0, 1fr) 48px; align-items: center; gap: 8px">
<a href="E5-Historique.dc.html" aria-label="Retour à l'historique" style="width: 48px; height: 48px; box-sizing: border-box; border-radius: 999px; border: 1px solid #E7E1DA; background: #FAF8F4; display: flex; align-items: center; justify-content: center">
<svg width="22" height="22" sc-camel-view-box="0 0 24 24" fill="none" stroke="#4C2944" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"></path></svg>
</a>
<h1 style="margin: 0; text-align: center; font-size: 19px; font-weight: 700; line-height: 1.2">Vos envois</h1>
<span></span>
</div>
<div style="flex-shrink: 0; padding: 18px 24px 0 24px; display: flex; flex-direction: column; gap: 10px">
''' + p17('Vos photos et vos signalements, envoyés ou en attente.') + '\n' + chip('Textes provisoires') + '\n</div>\n' + \
      si('aDesEnvois', '<ul aria-label="Vos envois" style="flex-shrink: 0; list-style: none; margin: 18px 20px 0 20px; padding: 0; display: flex; flex-direction: column; gap: 12px">\n<sc-for list="{{envois}}" as="item" hint-placeholder-count="6">\n' + carte + '\n</sc-for>\n</ul>', 'true') + '\n' + \
      si('vide', '<p role="status" style="flex-shrink: 0; margin: 72px 24px 40px 24px; font-size: 17px; line-height: 1.45; text-align: center">Aucun envoi à retirer.</p>') + '\n' + \
      '<div style="flex-shrink: 0; padding: 20px 24px 20px 24px; display: flex; flex-direction: column">\n' + p17('Vous ne retrouvez pas un envoi ?') + '\n<a href="E6-Ecrire.dc.html" style="' + SOUL + '">Nous écrire</a>\n' + \
      si('showStatus', '<p style="margin: 6px 0 0 0; font-size: 13px; line-height: 1.4; color: #6E5A6B">[Produits et codes d\'exemple du prototype : aucun produit réel]</p>', 'true') + '\n</div>\n</div>\n<div style="flex-shrink: 0; padding-top: 8px">\n' + nav + '\n</div>\n' + volet + '\n</div>\n</x-dc>\n'
    script = r[r.index('<script type="text/x-dc"'):]
    vals = script.index("    // Réglages de l'historique (D-114, C1"); fin = script.index('</script>')
    # le début commun (mémoire du retour, onglets) est repris tel quel
    commun = script[script.index('  renderVals() {'):vals]
    CAS = ['Photos', 'Signalement', 'Signalement et photos', 'Signalement envoyé, photos en attente', "Rien n'est encore parti"]
    DEP = ['Liste', 'Page vide', 'Confirmation', 'Après le retrait']; SRV = ['Répond', 'Ne répond pas']
    js = """    var D = %s, C = %s, self = this, st = this.state || {};
    var d = Math.max(0, D.indexOf(this.props.depart)), cas = Math.max(0, C.indexOf(this.props.envoi));
    // Tant que le serveur n'a pas répondu : « Retrait en attente », jamais « Envoi retiré », sauf si rien n'était parti.
    var repond = this.props.serveur !== 'Ne répond pas';
    var L = [
      { id: 0, nom: 'Produit inconnu', detail: 'Code lu : 0 000000 000000', forme: 'inconnu', etat: 'Photos envoyées le [date]', type: 'photos' },
      { id: 1, nom: 'Lait corps nourrissant', detail: 'Marque exemple · 250 ml', forme: 'pompe', etat: 'Signalement envoyé le [date]', type: 'signal' },
      { id: 2, nom: 'Gel douche surgras', detail: 'Marque essai · 500 ml', forme: 'cube', etat: 'Signalement et photos envoyés le [date]', type: 'deux' },
      // Cas sans texte propre dans la demande : le serveur a le signalement, et peut-être déjà une partie des photos ; traité comme les deux (JU-7.9, §17.4, règle 1).
      { id: 3, nom: 'Crème mains réparatrice', detail: 'Marque essai · 50 ml', forme: 'tube', etat: 'Signalement envoyé le [date], photos en attente', type: 'deux' },
      { id: 4, nom: 'Baume lèvres', detail: 'Marque essai · Contenance non indiquée', forme: 'tube', etat: 'En attente de connexion', type: 'rien' },
      { id: 5, nom: 'Shampooing doux', detail: 'Marque exemple · 250 ml', forme: 'flacon', etat: 'Retrait en attente', type: 'retrait' }
    ];
    var partis = st.partis || {}, attente = st.attente || {};
    var etape = typeof st.etape === 'string' ? st.etape : (d === 2 ? 'confirme' : (d === 3 ? 'apres' : ''));
    var choisi = L[typeof st.choisi === 'number' ? st.choisi : cas];
    var rien = choisi.type === 'rien', fait = rien || repond, preuve = %s;
    // Derrière « Envoi retiré », l'envoi n'est déjà plus dans la liste ; derrière « Retrait en attente », sa ligne le dit.
    var ici = function (e) { return etape === 'apres' && e.id === choisi.id; };
    var envois = d === 1 ? [] : L.filter(function (e) { return !partis[e.id] && !(ici(e) && fait); }).map(function (e) {
      var enRetrait = e.type === 'retrait' || !!attente[e.id] || ici(e), etat = enRetrait ? 'Retrait en attente' : e.etat;
      return { nom: e.nom, detail: e.detail, etat: etat, fin: !enRetrait && e.type !== 'rien', retirable: !enRetrait,
        // Lecteur d'écran : le bouton dit aussi la date et le produit.
        parle: 'Retirer cet envoi : ' + e.nom + ', ' + e.detail + '. ' + etat + '.',
        isInconnu: e.forme === 'inconnu', isPompe: e.forme === 'pompe', isFlacon: e.forme === 'flacon', isTube: e.forme === 'tube', isCube: e.forme === 'cube',
        retirer: function () { self.setState({ etape: 'confirme', choisi: e.id }); } };
    });
    var terminer = function () { var o = {}; o[choisi.id] = true;
      self.setState(fait ? { etape: '', partis: Object.assign({}, partis, o) } : { etape: '', attente: Object.assign({}, attente, o) }); };
    return {
      envois: envois, aDesEnvois: envois.length > 0, vide: envois.length === 0,
      voletOn: etape !== '', confirme: etape === 'confirme', apres: etape === 'apres',
      voletTitre: etape === 'confirme' ? 'Retirer cet envoi ?' : (fait ? 'Envoi retiré' : 'Retrait en attente'),
      cPhotos: etape === 'confirme' && choisi.type === 'photos', cSignal: etape === 'confirme' && choisi.type === 'signal',
      cDeux: etape === 'confirme' && choisi.type === 'deux', cRien: etape === 'confirme' && rien,
      apresTexte: rien ? "Il est effacé de ce téléphone. Rien n'est parti."
        : (!repond ? "Votre demande est bien enregistrée. Elle partira au retour de la connexion, ou quand vous rouvrirez Ficolia. D'ici là, votre envoi peut encore se trouver sur nos serveurs."
        : (choisi.type === 'photos' ? 'Vos photos sont effacées de nos serveurs.' + preuve
        : (choisi.type === 'signal' ? 'Votre signalement est effacé de nos serveurs.' : 'Votre signalement et vos photos sont effacés de nos serveurs.' + preuve))),
      valider: function () { self.setState({ etape: 'apres', choisi: choisi.id }); },
      terminer: terminer, voileParle: etape === 'confirme' ? 'Garder cet envoi' : 'Terminer',
      fermer: function () { if (etape === 'apres') terminer(); else self.setState({ etape: '' }); },
      showStatus: this.props.statuts !== false
    };
  }
}
""" % (repr(DEP), '[' + ', '.join('"%s"' % c for c in CAS) + ']', '"%s"' % PREUVE)
    def props(dep):
        e = lambda o, x, sec: f'{{{Q}editor{Q}:{Q}enum{Q},{Q}options{Q}:[{",".join(Q + v + Q for v in o)}],{Q}default{Q}:{Q}{x}{Q},{Q}section{Q}:{Q}{sec}{Q}}}'
        return f'{{{Q}depart{Q}:{e(DEP, dep, "État de départ")},{Q}envoi{Q}:{e(CAS, CAS[0], "Envoi à retirer (confirmation, après)")},{Q}serveur{Q}:{e(SRV, SRV[0], "Réponse du serveur")},{Q}statuts{Q}:{{{Q}editor{Q}:{Q}boolean{Q},{Q}default{Q}:true,{Q}section{Q}:{Q}Statuts des textes (provisoire){Q}}},{Q}$preview{Q}:{{{Q}width{Q}:390,{Q}height{Q}:844}}}}'
    maj = """class Component extends DCLogic {
  componentDidUpdate(a) {
    if (a && (a.depart !== this.props.depart || a.envoi !== this.props.envoi || a.serveur !== this.props.serveur) && this.state && Object.keys(this.state).some(function (k) { return this.state[k] !== null; }, this)) this.setState({ etape: null, choisi: null, partis: null, attente: null });
  }
"""
    for nom, titre, dep in (('E5-Envois', 'Ficolia — Vos envois', DEP[0]), ('E5-Envois-Confirmer', 'Ficolia — Vos envois, « Retirer cet envoi ? »', DEP[2]), ('E5-Envois-Retire', 'Ficolia — Vos envois, envoi retiré', DEP[3])):
        s = re.sub(r'<title>.*?</title>', f'<title>{titre}</title>', r[:racine], count=1) + corps
        s += f'<script type="text/x-dc" data-dc-script="" data-props="{props(dep)}">\n' + maj + commun.replace('E5-Reglages-Confirmer.dc.html', nom + '.dc.html') + js + script[fin:]
        open(f'{dos}/{nom}.dc.html', 'w', encoding='utf-8').write(s); print('créée :', nom)

# ---------- 2. planches existantes ----------
# version courte, choisie par la porteuse le 29/12 (« oui ok version courte ») ; le détail de l'exception va dans « En savoir plus »
FIN = " sont effacées au bout de [durée à fixer] au plus. Vous pouvez les retirer avant, depuis l'historique."
P_AJOUT = 'Vos photos et le code-barres servent à ajouter ce produit. Les photos' + FIN
P_FICHE = 'Vos photos servent à corriger la fiche. Elles' + FIN
EXC = "Une exception : une photo où l'on ne voit que l'emballage peut être gardée comme preuve, sans lien avec vous. Elle ne peut plus être retirée, et peut être montrée à la marque."
# porteuse, 29/12 : « pour ajouter ce produit » ne couvrait ni la photo gardée comme preuve, ni celle montrée à une marque, ni un signalement
AUT = 'En envoyant vos photos, vous autorisez Ficolia à les utiliser comme indiqué avant de les prendre.'
RETRAIT = "Vous pouvez retirer cet envoi depuis l'historique."
LIEN15 = '<a href="E6-Confidentialite.dc.html" style="align-self: flex-start; min-height: 48px; margin: -6px 0; display: flex; align-items: center; font-size: 15px; font-weight: 700; color: #321C31; text-decoration: underline; text-underline-offset: 3px">En savoir plus</a>'
def fin_ecran(s, titre):
    i = s.index(titre + '</h1>'); a = '<p style="margin: 0; font-size: 17px; line-height: 1.45">Merci pour votre aide.</p>'
    s = s[:i] + s[i:].replace(a, a + '\n<p style="margin: 0; font-size: 15px; line-height: 1.45; color: #6E5A6B; text-wrap: pretty">%s</p>' % RETRAIT, 1)
    if s.count(RETRAIT) != 1: raise ValueError('fin d\'envoi')
    return s
CHIP_P, CHIP_T = 'color: #6E5A6B">Proposition</span>', 'color: #6E5A6B">Texte provisoire</span>'
def etiquette(s, repere):
    i = s.index(repere); k = s.index(CHIP_P, i)
    if k - i > 2500: raise ValueError('étiquette loin de : ' + repere[:40])
    return s[:k] + CHIP_T + s[k + len(CHIP_P):]
def photo(s, n):
    s = un(s, p15('Vos photos et le code-barres servent à ajouter ce produit. Les photos sont effacées au plus tard au bout de [60] jours.'), p15(P_AJOUT) + '\n' + p15(EXC))
    s = un(s, p15('Vos photos servent à corriger la fiche. Elles sont effacées au plus tard au bout de [60] jours.'), p15(P_FICHE) + '\n' + p15(EXC))
    s = etiquette(s, p15(P_AJOUT)); s = etiquette(s, p15(P_FICHE))
    # l'autorisation reste au-dessus d'« Envoyer » ; elle n'annonce plus un retrait sans dire l'exception
    s = un(s, '<p style="margin: 0 4px; font-size: 15px; line-height: 1.4; text-wrap: pretty">En envoyant ces photos, vous autorisez Ficolia à les utiliser pour ajouter ce produit. Vous pouvez les retirer depuis l\'historique.</p>\n', '<p style="margin: 0 4px; font-size: 15px; line-height: 1.4; text-wrap: pretty">' + AUT + '</p>\n', 2)
    return fin_ecran(s, 'Photos envoyées')
def signal(s, n):
    s = un(s, 'En envoyant ces photos, vous autorisez Ficolia à les utiliser pour corriger la fiche.', AUT)
    s = un(s, "texteDuree: avecPhotos ? 'Votre signalement et vos photos servent à corriger la fiche. Ils sont effacés au plus tard au bout de [90] jours.' : 'Votre signalement sert à corriger la fiche. Il est effacé au plus tard au bout de [90] jours.',",
      "// Les photos jointes ont leur propre information, avant d'être prises (JU79-D8, porteuse, 29/12).\n      texteDuree: \"Votre signalement sert à corriger la fiche. Il est effacé au bout de [durée à fixer] au plus. Vous pouvez le retirer avant, depuis l'historique.\",")
    i, j = bloc(s[s.index('{{texteDuree}}'):], '<sc-if value="{{showMsg}}" hint-placeholder-val="{{ true }}">' if '<sc-if value="{{showMsg}}" hint-placeholder-val="{{ true }}">' in s[s.index('{{texteDuree}}'):] else '<sc-if value="{{showMsg}}" hint-placeholder-val="{{ false }}">'); j += s.index('{{texteDuree}}')
    return fin_ecran(etiquette(s[:j] + '\n' + LIEN15 + s[j:], '{{texteDuree}}'), 'Signalement envoyé')
def reglages(s, n):
    # « ECRIS Laction en entier » (porteuse, 29/12) : le bouton dit ce qu'il fait
    s = un(s, 'cursor: pointer">Annuler</button>', 'cursor: pointer">Garder l\'historique</button>')
    s = un(s, 'sc-camel-on-click="{{cancelErase}}" aria-label="Annuler"', 'sc-camel-on-click="{{cancelErase}}" aria-label="Garder l\'historique"')
    s = un(s, 'Les produits consultés, leurs verdicts et les scans en attente seront retirés de ce téléphone.</p>', 'Les produits consultés, leurs verdicts, les scans et les envois en attente seront retirés de ce téléphone.</p>\n' +
      si('resteEnvoi', p17("Effacer l'historique n'efface pas vos envois de nos serveurs. Ensuite, vous ne pourrez plus les retirer depuis l'application : il faudra nous écrire.") + '\n<a href="E5-Envois.dc.html" style="' + SOUL + '; margin: -6px 0">Voir vos envois</a>', 'true'))
    s = un(s, f'{Q}statuts{Q}:{{', f'{Q}envois{Q}:{{{Q}editor{Q}:{Q}enum{Q},{Q}options{Q}:[{Q}Il en reste{Q},{Q}Aucun{Q}],{Q}default{Q}:{Q}Il en reste{Q},{Q}section{Q}:{Q}Vos envois (prototype){Q}}},{Q}statuts{Q}:{{')
    return un(s, '      confirmOn: confirm,', "      confirmOn: confirm,\n      resteEnvoi: this.props.envois !== 'Aucun',")
def historique(s, n):
    defaut = '6' if n in ('E5-Historique', 'E5-Historique-PhotosEnvoyees') else 'Aucun'
    a = '<sc-if value="{{isEmpty}}"'
    entree = ('<!-- « Vos envois » (D-1075 ; JU79-D8, porteuse, 29/12) : seulement s\'il y en a, même si l\'historique est vide. -->\n' + si('aEnvois', '<a href="E5-Envois.dc.html" class="e2-row" style="margin: 0 0 8px 0; min-height: 56px; box-sizing: border-box; padding: 8px 12px 8px 16px; border: 1px solid #E7E1DA; border-radius: 16px; background-color: #FAF8F4; color: #321C31; display: flex; align-items: center; gap: 12px">\n'
      '<span style="flex: 1 1 auto; font-size: 17px; font-weight: 700; line-height: 1.3">Vos envois</span>\n<span style="font-size: 17px; line-height: 1.3; color: #6E5A6B">{{nbEnvois}}</span>\n<svg width="22" height="22" sc-camel-view-box="0 0 24 24" fill="none" stroke="#6E5A6B" stroke-width="1.6" stroke-linecap="square" aria-hidden="true"><path d="M9 5l7 7-7 7"></path></svg>\n</a>\n' + chip('Texte provisoire').replace('align-self: flex-start;', 'display: inline-block; margin: 0 0 6px 8px;')) + '\n')
    s = un(s, a, entree + a)
    # le volet « Photos envoyées » mène à la page ; ses anciens écrans de retrait partent (l'un disait « C'est fait. Vos photos sont effacées de nos serveurs. »)
    i, j = bloc(s, '<sc-if value="{{vEnvoi}}" hint-placeholder-val="{{ false }}">'); b = s[i:j]
    b, k = re.subn(r'<button type="button" sc-camel-on-click="\{\{demanderRetrait\}\}".*?</button>', lambda m: '<a href="E5-Envois.dc.html" style="margin-top: 6px; ' + CONTOUR + '">Voir vos envois</a>', b, flags=re.S)
    if k != 1: raise ValueError('volet')
    s = s[:i] + b + s[j:]
    for v in ('<sc-if value="{{vRetrait}}" hint-placeholder-val="{{ false }}">', '<sc-if value="{{vRetire}}" hint-placeholder-val="{{ false }}">', '<sc-if value="{{envoiFin}}" hint-placeholder-val="{{ false }}">'):
        i, j = bloc(s, v); s = s[:i] + s[j:].lstrip('\n')
    for l in ("      demanderRetrait: function () { self.setState({ volet: 'retrait' }); },\n", "      confirmerRetrait: function () { self.setState({ volet: 'retire', retraitFait: true }); },\n", "      vRetrait: volet === 'retrait',\n", "      vRetire: volet === 'retire',\n", "      envoiFin: d === 10 && !!st.retraitFait,\n", ", retrait: 'Retirer cet envoi ?', retire: 'Envoi retiré'", ', retraitFait: false'): s = un(s, l, '')
    s = un(s, 'envoiActif: d === 10 && !st.retraitFait,', "envoiActif: d === 10,\n      aEnvois: this.props.envois !== 'Aucun', nbEnvois: this.props.envois || '6',")
    s = un(s, "      vFermer: volet !== 'retrait',", '      vFermer: true,')
    return un(s, f'{Q}photos{Q}:{{', f'{Q}envois{Q}:{{{Q}editor{Q}:{Q}enum{Q},{Q}options{Q}:[{Q}Aucun{Q},{Q}1{Q},{Q}6{Q}],{Q}default{Q}:{Q}{defaut}{Q},{Q}section{Q}:{Q}Vos envois (prototype){Q}}},{Q}photos{Q}:{{')
def adapter(dos, ecrire):
    neuf, err = {}, []
    for p in sorted(glob.glob(dos + '/*.dc.html')):
        n = os.path.basename(p)[:-8]; s = open(p, encoding='utf-8', newline='').read()
        f = historique if '{{vRetrait}}' in s else photo if n.startswith('E4-Photo') else signal if n.startswith('E4-Signalement') and 'texteDuree' in s else reglages if n.startswith('E5-Reglages') else None
        if not f: continue
        try: neuf[p] = f(s, n)
        except ValueError as e: err.append(f'{n} : {e}')
    print(len(neuf), 'planches prêtes ;', len(err), 'refusées'); print('\n'.join(err))
    if err or not neuf: sys.exit(1)
    if ecrire:
        for p, s in neuf.items(): open(p, 'w', encoding='utf-8', newline='').write(s)
        print('écrit')
creer(sys.argv[2]) if sys.argv[1] == 'creer' else adapter(sys.argv[2], '--ecrire' in sys.argv)
