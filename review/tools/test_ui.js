// Drives the built page in Chromium: every step of every idea at four sizes
// (overflow, clipped text, console errors), then a click-through that answers
// every question correctly, then the mock exam.
// It also taps through every lab: the running line must stay on the screen, no code line may be cut,
// and the "next lap" button must land on the right step. In the road labs every value is tapped: the lines
// that light up, the tests and the output must be the ones the program gave.
// In the summary it opens every writing question and compares the solution with the data, tries "question only",
// the locked mock questions, every jump link, and the back button.
// usage: node tools/test_ui.js
const { chromium } = require('playwright');
const path = require('path');
const URL = 'file://' + path.resolve(__dirname, '..', 'index.html');
const SIZES = [['ipad-land', 1180, 820, 'light'], ['ipad-port', 820, 1180, 'light'], ['ipad-dark', 820, 1180, 'dark'], ['phone', 400, 860, 'light']];
const BANKS = ['cbank', 'lbank', 'abank', 'sbank', 'fbank', 'obank'];
const PAGES = ['home', ...BANKS, 'mixed', 'mock', 'traps', 'ref', 'words', 'mistakes'];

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
  // a table whose last column can only be seen by dragging it
  for (const e of document.querySelectorAll('.sec:not([hidden]) .scroll, .sum .scroll')) if (e.clientWidth && e.scrollWidth > e.clientWidth + 2) out.push('a cut table, ' + e.scrollWidth + ' in ' + e.clientWidth);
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
  const walk = async ([name, w, h, scheme], half) => {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, colorScheme: scheme, hasTouch: true });
    const page = await ctx.newPage(); listen(page, name);
    await page.goto(URL + '#home');
    const data = await page.evaluate(() => JSON.parse(document.getElementById('data').textContent)); D = data;
    const stops = [...PAGES, 'sum', ...data.sum.lessons.map(s => 'sum-' + s.id), 'sum-codes'];
    for (const i of data.ideas) {
      const n = i.blocks.filter(b => b[0] === 'step').length + (i.quick.length ? 1 : 0);
      for (let k = 1; k <= n; k++) stops.push(i.id + '-' + k);
    }
    for (const s of stops.filter((_, k) => k % 2 === half)) {
      await page.evaluate(x => { location.hash = x; }, s);
      await page.waitForTimeout(35);
      if (s.startsWith('sum-')) {               // everything that opens is open while it is measured
        await page.evaluate(() => { const b = document.querySelector('[data-a="mock"]'); if (b) b.click(); });
        await page.evaluate(() => document.querySelectorAll('.sum details').forEach(d => { d.open = true; }));
        await page.waitForTimeout(60);
      }
      const bad = await page.evaluate(tooWide);
      if (bad.length) wide.push(name + ' #' + s + ' ' + bad.join(' | '));
      if (s.includes('-') && !s.startsWith('sum')) { const shown = await page.evaluate(() => document.querySelectorAll('.sec:not([hidden])').length); if (shown !== 1) errors.push(name + ' #' + s + ' shows ' + shown + ' steps'); }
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
    const bad = []; let answered = 0, hints = 0;
    for (const r of [...data.ideas.map(i => i.id), ...BANKS, 'mixed']) {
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
        } else {
          const want = q.kind === 'write' ? [q.explain, q.hint].filter(Boolean).length : 0;
          for (let k = 1; k <= want; k++) {
            await page.click(card + ' [data-a="hint"]');
            if ((await page.$$(card + ' .hint')).length !== k) errors.push('hint ' + k + ' of ' + qid + ' does not show');
          }
          hints += want;
          if (await page.$(card + ' [data-a="hint"]')) errors.push(qid + ' still offers a hint');
          await page.click(card + ' [data-a="reveal"]');
          if (await page.$(card + ' .hint')) errors.push('the hints of ' + qid + ' stay after the answer');
          if (q.marks) {
            for (let k = 0; k < q.marks.length; k++) await page.click(card + ' [data-ck="' + k + '"]');
            await page.click(card + ' [data-a="grade"]');
            const all = q.marks.reduce((x, y) => x + y, 0);
            if (!(await page.$eval(card + ' .self', e => e.textContent)).includes(all + ' من ' + all)) bad.push(qid);
          } else await page.click(card + ' [data-a="right"]');
        }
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
    return { answered, bad, ticks, endNotes, tagged, hints };
  };

  const loopLabs = async () => {
    const ctx = await browser.newContext({ viewport: { width: 1180, height: 820 } });
    const page = await ctx.newPage(); listen(page, 'loop labs');
    await page.addInitScript(() => localStorage.setItem('csc115-all', '1'));
    await page.goto(URL + '#home');
    const data = await page.evaluate(() => JSON.parse(document.getElementById('data').textContent));
    // every loop lab: walk to the end one tap at a time, the table must match the steps' own values
    let laps = 0;
    for (const i of data.ideas.filter(x => x.blocks.some(b => b[0] === 'lab' && b[1] === 'laps'))) {
      await page.goto(URL + '#' + i.id); await page.waitForTimeout(60);
      for (const l of await page.$$('.lab.laps')) {
        const L = data.labs[i.blocks.filter(b => b[1] === 'laps')[await page.$$eval('.lab.laps', (e, x) => e.indexOf(x), l)][2]];
        for (let k = 1; k < L.steps.length; k++) await (await l.$('[data-m="next"]')).click();
        const seen = await l.evaluate(e => [...e.querySelectorAll('.lt td:not(.old)')].map(x => x.textContent).filter(Boolean).join(' '));
        const want = L.steps.flatMap(s => s.w.map(([c, v]) => L.cols[c][1] === 'c' ? (v ? 'صح' : 'خطأ') : v)).join(' ');
        if (seen !== want) errors.push('loop lab in ' + i.id + ' shows ' + seen + ' instead of ' + want);
        if (!/خلص/.test(await l.evaluate(e => e.querySelector('.say').textContent))) errors.push('loop lab in ' + i.id + ' does not end');
        laps++;
      }
    }
    await ctx.close();
    return laps;
  };

  // every lab inside the lessons: tap to the end and look at the screen after each tap
  const labWalk = async (w, h, half) => {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, hasTouch: true, reducedMotion: 'reduce' });
    const page = await ctx.newPage(); listen(page, 'labs ' + w);
    await page.goto(URL + '#home');
    const stops = await page.evaluate(() => JSON.parse(document.getElementById('data').textContent).ideas.flatMap(i => {
      let n = 0;
      return i.blocks.flatMap(b => { if (b[0] === 'step') n++; return b[0] === 'lab' && /rooms|laps|solve/.test(b[1]) ? [[i.id + '-' + n, b[1], b[2]]] : []; });
    }));
    let taps = 0;
    for (const [s, kind, id] of stops.filter((_, k) => k % 2 === half)) {
      await page.evaluate(x => { location.hash = x; }, s); await page.waitForTimeout(40);
      const r = await page.evaluate(([kind, id]) => {
        const D = JSON.parse(document.getElementById('data').textContent), L = kind === 'solve' ? D.solves[id] : D.labs[id];
        const lab = document.querySelector('.sec:not([hidden]) .lab.' + kind), q = s => lab.querySelector(s), top = () => document.querySelector('.top').getBoundingClientRect().bottom;
        const at = () => +q('.cnt').textContent.split('/')[0], say = [];
        window.scrollTo(0, window.scrollY + lab.getBoundingClientRect().top - top() - 6);
        const n = +q('.cnt').textContent.split('/')[1];
        for (let k = 1; k <= n; k++) {
          const cp = q('.cpanel'), line = q('.ln.ex') || q('.ln.nx');
          if (cp.scrollWidth > cp.clientWidth + 2) say.push('step ' + k + ': a code line is cut');
          if (line && k > 1) {
            const l = line.getBoundingClientRect(), c = cp.getBoundingClientRect();
            const low = Math.min(c.bottom, q('.foot2').getBoundingClientRect().top), high = Math.max(c.top, top());
            if (l.top < high - 2 || Math.min(l.bottom, l.top + 34) > low + 2) say.push('step ' + k + ': the running line is hidden');
          }
          if (k < n) q('[data-m="next"]').click();
        }
        if (at() !== n) say.push('ends at ' + at() + ' of ' + n);
        if (kind === 'solve' ? !q('.runs .sample') : !/خلص/.test(q('.say').textContent)) say.push('does not say it is over');
        const jump = q('[data-m="jump"]');
        if (!L.jump) { if (getComputedStyle(jump).display !== 'none') say.push('an empty jump button'); }
        else {
          q('[data-m="reset"]').click();
          for (const x of [...L.jump.at.filter(x => x > 0), n - 1]) { jump.click(); if (at() !== x + 1) { say.push('the jump lands on ' + at() + ', not ' + (x + 1)); break; } if (at() === n) break; }
        }
        return { n, say };
      }, [kind, id]);
      taps += r.n;
      r.say.forEach(x => errors.push('lab ' + id + ' in #' + s + ' at ' + w + 'x' + h + ': ' + x));
    }
    await ctx.close();
    return { labs: stops.filter((_, k) => k % 2 === half).length, taps };
  };

  // the road labs: before a tap nothing is given away; after it, the page shows exactly what ran
  const roads = async (w, h) => {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, hasTouch: true, reducedMotion: 'reduce' });
    const page = await ctx.newPage(); listen(page, 'roads ' + w);
    await page.goto(URL + '#home');
    const stops = await page.evaluate(() => JSON.parse(document.getElementById('data').textContent).ideas.flatMap(i => {
      let n = 0;
      return i.blocks.flatMap(b => { if (b[0] === 'step') n++; return b[0] === 'lab' && b[1] === 'road' ? [[i.id + '-' + n, b[2]]] : []; });
    }));
    let taps = 0;
    for (const [s, id] of stops) {
      await page.evaluate(x => { location.hash = x; }, s); await page.waitForTimeout(40);
      const r = await page.evaluate(id => {
        const L = JSON.parse(document.getElementById('data').textContent).labs[id], say = [];
        const lab = document.querySelector('.sec:not([hidden]) .lab.road'), all = (q, e = lab) => [...e.querySelectorAll(q)];
        if (all('.ln.ex, .ln.off, .ck').length || all('.con').some(e => e.textContent !== '؟')) say.push('gives the answer before a tap');
        L.values.forEach((v, k) => {
          all('.rbar button')[k].click();
          all('.rcol').forEach((col, c) => {
            const run = L.codes[c].runs[k], where = L.name + ' = ' + v + ', code ' + (c + 1) + ': ';
            all('.ln', col).forEach((ln, i) => {
              const on = run.ln[i + 1], now = ln.classList.contains('ex') ? 'ran' : ln.classList.contains('off') ? 'skipped' : 'passed';
              if (now !== (!on ? 'skipped' : on[0] === 'x' ? 'ran' : 'passed')) say.push(where + 'line ' + (i + 1) + ' is shown as ' + now);
              if (on && on[0] === 't' && !ln.querySelector(on[2] ? '.ck.y' : '.ck.f')) say.push(where + 'line ' + (i + 1) + ' has the wrong test');
            });
            if (all('.con', col)[0].textContent !== (run.out || 'ما طبع شي')) say.push(where + 'prints ' + all('.con', col)[0].textContent);
            const cp = all('.cpanel', col)[0], box = cp.getBoundingClientRect();
            if (cp.scrollWidth > cp.clientWidth + 2) say.push(where + 'a code line is cut');
            all('.ck', cp).forEach(e => { const b = e.getBoundingClientRect(), t = e.parentElement.children[1].getBoundingClientRect(); if (b.right > box.right + 1 || (b.left < t.right - 1 && Math.abs(b.top - t.top) < 14)) say.push(where + 'a mark covers the code'); });
          });
        });
        all('.rcol').pop().scrollIntoView({ block: 'end' });
        const bar = lab.querySelector('.rbar').getBoundingClientRect(), top = document.querySelector('.top').getBoundingClientRect().bottom;
        if (bar.top < top - 1 || bar.bottom > innerHeight) say.push('the values are off the screen at the last code');
        return { n: L.values.length, say };
      }, id);
      taps += r.n;
      r.say.forEach(x => errors.push('road ' + id + ' in #' + s + ' at ' + w + 'x' + h + ': ' + x));
    }
    await ctx.close();
    return { labs: stops.length, taps };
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
    // miss one line of every marked question: the score must drop by exactly that line
    let missed = 0;
    for (const qid of ids.filter(x => data.q[x].marks)) {
      for (let k = 1; k < data.q[qid].marks.length; k++) await page.click('#q-' + qid + ' [data-ck="' + k + '"]');
      await page.click('#q-' + qid + ' [data-a="grade"]'); missed += data.q[qid].marks[0];
    }
    const after = await page.$eval('.score', e => e.textContent) + ' | bars: ' + await page.$$eval('#hb .v', e => e.map(x => x.textContent).join(' '));
    // an attempt saved before the questions changed must not open on the new ones
    const ctx2 = await browser.newContext();
    await ctx2.addInitScript(() => localStorage.setItem('csc115-review-v1', JSON.stringify({ v: 1, ans: { s1_q1: { n: 1, f: 1, l: 1, t: 1 } }, tags: {}, last: null, mock: { hist: [{ t: 1, score: 20, total: 25 }], cur: { qs: ['m1', 'm2'], sel: { m1: 0 }, flag: {}, i: 0, end: Date.now() + 1e6 }, last: { t: 1, qs: ['m1'], sel: {}, res: {} } } })));
    const p2 = await ctx2.newPage(); listen(p2, 'old attempt');
    await p2.goto(URL + '#mock');
    if (!(await p2.$('#go')) || await p2.$('#rv')) errors.push('an old mock attempt was opened');
    const kept = await p2.evaluate(() => JSON.parse(localStorage.getItem('csc115-review-v1')).ans.s1_q1.l);
    if (kept !== 1) errors.push('old progress was lost');
    await ctx2.close();
    await ctx.close();
    return { before, after, missed };
  };

  // the way a student moves: next, next, back button, then return from home
  const moving = async () => {
    const ctx = await browser.newContext({ viewport: { width: 820, height: 1180 } });
    const page = await ctx.newPage(); listen(page, 'moving');
    await page.goto(URL + '#s5');
    // the page changes step on hashchange, so wait for the new step before the next tap
    await page.click('#sec-1 .go'); await page.waitForSelector('#sec-2:not([hidden]) .go');
    await page.click('#sec-2 .go'); await page.waitForSelector('#sec-3:not([hidden])');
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

  // the summary: every page reads clean, every link lands where it says, every solution is the one in the data
  const summary = async (w, h) => {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, hasTouch: true, reducedMotion: 'reduce' });
    const page = await ctx.newPage(), name = 'summary ' + w; listen(page, name);
    const say = x => errors.push(name + ': ' + x), go = async s => { await page.evaluate(x => { location.hash = x; }, s); if (s.startsWith('sum')) await page.waitForFunction(x => document.getElementById('main').dataset.idea === x, s === 'sum' ? 'sum-' : s.split('-').slice(0, 2).join('-')); await page.waitForTimeout(40); };
    // what is read outside the codes must not show the marks the text is written with
    const rawIn = sel => page.evaluate(sel => [...document.querySelectorAll(sel)].map(e => { const c = e.cloneNode(true); c.querySelectorAll('code, pre, .vl, .outp, .sample, .anno, .fig').forEach(x => x.remove()); return [e.dataset.q || '', (c.textContent.match(/\[\[|\*\*|`|@@|undefined|NaN|\[object/) || [])[0]]; }).filter(x => x[1]), sel);
    await page.goto(URL + '#s5-2'); await page.waitForTimeout(40);
    const D = await page.evaluate(() => JSON.parse(document.getElementById('data').textContent)), codes = D.sum.codes, last = () => page.evaluate(() => JSON.parse(localStorage.getItem('csc115-review-v1')).last), was = await last();
    await page.click('.top a[href="#sum"]'); await page.waitForTimeout(40);
    const cards = await page.$$eval('.sumi a', e => e.map(x => x.getAttribute('href').slice(1)));
    if (cards.join() !== [...D.sum.lessons.map(s => 'sum-' + s.id), 'sum-codes'].join()) say('the first page lists ' + cards);
    let jumps = 0;
    // a jump link: the heading must be under the bars that stay on top, and near them
    const lands = async (from, href) => {
      const y = await page.evaluate(h => { const e = document.getElementById(h), n = document.querySelector('.snav'), t = document.querySelector('.top').getBoundingClientRect().bottom, b = n.getBoundingClientRect(); return [e && e.querySelector('h2,h3').getBoundingClientRect().top, Math.max(t, b.width > innerWidth / 2 && b.bottom < innerHeight / 2 ? b.bottom : 0), document.documentElement.scrollHeight - innerHeight - scrollY]; }, href);
      if (y[0] == null) say('#' + href + ' in #' + from + ' is not on the page');
      else if (y[0] < y[1] - 1 || (y[0] > y[1] + 90 && y[2] > 2)) say('#' + href + ' lands at ' + Math.round(y[0]) + ', the bars end at ' + Math.round(y[1]));
      jumps++;
    };
    for (const s of cards) {
      await go(s);
      const r = await page.evaluate(() => { document.querySelectorAll('.wd').forEach(d => { d.open = true; }); return { n: document.querySelectorAll('.sec').length, on: document.querySelector('.snav [aria-current]').getAttribute('href').slice(1), j: [...document.querySelectorAll('.jump a')].map(a => a.getAttribute('href').slice(1)) }; });
      (await rawIn('#main')).forEach(x => say('#' + s + ' shows ' + x[1]));
      if (r.n !== 3 || r.j.length !== 3 || r.on !== s) say('#' + s + ' has ' + r.n + ' parts, ' + r.j.length + ' links, and marks ' + r.on);
      for (const j of r.j) { await page.evaluate(() => window.scrollTo(0, 0)); await page.click('.jump a[href="#' + j + '"]'); await page.waitForTimeout(30); await lands(s, j); }
    }
    for (const [g] of codes) { await go('sum'); await go('sum-codes-' + g); await lands('sum-codes', 'sum-codes-' + g); }
    // the mock questions stay closed until the student asks
    await go('sum-codes');
    const count = g => page.$$eval('#sum-codes-' + g + ' .cq', e => e.length);
    if (await count('mock')) say('the mock questions are open before the mock');
    await page.click('[data-a="mock"]'); await page.waitForTimeout(40);
    for (const [g, items] of codes) if (await count(g) !== items.length) say(g + ' shows ' + await count(g) + ' of ' + items.length);
    // open them all: each one shows its question and the solution in the data
    const text = s => s.replace(/\s+/g, ' ').trim();
    const read = () => page.$$eval('.cq', e => e.map(d => ({ id: d.dataset.q, open: d.open, pre: [...d.querySelectorAll('.sol pre')].map(p => p.textContent) })));
    await page.click('[data-a="all"]'); await page.waitForTimeout(150);
    let seen = await read(), solved = 0;
    for (const x of seen) {
      const q = D.q[x.id];
      if (!x.open) say(x.id + ' did not open');
      else if (!x.pre.length || text(x.pre[0]) !== text(q.model)) say(x.id + ' shows another solution');
      else solved++;
    }
    (await rawIn('.cq')).forEach(x => say(x[0] + ' shows ' + x[1]));
    if (seen.length !== codes.reduce((n, g) => n + g[1].length, 0)) say('there are ' + seen.length + ' writing questions');
    // question only: no solution until it is asked for, one at a time
    await page.click('[data-m="0"]'); await page.waitForTimeout(80);
    seen = await read(); if (seen.some(x => x.pre.length)) say('a solution shows in question only');
    await page.click('.cq [data-a="sol"]'); seen = await read();
    if (seen.filter(x => x.pre.length).length !== 1) say('one tap shows ' + seen.filter(x => x.pre.length).length + ' solutions');
    await page.click('[data-m="1"]'); await page.waitForTimeout(80);
    if ((await read()).some(x => !x.pre.length)) say('the solutions do not come back');
    await page.click('[data-a="all"]'); await page.waitForTimeout(80);
    if ((await read()).some(x => x.open)) say('they do not close');
    // leave for the lesson from an open question, then come back to the same place
    await page.click('.cq[data-q="a5_x"] summary'); await page.waitForTimeout(40);
    await page.evaluate(() => document.querySelector('.cq[data-q="a5_x"] .ft').scrollIntoView({ block: 'center' }));
    const y0 = await page.evaluate(() => scrollY);
    await page.click('.cq[data-q="a5_x"] .ft a'); await page.waitForTimeout(60); await page.goBack(); await page.waitForTimeout(80);
    const y1 = await page.evaluate(() => [scrollY, document.querySelector('.cq[data-q="a5_x"]').open]);
    if (Math.abs(y1[0] - y0) > 4 || !y1[1]) say('back from the lesson lands at ' + y1 + ' instead of ' + y0);
    // reading the summary must not move "continue"
    await go('home'); await go('sum-lp'); await go('sum-codes');
    if (await last() !== 'a5' && await last() !== was) say('"continue" moved to ' + await last());
    // after a mock exam its questions are open here
    await page.evaluate(() => { const k = 'csc115-review-v1', s = JSON.parse(localStorage.getItem(k)); s.mock.hist = [{ t: 1, score: 20, total: 40 }]; localStorage.setItem(k, JSON.stringify(s)); });
    await page.goto(URL + '#home'); await page.reload(); await go('sum-codes');
    if (!(await count('mock'))) say('the mock questions stay closed after the mock');
    await ctx.close();
    return { jumps, solved };
  };

  const LABS = [[820, 1180], [1180, 820], [600, 1060]], ROADS = [[820, 1180], [1180, 820], [400, 860]], SUMS = [[820, 1180], [1180, 820], [400, 860]];
  const [a, laps, m, mv, rd, su, ...lw] = await Promise.all([answerAll(), loopLabs(), mock(), moving(), Promise.all(ROADS.map(([w, h]) => roads(w, h))), Promise.all(SUMS.map(([w, h]) => summary(w, h))), ...LABS.flatMap(([w, h]) => [labWalk(w, h, 0), labWalk(w, h, 1)]), ...SIZES.flatMap(s => [walk(s, 0), walk(s, 1)])]);
  const walked = lw.slice(0, LABS.length * 2);
  await browser.close();
  console.log('screens checked at each of', SIZES.length, 'sizes:', steps);
  console.log('answered by clicking:', a.answered, '| wrong feedback on correct clicks:', a.bad.length ? a.bad : 'none');
  console.log('ideas ticked on the home page:', a.ticks, 'of', D.ideas.length - 1, '| labs that reach the end:', a.endNotes, '| wrong answer logged:', a.tagged, '| loop labs walked:', laps);
  console.log('labs walked in the lessons:', walked[0].labs + walked[1].labs, 'at', LABS.length, 'sizes,', walked.reduce((x, y) => x + y.taps, 0), 'taps | hints opened:', a.hints);
  console.log('road labs:', rd[0].labs, 'at', ROADS.length, 'sizes,', rd.reduce((x, y) => x + y.taps, 0), 'taps');
  console.log('summary: solutions compared', su.map(x => x.solved).join(' '), '| jump links followed', su.map(x => x.jumps).join(' '), 'at', SUMS.length, 'sizes');
  console.log('mock score before self-marking:', m.before, '| after, with', m.missed, 'marks left out:', m.after);
  console.log('moving:', JSON.stringify(mv));
  console.log('too wide:', wide.length ? wide.slice(0, 20) : 'none');
  console.log('errors:', errors.length ? errors.slice(0, 10) : 'none');
  if (wide.length || errors.length || a.bad.length) process.exit(1);
})();
