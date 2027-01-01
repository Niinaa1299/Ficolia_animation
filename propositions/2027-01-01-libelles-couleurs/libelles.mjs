// Jeux de libellés de verdict : copies des planches, mesures et images comparatives. Les sources ne changent pas.
// Usage, depuis la racine : node propositions/2027-01-01-libelles-couleurs/libelles.mjs <dossier-temporaire>
import fs from 'fs'; import path from 'path'; import http from 'http'; import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
const ici = path.dirname(new URL(import.meta.url).pathname), R = path.resolve(ici, '../..'), P = R + '/prototype/sources/project/', tmp = process.argv[2];
if (!tmp) { console.error('usage : libelles.mjs <dossier-temporaire>'); process.exit(2); }
const ACT = ['Composition sans signal identifié', 'Composition à signal modéré', 'Composition préoccupante', 'Composition incompatible'];
const JEUX = {
  Actuel: ACT,
  1: ['Composition peu préoccupante', 'Composition mitigée', 'Composition préoccupante', 'Composition très préoccupante'],
  2: ['Composition à signal faible', 'Composition à signal modéré', 'Composition à signal élevé', 'Composition à signal critique'],
  3: ['Composition sans grande réserve', 'Composition avec réserves', 'Composition préoccupante', 'Composition incompatible'],
};
const PLANCHES = [['E2-Verdict-N1', 0, 'Niveau 1'], ['E1-Verdict-Gel', 0, 'Niveau 1, produit rincé'], ['E2-Verdict-N2', 1, 'Niveau 2'], ['E2-Verdict-N3', 2, 'Niveau 3'], ['E2-Verdict-N4', 3, 'Niveau 4']];
const MOT = ['react.production.min.js', 'react-dom.production.min.js', 'support.js'], pages = new Map();
const srv = http.createServer((q, r) => { const n = decodeURIComponent(q.url.slice(1)); if (pages.has(n)) { r.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return r.end(pages.get(n)); } if (MOT.includes(n)) { r.writeHead(200, { 'Content-Type': 'text/javascript' }); return r.end(fs.readFileSync(R + '/outils/runtime/' + n)); } r.writeHead(404); r.end(); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const base = `http://127.0.0.1:${srv.address().port}/`;
const nav = await chromium.launch(); fs.mkdirSync(tmp, { recursive: true });
async function rendre(pl, jeu, taille, larg) {
  let h = fs.readFileSync(P + pl + '.dc.html', 'utf8'); const B = JEUX[jeu];
  h = h.replace(new RegExp(ACT.join('|'), 'g'), m => B[ACT.indexOf(m)]);
  if (taille) { const av = '&quot;default&quot;:&quot;Standard&quot;'; if (h.split(av).length !== 2) throw Error(pl + ' : réglage de taille'); h = h.replace(av, `&quot;default&quot;:&quot;${taille}&quot;`); }
  // étiquette de statut, réservée à la relecture : coupée partout pour comparer les cartes
  h = h.replace(/(&quot;statuts&quot;:\{&quot;editor&quot;:&quot;boolean&quot;,&quot;default&quot;:)true/, '$1false');
  h = h.replace('<script src="./support.js"></script>', MOT.map(f => `<script src="/${f}"></script>`).join(''));
  const cle = `${pl}-${jeu}-${taille ? 'g' : 's'}-${larg}.html`; pages.set(cle, h); const p = await nav.newPage({ viewport: { width: larg, height: 844 }, deviceScaleFactor: 2 });
  await p.goto(base + encodeURIComponent(cle)); await p.waitForTimeout(1500);
  const el = p.locator('section[aria-label="Verdict"]').first();
  const m = await el.locator('h2').evaluate(e => { const r = document.createRange(); r.selectNodeContents(e); return { texte: e.textContent, place: Math.round(e.clientWidth), texteLarge: Math.round(r.getBoundingClientRect().width), lignes: Math.round(e.getBoundingClientRect().height / parseFloat(getComputedStyle(e).lineHeight)), coupe: e.scrollWidth > e.clientWidth, police: document.fonts.check('700 19px "Atkinson Hyperlegible Next"') }; });
  const f = `${tmp}/${pl}-${jeu}-${taille ? 'grand' : 'std'}-${larg}.png`; await el.screenshot({ path: f }); await p.close(); return { m, f };
}
const html = {};
// un jeu à la fois, ses cinq planches en parallèle
for (const j of Object.keys(JEUX)) await Promise.all(PLANCHES.map(async ([pl, i]) => {
  const a = await rendre(pl, j, null, 390); html[`${j}|${pl}`] = a.f;
  const b = await rendre(pl, j, null, 360), c = await rendre(pl, j, 'Très grand (200 %)', 390);
  if (a.m.texte !== JEUX[j][i]) throw Error(`${pl} ${j} : ${a.m.texte}`);
  console.log(j, '|', a.m.texte, `| ${a.m.texteLarge}/${a.m.place} px, ${a.m.lignes} l. | 360 : ${b.m.lignes} l. | 200 % : ${c.m.lignes} l., coupé ${c.m.coupe} | police ${a.m.police}`);
}));
const img = f => `<img style="display:block;width:366px" src="data:image/png;base64,${fs.readFileSync(f).toString('base64')}">`;
for (const j of ['1', '2', '3']) {
  const p = await nav.newPage({ viewport: { width: 820, height: 600 }, deviceScaleFactor: 2 });
  await p.setContent(`<body style="margin:0;padding:24px;box-sizing:border-box;width:820px;background:#fff;color:#321C31;font-family:'Atkinson Hyperlegible Next',system-ui,sans-serif"><div style="display:grid;grid-template-columns:366px 366px;gap:10px 40px;align-items:start"><b style="font-size:22px">Aujourd'hui</b><b style="font-size:22px">Jeu ${j} · Proposition</b>${PLANCHES.map(([pl, , t]) => `<div style="grid-column:1/3;margin-top:10px;font-size:15px;color:#6E5A6B">${t}</div>${img(html['Actuel|' + pl])}${img(html[j + '|' + pl])}`).join('')}</div></body>`);
  await p.waitForTimeout(300); await p.screenshot({ path: `${ici}/libelles-jeu-${j}.png`, fullPage: true }); await p.close();
}
await nav.close(); srv.close();
