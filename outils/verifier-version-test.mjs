#!/usr/bin/env node
// Vérifie, dans un navigateur, la version de test construite par outils/construire-version-test.py.
//
// Usage : node outils/verifier-version-test.mjs [dossier] [--captures <dossier>] [--seulement <planche,...>]
//         (par défaut : docs/ ; le rapport complet s'écrit dans <captures>/rapport.json si --captures est donné)
//         BASE=https://niinaa1299.github.io/Ficolia_animation/ node outils/verifier-version-test.mjs docs
//         vérifie le site en ligne au lieu du serveur local ([dossier] fournit toujours la liste des planches ;
//         ajouté le 08/12 : le site servait, à l'octet près, les 233 fichiers de docs/).
//
// Pour chaque planche gardée, sur deux écrans de téléphone (iPhone dans Safari, 390 × 664 ; petit Android, 360 × 640),
// la page est servie comme sur GitHub Pages (un serveur local), puis :
//   1. aucune erreur (page, console, ressource introuvable) ;
//   2. la barre du test est là (« Parcours du test », « Commenter cet écran ») ;
//   3. aucune étiquette de statut n'est visible (« Phrase validée (CT-… », « Texte provisoire »…) ;
//   4. chaque lien de la page, et chaque planche citée dans sa source, mène à un fichier qui existe ;
//   5. chaque élément qu'on peut toucher (lien, bouton, champ) peut être amené à l'écran, au-dessus de la barre du test,
//      sans être couvert par un autre élément : « hors de l'écran » et « sous la barre du test » sont des erreurs ;
//      « couvert par … » est signalé pour être regardé (une bulle d'aide ou un volet couvrent parfois un bouton exprès) ;
//   6. les vidéos se chargent ;
// puis la page d'accueil du test : ses liens existent, et lancer un parcours vide la mémoire de session de l'application.
//
// Limites : un navigateur Chromium, pas Safari ni un vrai téléphone ; les écrans d'arrivée par défaut seulement
// (les états qu'on atteint en touchant, volets ouverts par exemple, ne sont vérifiés que par leurs liens) ;
// les polices viennent de Google Fonts (si le réseau les refuse, la police de repli s'affiche).
import fs from 'fs';
import path from 'path';
import http from 'http';
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const args = process.argv.slice(2);
const opt = (n) => { const i = args.indexOf(n); if (i < 0) return null; const v = args[i + 1]; args.splice(i, 2); return v; };
const captures = opt('--captures');
const seulement = opt('--seulement');
const dossier = path.resolve(args[0] || 'docs');
const plan = JSON.parse(fs.readFileSync(path.join(dossier, 'planches.json'), 'utf8'));
let planches = plan.gardees;
if (seulement) planches = seulement.split(',').map(s => s.replace(/\.dc\.html$/, ''));
if (captures) fs.mkdirSync(captures, { recursive: true });

const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.svg': 'image/svg+xml', '.webp': 'image/webp',
  '.mp4': 'video/mp4', '.webm': 'video/webm', '.woff2': 'font/woff2', '.txt': 'text/plain' };
const serveur = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split('?')[0].split('#')[0]);
  if (p.endsWith('/')) p += 'index.html';
  const f = path.join(dossier, p);
  if (!f.startsWith(dossier) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
  const taille = fs.statSync(f).size, type = TYPES[path.extname(f).toLowerCase()] || 'application/octet-stream';
  const m = /bytes=(\d*)-(\d*)/.exec(req.headers.range || '');
  if (m) {
    const debut = m[1] ? +m[1] : 0, fin = m[2] ? Math.min(+m[2], taille - 1) : taille - 1;
    res.writeHead(206, { 'Content-Type': type, 'Content-Range': `bytes ${debut}-${fin}/${taille}`, 'Accept-Ranges': 'bytes', 'Content-Length': fin - debut + 1 });
    return fs.createReadStream(f, { start: debut, end: fin }).pipe(res);
  }
  res.writeHead(200, { 'Content-Type': type, 'Accept-Ranges': 'bytes', 'Content-Length': taille });
  fs.createReadStream(f).pipe(res);
});
await new Promise(r => serveur.listen(0, '127.0.0.1', r));
const base = process.env.BASE || `http://127.0.0.1:${serveur.address().port}/`;

const ECRANS = [{ nom: 'iphone', w: 390, h: 664 }, { nom: 'android', w: 360, h: 640 }];
// « Proposition » ajouté le 09/12 (décision 336) : l'étiquette « Proposition · » de E2-Liste-Coller, visible sans condition, échappait au contrôle.
const STATUTS = ['Phrase validée (CT-', 'Proposition', 'Texte provisoire', 'Textes provisoires', 'Libellé provisoire', 'Titres provisoires', 'Statut :'];

const browser = await chromium.launch();
const rapport = { dossier, date: new Date().toISOString(), planches: {}, hotes: {}, accueil: null };
const hotes = rapport.hotes;

async function verifier(nom, ecran) {
  const ctx = await browser.newContext({ viewport: { width: ecran.w, height: ecran.h }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const r = { erreurs: [], liensCasses: [], statutsVisibles: [], inatteignables: [], couverts: [], videos: [] };
  page.on('pageerror', e => r.erreurs.push('page : ' + e.message.slice(0, 200)));
  page.on('console', c => { if (c.type() === 'error' && !/\{\{.*\}\}/.test(c.text())) r.erreurs.push('console : ' + c.text().slice(0, 200)); });
  page.on('request', q => { try { const h = new URL(q.url()).host; hotes[h] = (hotes[h] || 0) + 1; } catch (e) {} });
  page.on('response', s => { if (s.status() >= 400) r.erreurs.push(`ressource ${s.status()} : ${s.url().replace(base, '/')}`); });
  page.on('requestfailed', q => { const e = q.failure() && q.failure().errorText; if (!/ERR_ABORTED/.test(e || '')) r.erreurs.push(`ressource en échec (${e}) : ${q.url().replace(base, '/')}`); });
  await page.goto(base + 'app/' + nom + '.dc.html', { waitUntil: 'load' });
  await page.waitForTimeout(2500);
  if (captures && ecran.nom === 'iphone') await page.screenshot({ path: path.join(captures, `${nom}.png`) });
  const v = await page.evaluate((STATUTS) => {
    const o = {};
    o.barre = !!document.getElementById('vt-barre') && document.querySelectorAll('#vt-barre a').length === 2;
    const txt = document.body.innerText;
    o.statuts = STATUTS.filter(s => txt.includes(s));
    o.zoom = getComputedStyle(document.body).zoom;
    o.vth = getComputedStyle(document.documentElement).getPropertyValue('--vt-h').trim();
    o.liens = [...document.querySelectorAll('a[href]')].map(a => a.href);
    o.videos = [...document.querySelectorAll('video')].map(x => ({ src: (x.currentSrc || x.getAttribute('src') || '').replace(location.origin, ''), etat: x.readyState, erreur: x.error ? x.error.code : null, preload: x.getAttribute('preload'), visible: x.getBoundingClientRect().width > 0 && getComputedStyle(x).visibility !== 'hidden' && getComputedStyle(x).display !== 'none' }));
    const vtb = document.getElementById('vt-barre'), H = innerHeight - (vtb ? vtb.getBoundingClientRect().height : 52), inat = [], couv = [];
    const cibles = [...document.body.querySelectorAll('a[href], button, [role="button"], input, select, textarea, summary')];
    for (const el of cibles) {
      const r0 = el.getBoundingClientRect(), st = getComputedStyle(el);
      if (r0.width === 0 || r0.height === 0 || st.visibility === 'hidden' || el.closest('[aria-hidden="true"], [inert]')) continue;
      if (el.closest('[data-fxr-synth]') || el.hasAttribute('data-fxr-synth')) continue;
      el.scrollIntoView({ block: 'center', inline: 'nearest' });
      const r = el.getBoundingClientRect();
      const cx = r.left + r.width / 2, cy = r.top + Math.min(r.height / 2, 20);
      const nomEl = (el.getAttribute('aria-label') || el.innerText || el.value || el.tagName).replace(/\s+/g, ' ').trim().slice(0, 70);
      if (cx < 0 || cx > innerWidth || cy < 0 || cy > innerHeight) { inat.push(nomEl + ' : hors de l\'écran'); continue; }
      const t = document.elementFromPoint(cx, cy);
      if (t && t.closest && t.closest('#vt-barre')) { inat.push(nomEl + ' : sous la barre du test'); continue; }
      if (cy > H) { inat.push(nomEl + ' : sous la barre du test'); continue; }
      if (!t || !(el === t || el.contains(t) || t.contains(el))) {
        const c = t ? (t.getAttribute('aria-label') || t.innerText || t.tagName).replace(/\s+/g, ' ').trim().slice(0, 40) : 'rien';
        couv.push(nomEl + ' : couvert par « ' + c + ' »');
      }
    }
    o.inat = inat; o.couv = couv;
    return o;
  }, STATUTS);
  if (!v.barre) r.erreurs.push('barre du test absente');
  r.statutsVisibles = v.statuts;
  r.inatteignables = v.inat;
  r.couverts = v.couv;
  r.zoom = v.zoom; r.hauteur = v.vth;
  r.videos = v.videos;
  // une vidéo en erreur est une faute ; une vidéo non chargée l'est aussi, sauf si l'écran ne la précharge pas (preload « none » : elle ne joue pas ici)
  for (const x of v.videos) if (x.erreur || (x.etat < 2 && x.preload !== 'none')) r.erreurs.push(`vidéo non chargée : ${x.src} (état ${x.etat}, erreur ${x.erreur}, preload ${x.preload})`);
  // 4. les liens de la page rendue, et les planches citées dans la source
  const cites = new Set(v.liens);
  const source = fs.readFileSync(path.join(dossier, 'app', nom + '.dc.html'), 'utf8');
  for (const m of source.matchAll(/([A-Za-z0-9_-]+\.dc\.html)/g)) cites.add(base + 'app/' + m[1]);
  for (const l of cites) {
    if (!l.startsWith(base)) { if (/^https?:/.test(l)) { try { const h = new URL(l).host; r.externes = [...new Set([...(r.externes || []), h])]; } catch (e) {} } continue; }
    const f = path.join(dossier, decodeURIComponent(l.slice(base.length).split('#')[0].split('?')[0]));
    if (l.slice(base.length).split('#')[0] === '' || f === dossier) continue;
    if (!fs.existsSync(f)) r.liensCasses.push(l.replace(base, '/'));
  }
  await ctx.close();
  return r;
}

// Les planches, par lots de six, sur les deux écrans.
const taches = [];
for (const n of planches) for (const e of ECRANS) taches.push([n, e]);
let i = 0;
async function ouvrier() {
  while (i < taches.length) {
    const [n, e] = taches[i++];
    try { (rapport.planches[n] ||= {})[e.nom] = await verifier(n, e); }
    catch (err) { (rapport.planches[n] ||= {})[e.nom] = { erreurs: ['vérification impossible : ' + String(err).slice(0, 200)], liensCasses: [], statutsVisibles: [], inatteignables: [], couverts: [] }; }
  }
}
await Promise.all(Array.from({ length: 6 }, ouvrier));

// La page d'accueil du test.
{
  const ctx = await browser.newContext({ viewport: { width: 390, height: 664 } });
  const page = await ctx.newPage();
  const errs = [];
  page.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  page.on('response', s => { if (s.status() >= 400) errs.push(`${s.status()} : ${s.url()}`); });
  await page.goto(base + 'index.html');
  const liens = await page.$$eval('main a[href]', l => l.map(a => ({ texte: a.innerText.trim(), href: a.getAttribute('href') })));
  const casses = liens.filter(l => !fs.existsSync(path.join(dossier, l.href.split('#')[0])));
  if (captures) await page.screenshot({ path: path.join(captures, 'accueil-du-test.png'), fullPage: true });
  await page.evaluate(() => { sessionStorage.setItem('ficolia-pile', '[{"de":"x"}]'); sessionStorage.setItem('ficolia-tuto', 'essai'); });
  await page.click('main ol a >> nth=1');
  await page.waitForLoadState('load');
  const reste = await page.evaluate(() => [sessionStorage.getItem('ficolia-pile'), sessionStorage.getItem('ficolia-tuto')]);
  rapport.accueil = { liens: liens.length, casses, erreurs: errs, memoireVidee: reste[0] !== '[{"de":"x"}]' && reste[1] !== 'essai', arrivee: page.url().replace(base, '/') };
  await ctx.close();
}
await browser.close();
serveur.close();

// Le bilan.
let nErr = 0, nAvert = 0;
const lignes = [];
for (const [n, parEcran] of Object.entries(rapport.planches)) {
  for (const [e, r] of Object.entries(parEcran)) {
    const fautes = [...r.erreurs, ...r.liensCasses.map(l => 'lien cassé : ' + l), ...r.statutsVisibles.map(s => 'statut visible : ' + s), ...r.inatteignables];
    nErr += fautes.length; nAvert += r.couverts.length;
    for (const f of fautes) lignes.push(`ERREUR   ${n} [${e}] ${f}`);
    for (const c of r.couverts) lignes.push(`À VOIR   ${n} [${e}] ${c}`);
  }
}
const a = rapport.accueil;
if (a.casses.length || a.erreurs.length || !a.memoireVidee) { nErr++; lignes.push(`ERREUR   page d'accueil du test : ${JSON.stringify(a)}`); }
if (captures) fs.writeFileSync(path.join(captures, 'rapport.json'), JSON.stringify(rapport, null, 1));
console.log(lignes.join('\n'));
console.log(`\n${Object.keys(rapport.planches).length} planches × ${ECRANS.length} écrans ; erreurs : ${nErr} ; à voir : ${nAvert}`);
console.log(`page d'accueil du test : ${a.liens} liens, ${a.casses.length} cassés, mémoire vidée au lancement d'un parcours : ${a.memoireVidee ? 'oui' : 'non'}`);
console.log('hôtes appelés : ' + Object.entries(hotes).map(([h, n]) => `${h.startsWith('127.0.0.1') ? 'local' : h} (${n})`).join(', '));
process.exit(nErr ? 1 : 0);
