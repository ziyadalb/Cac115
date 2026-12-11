// Drives the built page in Chromium: screenshots, overflow, console errors,
// and a click-through that answers every question correctly.
// usage: node tools/test_ui.js [shots]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const URL = 'file://' + path.resolve(__dirname, '..', 'index.html');
const OUT = path.resolve(__dirname, '..', 'build', 'shots');
const SHOTS = process.argv[2] === 'shots';
fs.mkdirSync(OUT, { recursive: true });
const sizes = [['ipad-land', 1180, 820], ['ipad-port', 820, 1180], ['split', 400, 860]];

(async () => {
  const browser = await chromium.launch();
  const errors = [];
  const overflow = [];
  for (const [name, w, h] of sizes) {
    const schemes = name === 'ipad-port' ? ['light', 'dark'] : ['light'];
    for (const scheme of schemes) {
      const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, colorScheme: scheme, hasTouch: true });
      const page = await ctx.newPage();
      page.on('pageerror', e => errors.push(name + ': ' + e.message));
      page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|ERR_/.test(m.text())) errors.push(name + ' console: ' + m.text()); });
      for (const r of ['home', 'pre', 's1', 's5', 's6', 'f2', 'f3', 'f7', 'f10', 'o1', 'o2', 'o3', 'o4', 'o5', 'o6', 'o7', 'o8', 'sbank', 'fbank', 'obank', 'mixed', 'mock', 'traps', 'ref', 'words', 'mistakes']) {
        await page.goto(URL + '#' + r);
        await page.waitForTimeout(120);
        const ov = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
        if (ov > 0) overflow.push(name + '/' + scheme + ' #' + r + ' +' + ov + 'px');
        if (SHOTS && scheme === 'light' && ['home', 's5', 'f10', 'o1', 'o5', 'o8', 'obank'].includes(r)) {
          await page.screenshot({ path: path.join(OUT, name + '-' + r + '.png') });
        }
      }
      if (SHOTS && scheme === 'dark') {
        await page.goto(URL + '#f7');
        await page.waitForTimeout(150);
        await page.screenshot({ path: path.join(OUT, name + '-dark-f7.png') });
      }
      await ctx.close();
    }
  }

  const ctx = await browser.newContext({ viewport: { width: 1180, height: 820 } });
  const page = await ctx.newPage();
  page.on('pageerror', e => errors.push('click: ' + e.message));
  await page.goto(URL + '#home');
  const D = await page.evaluate(() => JSON.parse(document.getElementById('data').textContent));
  const routes = [...D.ideas.map(i => i.id), 'sbank', 'fbank', 'obank', 'mixed'];
  let answered = 0;
  const bad = [];
  for (const r of routes) {
    await page.goto(URL + '#' + r);
    await page.waitForTimeout(60);
    const ids = await page.$$eval('article.q', els => els.map(e => e.id.slice(2)));
    for (const qid of ids) {
      const q = D.q[qid];
      const card = '#q-' + qid;
      if (q.kind === 'trace') await page.click(card + ' [data-a="show"]');
      if (q.kind === 'mcq' || q.kind === 'trace') {
        await page.click(card + ' .opt[data-i="' + q.ans + '"]');
        if (!(await page.$(card + ' .fb.ok'))) bad.push(qid);
      } else if (q.kind === 'table') {
        for (let ri = 0; ri < q.rows.length; ri++) {
          await page.click(card + ' .row[data-r="' + ri + '"] button[data-c="' + q.rows[ri].ok + '"]');
        }
        await page.click(card + ' [data-a="check"]');
        if (!(await page.$(card + ' .fb.ok'))) bad.push(qid);
      } else {
        await page.click(card + ' [data-a="reveal"]');
        await page.click(card + ' [data-a="right"]');
      }
      answered++;
    }
  }

  await page.goto(URL + '#s5');
  await page.click('#q-s5_q1 .opt[data-i="0"]');
  const tagged = await page.evaluate(() => JSON.parse(localStorage.getItem('csc115-review-v1')).tags.find_pos);

  await page.goto(URL + '#f10');
  for (const l of await page.$$('.lab.rooms')) {
    const b = await l.$('[data-m="end"]');
    await b.click();
  }
  const endNote = await page.$eval('.lab.rooms .say', e => e.textContent);

  await page.goto(URL + '#mock');
  await page.click('#go');
  for (let i = 0; i < D.banks.mock.length; i++) {
    const qid = D.banks.mock[i];
    const q = D.q[qid];
    if (q.kind === 'mcq' || q.kind === 'trace') {
      await page.click('#q-' + qid + ' .opt[data-i="' + q.ans + '"]');
    } else if (q.kind === 'table') {
      for (let ri = 0; ri < q.rows.length; ri++) {
        await page.click('#q-' + qid + ' .row[data-r="' + ri + '"] button[data-c="' + q.rows[ri].ok + '"]');
      }
    } else {
      await page.click('#wr');
    }
    if (i < D.banks.mock.length - 1) await page.click('#nx');
  }
  await page.click('#sb');
  await page.click('.dlg [data-y]');
  const before = await page.$eval('.score b', e => e.textContent);
  for (const b of await page.$$('#qs [data-a="right"]')) await b.click();
  const after = await page.$eval('.score b', e => e.textContent);
  if (SHOTS) await page.screenshot({ path: path.join(OUT, 'mock-results.png') });
  await ctx.close();
  await browser.close();

  console.log('answered by clicking:', answered, '| wrong feedback on correct clicks:', bad.length ? bad : 'none');
  console.log('wrong answer logged as find_pos:', tagged);
  console.log('lab end note:', endNote.slice(0, 80));
  console.log('mock score before self-marking:', before, '| after:', after);
  console.log('horizontal overflow:', overflow.length ? overflow : 'none');
  console.log('errors:', errors.length ? errors : 'none');
})();
