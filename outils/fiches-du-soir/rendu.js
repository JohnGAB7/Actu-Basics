const { chromium } = require('playwright');
const jobs = require(process.argv[2]);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const j of jobs) {
    await p.goto('file://' + j.html);
    await p.waitForFunction(() => document.body.dataset.pret === '1');
    await p.waitForTimeout(300);
    const deb = await p.evaluate(() => { const els=[...document.querySelectorAll('.piege,.faux,.quiz,.q,.geste,.carte,.ligne')]; const pied=document.querySelector('.pied'); return {bas:Math.max(0,...els.map(e=>e.getBoundingClientRect().bottom)), pied: pied.getBoundingClientRect().top}; });
    if (deb.bas > deb.pied - 16) { console.error('DEBORDE', j.jpg, deb); process.exitCode = 1; }
    await p.screenshot({ path: j.jpg, type: 'jpeg', quality: 92 });
    console.log(j.jpg, 'bas', Math.round(deb.bas), 'pied', Math.round(deb.pied));
  }
  await b.close();
})();
