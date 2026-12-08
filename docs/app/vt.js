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
  // Grand écran (ordinateur, tablette) ou planche à hauteur fixe : la planche entière, réduite ou agrandie pour tenir.
  // Téléphone : la planche prend la largeur de l'écran et la hauteur disponible ; son contenu défile.
  function ajuster() {
    var vw = window.innerWidth, vh = window.innerHeight - BARRE;
    var entiere = Math.min(vw / L, vh / H);
    var z, h;
    if (fixe || entiere >= 0.9) { z = entiere; h = H; }
    else { z = vw / L; h = Math.max(HMIN, Math.min(H, vh / z)); }
    if (!(z > 0)) { z = 1; h = H; }
    document.documentElement.style.setProperty('--vt-h', h + 'px');
    document.body.style.zoom = String(z);
  }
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
      c.href = FORMULAIRE.replace('{ecran}', encodeURIComponent(ecran()));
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
