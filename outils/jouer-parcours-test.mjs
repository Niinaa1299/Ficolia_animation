#!/usr/bin/env node
// Joue les parcours de la version de test comme une testeuse : des gestes enchaînés (toucher, saisir), avec une capture
// après chaque geste (pour la validation par la porteuse, R6).
//
// Usage : node outils/jouer-parcours-test.mjs [dossier] <dossier-des-captures> [numéro du parcours ...]
//         (par défaut : docs/ ; tous les parcours)
//         BASE=https://niinaa1299.github.io/Ficolia_animation/ node outils/jouer-parcours-test.mjs docs <captures>
//         joue les parcours sur le site en ligne au lieu du serveur local (ajouté le 08/12).
//
// Écran : iPhone dans Safari (390 × 664), à l'échelle 2. Chaque parcours part de la page d'accueil du test, comme une
// testeuse (la mémoire de session de l'application est vidée), puis touche les éléments par leur nom accessible
// (aria-label) ou leur texte. Un élément introuvable arrête le parcours ; les erreurs de page et les ressources
// introuvables sont rapportées.
//
// Limites : Chromium, pas Safari ; les gestes sont ceux écrits ici, pas ceux d'une vraie personne ; les captures sont
// prises après un délai fixe (une animation peut être saisie en cours).
import fs from 'fs';
import path from 'path';
import http from 'http';
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const args = process.argv.slice(2);
let dossier = 'docs';
if (args.length && fs.existsSync(path.join(args[0], 'planches.json'))) dossier = args.shift();
dossier = path.resolve(dossier);
const sortie = path.resolve(args.shift() || 'captures-parcours');
const choisis = args.map(Number);
fs.mkdirSync(sortie, { recursive: true });

// Les gestes de chaque parcours. clic : expression du nom de l'élément ; saisir : [sélecteur, texte] ; attente en ms ;
// accueil : k, retour à la page d'accueil du test et k-ième lien du parcours (parcours à plusieurs départs).
const PARCOURS = [
  { n: 1, titre: 'Le premier lancement', gestes: [
    { note: 'Ouverture', attente: 1500 }, { note: 'Bienvenue', attente: 9000 },
    { clic: /^Continuer$/, note: 'Conditions', attente: 4000 },
    { clic: /^Lire les conditions d'utilisation$/, note: 'Les conditions', attente: 2000 },
    { clic: /^Retour/, note: 'Retour aux conditions', attente: 3000 },
    { clic: /^Accepter$/, note: 'Après « Accepter » : le scanner', attente: 2000 } ] },
  { n: 2, titre: 'Scanner le lait corps', gestes: [
    { note: 'Le scanner' }, { clic: /Simuler un scan/, note: 'Le produit' }, { clic: /^Grossesse$/, note: 'Le verdict grossesse' },
    { clic: /^Information sur ce niveau$/, note: 'Le volet « i »' }, { clic: /^Fermer$/, note: 'Volet fermé' },
    { clic: /^Ingrédients et rôle de chacun$/, note: 'Les ingrédients' }, { clic: /^Retour/, note: 'Retour' } ] },
  { n: 3, titre: 'La ligne allaitement', gestes: [
    { note: 'Le produit' }, { clic: /^Allaitement$/, note: 'Le verdict allaitement' },
    { clic: /^Application du produit sur le mamelon/, note: 'Une case « À savoir »' }, { clic: /^Fermer$/, note: 'Volet fermé' },
    { clic: /^Produit parfumé/, note: 'La case du parfum' } ] },
  { n: 4, titre: 'Un soin des mamelons', gestes: [
    { note: 'Le produit' }, { clic: /^Allaitement$/, note: 'Le verdict allaitement' },
    { clic: /^Crevasses : fiche de bonnes pratiques$/, note: 'Le volet de la fiche' },
    { clic: /^Lire la fiche/, note: 'La fiche « Crevasses »' }, { clic: /^Retour/, note: 'Retour' } ] },
  { n: 5, titre: 'Un gel douche', gestes: [
    { note: 'Le produit' }, { clic: /^Grossesse$/, note: 'Le verdict grossesse' },
    // « Ce que ça change » (CT-1.4, décision 313) : l'ingrédient signalé d'un produit qui se rince.
    { clic: /^Ingrédients et rôle de chacun$/, note: 'Les ingrédients' },
    { clic: /^\[Ingrédient signalé — exemple\]/, note: 'Ce que ça change' },
    { clic: /^Fermer$/, note: 'Volet fermé' }, { clic: /^Retour/, note: 'Retour au verdict' }, { clic: /^Retour/, note: 'Retour au produit' },
    { clic: /^Allaitement$/, note: 'Le verdict allaitement' },
    { clic: /^Toilette des seins : fiche de bonnes pratiques$/, note: 'Le volet de la fiche' },
    { clic: /^Lire la fiche/, note: 'La fiche « Toilette des seins »' }, { clic: /^Retour/, note: 'Retour' } ] },
  { n: 6, titre: 'Rechercher', gestes: [
    { note: 'La recherche' }, { saisir: ['#e2-q', 'lait'], note: '« lait »' }, { clic: /Lait corps nourrissant/, note: 'Un résultat touché' },
    { clic: /^Retour/, note: 'Retour' }, { saisir: ['#e2-q', 'zzz'], note: 'Aucun résultat' } ] },
  { n: 7, titre: 'Un produit inconnu', gestes: [
    { note: 'Produit inconnu', attente: 3000 }, { clic: /^Ajouter ce produit$/, note: 'Contribuer' }, { clic: /^Commencer$/, note: 'La première photo' } ] },
  { n: 8, titre: 'Sans connexion', gestes: [
    { note: 'Le produit' }, { clic: /^Grossesse$/, note: 'Le verdict à actualiser' } ] },
  { n: 9, titre: 'Un produit réévalué', gestes: [
    { note: "L'alerte à l'ouverture" }, { clic: /^Voir l'historique$/, note: "L'historique" },
    { clic: /Lait corps nourrissant.*Réévalué/, note: 'Le produit réévalué' }, { clic: /^Allaitement.*Réévalué/, note: 'Le verdict réévalué' } ] },
  { n: 10, titre: 'Signaler une erreur', gestes: [
    { note: 'Le signalement' }, { clic: /^Un ingrédient est mal évalué$/, note: 'Un ingrédient' } ] },
  { n: 11, titre: 'Les quatre niveaux', gestes: [
    { note: 'Niveau 1' }, { accueil: 2, note: 'Niveau 2' }, { accueil: 3, note: 'Niveau 3' }, { accueil: 4, note: 'Niveau 4' } ] },
];

const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.mp4': 'video/mp4', '.woff2': 'font/woff2' };
const serveur = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split('?')[0].split('#')[0]);
  if (p.endsWith('/')) p += 'index.html';
  const f = path.join(dossier, p);
  if (!f.startsWith(dossier) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(f).toLowerCase()] || 'application/octet-stream' });
  res.end(fs.readFileSync(f));
});
await new Promise(r => serveur.listen(0, '127.0.0.1', r));
const base = process.env.BASE || `http://127.0.0.1:${serveur.address().port}/`;

const browser = await chromium.launch();
const bilan = [];
for (const P of PARCOURS) {
  if (choisis.length && !choisis.includes(P.n)) continue;
  const ctx = await browser.newContext({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 2 });
  const page = await ctx.newPage();
  const erreurs = [];
  page.on('pageerror', e => erreurs.push('page : ' + e.message.slice(0, 160)));
  page.on('console', c => { if (c.type() === 'error' && !/\{\{.*\}\}/.test(c.text())) erreurs.push('console : ' + c.text().slice(0, 160)); });
  page.on('response', s => { if (s.status() >= 400) erreurs.push(`ressource ${s.status()} : ${s.url().replace(base, '/')}`); });
  const r = { parcours: P.n, titre: P.titre, etapes: [] };
  // départ : la page d'accueil du test, puis le lien du parcours (la mémoire de session est vidée par la page)
  await page.goto(base + 'index.html');
  await page.click(`main ol li:nth-child(${P.n}) a`);
  await page.waitForLoadState('load');
  let k = 0;
  for (const g of P.gestes) {
    k++;
    let geste = 'arrivée', arret = false;
    try {
      if (g.clic) {
        geste = 'toucher ' + g.clic;
        const trouve = await page.evaluate((src) => {
          const re = new RegExp(src.source, src.flags);
          document.querySelectorAll('[data-vt-cible]').forEach(e => e.removeAttribute('data-vt-cible'));
          const els = [...document.querySelectorAll('a[href], button, [role="button"]')].filter(e => {
            const b = e.getBoundingClientRect(); return b.width > 0 && b.height > 0 && !e.closest('#vt-barre');
          });
          const cands = els.filter(e => re.test((e.getAttribute('aria-label') || e.innerText || '').replace(/\s+/g, ' ').trim()));
          if (!cands.length) return false;
          // Comme une testeuse : l'élément qu'on voit au-dessus (pas celui qu'un volet recouvre) ; sinon le premier, et le
          // toucher échoue (incident).
          const visible = cands.find(e => {
            e.scrollIntoView({ block: 'center' });
            const b = e.getBoundingClientRect(), h = document.elementFromPoint(b.left + b.width / 2, b.top + b.height / 2);
            return h && (h === e || e.contains(h));
          });
          const el = visible || cands[0];
          el.setAttribute('data-vt-cible', '1'); el.scrollIntoView({ block: 'center' }); return true;
        }, { source: g.clic.source, flags: g.clic.flags });
        if (!trouve) throw new Error('élément introuvable');
        await page.click('[data-vt-cible]', { timeout: 5000 });
      } else if (g.saisir) {
        geste = `saisir « ${g.saisir[1]} »`;
        await page.fill(g.saisir[0], '');
        await page.type(g.saisir[0], g.saisir[1], { delay: 60 });
      } else if (g.accueil) {
        geste = `page d'accueil, lien ${g.accueil} du parcours`;
        await page.goto(base + 'index.html');
        await page.click(`main ol li:nth-child(${P.n}) a >> nth=${g.accueil - 1}`);
      } else if (g.touche) {
        geste = 'touche ' + g.touche;
        await page.keyboard.press(g.touche);
      }
      await page.waitForTimeout(g.attente || 1500);
      await page.waitForLoadState('load');
    } catch (e) {
      erreurs.push(`geste ${k} (${geste}) : ${String(e.message || e).split('\n')[0].slice(0, 160)}`);
      arret = true;
    }
    const png = path.join(sortie, `p${String(P.n).padStart(2, '0')}-${String(k).padStart(2, '0')}.png`);
    await page.screenshot({ path: png });
    r.etapes.push({ geste, note: g.note, url: page.url().replace(base, '/'), capture: path.basename(png), erreurs: erreurs.splice(0) });
    if (arret) break;
  }
  bilan.push(r);
  await ctx.close();
}
await browser.close();
serveur.close();
fs.writeFileSync(path.join(sortie, 'parcours.json'), JSON.stringify(bilan, null, 1));
let n = 0;
for (const r of bilan) {
  console.log(`Parcours ${r.parcours} · ${r.titre}`);
  for (const e of r.etapes) { console.log(`   ${e.capture}  ${e.note.padEnd(32)} ${e.url}${e.erreurs.length ? '  ⚠ ' + e.erreurs.join(' | ') : ''}`); n += e.erreurs.length; }
}
console.log(`\nincidents : ${n}`);
process.exit(n ? 1 : 0);
