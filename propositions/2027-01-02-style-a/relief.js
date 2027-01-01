// Style A, sur les écrans du 02/01/2027 (fond de la liste d'ingrédients aligné). Essai : aucune source modifiée.
// Deuxième essai (28/12), après « trop bombé, trop d'ombre » : trois versions plus calmes, posées sur une planche déjà affichée.
// window.__V : 'A' relief sur la carte du verdict, le reste à plat avec un trait fin ; 'B' relief sur la carte du verdict, ombre
// très légère ailleurs ; 'C' aucun relief, ombre très légère partout. Brouillon pour les captures : aucune source n'est modifiée.
(() => {
  const V = { A: { carte: 'none', bord: '1px solid #E7E1DA', petit: 'none', nav: '0 4px 14px rgba(50,28,49,.06)', cartes: false, relief: true },
              B: { carte: '0 2px 8px rgba(50,28,49,.07)', bord: '1px solid rgba(231,225,218,.7)', petit: '0 1px 4px rgba(50,28,49,.08)', nav: '0 4px 14px rgba(50,28,49,.08)', cartes: true, relief: true },
              C: { carte: '0 2px 8px rgba(50,28,49,.07)', bord: '1px solid rgba(231,225,218,.7)', petit: '0 1px 4px rgba(50,28,49,.08)', nav: '0 4px 14px rgba(50,28,49,.08)', cartes: true, relief: false } }[window.__V];
  const B = 'rgb(255, 255, 255)', C = 'rgb(250, 248, 244)', L = 'rgb(231, 225, 218)', A = 'rgb(76, 41, 68)', T = 'rgb(110, 90, 107)', VIG = '#F5F1EB';
  const met = (e, o) => { for (const k in o) e.style.setProperty(k, o[k], 'important'); }, cs = e => getComputedStyle(e);
  const infos = [...document.querySelectorAll('body *')].filter(e => (!e.closest('svg') || e.tagName === 'svg') && e.getBoundingClientRect().width > 0 && e.getBoundingClientRect().height > 0).map(e => { const s = cs(e), r = e.getBoundingClientRect(); return { e, w: r.width, h: r.height, bg: s.backgroundColor, bt: parseFloat(s.borderTopWidth), bb: parseFloat(s.borderBottomWidth), bl: parseFloat(s.borderLeftWidth), cT: s.borderTopColor, cB: s.borderBottomColor, ray: parseFloat(s.borderTopLeftRadius) || 0, touche: /^(A|BUTTON)$/.test(e.tagName), nav: !!e.closest('nav'), verdict: !!e.closest('section[aria-label="Verdict"]') }; });
  const racine = infos.find(i => i.w === 390 && i.h === 844), cartes = new Set();
  // les animations et images de la figue ont un fond blanc : ces écrans restent blancs, sinon un rectangle se voit
  const figue = [...document.querySelectorAll('video, img')].some(m => { let e = m, r = m.getBoundingClientRect(); while (e && !r.width && e.parentElement) { e = e.parentElement; r = e.getBoundingClientRect(); } return r.width > 150 && r.width <= 390 && r.height > 100 && cs(e).display !== 'none' && r.height < 844; });
  if (racine && (racine.bg === B || racine.bg === 'rgb(250, 250, 250)') && !figue) met(racine.e, { background: '#FAF8F4' });
  for (const i of infos) {
    const { e } = i; if (i === racine) continue;
    if (e.tagName === 'NAV') { met(e, { background: '#FFFFFF', border: V.bord, 'box-shadow': V.nav }); continue; }
    if (i.nav) continue;
    // « Évaluation incomplète » n'est pas un résultat : ni couleur, ni relief
    if (e.matches('section[aria-label="Verdict"]') && (i.bg === B || i.bg === C || i.bg === 'rgba(0, 0, 0, 0)')) { met(e, { background: '#FFFFFF', border: '1px solid #9A8C96', 'border-radius': '28px', 'box-shadow': 'none' }); continue; }
    if (e.matches('section[aria-label="Verdict"]')) { met(e, { border: '0', 'border-radius': '28px', 'box-shadow': V.relief ? '0 8px 18px rgba(50,28,49,.12), inset 0 -5px 10px rgba(50,28,49,.10), inset 0 4px 8px rgba(255,255,255,' + (cs(e).color === B ? '.16' : '.32') + ')' : '0 2px 8px rgba(50,28,49,.08)' }); continue; }
    if (i.verdict) continue;
    if (/^(INPUT|TEXTAREA)$/.test(e.tagName)) { met(e, { border: '1px solid #9A8C96', 'border-radius': '18px', background: '#FFFFFF' }); continue; }
    if (i.bg === B && i.w >= 380) { if (!figue) met(e, { background: '#FAF8F4' }); continue; }
    const contour = i.bt > 0 && i.bl > 0 && (i.cT === L || i.cT === T), clair = i.bg === B || i.bg === C;
    if (contour && clair && i.w <= 52 && i.h <= 52 && i.touche) { met(e, { width: '48px', height: '48px', margin: (48 - i.w) / -2 + 'px', border: V.bord, background: '#FFFFFF', 'box-shadow': V.petit }); continue; }
    if (contour && clair && i.w <= 70 && i.h <= 70) { met(e, { border: '0', background: VIG }); continue; }
    if (contour && clair && i.cT === L && i.w > 300 && i.h > 120 && e.querySelector(':scope svg[role="img"][aria-label^="Photo"]') && !e.querySelector('h2,b,a,button') && !/\S/.test(e.innerText || '')) { met(e, { border: V.bord, background: '#FFFFFF', 'box-shadow': V.carte }); [...e.children].forEach(c => { if (cs(c).borderTopLeftRadius.startsWith('999')) met(c, { background: 'transparent' }); }); continue; }
    if (contour && clair && i.touche && i.ray > 100) { met(e, { background: '#FFFFFF', 'min-height': Math.max(48, i.h) + 'px', border: '1px solid #9A8C96', 'box-shadow': 'none' }); continue; }
    if (contour && clair && ((i.w > 200 && i.h >= 44) || (i.w > 90 && i.h >= 80))) { met(e, { border: i.cT === T ? '1px solid #9A8C96' : V.bord, background: '#FFFFFF', 'border-radius': Math.min(28, Math.max(20, i.ray)) + 'px', 'box-shadow': i.cT === T ? 'none' : V.carte }); cartes.add(e); continue; }
    if (i.touche && i.h >= 40 && i.h < 48) met(e, { 'min-height': '48px' });
  }
  // la carte du produit : une seule surface blanche, la photo et le nom ensemble, sans trait ni changement de fond
  for (const c of cartes) for (const p of c.querySelectorAll(':scope > div')) { const s = cs(p), r = p.getBoundingClientRect(); if ((r.width > 300 && r.height > 60 && s.backgroundColor === C) || p.querySelector(':scope > svg[role="img"][aria-label^="Photo"]')) { met(p, { background: '#FFFFFF', 'border-bottom': '0' }); [...p.children].forEach(x => { if (parseFloat(cs(x).borderTopLeftRadius) > 40) met(x, { background: 'transparent' }); }); if (p.nextElementSibling) met(p.nextElementSibling, { 'border-top': '0' }); } }
  if (V.cartes && /Rechercher|Recherche|Historique/.test(document.title)) for (const i of infos) { let p = i.e.parentElement, dans = false; while (p) { if (cartes.has(p)) { dans = true; break; } p = p.parentElement; }
    if (!i.nav && !dans && i.w > 280 && i.h >= 64 && i.h < 220 && i.bl === 0 && ((i.bb > 0 && i.cB === L) || (i.bt > 0 && i.cT === L)) && i.e.querySelector('svg')) met(i.e, { border: V.bord, background: '#FFFFFF', 'border-radius': '20px', 'box-shadow': V.carte, margin: '0 0 8px 0', padding: '6px 12px' }); }
})();
