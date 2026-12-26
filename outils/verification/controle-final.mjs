#!/usr/bin/env node
// Contrôle final du prototype (tâche 3.25, PR-3.7) : rend chaque planche et relève, sans rien modifier,
//   A. au rendu par défaut : erreurs, contrastes du texte, zones à toucher (au moins 48 × 48 px, décision de la
//      porteuse du 25/12/2026, 19 h 42), texte déjà coupé ;
//   B. en texte très grand (200 %) : le réglage « texte » de la planche quand elle l'a (« Très grand (200 %) ») ;
//      sinon une simulation (toutes les tailles de police et les interlignes en px doublés) ; texte coupé ou
//      sorti de l'écran, en plus de ce qui l'était déjà en A ; une capture par planche ;
//   C. avec « réduire les animations » demandé par le téléphone (prefers-reduced-motion: reduce), réglages par
//      défaut : animations CSS qui déplacent encore quelque chose, vidéos qui jouent, écran qui change ;
//      et, si la planche a le réglage « animation » ou « mouvement », la même chose avec sa valeur réduite.
//
// Usage, depuis la racine du dépôt :
//   node outils/verification/controle-final.mjs <dossier-de-sortie> [source.dc.html ...]
// Sans source : toutes les planches de prototype/sources/project/. Écrit <sortie>/resultats.json et les captures
// <sortie>/grand/<planche>.png (390 × 844 ou la taille de la planche, échelle 1).
//
// Écrit le 26/12/2026 pour PR-3.7. Calqué sur outils/rendre.mjs et outils/rendre-reglage.mjs (même moteur, même
// façon d'imposer un réglage, sur une copie en mémoire).
//
// Limites, à dire avec chaque résultat :
// - une reconstitution du rendu, pas le canevas ; un seul état par planche (ses réglages par défaut), les autres
//   états d'un gabarit ne sont pas rendus ;
// - contraste : couleur du texte contre le premier fond uni de ses ancêtres (les fonds semi-transparents sont
//   composés, l'opacité des ancêtres est appliquée) ; un texte posé sur une image, une vidéo, un dégradé ou un
//   élément voisin positionné par-dessus n'est pas mesuré, il est compté à part ;
// - zones à toucher : liens, boutons, champs, rôles interactifs et éléments au curseur « main » ; la zone mesurée
//   est la boîte de l'élément (marges intérieures comprises), pas une zone élargie invisible ; un lien dans une
//   phrase est compté à part (exception du critère WCAG 2.5.8) ;
// - texte agrandi simulé : le téléphone agrandit le texte de l'application, pas forcément de la même façon ; seul
//   ce qui se mesure est relevé (débordement, texte coupé), pas les chevauchements : ils se voient sur les captures ;
// - mouvement : seules les animations du navigateur (CSS, Web Animations) sont analysées ; une animation menée
//   en JavaScript image par image ne se voit que par « l'écran change », qui compte aussi les fondus (permis).
import fs from 'fs';
import path from 'path';
import http from 'http';
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const [, , sortie, ...args] = process.argv;
if (!sortie) { console.error('usage : controle-final.mjs <dossier-de-sortie> [source.dc.html ...]'); process.exit(2); }
const racine = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..', '..');
const runtime = path.join(racine, 'outils', 'runtime');
const dossier = path.join(racine, 'prototype', 'sources', 'project');
const sources = args.length ? args.map(a => path.resolve(a)) : fs.readdirSync(dossier).filter(f => f.endsWith('.dc.html')).sort().map(f => path.join(dossier, f));
const MOTEUR = ['react.production.min.js', 'react-dom.production.min.js', 'support.js'];
fs.mkdirSync(path.join(sortie, 'grand'), { recursive: true });

const pages = new Map();
const serveur = http.createServer((req, res) => {
  const nom = decodeURIComponent(req.url.slice(1).split('?')[0]);
  if (pages.has(nom)) { res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return res.end(pages.get(nom)); }
  if (MOTEUR.includes(nom)) { res.writeHead(200, { 'Content-Type': 'text/javascript' }); return res.end(fs.readFileSync(path.join(runtime, nom))); }
  if (nom.startsWith('assets/') && !nom.includes('..')) {
    const f = path.join(dossier, nom);
    if (fs.existsSync(f)) { res.writeHead(200); return res.end(fs.readFileSync(f)); }
  }
  res.writeHead(404); res.end();
});
await new Promise(r => serveur.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${serveur.address().port}/`;

function reglage(html, k, val) {
  const re = new RegExp(`(&quot;${k}&quot;:\\{[^}]*?&quot;default&quot;:)(&quot;[^&]*&quot;|true|false)`);
  if (!re.test(html)) return null;
  const enc = (val === true || val === false) ? String(val) : `&quot;${val}&quot;`;
  return html.replace(re, `$1${enc}`);
}
function options(html, k) {
  const i = html.indexOf(`&quot;${k}&quot;:{`); if (i < 0) return null;
  const m = html.slice(i, i + 2000).match(/&quot;options&quot;:\[(.*?)\]/); if (!m) return null;
  return m[1].split('&quot;,&quot;').map(s => s.replace(/&quot;/g, ''));
}

// ---- mesures dans la page ----
const MESURE_A = () => {
  const parse = c => { const m = c && c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[\s,\/]+/).filter(Boolean).map(Number); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
  const over = (f, b) => ({ r: f.r * f.a + b.r * (1 - f.a), g: f.g * f.a + b.g * (1 - f.a), b: f.b * f.a + b.b * (1 - f.a), a: 1 });
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const hex = c => '#' + [c.r, c.g, c.b].map(v => Math.round(v).toString(16).padStart(2, '0')).join('').toUpperCase();
  const visible = el => { for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity === 0) return false; } return true; };
  const contraste = [], nonMesure = []; const vus = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n; (n = w.nextNode());) {
    const t = n.textContent.replace(/\s+/g, ' ').trim(); if (!t || /^\{\{.*\}\}$/.test(t)) continue;
    const el = n.parentElement; if (!el || el.closest('svg,script,style,noscript,title')) continue;
    const rg = document.createRange(); rg.selectNodeContents(n); const r = rg.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    if (!visible(el)) continue;
    const cs = getComputedStyle(el); let fg = parse(cs.color); if (!fg) continue;
    let couches = [], complexe = null, opa = 1;
    for (let e = el; e; e = e.parentElement) {
      const s = getComputedStyle(e);
      if (s.backgroundImage && s.backgroundImage !== 'none') { complexe = 'fond en image ou dégradé'; break; }
      if (['IMG', 'VIDEO', 'CANVAS'].includes(e.tagName)) { complexe = 'sur une image'; break; }
      const b = parse(s.backgroundColor);
      if (b && b.a > 0) { couches.push(b); if (b.a >= 1) break; }
      else opa *= +s.opacity;
    }
    const desactive = !!el.closest('[aria-disabled="true"],[disabled]');
    const cle = t + '|' + cs.color;
    if (complexe) { if (!vus.has('n' + cle)) { vus.add('n' + cle); nonMesure.push({ texte: t.slice(0, 70), raison: complexe }); } continue; }
    let bg = { r: 255, g: 255, b: 255, a: 1 }; for (const c of couches.reverse()) bg = over(c, bg);
    fg = over({ ...fg, a: fg.a * opa }, bg);
    const px = parseFloat(cs.fontSize), gras = +cs.fontWeight >= 700, grand = px >= 24 || (px >= 18.66 && gras);
    const rt = ratio(fg, bg);
    if (rt < 4.5 && !vus.has(cle)) { vus.add(cle); contraste.push({ texte: t.slice(0, 70), fg: hex(fg), bg: hex(bg), ratio: Math.round(rt * 100) / 100, px, poids: +cs.fontWeight, grand, desactive }); }
  }
  // zones à toucher
  const sel = 'a[href],button,input:not([type=hidden]),select,textarea,[role=button],[role=link],[role=switch],[role=tab],[role=checkbox],[role=radio],[tabindex]:not([tabindex="-1"])';
  const cands = new Set([...document.querySelectorAll(sel)]);
  for (const e of document.querySelectorAll('body *')) { if (e.closest('svg') && e.tagName !== 'svg') continue; const s = getComputedStyle(e); if (s.cursor === 'pointer' && (!e.parentElement || getComputedStyle(e.parentElement).cursor !== 'pointer')) cands.add(e); }
  const cibles = []; const boites = new Set();
  for (const e of cands) {
    if (!visible(e)) continue; const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    const k = [r.x, r.y, r.width, r.height].map(Math.round).join(','); if (boites.has(k)) continue; boites.add(k);
    const s = getComputedStyle(e);
    const lab = (e.getAttribute('aria-label') || e.innerText || e.getAttribute('title') || e.getAttribute('placeholder') || e.tagName).replace(/\s+/g, ' ').trim().slice(0, 50);
    const parent = e.parentElement; const dansTexte = s.display === 'inline' && parent && parent.innerText.replace(/\s+/g, ' ').trim().length > (e.innerText || '').trim().length + 3;
    const desactive = e.getAttribute('aria-disabled') === 'true' || e.disabled;
    if (r.width < 47.5 || r.height < 47.5) cibles.push({ libelle: lab, l: Math.round(r.width), h: Math.round(r.height), dansTexte, desactive, balise: e.tagName.toLowerCase() });
  }
  return { contraste, nonMesure, cibles, nbCibles: boites.size };
};

const MESURE_COUPE = () => {
  const vw = innerWidth; const out = [];
  const lab = e => (e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 60);
  const defile = e => { for (let a = e.parentElement; a; a = a.parentElement) { const s = getComputedStyle(a); if (/(auto|scroll)/.test(s.overflowX)) return true; } return false; };
  for (const e of document.querySelectorAll('body *')) {
    if (e.closest('svg')) continue; const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') continue;
    const aTexte = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (aTexte) { const r = e.getBoundingClientRect(); if ((r.right > vw + 1 || r.left < -1) && r.width > 0 && !defile(e)) out.push({ type: 'sort de l\'écran', texte: lab(e) }); }
    if (s.textOverflow === 'ellipsis' && e.scrollWidth > e.clientWidth + 1) out.push({ type: 'points de suspension', texte: lab(e) });
    if (s.webkitLineClamp && s.webkitLineClamp !== 'none' && e.scrollHeight > e.clientHeight + 1) out.push({ type: 'nombre de lignes limité', texte: lab(e) });
    if (/(hidden|clip)/.test(s.overflowY + s.overflowX) && lab(e)) {
      const h = /(hidden|clip)/.test(s.overflowY) && e.scrollHeight > e.clientHeight + 2, l = /(hidden|clip)/.test(s.overflowX) && e.scrollWidth > e.clientWidth + 2;
      if (h || l) out.push({ type: h ? 'coupé en hauteur' : 'coupé en largeur', texte: lab(e), de: Math.max(e.scrollHeight - e.clientHeight, e.scrollWidth - e.clientWidth) });
    }
  }
  const vus = new Set(); return out.filter(o => { const k = o.type + o.texte; if (vus.has(k)) return false; vus.add(k); return true; });
};

const DOUBLER = () => {
  const els = [...document.querySelectorAll('body *')].filter(e => !e.closest('svg'));
  const v = els.map(e => { const s = getComputedStyle(e); return [parseFloat(s.fontSize), s.lineHeight]; });
  els.forEach((e, i) => { e.style.setProperty('font-size', (v[i][0] * 2) + 'px', 'important'); if (/px$/.test(v[i][1])) e.style.setProperty('line-height', (parseFloat(v[i][1]) * 2) + 'px', 'important'); });
};

const MOUVEMENT = () => {
  const MOV = /^(transform|translate|scale|rotate|offset|left|top|right|bottom|margin|inset|x|y|cx|cy|d|strokeDashoffset|stroke-dashoffset)/i;
  const anim = [];
  for (const a of document.getAnimations()) {
    if (a.playState !== 'running') continue;
    let props = []; try { props = [...new Set(a.effect.getKeyframes().flatMap(k => Object.keys(k)).filter(p => !['offset', 'easing', 'composite', 'computedOffset'].includes(p)))]; } catch (e) {}
    const t = a.effect && a.effect.target; const nom = t ? (t.getAttribute && (t.getAttribute('class') || t.id) || t.tagName) : '?';
    const bouge = props.some(p => MOV.test(p));
    anim.push({ nom: a.animationName || String(nom).slice(0, 40), props: props.join(','), bouge });
  }
  const videos = [...document.querySelectorAll('video')].filter(v => !v.paused && !v.ended && v.readyState > 1).map(v => (v.currentSrc || '').split('/').pop());
  return { anim, videos };
};

async function rendre(browser, src, html, opt = {}) {
  const nom = `${opt.tag || 'p'}-${Math.random().toString(36).slice(2)}-${path.basename(src)}`;
  pages.set(nom, html);
  const m = html.match(/&quot;\$preview&quot;:\{&quot;width&quot;:(\d+),&quot;height&quot;:(\d+)/);
  const w = m ? +m[1] : 390, h = m ? +m[2] : 844;
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, reducedMotion: opt.reduce ? 'reduce' : 'no-preference' });
  const page = await ctx.newPage(); const errs = [];
  page.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  page.on('console', c => { if (c.type() === 'error' && !/\{\{.*\}\}/.test(c.text()) && !/fonts\.g|Failed to load resource/.test(c.text())) errs.push(c.text().slice(0, 160)); });
  await page.goto(base + encodeURIComponent(nom));
  await page.waitForTimeout(opt.attente || 2500);
  return { page, ctx, errs, done: async () => { await ctx.close(); pages.delete(nom); } };
}

async function controler(browser, src) {
  const nomP = path.basename(src).replace(/\.dc\.html$/, '');
  let html0 = fs.readFileSync(src, 'utf8');
  if (!html0.includes('<script src="./support.js"></script>')) return { planche: nomP, ignoree: true };
  html0 = html0.replace('<script src="./support.js"></script>', MOTEUR.map(f => `<script src="/${f}"></script>`).join('\n'));
  const res = { planche: nomP };
  // A
  let r = await rendre(browser, src, html0, { tag: 'a' });
  Object.assign(res, await r.page.evaluate(MESURE_A)); res.coupeA = await r.page.evaluate(MESURE_COUPE); res.erreurs = r.errs; await r.done();
  // B
  const optT = options(html0, 'texte');
  const v200 = optT && optT.find(o => /200/.test(o));
  const htmlB = v200 ? reglage(html0, 'texte', v200) : null;
  res.grandMode = htmlB ? 'réglage de la planche (200 %)' : 'simulation (polices doublées)';
  r = await rendre(browser, src, htmlB || html0, { tag: 'b' });
  if (!htmlB) { await r.page.evaluate(DOUBLER); await r.page.waitForTimeout(700); }
  const cB = await r.page.evaluate(MESURE_COUPE);
  const dejaA = new Set(res.coupeA.map(o => o.type + o.texte)); res.coupeB = cB.filter(o => !dejaA.has(o.type + o.texte));
  await r.page.screenshot({ path: path.join(sortie, 'grand', nomP + '.png') }); res.erreursB = r.errs; await r.done();
  // C
  r = await rendre(browser, src, html0, { tag: 'c', reduce: true, attente: 2200 });
  const s1 = await r.page.screenshot(); res.mouvementReduit = await r.page.evaluate(MOUVEMENT); await r.page.waitForTimeout(900);
  const s2 = await r.page.screenshot(); res.mouvementReduit.ecranChange = !s1.equals(s2); await r.done();
  for (const [k, re] of [['animation', /Image fixe/], ['mouvement', /Réduit/]]) {
    const o = options(html0, k); const v = o && o.find(x => re.test(x));
    if (!v) continue;
    r = await rendre(browser, src, reglage(html0, k, v), { tag: 'd', reduce: true, attente: 2200 });
    const t1 = await r.page.screenshot(); const mv = await r.page.evaluate(MOUVEMENT); await r.page.waitForTimeout(900); const t2 = await r.page.screenshot();
    res.mouvementReglage = { reglage: `${k} = ${v}`, ...mv, ecranChange: !t1.equals(t2) }; await r.done();
  }
  return res;
}

const browser = await chromium.launch();
const resultats = []; let i = 0; const N = +(process.env.PARALLELE || 5);
async function ouvrier() { while (i < sources.length) { const src = sources[i++]; try { const x = await controler(browser, src); resultats.push(x); process.stdout.write(`${resultats.length}/${sources.length} ${x.planche}\n`); } catch (e) { resultats.push({ planche: path.basename(src), echec: String(e).slice(0, 200) }); } } }
await Promise.all(Array.from({ length: N }, ouvrier));
resultats.sort((a, b) => a.planche.localeCompare(b.planche));
fs.writeFileSync(path.join(sortie, 'resultats.json'), JSON.stringify(resultats, null, 1));
await browser.close(); serveur.close();
console.log('fini :', resultats.length, 'planches →', path.join(sortie, 'resultats.json'));
