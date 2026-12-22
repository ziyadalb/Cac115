// Drives the built page in Chromium: every step of every idea at four sizes
// (overflow, clipped text, console errors), then a click-through that answers
// every question correctly, then the mock exam.
// usage: node tools/test_ui.js
const { chromium } = require('playwright');
const path = require('path');
const URL = 'file://' + path.resolve(__dirname, '..', 'index.html');
const SIZES = [['ipad-land', 1180, 820, 'light'], ['ipad-port', 820, 1180, 'light'], ['ipad-dark', 820, 1180, 'dark'], ['phone', 400, 860, 'light']];
const PAGES = ['home', 'sbank', 'fbank', 'obank', 'mixed', 'mock', 'traps', 'ref', 'words', 'mistakes'];

// anything wider than the window that is not inside its own scroller
const tooWide = () => {
  const W = document.documentElement.clientWidth, out = [];
  for (const e of document.querySelectorAll('#main *, .top *')) {
    const r = e.getBoundingClientRect();
    if (!r.width || (r.right <= W + 1 && r.left >= -1)) continue;
    let p = e.parentElement, ok = false;
    while (p && p !== document.body) { if (/auto|scroll|hidden/.test(getComputedStyle(p).overflowX)) { ok = true; break; } p = p.parentElement; }
    if (!ok) { out.push(e.tagName + '.' + (e.getAttribute('class') || '') + ' ' + Math.round(r.left) + '..' + Math.round(r.right)); if (out.length > 2) break; }
  }
  return out;
};

(async () => {
  const browser = await chromium.launch();
  const errors = [], wide = [];
  let D = null, steps = 0;
  const listen = (page, name) => {
    page.on('pageerror', e => errors.push(name + ': ' + e.message));
    page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|ERR_/.test(m.text())) errors.push(name + ' console: ' + m.text()); });
  };
  const walk = async ([name, w, h, scheme]) => {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, colorScheme: scheme, hasTouch: true });
    const page = await ctx.newPage(); listen(page, name);
    await page.goto(URL + '#home');
    const data = await page.evaluate(() => JSON.parse(document.getElementById('data').textContent)); D = data;
    const stops = [...PAGES];
    for (const i of data.ideas) {
      const n = i.blocks.filter(b => b[0] === 'step').length + (i.quick.length ? 1 : 0);
      for (let k = 1; k <= n; k++) stops.push(i.id + '-' + k);
    }
    for (const s of stops) {
      await page.evaluate(x => { location.hash = x; }, s);
      await page.waitForTimeout(35);
      const bad = await page.evaluate(tooWide);
      if (bad.length) wide.push(name + ' #' + s + ' ' + bad.join(' | '));
      if (s.includes('-')) { const shown = await page.evaluate(() => document.querySelectorAll('.sec:not([hidden])').length); if (shown !== 1) errors.push(name + ' #' + s + ' shows ' + shown + ' steps'); }
    }
    steps = stops.length;
    await ctx.close();
  };

  const answerAll = async () => {
    const ctx = await browser.newContext({ viewport: { width: 1180, height: 820 } });
    const page = await ctx.newPage(); listen(page, 'click');
    await page.addInitScript(() => localStorage.setItem('csc115-all', '1'));
    await page.goto(URL + '#home');
    const data = await page.evaluate(() => JSON.parse(document.getElementById('data').textContent));
    const bad = []; let answered = 0;
    for (const r of [...data.ideas.map(i => i.id), 'sbank', 'fbank', 'obank', 'mixed']) {
      await page.goto(URL + '#' + r);
      await page.waitForTimeout(60);
      for (const qid of await page.$$eval('article.q', els => els.map(e => e.id.slice(2)))) {
        const q = data.q[qid], card = '#q-' + qid;
        if (q.kind === 'trace') await page.click(card + ' [data-a="show"]');
        if (q.kind === 'mcq' || q.kind === 'trace') {
          await page.click(card + ' .opt[data-i="' + q.ans + '"]');
          if (!(await page.$(card + ' .fb.ok'))) bad.push(qid);
        } else if (q.kind === 'table') {
          for (let ri = 0; ri < q.rows.length; ri++) await page.click(card + ' .row[data-r="' + ri + '"] button[data-c="' + q.rows[ri].ok + '"]');
          await page.click(card + ' [data-a="check"]');
          if (!(await page.$(card + ' .fb.ok'))) bad.push(qid);
        } else { await page.click(card + ' [data-a="reveal"]'); await page.click(card + ' [data-a="right"]'); }
        answered++;
      }
    }
    await page.goto(URL + '#home'); await page.waitForTimeout(80);
    const ticks = await page.$$eval('.chap li a.ok', e => e.length);
    await page.goto(URL + '#f10');
    for (const l of await page.$$('.lab.rooms')) await (await l.$('[data-m="end"]')).click();
    const endNotes = await page.$$eval('.lab.rooms .say', e => e.filter(x => /البرنامج خلص/.test(x.textContent)).length + '/' + e.length);
    await page.goto(URL + '#s5');
    await page.click('#q-s5_q1 .opt[data-i="0"]').catch(() => {});
    const tagged = await page.evaluate(() => JSON.parse(localStorage.getItem('csc115-review-v1')).tags.find_pos);
    await ctx.close();
    return { answered, bad, ticks, endNotes, tagged };
  };

  const mock = async () => {
    const ctx = await browser.newContext({ viewport: { width: 1180, height: 820 } });
    const page = await ctx.newPage(); listen(page, 'mock');
    await page.goto(URL + '#mock');
    const data = await page.evaluate(() => JSON.parse(document.getElementById('data').textContent));
    await page.click('#go');
    const ids = data.banks.mock;
    for (let i = 0; i < ids.length; i++) {
      const qid = ids[i], q = data.q[qid];
      if (q.kind === 'mcq' || q.kind === 'trace') await page.click('#q-' + qid + ' .opt[data-i="' + q.ans + '"]');
      else if (q.kind === 'table') { for (let ri = 0; ri < q.rows.length; ri++) await page.click('#q-' + qid + ' .row[data-r="' + ri + '"] button[data-c="' + q.rows[ri].ok + '"]'); }
      else await page.click('#wr');
      if (i < ids.length - 1) await page.click('#nx');
    }
    await page.click('#sb'); await page.click('.dlg [data-y]');
    const before = await page.$eval('.score b', e => e.textContent);
    for (const b of await page.$$('#qs [data-a="right"]')) await b.click();
    const after = await page.$eval('.score b', e => e.textContent);
    await ctx.close();
    return { before, after };
  };

  // the way a student moves: next, next, back button, then return from home
  const moving = async () => {
    const ctx = await browser.newContext({ viewport: { width: 820, height: 1180 } });
    const page = await ctx.newPage(); listen(page, 'moving');
    await page.goto(URL + '#s5');
    await page.click('.sec:not([hidden]) .go'); await page.click('.sec:not([hidden]) .go');
    const at3 = await page.evaluate(() => location.hash);
    await page.goBack(); await page.waitForTimeout(80);
    const back = await page.evaluate(() => [location.hash, document.querySelector('.sec:not([hidden])').id]);
    await page.click('.top .home'); await page.waitForTimeout(80);
    const cont = await page.$eval('.cont', e => e.getAttribute('href'));
    await page.click('.cont'); await page.click('#allbtn'); await page.waitForTimeout(80);
    const all = await page.$$eval('.sec:not([hidden])', e => e.length);
    await ctx.close();
    return { at3, back, cont, all };
  };

  const [a, m, mv] = await Promise.all([answerAll(), mock(), moving(), ...SIZES.map(walk)]);
  await browser.close();
  console.log('screens checked at each of', SIZES.length, 'sizes:', steps);
  console.log('answered by clicking:', a.answered, '| wrong feedback on correct clicks:', a.bad.length ? a.bad : 'none');
  console.log('ideas ticked on the home page:', a.ticks, 'of', D.ideas.length - 1, '| labs that reach the end:', a.endNotes, '| wrong answer logged:', a.tagged);
  console.log('mock score before self-marking:', m.before, '| after:', m.after);
  console.log('moving:', JSON.stringify(mv));
  console.log('too wide:', wide.length ? wide.slice(0, 20) : 'none');
  console.log('errors:', errors.length ? errors.slice(0, 10) : 'none');
  if (wide.length || errors.length || a.bad.length) process.exit(1);
})();
