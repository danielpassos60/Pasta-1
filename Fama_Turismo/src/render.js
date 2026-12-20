// Renderiza cada página HTML de mockup em PNG (fundo transparente quando a página não pinta o fundo)
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const only = process.argv[3] ? new RegExp(process.argv[3]) : null;
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ deviceScaleFactor: 2, viewport: { width: 1600, height: 1000 } });
  const page = await ctx.newPage();
  for (const j of jobs) {
    if (only && !only.test(j.out)) continue;
    await page.setViewportSize({ width: j.w, height: j.h });
    await page.goto('file://' + j.html);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    await page.screenshot({ path: j.out, omitBackground: true, clip: { x: 0, y: 0, width: j.w, height: j.h } });
    process.stdout.write('.');
  }
  await browser.close();
  console.log(' done');
})();
