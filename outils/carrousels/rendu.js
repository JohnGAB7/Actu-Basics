// Rend en PNG les pages HTML des carrousels (Playwright). S'arrête en erreur si un texte déborde de la zone utile.
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const taches = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const nav = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await nav.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const fautes = [];
  for (const t of taches) {
    await p.setViewportSize({ width: 1080, height: t.h });
    await p.goto('file://' + t.html);
    await p.waitForFunction(() => document.body.dataset.pret === '1', null, { timeout: 20000 });
    await p.waitForTimeout(150);
    if ((await p.evaluate(() => document.body.dataset.deborde)) === '1') fautes.push(t.html);
    await p.screenshot({ path: t.png });
  }
  await nav.close();
  if (fautes.length) { console.error('Texte qui déborde :\n' + fautes.join('\n')); process.exit(1); }
})();
