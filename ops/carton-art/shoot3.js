const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 2200 } });
  await p.goto('file://' + __dirname + '/panels3.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  for (const el of await p.$$('.p')) { const id = await el.getAttribute('id'); await el.screenshot({ path: id + '.png' }); }
  await b.close();
})();
