// Passe complémentaire pour la revue d'accessibilité (26/12) : noms accessibles, titres, images, langue, vidéos.
import fs from 'fs'; import path from 'path'; import http from 'http'; import { createRequire } from 'module';
const require = createRequire(import.meta.url); const { chromium } = require('playwright');
const racine = process.cwd(); const runtime = path.join(racine, 'outils', 'runtime'); const dossier = path.join(racine, 'prototype', 'sources', 'project');
const MOTEUR = ['react.production.min.js', 'react-dom.production.min.js', 'support.js'];
const sources = fs.readdirSync(dossier).filter(f => f.endsWith('.dc.html')).sort();
const pages = new Map();
const srv = http.createServer((q, r) => { const n = decodeURIComponent(q.url.slice(1).split('?')[0]);
  if (pages.has(n)) { r.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return r.end(pages.get(n)); }
  if (MOTEUR.includes(n)) { r.writeHead(200, { 'Content-Type': 'text/javascript' }); return r.end(fs.readFileSync(path.join(runtime, n))); }
  if (n.startsWith('assets/')) { const f = path.join(dossier, n); if (fs.existsSync(f)) { r.writeHead(200); return r.end(fs.readFileSync(f)); } }
  r.writeHead(404); r.end(); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const base = `http://127.0.0.1:${srv.address().port}/`;
const browser = await chromium.launch(); const out = []; let i = 0;
async function w() { while (i < sources.length) { const s = sources[i++];
  let html = fs.readFileSync(path.join(dossier, s), 'utf8').replace('<script src="./support.js"></script>', MOTEUR.map(f => `<script src="/${f}"></script>`).join('\n'));
  pages.set(s, html); const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
  await p.goto(base + encodeURIComponent(s)); await p.waitForTimeout(2300);
  const r = await p.evaluate(() => {
    const nom = e => { const l = e.getAttribute('aria-label'); if (l && l.trim()) return l; const lb = e.getAttribute('aria-labelledby'); if (lb) { const t = lb.split(/\s+/).map(id => document.getElementById(id)).filter(Boolean).map(x => x.innerText).join(' ').trim(); if (t) return t; } const t = (e.innerText || '').trim(); if (t) return t; const im = e.querySelector('img[alt]'); if (im && im.alt.trim()) return im.alt; return e.getAttribute('title') || ''; };
    const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden'; };
    const sansNom = [...document.querySelectorAll('a[href],button,[role=button],[role=switch],[role=link],input,select,textarea')].filter(vis).filter(e => { if (['INPUT','SELECT','TEXTAREA'].includes(e.tagName)) { const id = e.id; return !(e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || (id && document.querySelector(`label[for="${id}"]`)) || e.closest('label')); } return !nom(e); }).map(e => e.outerHTML.slice(0, 120));
    const imgs = [...document.querySelectorAll('img')].filter(vis).filter(e => !e.hasAttribute('alt') && !e.closest('[aria-hidden="true"]')).map(e => (e.getAttribute('src') || '').slice(-30));
    const svgs = [...document.querySelectorAll('svg')].filter(vis).filter(e => !e.closest('[aria-hidden="true"]') && e.getAttribute('aria-hidden') !== 'true' && !e.getAttribute('role') && !e.getAttribute('aria-label') && !e.closest('a,button,[role=img],[aria-label]')).length;
    const videos = [...document.querySelectorAll('video')].map(v => ({ cache: !!v.closest('[aria-hidden="true"]') || v.getAttribute('aria-hidden') === 'true', boucle: v.loop, autoplay: v.autoplay }));
    const h1 = [...document.querySelectorAll('h1')].filter(vis).map(h => h.innerText.trim().slice(0, 50));
    const titres = [...document.querySelectorAll('h1,h2,h3,h4')].filter(vis).map(h => +h.tagName[1]);
    let saut = false; for (let k = 1; k < titres.length; k++) if (titres[k] - titres[k - 1] > 1) saut = true;
    const roles = { nav: !!document.querySelector('nav,[role=navigation]'), main: !!document.querySelector('main,[role=main]') };
    return { lang: document.documentElement.lang, sansNom, imgs, svgsNonMasques: svgs, videos, h1, saut, roles };
  });
  out.push({ planche: s.replace('.dc.html', ''), ...r }); await ctx.close(); pages.delete(s); } }
await Promise.all(Array.from({ length: 6 }, w)); out.sort((a, b) => a.planche.localeCompare(b.planche));
fs.writeFileSync(process.argv[2], JSON.stringify(out, null, 1)); await browser.close(); srv.close(); console.log('fini', out.length);
