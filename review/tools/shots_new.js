// Screenshots of the parts added after the student read-through.
const { chromium } = require('playwright');
const path = require('path');
const URL = 'file://' + path.resolve(__dirname, '..', 'index.html');
const OUT = path.resolve(__dirname, '..', 'build', 'shots');

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 820, height: 1180 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const shot = async (sel, name) => { const el = page.locator(sel).first(); await el.scrollIntoViewIfNeeded(); await el.screenshot({ path: path.join(OUT, name) }); };

  await page.goto(URL + '#pre');
  await page.waitForTimeout(150);
  const h = await page.$$eval('h3', els => els.map(e => e.textContent));
  await shot('h3:has-text("++") ~ .scroll', 'new-pre-table.png');

  await page.goto(URL + '#f4');
  await page.waitForTimeout(150);
  await shot('.anat', 'new-anatomy.png');
  await shot('.lab.rooms', 'new-void-lab.png');

  await page.goto(URL + '#f10');
  await page.waitForTimeout(150);
  const tables = page.locator('table.t');
  const n = await tables.count();
  await tables.nth(n - 1).scrollIntoViewIfNeeded();
  await tables.nth(n - 1).screenshot({ path: path.join(OUT, 'new-f10-paper.png') });

  await page.goto(URL + '#s4');
  await page.waitForTimeout(150);
  await shot('table.t', 'new-s4-paper.png');

  await page.goto(URL + '#s7');
  await page.waitForTimeout(150);
  await shot('.xnote', 'new-xnote.png');

  await page.goto(URL + '#home');
  await page.waitForTimeout(150);
  await page.screenshot({ path: path.join(OUT, 'new-home.png') });
  await browser.close();
  console.log('h3 on pre:', h.join(' | '));
})();
