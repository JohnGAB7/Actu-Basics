const { chromium } = require('playwright');
const jobs = require(process.argv[2]);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const j of jobs) {
    if (j.html.endsWith('-tiktok.html')) continue;
    await p.goto('file://' + j.html);
    await p.waitForFunction(() => document.body.dataset.pret === '1');
    const out = j.jpg.replace(/\.jpg$/, '.pdf');
    await p.pdf({ path: out, width: '1080px', height: '1350px', printBackground: true, pageRanges: '1' });
    console.log(out);
  }
  await b.close();
})();
