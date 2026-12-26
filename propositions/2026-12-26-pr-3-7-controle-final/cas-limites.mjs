// break-ui (26/12) : données défavorables mais réalistes, posées dans une copie en mémoire des planches.
import fs from 'fs'; import path from 'path'; import http from 'http'; import { createRequire } from 'module';
const require = createRequire(import.meta.url); const { chromium } = require('playwright');
const racine = process.cwd(); const runtime = path.join(racine, 'outils', 'runtime'); const dossier = path.join(racine, 'prototype', 'sources', 'project');
const MOTEUR = ['react.production.min.js', 'react-dom.production.min.js', 'support.js'];
const PIRE = [['Lait corps nourrissant', 'Lait corps nourrissant réparateur intense au beurre de karité, peaux très sèches à atopiques'],
  ['Marque exemple', 'Laboratoires Dermo-Cosmétiques de Saint-Gervais-les-Bains'], ['250 ml', '2 × 400 ml + 100 ml offerts'], ['Marque essai', 'Ô'],
  ['nom@exemple.fr', 'bartholomew.fitzgerald-dupont@northwind-industries-holdings.example.com'],
  ['Glycerin', 'Polyglyceryl-4 Diisostearate/Polyhydroxystearate/Sebacate']];
const planches = process.argv.slice(3); const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
const pages = new Map();
const srv = http.createServer((q, r) => { const n = decodeURIComponent(q.url.slice(1).split('?')[0]);
  if (pages.has(n)) { r.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return r.end(pages.get(n)); }
  if (MOTEUR.includes(n)) { r.writeHead(200, { 'Content-Type': 'text/javascript' }); return r.end(fs.readFileSync(path.join(runtime, n))); }
  if (n.startsWith('assets/')) { const f = path.join(dossier, n); if (fs.existsSync(f)) { r.writeHead(200); return r.end(fs.readFileSync(f)); } }
  r.writeHead(404); r.end(); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const base = `http://127.0.0.1:${srv.address().port}/`;
const browser = await chromium.launch();
for (const p of planches) { let html = fs.readFileSync(path.join(dossier, p + '.dc.html'), 'utf8').replace('<script src="./support.js"></script>', MOTEUR.map(f => `<script src="/${f}"></script>`).join('\n'));
  for (const [a, b] of PIRE) html = html.split(a).join(b);
  pages.set(p, html); const page = await browser.newPage({ viewport: { width: 390, height: 844 } }); const errs = [];
  page.on('pageerror', e => errs.push(e.message.slice(0, 120)));
  await page.goto(base + encodeURIComponent(p)); await page.waitForTimeout(2300);
  const deb = await page.evaluate(() => { const o = []; for (const e of document.querySelectorAll('body *')) { if (e.closest('svg')) continue; const s = getComputedStyle(e); const t = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()); if (t) { const r = e.getBoundingClientRect(); if (r.right > innerWidth + 1 && r.width) o.push('sort : ' + e.innerText.slice(0, 50)); } if (/(hidden|clip)/.test(s.overflowY) && e.scrollHeight > e.clientHeight + 2 && e.innerText.trim()) o.push('coupé : ' + e.innerText.replace(/\s+/g, ' ').slice(0, 50)); if (s.textOverflow === 'ellipsis' && e.scrollWidth > e.clientWidth) o.push('… : ' + e.innerText.slice(0, 40)); } return [...new Set(o)]; });
  await page.screenshot({ path: path.join(out, p + '.png') }); console.log(p, '· erreurs', errs.length, errs[0] || '', '\n   ', deb.join('\n    ')); await page.close(); }
await browser.close(); srv.close();
