// Jeux de couleurs de verdict : copies des planches et images comparatives. Les sources ne changent pas. Libellés actuels.
// Usage, depuis la racine : node propositions/2027-01-01-libelles-couleurs/couleurs.mjs <dossier-temporaire> [2]   (2 : deuxième série, les teintes relevées par la porteuse)
import fs from 'fs'; import path from 'path'; import http from 'http'; import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
const ici = path.dirname(new URL(import.meta.url).pathname), R = path.resolve(ici, '../..'), P = R + '/prototype/sources/project/', tmp = process.argv[2];
if (!tmp) { console.error('usage : couleurs.mjs <dossier-temporaire>'); process.exit(2); }
const AV = [['#96F7C5', '#DAFCEB'], ['#FFCC00', '#FFEDA6']];
const JEUX = { Actuel: ['#96F7C5', '#FFCC00'], 1: ['#BDF0A8', '#FFD60A'], 2: ['#7ED67A', '#FFDD00'], 3: ['#4DBD63', '#FFDD00'],
  A: ['#5CC46A', '#FFDD00'], B: ['#3DB85A', '#FFE100'], C: ['#34A853', '#FFE53B'] };
const SERIE2 = process.argv[3] === '2', SUF = SERIE2 ? '-2' : '';
const ORDRE = SERIE2 ? ['Actuel', 'A', 'B', 'C'] : ['Actuel', '1', '2', '3'];
// teinte pâle de la jauge : 35 % de la couleur, 65 % de blanc (règle du 28/12)
const pale = h => '#' + [1, 3, 5].map(i => Math.round(255 - (255 - parseInt(h.slice(i, i + 2), 16)) * .35).toString(16).padStart(2, '0').toUpperCase()).join('');
const PLANCHES = ['E2-Verdict-N1', 'E2-Verdict-N2', 'E2-Verdict-N3', 'E2-Verdict-N4'];
const MOT = ['react.production.min.js', 'react-dom.production.min.js', 'support.js'], pages = new Map();
const srv = http.createServer((q, r) => { const n = decodeURIComponent(q.url.slice(1)); if (pages.has(n)) { r.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return r.end(pages.get(n)); } if (MOT.includes(n)) { r.writeHead(200, { 'Content-Type': 'text/javascript' }); return r.end(fs.readFileSync(R + '/outils/runtime/' + n)); } r.writeHead(404); r.end(); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const base = `http://127.0.0.1:${srv.address().port}/`;
const nav = await chromium.launch(); fs.mkdirSync(tmp, { recursive: true });
async function rendre(pl, jeu) {
  let h = fs.readFileSync(P + pl + '.dc.html', 'utf8');
  AV.forEach(([bg, teinte], i) => { const av = `bg: '${bg}', fg: '#1A1A1A', tint: '${teinte}'`; if (h.split(av).length !== 2) throw Error(pl + ' ' + bg); h = h.replace(av, `bg: '${JEUX[jeu][i]}', fg: '#1A1A1A', tint: '${pale(JEUX[jeu][i])}'`); });
  h = h.replace('<script src="./support.js"></script>', MOT.map(f => `<script src="/${f}"></script>`).join(''));
  const cle = `${pl}-${jeu}.html`; pages.set(cle, h); const p = await nav.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  await p.goto(base + encodeURIComponent(cle)); await p.waitForTimeout(1500);
  const b = await p.locator('section[aria-label="Verdict"]').first().boundingBox();
  const f = `${tmp}/c-${pl}-${jeu}.png`; await p.screenshot({ path: f, clip: { x: 8, y: b.y - 78, width: 374, height: b.height + 86 } }); 
  if (pl === 'E2-Verdict-N2') { await p.getByLabel('Information sur ce niveau').first().click(); await p.waitForTimeout(600); await p.screenshot({ path: `${tmp}/v-${jeu}.png` }); }
  await p.close(); return f;
}
const im = {};
for (const j of ORDRE) await Promise.all(PLANCHES.map(async pl => { im[j + pl] = await rendre(pl, j); }));
const p = await nav.newPage({ viewport: { width: 1640, height: 600 }, deviceScaleFactor: 1.5 });
await p.setContent(`<body style="margin:0;padding:24px;box-sizing:border-box;width:1640px;background:#fff;color:#321C31;font-family:system-ui,sans-serif"><div style="display:grid;grid-template-columns:repeat(4,374px);gap:12px 32px;align-items:start">${ORDRE.map(j => `<b style="font-size:28px">${j === 'Actuel' ? "Aujourd'hui" : 'Jeu ' + j}<br><small style="font-size:17px;font-weight:400">${JEUX[j].join(' · ')}</small></b>`).join('')}${PLANCHES.map(pl => ORDRE.map(j => `<img style="display:block;width:374px" src="data:image/png;base64,${fs.readFileSync(im[j + pl]).toString('base64')}">`).join('')).join('')}</div></body>`);
await p.waitForTimeout(300); await p.screenshot({ path: `${ici}/couleurs-jeux${SUF}.png`, fullPage: true });
// le volet du « i », ouvert depuis le niveau 2 : les quatre couleurs à la fois
await p.setContent(`<body style="margin:0;padding:24px;box-sizing:border-box;width:1640px;background:#fff;color:#321C31;font-family:system-ui,sans-serif"><div style="display:grid;grid-template-columns:repeat(4,374px);gap:12px 32px">${ORDRE.map(j => `<b style="font-size:28px">${j === 'Actuel' ? "Aujourd'hui" : 'Jeu ' + j}<br><small style="font-size:17px;font-weight:400">${JEUX[j].join(' · ')}</small></b>`).join('')}${ORDRE.map(j => `<img style="display:block;width:374px;border:1px solid #E7E1DA;box-sizing:border-box" src="data:image/png;base64,${fs.readFileSync(`${tmp}/v-${j}.png`).toString('base64')}">`).join('')}</div></body>`);
await p.waitForTimeout(300); await p.screenshot({ path: `${ici}/couleurs-volet${SUF}.png`, fullPage: true });
await nav.close(); srv.close();
