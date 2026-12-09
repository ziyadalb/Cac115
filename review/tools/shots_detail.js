// Close-up screenshots of the interactive parts, for a visual check.
const { chromium } = require('playwright');
const path = require('path');
const URL = 'file://' + path.resolve(__dirname, '..', 'index.html');
const OUT = path.resolve(__dirname, '..', 'build', 'shots');

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 820, height: 1180 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();

  // string lab on s6, switched to replace
  await page.goto(URL + '#s6');
  const lab = page.locator('.lab').first();
  await lab.locator('[data-op="replace"]').click();
  await lab.locator('[data-k="len"][data-d="-1"]').click();
  await lab.screenshot({ path: path.join(OUT, 'detail-strlab.png') });

  // rooms lab for the biggest trap, stepped into f1
  await page.goto(URL + '#f10');
  const rooms = page.locator('.lab.rooms').nth(3);
  await rooms.scrollIntoViewIfNeeded();
  for (let i = 0; i < 6; i++) await rooms.locator('[data-m="next"]').click();
  await rooms.screenshot({ path: path.join(OUT, 'detail-rooms.png') });

  // a wrong answer with its feedback
  await page.goto(URL + '#f10');
  const q = page.locator('#q-f10_q2');
  await q.scrollIntoViewIfNeeded();
  await q.locator('[data-a="show"]').click();
  await q.locator('.opt[data-i="2"]').click();
  await q.screenshot({ path: path.join(OUT, 'detail-feedback.png') });

  // trace table answered
  const t = page.locator('#q-f10_q1');
  await t.scrollIntoViewIfNeeded();
  const D = await page.evaluate(() => JSON.parse(document.getElementById('data').textContent));
  const rows = D.q.f10_q1.rows;
  const picks = ['0', '1', '0', '2'];
  for (let i = 0; i < rows.length; i++) await t.locator('.row[data-r="' + i + '"] button[data-c="' + picks[i] + '"]').click();
  await t.locator('[data-a="check"]').click();
  await t.screenshot({ path: path.join(OUT, 'detail-table.png') });

  // writing question revealed
  await page.goto(URL + '#sbank');
  const w = page.locator('#q-sb3');
  await w.scrollIntoViewIfNeeded();
  await w.locator('[data-a="reveal"]').click();
  await w.locator('[data-a="wrong"]').click();
  await w.screenshot({ path: path.join(OUT, 'detail-write.png') });

  // number line and char lab
  await page.goto(URL + '#f2');
  await page.locator('.lab').first().screenshot({ path: path.join(OUT, 'detail-numline.png') });
  await page.goto(URL + '#f3');
  await page.locator('.lab').first().screenshot({ path: path.join(OUT, 'detail-chars.png') });

  // narrow title check
  const ctx2 = await browser.newContext({ viewport: { width: 400, height: 860 } });
  const p2 = await ctx2.newPage();
  await p2.goto(URL + '#f10');
  await p2.screenshot({ path: path.join(OUT, 'detail-split-title.png') });
  await browser.close();
  console.log('done');
})();
