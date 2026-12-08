// Version de test (outils/construire-version-test.py) : mise à l'écran et barre d'outils, hors de l'application.
(function () {
  'use strict';
  var FORMULAIRE = null;
  var L = 390, H = 844, BARRE = 52, HMIN = 560;
  var fixe = !!document.querySelector('meta[name="vt-hauteur-fixe"]');
  function ecran() {
    var m = document.querySelector('meta[name="vt-ecran"]');
    return m ? m.getAttribute('content') : document.title;
  }
  // Grand écran (ordinateur, tablette) : la planche entière, réduite ou agrandie pour tenir.
  // Téléphone : la planche prend la largeur de l'écran et la hauteur disponible ; son contenu défile.
  // Téléphone et planche à hauteur fixe (ouverture, accueil) : pleine largeur, taille réelle, calée sur le bas (le texte et
  // le bouton se voient d'emblée ; le haut du ciel sort de l'écran et se retrouve en faisant défiler la page).
  // L'ouverture (meta vt-suivi) part du haut, pour la révélation, puis descend avec la caméra, calée sur l'horloge de la
  // vidéo ; elle est en bas avant que le texte paraisse. Mouvement réduit : pas de vidéo, des fondus ; calée sur le bas
  // d'emblée, sans aucun déplacement. Vidéo absente, en erreur ou pas partie après 8,5 s : calée sur le bas.
  // Dès que la personne fait elle-même défiler la page, plus rien ne la déplace.
  var ancre = false, touche = false, suivi = null;
  var ms = document.querySelector('meta[name="vt-suivi"]');
  if (ms && !(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches)) {
    var q = ms.getAttribute('content').split(' ');
    suivi = { sel: q[0], t0: +q[1], t1: +q[2], debut: Date.now() };
  }
  function ajuster() {
    var vw = window.innerWidth, vh = window.innerHeight - BARRE;
    var entiere = Math.min(vw / L, vh / H);
    var z, h;
    ancre = false;
    if (entiere >= 0.9) { z = entiere; h = H; }
    else if (fixe) { z = vw / L; h = H; ancre = true; }
    else { z = vw / L; h = Math.max(HMIN, Math.min(H, vh / z)); }
    if (!(z > 0)) { z = 1; h = H; ancre = false; }
    document.documentElement.style.setProperty('--vt-h', h + 'px');
    document.body.style.zoom = String(z);
    document.body.style.paddingBottom = ancre ? (BARRE / z) + 'px' : '';
    caler();
  }
  function caler() { if (ancre && !touche && !suivi) window.scrollTo(0, document.documentElement.scrollHeight); }
  function suivre() {
    if (!suivi) return;
    var v = document.querySelector(suivi.sel);
    if ((v && (v.error || v.ended || v.currentTime >= suivi.t1)) || ((!v || v.currentTime === 0) && Date.now() - suivi.debut > 8500)) {
      suivi = null; caler(); return;
    }
    if (v && ancre && !touche) {
      var p = Math.max(0, Math.min(1, (v.currentTime - suivi.t0) / (suivi.t1 - suivi.t0)));
      window.scrollTo(0, p * p * (3 - 2 * p) * (document.documentElement.scrollHeight - window.innerHeight));
    }
    window.requestAnimationFrame(suivre);
  }
  if (suivi) window.requestAnimationFrame(suivre);
  // Un toucher (« Continuer ») n'est pas un défilement : seuls le glissé, la molette et les touches de défilement comptent.
  ['touchmove', 'wheel'].forEach(function (t) { window.addEventListener(t, function () { touche = true; }, { passive: true }); });
  window.addEventListener('keydown', function (e) {
    if (['ArrowDown', 'ArrowUp', 'PageDown', 'PageUp', 'Home', 'End', ' '].indexOf(e.key) >= 0) touche = true;
  });
  [300, 1000, 2000].forEach(function (d) { window.setTimeout(caler, d); });
  function barre() {
    if (document.getElementById('vt-barre')) return;
    var b = document.createElement('nav');
    b.id = 'vt-barre';
    b.setAttribute('aria-label', 'Outils du test');
    var p = document.createElement('a');
    p.href = '../index.html#parcours';
    p.textContent = 'Parcours du test';
    var c = document.createElement('a');
    c.textContent = 'Commenter cet écran';
    if (FORMULAIRE) {
      c.href = FORMULAIRE.replace('ECRAN', encodeURIComponent(ecran()));
      c.target = '_blank';
      c.rel = 'noopener';
    } else {
      c.href = '#';
      c.addEventListener('click', function (e) {
        e.preventDefault();
        window.alert("Le formulaire de commentaires n'est pas encore relié à cette version.");
      });
    }
    b.appendChild(p);
    b.appendChild(c);
    document.documentElement.appendChild(b);
  }
  function demarrer() { ajuster(); barre(); }
  window.addEventListener('resize', ajuster);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', demarrer); else demarrer();
  window.setInterval(function () { if (!document.getElementById('vt-barre')) barre(); }, 1000);
})();
