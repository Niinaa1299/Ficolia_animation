// Le style argile (« 9 · Claymorphisme, couleurs du prototype », choisi le 26/12) posé sur une planche déjà affichée.
// Brouillon pour les captures : il restyle le rendu, il ne modifie aucune source. Valeurs reprises de
// propositions/2026-12-26-styles-ecran-produit/generer-trois-styles-prototype.py. Zones à toucher : 48 px au moins (25/12).
(() => {
  const B = 'rgb(255, 255, 255)', C = 'rgb(250, 248, 244)', L = 'rgb(231, 225, 218)', A = 'rgb(76, 41, 68)', T = 'rgb(110, 90, 107)';
  const RELIEF = '0 10px 18px rgba(50,28,49,.10), inset 0 -8px 12px rgba(231,225,218,.9), inset 0 8px 12px #FFFFFF';
  const PETIT = '0 6px 12px rgba(50,28,49,.12), inset 0 -5px 8px rgba(231,225,218,.9), inset 0 5px 8px #FFFFFF';
  const CREUX = 'inset 0 6px 12px rgba(50,28,49,.12), inset 0 -6px 12px rgba(255,255,255,.8)';
  const PRUNE = '0 10px 18px rgba(50,28,49,.22), inset 0 -6px 10px rgba(0,0,0,.28), inset 0 6px 10px rgba(255,255,255,.18)';
  const met = (e, o) => { for (const k in o) e.style.setProperty(k, o[k], 'important'); };
  const cs = e => getComputedStyle(e), tous = [...document.querySelectorAll('body *')].filter(e => !e.closest('svg') || e.tagName === 'svg');
  const vus = tous.filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; });
  const infos = vus.map(e => { const s = cs(e), r = e.getBoundingClientRect(); return { e, w: r.width, h: r.height, bg: s.backgroundColor, bt: parseFloat(s.borderTopWidth), bb: parseFloat(s.borderBottomWidth), bl: parseFloat(s.borderLeftWidth), cT: s.borderTopColor, cB: s.borderBottomColor, cL: s.borderLeftColor, ray: parseFloat(s.borderTopLeftRadius) || 0, touche: /^(A|BUTTON)$/.test(e.tagName), nav: !!e.closest('nav'), verdict: !!e.closest('section[aria-label="Verdict"]'), note: !!e.closest('[role="note"],[role="dialog"]'), pos: s.position }; });
  const racine = infos.find(i => i.w === 390 && i.h === 844);
  const cartes = new Set();
  if (racine && racine.bg === B) met(racine.e, { background: '#FAF8F4' });
  for (const i of infos) {
    const { e } = i; if (i === racine) continue;
    if (e.tagName === 'NAV') { met(e, { background: '#FFFFFF', border: '0', 'border-radius': '32px', 'box-shadow': '0 12px 24px rgba(50,28,49,.12), inset 0 -8px 14px rgba(231,225,218,.9), inset 0 8px 14px #FFFFFF' }); continue; }
    if (i.nav) { if (i.bg === A) met(e, { 'box-shadow': 'inset 0 -5px 8px rgba(0,0,0,.25), inset 0 5px 8px rgba(255,255,255,.2)' }); continue; }
    if (e.matches('section[aria-label="Verdict"]')) { met(e, { border: '0', 'border-radius': '30px', 'box-shadow': '0 12px 22px rgba(50,28,49,.14)' }); continue; }
    if (i.verdict) continue;
    if (/^(INPUT|TEXTAREA)$/.test(e.tagName)) { met(e, { border: '0', 'border-radius': '24px', background: '#FFFFFF', 'box-shadow': 'inset 0 4px 10px rgba(50,28,49,.25)' }); continue; }
    if (i.bg === A && i.w >= 380) { met(e, { 'box-shadow': 'inset 0 8px 14px rgba(255,255,255,.08)' }); continue; }
    if (i.bg === A && i.touche) { met(e, { 'box-shadow': PRUNE, border: '0' }); continue; }
    if (i.bg === B && i.w >= 380) { met(e, { background: '#FAF8F4' }); continue; }                                   // feuille sous le bandeau
    const contour = i.bt > 0 && i.bl > 0 && (i.cT === L || i.cT === T), clair = i.bg === B || i.bg === C;
    if (contour && clair && i.w <= 52 && i.h <= 52 && i.touche) { const m = (48 - i.w) / -2; met(e, { width: '48px', height: '48px', margin: m + 'px', border: '0', background: '#FFFFFF', 'border-radius': '18px', 'box-shadow': PETIT }); continue; }
    if (contour && clair && i.w <= 70 && i.h <= 70) { met(e, { border: '0', background: '#F3EFEA', 'border-radius': '18px', 'box-shadow': CREUX }); continue; } // vignettes
    if (contour && clair && i.cT === L && i.w > 300 && i.h > 120 && e.querySelector(':scope svg[role="img"][aria-label^="Photo"]') && !e.querySelector('h2,b,a,button') && !/\S/.test(e.innerText || '')) { met(e, { border: '0', background: '#F3EFEA', 'border-radius': '30px', 'box-shadow': CREUX }); [...e.children].forEach(c => { if (cs(c).borderTopLeftRadius.startsWith('999')) met(c, { background: 'transparent' }); }); continue; }
    if (contour && clair && i.touche && i.ray > 100) { met(e, { border: '0', background: '#FFFFFF', 'min-height': Math.max(48, i.h) + 'px', 'box-shadow': i.w > 200 ? RELIEF : PETIT }); continue; } // boutons bordés
    if (contour && clair && i.w > 200 && i.h >= 44) { met(e, { border: '0', background: '#FFFFFF', 'border-radius': Math.min(28, Math.max(24, i.ray)) + 'px', 'box-shadow': RELIEF }); if (i.touche) met(e, { 'min-height': Math.max(56, i.h) + 'px' }); cartes.add(e); continue; }
    if (contour && clair && i.w > 90 && i.h >= 80) { met(e, { border: '0', background: '#FFFFFF', 'border-radius': '24px', 'box-shadow': RELIEF }); cartes.add(e); continue; } // cases
    if (i.bg === 'rgb(227, 237, 248)' && i.w > 200) { met(e, { 'border-radius': '24px', 'box-shadow': '0 8px 16px rgba(43,92,143,.12)' }); continue; } // information
    if (i.touche && i.bg.startsWith('rgba(255, 247, 240')) { met(e, { 'box-shadow': '0 8px 14px rgba(0,0,0,.35), inset 0 -5px 8px rgba(0,0,0,.3), inset 0 5px 8px rgba(255,255,255,.16)' }); continue; } // sur le scanner
    if (i.touche && i.h >= 40 && i.h < 48) met(e, { 'min-height': '48px' });
  }
  // la photo dans la carte du produit : un creux, sans rond blanc
  for (const c of cartes) for (const p of c.querySelectorAll(':scope > div')) { const s = cs(p), r = p.getBoundingClientRect(); if (r.width > 300 && r.height > 60 && s.backgroundColor === C || p.querySelector(':scope > svg[role="img"][aria-label^="Photo"]')) { met(p, { background: '#F3EFEA', 'border-bottom': '0', margin: '10px 10px 0 10px', 'border-radius': '20px', 'box-shadow': CREUX }); [...p.children].forEach(x => { if (parseFloat(cs(x).borderTopLeftRadius) > 40) met(x, { background: 'transparent' }); }); if (p.nextElementSibling) met(p.nextElementSibling, { 'border-top': '0' }); } }
  // les lignes d'une liste deviennent des cartes (résultats, historique) ; dans une carte, elles restent des lignes
  for (const i of infos) { const { e } = i; if (i.nav || i.verdict || i.note) continue; let p = e.parentElement, dans = false; while (p) { if (cartes.has(p)) { dans = true; break; } p = p.parentElement; }
    const ligne = i.w > 280 && i.h >= 64 && i.h < 220 && i.bl === 0 && ((i.bb > 0 && i.cB === L) || (i.bt > 0 && i.cT === L)) && !dans && e.querySelector('svg');
    if (ligne && document.title.match(/Rechercher|Recherche|Historique/)) met(e, { border: '0', background: '#FFFFFF', 'border-radius': '26px', 'box-shadow': RELIEF, margin: '0 0 10px 0', padding: '8px 14px', 'min-height': '0' }); }
})();
