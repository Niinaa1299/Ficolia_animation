// Contrôle des libellés de verdict : nombre de lignes et débordement, planche par planche.
// Usage, depuis la racine : node propositions/2027-01-01-libelles-couleurs/controle-libelles.mjs <dossier de planches> [largeur] [volet]
import fs from 'fs'; import http from 'http'; import path from 'path'; import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
const [, , dos, larg = '390', volet] = process.argv, R = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../..');
const MOT = ['react.production.min.js', 'react-dom.production.min.js', 'support.js'];
const srv = http.createServer((q, r) => { const n = decodeURIComponent(q.url.slice(1)); if (MOT.includes(n)) { r.writeHead(200, { 'Content-Type': 'text/javascript' }); return r.end(fs.readFileSync(R + '/outils/runtime/' + n)); } if (/^[\w-]+\.dc\.html$/.test(n) && fs.existsSync(dos + '/' + n)) { r.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return r.end(fs.readFileSync(dos + '/' + n, 'utf8').replace('<script src="./support.js"></script>', MOT.map(f => `<script src="/${f}"></script>`).join(''))); } r.writeHead(404); r.end(); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const nav = await chromium.launch();
const file = fs.readdirSync(dos).filter(f => /\.dc\.html$/.test(f) && !/^E0-/.test(f) && !/-[a-z]\d[a-z]\d\.dc/.test(f) && fs.readFileSync(dos + '/' + f, 'utf8').includes('Composition à signal faible'));
let vus = 0, lus = 0, defauts = 0; const lignes = {};
await Promise.all(Array.from({ length: 8 }, async () => { let f; while ((f = file.pop())) {
  const p = await nav.newPage({ viewport: { width: +larg, height: 844 } }); await p.goto(`http://127.0.0.1:${srv.address().port}/${f}`); await p.waitForTimeout(1200);
  if (volet) { const b = p.getByLabel('Information sur ce niveau').first(); if (await b.count() && await b.isVisible()) { await b.click({ force: true }); await p.waitForTimeout(400); } }
  const r = await p.evaluate(() => [...document.querySelectorAll('body *')].filter(e => [...e.childNodes].some(n => n.nodeType === 3 && /^\s*Composition à signal/.test(n.data)) && !['SCRIPT', 'STYLE', 'TITLE'].includes(e.tagName) && e.getClientRects().length).map(e => { const g = document.createRange(); g.selectNodeContents(e); const q = [...g.getClientRects()]; const b = g.getBoundingClientRect(); let c = false; for (let a = e; a && a !== document.body; a = a.parentElement) { const s = getComputedStyle(a), z = a.getBoundingClientRect(); if (/hidden|clip|auto|scroll/.test(s.overflowX) && (b.right > z.right + 1 || b.left < z.left - 1)) c = true; } return { t: e.textContent.trim(), n: new Set(q.map(x => Math.round(x.top))).size, bal: e.tagName, hors: c || b.right > innerWidth || b.left < 0 || e.scrollWidth > e.clientWidth + 1 && e.clientWidth > 0 }; }));
  vus++; lus += r.length; for (const x of r) { const k = `${x.bal} ${x.n} ligne(s)`; lignes[k] = (lignes[k] || 0) + 1; if (x.hors) { defauts++; console.log('débord :', f, x.t); } } await p.close();
} })); await nav.close(); srv.close(); console.log(`${vus} planches, ${lus} libellés lus, ${defauts} débordements`, JSON.stringify(lignes));
