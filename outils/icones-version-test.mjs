// Icônes de la version de test, pour l'écran d'accueil du téléphone (plein écran, décision 317, 08/12/2026).
// Le symbole de la figue (brief §5, tel quel) au centre d'un carré ivoire rosé (#FFF7F0, couleur de marque hors interface).
// Sa hauteur fait 62 % du carré : il tient dans le cercle central que garde Android pour une icône « maskable » (80 %),
// et dans les coins arrondis d'iOS. Proposition : ce n'est pas l'icône de l'application, qui reste à dessiner.
//
// Usage, depuis la racine du dépôt (le symbole est dans le zip du brief, comme pour les assembleurs du site) :
//   unzip -j Ficolia_contexte_Claude_Code_09_10_2026.zip 'ficolia-claude-code/design/assets/figue-symbole.svg' -d ENTREES
//   node outils/icones-version-test.mjs ENTREES/figue-symbole.svg
// Écrit outils/sources/version-test/icone-180.png, icone-192.png, icone-512.png ; outils/construire-version-test.py les
// copie dans docs/.
import { readFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');

const svg = readFileSync(process.argv[2] || 'ENTREES/figue-symbole.svg', 'utf8').trim();
if (!svg.startsWith('<svg ') || !svg.endsWith('</svg>')) throw new Error('symbole illisible');
const sortie = join(dirname(fileURLToPath(import.meta.url)), 'sources', 'version-test');
mkdirSync(sortie, { recursive: true });

const navigateur = await chromium.launch();
for (const n of [180, 192, 512]) {
  const page = await navigateur.newPage({ viewport: { width: n, height: n }, deviceScaleFactor: 1 });
  await page.setContent(`<!doctype html><html><head><style>
    html, body { margin: 0; width: ${n}px; height: ${n}px; background: #FFF7F0; overflow: hidden; }
    body { display: flex; align-items: center; justify-content: center; }
    svg { height: ${Math.round(n * 0.62)}px; width: auto; display: block; }
  </style></head><body>${svg}</body></html>`);
  await page.screenshot({ path: join(sortie, `icone-${n}.png`), omitBackground: false });
  await page.close();
  console.log(`icone-${n}.png`);
}
await navigateur.close();
