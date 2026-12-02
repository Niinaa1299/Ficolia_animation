// Parcours entre planches : sert toutes les sources du projet sur un serveur local (le moteur à la place de support.js),
// puis joue un scénario dans un seul onglet ; les liens <a href="X.dc.html"> mènent vraiment à la planche X, et la
// mémoire de session (sessionStorage) persiste d'une planche à l'autre, comme dans un onglet du canevas.
// Usage, depuis la racine du dépôt : node outils/verification/parcours.mjs <scenario.json> [dossier-captures]
// Variables facultatives : REGLAGES='{"cle":"valeur"}' impose la valeur par défaut d'un réglage sur toute planche qui l'a ;
// PROJET=<dossier> sert les planches d'une copie au lieu de prototype/sources/project.
// Écrit le 25/11 pour vérifier le retour « là d'où l'on vient » (décision 288) ; scénarios d'exemple : outils/verification/parcours-exemples.json.
// Scénario : [{ "goto": "E2-Recherche.dc.html" }, { "fill": ["#e2-q", "coffret"] }, { "click": "Coffret découverte" },
//   { "clicksel": "a[aria-label^=Retour]" }, { "shot": "nom" }, { "eval": "sessionStorage.getItem('x')" }, { "wait": 500 }]
// Limite : reconstitution locale, pas le canevas ; un lien est suivi par le navigateur, pas par le lecteur du canevas.
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const [, , scenarioFile, captures = path.dirname(path.resolve(scenarioFile))] = process.argv;
const steps = JSON.parse(fs.readFileSync(scenarioFile, 'utf8'));
const ICI = path.dirname(new URL(import.meta.url).pathname);
const runtime = path.resolve(ICI, '..', 'runtime');
const projet = process.env.PROJET || path.resolve(ICI, '..', '..', 'prototype', 'sources', 'project');
const MOTEUR = ['react.production.min.js', 'react-dom.production.min.js', 'support.js'];
const inject = MOTEUR.map(f => `<script src="/${f}"></script>`).join('\n');

const serveur = http.createServer((req, res) => {
  const nom = decodeURIComponent(req.url.split('?')[0].split('#')[0].slice(1));
  if (MOTEUR.includes(nom)) { res.writeHead(200, { 'Content-Type': 'text/javascript' }); return res.end(fs.readFileSync(path.join(runtime, nom))); }
  if (/^[A-Za-z0-9-]+\.dc\.html$/.test(nom) && fs.existsSync(path.join(projet, nom))) {
    let html = fs.readFileSync(path.join(projet, nom), 'utf8').replace('<script src="./support.js"></script>', inject);
    // REGLAGES='{"cle":"valeur"}' impose la valeur par défaut d'un réglage, sur toute planche qui l'a (copie en mémoire).
    for (const [k, v] of Object.entries(JSON.parse(process.env.REGLAGES || '{}'))) {
      html = html.replace(new RegExp('(&quot;' + k + '&quot;:\\{[^}]*?&quot;default&quot;:)(&quot;[^&]*&quot;|true|false)'), (m, a) => a + (typeof v === 'string' ? '&quot;' + v + '&quot;' : String(v)));
    }
    res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return res.end(html);
  }
  if (nom.startsWith('assets/') && !nom.includes('..') && fs.existsSync(path.join(projet, nom))) { res.writeHead(200); return res.end(fs.readFileSync(path.join(projet, nom))); }
  res.writeHead(404); res.end();
});
await new Promise(r => serveur.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${serveur.address().port}/`;
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 });
const errs = [];
page.on('pageerror', e => errs.push(e.message.slice(0, 160)));
page.on('console', c => { if (c.type() === 'error' && !/\{\{.*\}\}/.test(c.text()) && !/fonts\.g/.test(c.text())) errs.push(c.text().slice(0, 160)); });
const ici = () => decodeURIComponent(new URL(page.url()).pathname.slice(1));
let n = 0;
for (const s of steps) {
  n++;
  try {
    if (s.goto) { await page.goto(base + s.goto); await page.waitForTimeout(1800); }
    else if (s.fill) { await page.fill(s.fill[0], s.fill[1]); await page.waitForTimeout(600); }
    else if (s.click) { await page.getByText(s.click, { exact: false }).filter({ visible: true }).first().click(); await page.waitForTimeout(1800); }
    else if (s.clicksel) { await page.locator(s.clicksel).filter({ visible: true }).first().click(); await page.waitForTimeout(1800); }
    else if (s.shot) { await page.screenshot({ path: path.join(captures, s.shot + '.png') }); }
    else if (s.eval) { console.log(`  ${n}. eval → ${JSON.stringify(await page.evaluate(s.eval))}`); continue; }
    else if (s.wait) { await page.waitForTimeout(s.wait); }
    console.log(`  ${n}. ${JSON.stringify(s)} → ${ici()}`);
  } catch (e) { console.log(`  ${n}. ${JSON.stringify(s)} → ÉCHEC : ${e.message.split('\n')[0].slice(0, 160)}`); }
}
console.log(`erreurs : ${errs.length}${errs.length ? ' · ' + errs.slice(0, 3).join(' | ') : ''}`);
await browser.close();
serveur.close();
