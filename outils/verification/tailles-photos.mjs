#!/usr/bin/env node
// Mesure, sur chaque planche rendue dans son état par défaut, la taille affichée de chaque dessin de produit
// (avec ou sans libellé : cadrages 0 0 200 260, 230 300, 228 260, et 250 160 pour les dessins de l'aide) et de son cadre.
// Sert à dire quelle taille de vignette les écrans demandent (journal du 22/12). Calqué sur outils/rendre.mjs.
// Usage : node outils/verification/tailles-photos.mjs outils/runtime <sortie.json> prototype/sources/project/*.dc.html
// Limites : état par défaut seulement ; un dessin n'est pas une photo ; tailles en points d'écran (CSS px).
import fs from 'fs';
import path from 'path';
import http from 'http';
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const [, , runtime, sortie, ...sources] = process.argv;
const MOTEUR = ['react.production.min.js', 'react-dom.production.min.js', 'support.js'];
const pages = new Map();
const dossierSources = path.dirname(path.resolve(sources[0]));
const serveur = http.createServer((req, res) => {
  const nom = decodeURIComponent(req.url.slice(1).split('?')[0]);
  if (pages.has(nom)) { res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return res.end(pages.get(nom)); }
  if (MOTEUR.includes(nom)) { res.writeHead(200, { 'Content-Type': 'text/javascript' }); return res.end(fs.readFileSync(path.join(runtime, nom))); }
  if (nom.startsWith('assets/') && !nom.includes('..')) {
    const f = path.join(dossierSources, nom);
    if (fs.existsSync(f)) { res.writeHead(200); return res.end(fs.readFileSync(f)); }
  }
  res.writeHead(404); res.end();
});
await new Promise(r => serveur.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${serveur.address().port}/`;
const browser = await chromium.launch();
const resultats = [];

async function mesure(src) {
  let html = fs.readFileSync(src, 'utf8');
  const m = html.match(/&quot;\$preview&quot;:\{&quot;width&quot;:(\d+),&quot;height&quot;:(\d+)/) || html.match(/"\$preview":\{"width":(\d+),"height":(\d+)/);
  const w = m ? +m[1] : 390, h = m ? +m[2] : 844;
  const nom = path.basename(src);
  if (!html.includes('<script src="./support.js"></script>')) return;
  html = html.replace('<script src="./support.js"></script>', MOTEUR.map(f => `<script src="/${f}"></script>`).join('\n'));
  pages.set(nom, html);
  const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  try {
    await page.goto(base + encodeURIComponent(nom));
    await page.waitForTimeout(1800);
    const photos = await page.evaluate(() => {
      const out = [];
      for (const el of document.querySelectorAll('svg')) {
        const vb = el.getAttribute('viewBox') || ''; if (!['0 0 200 260','0 0 230 300','0 0 228 260','0 0 250 160'].includes(vb)) continue; const l = (el.getAttribute('aria-label') || (el.getAttribute('aria-hidden') ? 'masqué' : 'sans libellé')) + ' · ' + vb;
        
        const r = el.getBoundingClientRect();
        const cs = getComputedStyle(el);
        if (r.width === 0 || r.height === 0 || cs.display === 'none' || cs.visibility === 'hidden') continue;
        const p = el.parentElement.getBoundingClientRect();
        out.push({ label: l, w: +r.width.toFixed(1), h: +r.height.toFixed(1), x: Math.round(r.x), y: Math.round(r.y),
          tag: el.tagName.toLowerCase(), pw: +p.width.toFixed(1), ph: +p.height.toFixed(1),
          fit: el.tagName === 'IMG' ? cs.objectFit : '' });
      }
      return out;
    });
    resultats.push({ planche: nom, ecran: [w, h], photos });
  } catch (e) { resultats.push({ planche: nom, erreur: String(e).slice(0, 200) }); }
  await page.close();
  pages.delete(nom);
}
const file = [...sources];
await Promise.all(Array.from({ length: 4 }, async () => { while (file.length) await mesure(file.shift()); }));
await browser.close();
serveur.close();
fs.writeFileSync(sortie, JSON.stringify(resultats, null, 1));
console.log(resultats.length, 'planches mesurées');
