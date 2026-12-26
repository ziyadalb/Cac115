{
const D = JSON.parse(document.getElementById('data').textContent);
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
// arithmetic like "x = 1 - 2 = -1" or "3 × 4 = 12" reads left to right as one unit inside Arabic text
const OPND = '(?:\\*\\*)?-?(?:[A-Za-z_][\\w.]*(?:\\[\\w+\\])?(?:\\([\\w, .]*\\))?|\\d+(?:\\.\\d+)?)(?:\\*\\*)?';
const OPR = '(?:\\s*(?:==|!=|&lt;=|&gt;=|&lt;|&gt;|[-+×/%=])\\s*|\\s\\*\\s)';
const MATH = new RegExp(`(^|[\\s(،:«])(?![A-Za-z]{2,}-[A-Za-z]{2,})(${OPND}(?:${OPR}${OPND})+)(?=$|[\\s.،:)»؟!])`, 'g');
const md = t => esc(t).split(/(`[^`]+`)/).map(p => p.length > 1 && p[0] === '`' && p[p.length - 1] === '`' ? `<code dir="ltr">${p.slice(1, -1)}</code>` : p.replace(MATH, '$1<span class="mth">$2</span>').replace(/(^|[\s(،:«*])(-\d+(?:\.\d+)?)/g, '$1<span class="neg">$2</span>').replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>')).join('').replace(/\n/g, '<br>');
const AR = /[؀-ۿ]/;
const LEVEL = {1: 'سهل', 2: 'متوسط', 3: 'صعب'};
const KIND = {mcq: 'اختيار', trace: 'تتبع', table: 'جدول تتبع', write: 'كتابة', fill: 'أكمل السطر'};
// chapters in study order: [ideas' ch, name, name in English, practice bank]
const CHAPS = [['cond', 'الشروط', 'Selection', 'cbank'], ['lp', 'التكرار', 'Loops', 'lbank'], ['arr', 'المصفوفات', 'Arrays', 'abank'], ['str', 'النصوص', 'Strings', 'sbank'], ['fn', 'الدوال', 'Functions', 'fbank'], ['oop', 'الكلاسات', 'OOP', 'obank']];
const CH = {pre: 'قبل تبدأ', ...Object.fromEntries(CHAPS.map(c => [c[0], c[1]]))};
const BANKS = CHAPS.map(c => c[3]);
const IDEA = Object.fromEntries(D.ideas.map(i => [i.id, i]));
const SEQ = ['pre', ...CHAPS.flatMap(([ch, , , bank]) => [...D.ideas.filter(i => i.ch === ch).map(i => i.id), bank]), 'sum', 'mixed', 'mock', 'traps'];
const PAGE = {...Object.fromEntries(CHAPS.map(c => [c[3], 'تدريب ' + c[1]])), sum: 'الملخص', mixed: 'أسئلة مدموجة', mock: 'الاختبار التجريبي', traps: 'ورقة الفخاخ', ref: 'المرجع', words: 'القاموس', mistakes: 'أغلاطي', practice: 'أعد اللي غلطت فيه', home: 'الرئيسية'};
const ALLQ = [...new Set([...D.ideas.flatMap(i => [...(i.inq || []), ...i.quick]), ...BANKS.flatMap(b => D.banks[b]), ...D.banks.mixed])];

/* ---------- state ---------- */
const KEY = 'csc115-review-v1';
let ALL = false; try { ALL = !!localStorage.getItem('csc115-all'); } catch (e) {}
let S = {v: 1, ans: {}, tags: {}, last: null, mock: {cur: null, hist: []}};
try { const s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s && s.v === 1) S = Object.assign(S, s); } catch (e) {}
S.mock = S.mock || {cur: null, hist: []};
// an attempt saved on an older version of the mock no longer matches its questions
if (S.mock.cur && S.mock.cur.k !== D.mkey) S.mock.cur = null;
if (S.mock.last && S.mock.last.k !== D.mkey) S.mock.last = null;
const full = qid => (D.q[qid].marks || [1]).reduce((a, b) => a + b, 0);
let syncState = 'local';
function save() {
  try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {}
  queueSync();
}
function record(qid, ok, tag) {
  const a = S.ans[qid] || {n: 0};
  if (!a.n) a.f = ok ? 1 : 0;
  a.l = ok ? 1 : 0; a.n++; a.t = Date.now();
  S.ans[qid] = a;
  if (!ok && tag) S.tags[tag] = (S.tags[tag] || 0) + 1;
  save(); topbar();
}
const done = id => IDEA[id] && [...(IDEA[id].inq || []), ...IDEA[id].quick].every(q => S.ans[q]);

/* ---------- code highlight ---------- */
const KW = new Set('if else for while do switch case break default return continue using namespace const static_cast true false class public private protected struct this'.split(' '));
const TY = new Set('int float double char bool void string'.split(' '));
const LB = new Set('cout cin endl getline std'.split(' '));
const TOK = /(\/\/[^\n]*)|("(?:\\.|[^"\\\n])*")|('(?:\\.|[^'\\\n])*')|(#\s*\w+(?:\s*<[^>\n]*>)?)|(\b\d+(?:\.\d+)?\b)|(\b[A-Za-z_]\w*\b)/g;
function hl(code) {
  let out = '', last = 0, m;
  TOK.lastIndex = 0;
  while ((m = TOK.exec(code))) {
    out += esc(code.slice(last, m.index));
    const [w] = m;
    let c = '';
    if (m[1]) c = 'c'; else if (m[2] || m[3]) c = 's'; else if (m[4]) c = 'p'; else if (m[5]) c = 'n';
    else if (KW.has(w)) c = 'k'; else if (TY.has(w)) c = 't'; else if (LB.has(w)) c = 'l';
    out += c ? `<span class="${c}">${esc(w)}</span>` : esc(w);
    last = m.index + w.length;
  }
  return out + esc(code.slice(last));
}
const codeBlock = (code, cls = '') => `<div class="scroll"><pre class="code ${cls}" dir="ltr"><code>${hl(code)}</code></pre></div>`;

/* ---------- svg icons ---------- */
const IC = {
  ok: '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  mid: '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4.5v9.5M12 19v.4" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/></svg>',
  no: '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>',
  next: '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  prev: '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
};

/* ---------- option text ---------- */
function optText(t) {
  if (t.startsWith('~')) return `<span class="ot ltr">${esc(t.slice(1))}</span>`;
  if (AR.test(t)) return `<span class="ot">${md(t)}</span>`;
  const shown = esc(t).replace(/␣/g, '<span class="spc">␣</span>');
  return `<span class="ot code">${shown}</span>`;
}

/* ---------- question card ---------- */
const marksText = n => `${n} ${n > 10 ? 'درجة' : 'درجات'}`, minutes = n => `${n} ${n > 10 ? 'دقيقة' : 'دقايق'}`;
function qHead(q, num) {
  const src = q.src ? `<span class="tag src">${q.src.startsWith('مبني') ? '' : 'من '}${esc(q.src)}</span>` : '';
  const st = S.ans[q.id] ? (S.ans[q.id].l ? `<span class="st0" style="color:var(--ok)">${IC.ok} حلّيته</span>` : `<span class="st0" style="color:var(--bad)">آخر مرة غلطت</span>`) : '';
  return `<div class="qh"><span class="num">${num ? 'س' + num : ''}</span><span>${KIND[q.kind]}</span><span class="lv${q.level}">${LEVEL[q.level]}</span>${q.marks ? `<span>${marksText(full(q.id))}</span>` : ''}${src}${st}</div>`;
}
function specHTML(sp) {
  const tb = (head, rows) => `<div class="scroll"><table class="t"><thead><tr>${head.map(x => `<th>${x}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map(c => `<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
  return `<div class="spec" dir="ltr"><div class="sh">Private members of class ${esc(sp.name)}</div>${tb(['Member', 'Type'], sp.private)}<div class="sh">Public member functions of class ${esc(sp.name)}</div>${tb(['Function', 'Description'], sp.public)}</div>`;
}
function qBody(q) {
  let h = `<div class="ask md">${md(q.ask)}</div>`;
  if (q.en) h += `<div class="en">${esc(q.en)}</div>`;
  if (q.spec) h += specHTML(q.spec);
  if (q.uml) h += blockHTML(['uml', ...q.uml]);
  if (q.code) h += codeBlock(q.code);
  if (q.sample && (q.kind === 'write' || q.kind === 'fill')) h += `<div class="sample">${esc(q.sample)}</div>`;
  return h;
}
// the solution, how to think about it, and other right ways to write it
function answerHTML(q) {
  let h = `<h3 style="margin-top:12px">الحل</h3>${codeBlock(q.model)}`;
  if (q.explain) h += `<div class="box expl md"><span class="lb">كيف تفكر فيه:</span>${md(q.explain)}</div>`;
  const vars = q.variants || [];
  if (vars.length) h += `<div class="md small">وهذي بعد صحيحة:</div>${vars.map(v => codeBlock(v)).join('')}`;
  if (q.note) h += `<div class="box note md">${md(q.note)}</div>`;
  return h;
}
function card(qid, num, host, mode = 'learn', pre = null) {
  const q = D.q[qid];
  const el = document.createElement('article');
  el.className = 'q'; el.id = 'q-' + qid;
  host.appendChild(el);
  const draw = () => { el.innerHTML = qHead(q, num) + `<div class="qb">${qBody(q)}<div class="qa"></div><div class="labslot"></div></div>`; fill(); };
  const qa = () => $('.qa', el);
  function fill() {
    if (q.kind === 'mcq' || q.kind === 'trace') {
      if (q.kind === 'trace' && mode === 'learn' && pre == null) {
        qa().innerHTML = `<div class="gate"><p>حلّه في راسك أو في ورقتك أول: وش بيطلع؟</p><button class="btn pri" data-a="show">حلّيته، وريني الخيارات</button></div>`;
      } else options();
    } else if (q.kind === 'table') table();
    else writeQ();
  }
  function options() {
    const sel = pre;
    qa().innerHTML = `<div class="opts">${q.options.map((o, i) => `<button class="opt" data-i="${i}"><span class="lt">${'abcd'[i]}</span>${optText(o[0])}<span class="mk"></span></button>`).join('')}</div><div class="fbx"></div>`;
    if (mode === 'exam') {
      const cur = S.mock.cur;
      const v = cur && cur.sel[qid];
      $$('.opt', el).forEach(b => b.classList.toggle('sel', +b.dataset.i === v));
    } else if (sel != null) judge(sel, true);
  }
  function judge(i, review) {
    const ok = i === q.ans;
    $$('.opt', el).forEach(b => {
      const j = +b.dataset.i; b.disabled = true;
      if (j === q.ans) { b.classList.add('good'); $('.mk', b).innerHTML = IC.ok; }
      else if (j === i) { b.classList.add('bad'); $('.mk', b).innerHTML = IC.no; }
    });
    const chosen = i >= 0 ? q.options[i] : null, right = q.options[q.ans];
    let h = `<div class="fb ${ok ? 'ok' : 'no'}"><div class="h">${ok ? 'صح' : chosen ? 'غلط' : 'ما جاوبته'}</div>`;
    h += ok ? `<div class="md">${md(right[1])}</div>` : `${chosen ? `<div class="md">${md(chosen[1])}</div>` : ''}<div class="md" style="margin-top:6px"><b>الصح ${'abcd'[q.ans]}:</b> ${md(right[1])}</div>`;
    if (!ok && chosen && chosen[2] && D.tags[chosen[2]]) {
      const [name, idea] = D.tags[chosen[2]];
      h += `<div class="small" style="margin-top:6px">الغلطة: <b>${md(name)}</b>${idea ? ` · <a href="#${idea}">ارجع للشرح</a>` : ''}</div>`;
    }
    h += `<details style="margin-top:8px"><summary class="lnk" style="display:inline-block">ليش الخيارات الثانية غلط؟</summary><ul>${q.options.map((o, j) => j === q.ans ? '' : `<li><b dir="ltr">${'abcd'[j]}</b> ${md(o[1])}</li>`).join('')}</ul></details>`;
    if (q.explain) h += `<div class="md" style="margin-top:6px">${md(q.explain)}</div>`;
    h += `</div><div class="act">${review ? '' : '<button class="btn" data-a="again">حاول مرة ثانية</button>'}${q.lab ? '<button class="btn" data-a="lab">وريني خطوة خطوة</button>' : ''}</div>`;
    $('.fbx', el).innerHTML = h;
    if (!review) record(qid, ok, ok || !chosen ? null : chosen[2]);
  }
  function table() {
    const cur = mode === 'exam' ? (S.mock.cur.sel[qid] || {}) : {};
    qa().innerHTML = `<div class="rows">${q.rows.map((r, ri) => `<div class="row" data-r="${ri}"><div class="rl2 md">${md(r.label)}</div><div class="rc">${r.choices.map(c => `<button data-c="${esc(c)}" class="${cur[ri] === c ? 'sel' : ''}">${esc(c)}</button>`).join('')}</div><div class="why"></div></div>`).join('')}</div>${mode === 'exam' ? '' : '<div class="act"><button class="btn pri" data-a="check" disabled>تحقق</button>' + (q.lab ? '<button class="btn" data-a="lab">وريني خطوة خطوة</button>' : '') + '</div>'}<div class="fbx"></div>`;
    if (pre) judgeTable(pre, true);
  }
  function tableSel() { const s = {}; $$('.row', el).forEach(r => { const b = $('.rc button.sel', r); if (b) s[r.dataset.r] = b.dataset.c; }); return s; }
  function judgeTable(sel, review) {
    let good = 0;
    q.rows.forEach((r, ri) => {
      const row = $(`.row[data-r="${ri}"]`, el);
      $$('.rc button', row).forEach(b => { b.disabled = true; b.classList.remove('sel'); if (b.dataset.c === r.ok) b.classList.add('good'); else if (b.dataset.c === sel[ri]) b.classList.add('bad'); });
      if (sel[ri] === r.ok) good++;
      $('.why', row).innerHTML = md(r.why);
    });
    const ok = good === q.rows.length;
    $('.fbx', el).innerHTML = `<div class="fb ${ok ? 'ok' : 'no'}"><div class="h">${ok ? 'كلها صح' : `${good} من ${q.rows.length} صح`}</div>${q.explain ? `<div class="md">${md(q.explain)}</div>` : ''}</div><div class="act">${review ? '' : '<button class="btn" data-a="again">حاول مرة ثانية</button>'}${q.lab ? '<button class="btn" data-a="lab">وريني خطوة خطوة</button>' : ''}</div>`;
    const btn = $('[data-a="check"]', el); if (btn) btn.remove();
    if (!review) record(qid, ok, ok ? null : q.tag);
  }
  function writeQ() {
    let h = '';
    if (mode === 'exam' && !pre) {
      h = `<div class="paper">اكتب حلك في ورقتك. الحل يطلع بعد ما تسلّم الاختبار.</div>`;
      qa().innerHTML = h; return;
    }
    const n = hints().length;
    h = `<div class="paper">اكتب حلك في ورقتك أول، بعدين قارنه بالحل.${n ? ' وقفت؟ خذ تلميح.' : ''}</div><div class="hints"></div><div class="act">${n ? '<button class="btn" data-a="hint">تلميح</button>' : ''}<button class="btn pri" data-a="reveal">وريني الحل</button></div><div class="sol"></div>`;
    qa().innerHTML = h;
    if (pre) reveal();
  }
  // first how to think about it, then the shape of the answer with the main lines left out
  const hints = () => q.kind !== 'write' ? [] : [
    q.explain && `<div class="box expl md"><span class="lb">كيف تفكر فيه:</span>${md(q.explain)}</div>`,
    q.hint && `<div class="cap">هيكل الحل${/main\(|::/.test(q.hint[0]) ? '' : ' داخل <code>main</code>'}. اكتب اللي مكان <code dir="ltr">...</code></div>${annoHTML(['anno', ...q.hint])}`].filter(Boolean);
  function hint(btn) {
    const all = hints(), box = $('.hints', el), i = box.children.length;
    box.insertAdjacentHTML('beforeend', `<div class="hint">${all[i]}</div>`);
    if (i + 1 < all.length) btn.textContent = 'تلميح ثاني: هيكل الحل'; else btn.remove();
  }
  const got = () => $$('[data-ck].on', el).reduce((s, b) => s + q.marks[b.dataset.ck], 0);
  function reveal() {
    const b = $('[data-a="reveal"]', el); if (b) b.parentElement.remove();
    $('.hints', el).innerHTML = '';
    let h = answerHTML(q) + `<div class="md" style="font-weight:600;margin-top:10px">${q.marks ? 'صحّح لنفسك: علّم على اللي سويته صح' : 'افحص حلك:'}</div><ul class="ckl">${(q.checklist || []).map((c, i) => `<li><button data-ck="${i}" aria-pressed="false"><i></i><span class="md">${md(c)}</span>${q.marks ? `<b class="pt">${q.marks[i]}</b>` : ''}</button></li>`).join('')}</ul>`;
    if (q.marks) h += `<div class="act self"><span class="got">درجتك <b>0</b> من ${full(qid)}</span><button class="btn pri" data-a="grade">سجّل الدرجة</button></div><div class="small mute">توزيع الدرجات تقديري، مو من الجامعة.</div><div class="mt"></div>`;
    else h += `<div class="act self"><button class="btn" data-a="right" style="border-color:var(--ok)">${IC.ok} جبتها صح</button><button class="btn" data-a="wrong" style="border-color:var(--bad)">${IC.no} غلطت</button></div><div class="mt"></div>`;
    $('.sol', el).innerHTML = h;
  }
  el.addEventListener('click', e => {
    const t = e.target.closest('button,summary'); if (!t || !el.contains(t)) return;
    const a = t.dataset.a;
    if (t.classList.contains('opt') && !t.disabled) {
      const i = +t.dataset.i;
      if (mode === 'exam') { S.mock.cur.sel[qid] = i; save(); $$('.opt', el).forEach(b => b.classList.toggle('sel', b === t)); el.dispatchEvent(new CustomEvent('answered', {bubbles: true})); return; }
      judge(i, false); return;
    }
    if (t.closest('.rc') && !t.disabled) {
      $$('button', t.parentElement).forEach(b => b.classList.toggle('sel', b === t));
      if (mode === 'exam') { const cur = S.mock.cur; cur.sel[qid] = Object.assign(cur.sel[qid] || {}, {[t.closest('.row').dataset.r]: t.dataset.c}); save(); el.dispatchEvent(new CustomEvent('answered', {bubbles: true})); return; }
      const c = $('[data-a="check"]', el); if (c) c.disabled = Object.keys(tableSel()).length < q.rows.length;
      return;
    }
    if (t.dataset.ck != null) {
      const on = t.classList.toggle('on');
      $('i', t).innerHTML = on ? '✓' : ''; t.setAttribute('aria-pressed', on);
      const g = $('.got b', el); if (g) g.textContent = got();
      return;
    }
    if (a === 'show') { options(); return; }
    if (a === 'check') { judgeTable(tableSel(), false); return; }
    if (a === 'again') { draw(); return; }
    if (a === 'reveal') { reveal(); return; }
    if (a === 'hint') { hint(t); return; }
    if (a === 'right' || a === 'wrong' || a === 'grade') {
      const pts = a === 'grade' ? got() : a === 'right' ? full(qid) : 0, all = pts === full(qid);
      const ok = pts >= full(qid) * .8;
      if (a === 'grade') $$('[data-ck]', el).forEach(b => { b.disabled = true; });
      if (mode === 'review') { el.dispatchEvent(new CustomEvent('selfmark', {bubbles: true, detail: {qid, ok, pts}})); }
      else record(qid, ok, null);
      $('.self', el).innerHTML = `<div class="fb ${ok ? 'ok' : 'no'}" style="flex:1"><div class="h">${a === 'grade' ? `${pts} من ${full(qid)}` : ok ? 'ممتاز' : 'ولا يهمك، هذا وقت الغلط'}</div>${all ? '' : '<div class="small">وش كانت غلطتك؟ (اختياري)</div>'}</div>`;
      if (!all) $('.mt', el).innerHTML = `<div class="mtags">${(q.mistakes || []).map(m => `<button data-mt="${m}">${md(D.tags[m][0])}</button>`).join('')}</div>`;
      return;
    }
    if (t.dataset.mt) { const m = t.dataset.mt; const on = t.classList.toggle('on'); S.tags[m] = Math.max(0, (S.tags[m] || 0) + (on ? 1 : -1)); save(); return; }
    if (a === 'lab') { const slot = $('.labslot', el); if (slot.innerHTML) { slot.innerHTML = ''; return; } (D.labs[q.lab].kind === 'laps' ? lapsLab : roomsLab)(q.lab, slot); slot.scrollIntoView({block: 'nearest', behavior: 'smooth'}); }
  });
  draw();
  return el;
}

/*FIGS*/

/* ---------- string lab ---------- */
const STR_OPS = [
  {id: 'at', l: 's[i]', ask: 1}, {id: 'len', l: 'length()', ask: 1}, {id: 'substr', l: 'substr(pos, len)', ask: 1},
  {id: 'find', l: 'find(x)', ask: 1}, {id: 'find2', l: 'find(x, pos)', ask: 1},
  {id: 'replace', l: 'replace(pos, n, str)', ask: 0}, {id: 'insert', l: 'insert(pos, str)', ask: 0}, {id: 'app', l: 's + str', ask: 0}];
const FINDX = {Welcome: ['e', 'o', 'co', 'me', 'z'], programming: ['m', 'g', 'r', 'ram', 'z'], HappyDay: ['a', 'y', 'D', 'Day', 'z'], CSC115: ['C', '1', '115', 'z'], 'fun day': [' ', 'd', 'un', 'z'], ABCBC: ['B', 'C', 'BC', 'z'], 'Hello there': ['e', 'l', 'the', 'z'], TimJohn: ['J', 'o', 'John', 'z']};
const PUT = ['A', 'AB', 'xxx', '-', ' ', '!', '*****'];
function strLab(p, host) {
  const s = {word: p.word, op: p.op || 'at', pos: p.pos ?? 0, len: p.len ?? 2, x: p.x || (FINDX[p.word] || ['e'])[0], str: p.str || 'xxx'};
  const OPS = STR_OPS.filter(o => !p.ops || p.ops.includes(o.id)), WORDS = p.words || [...new Set([...D.presets, p.word])];
  host.innerHTML = `<div class="lab"><div class="lh"><b>جرّب بنفسك</b></div><div class="lb2"></div></div>`;
  const body = $('.lb2', host);
  const lit = v => '"' + v + '"';
  const cells = (w, cls = {}, from = -1) => `<div class="strow">${[...w].map((c, i) => `<div class="cell ${c === ' ' ? 'sp' : ''} ${cls[i] || ''} ${i === from ? 'from' : ''}"><div class="v">${c === ' ' ? '␣' : esc(c)}</div><div class="i">${i}</div></div>`).join('')}${w.length ? '' : '<span class="mute">(نص فاضي)</span>'}</div>`;
  const stepper = (k, label, min, max) => `<span class="step"><span>${label}</span><button data-k="${k}" data-d="-1" aria-label="${label} -1">−</button><output>${s[k]}</output><button data-k="${k}" data-d="1" aria-label="${label} +1">+</button></span>`;
  function draw() {
    const w = s.word, n = w.length, op = STR_OPS.find(o => o.id === s.op);
    s.pos = Math.max(0, Math.min(s.pos, n + 1)); s.len = Math.max(0, Math.min(s.len, 12));
    let h = `<div class="chips">${WORDS.map(x => `<button class="chip ${x === w ? 'on' : ''}" data-w="${esc(x)}" dir="ltr">${esc(lit(x))}</button>`).join('')}</div>`;
    if (OPS.length > 1) h += `<div class="ops">${OPS.map(o => `<button class="op ${o.ask ? 'ask' : 'chg'} ${o.id === s.op ? 'on' : ''}" data-op="${o.id}">${o.l}</button>`).join('')}</div>`;
    let prm = '';
    if (['at', 'substr', 'find2', 'replace', 'insert'].includes(s.op)) prm += stepper('pos', s.op === 'at' ? 'i' : 'pos', 0, n);
    if (s.op === 'substr') prm += stepper('len', 'len', 0, 12);
    if (s.op === 'replace') prm += stepper('len', 'n', 0, 12);
    if (s.op === 'find' || s.op === 'find2') prm += `<span class="chips" style="margin:0">${(FINDX[w] || [...new Set(w)].slice(0, 4).concat('z')).map(x => `<button class="chip ${x === s.x ? 'on' : ''}" data-x="${esc(x)}" dir="ltr">${esc(lit(x))}</button>`).join('')}</span>`;
    if (['replace', 'insert', 'app'].includes(s.op)) prm += `<span class="chips" style="margin:0">${PUT.map(x => `<button class="chip ${x === s.str ? 'on' : ''}" data-s="${esc(x)}" dir="ltr">${esc(lit(x))}</button>`).join('')}</span>`;
    h += prm ? `<div class="prm">${prm}</div>` : '';
    // compute
    let src = {}, from = -1, stmt = '', res = '', badge = '', after = null, err = '';
    const P = s.pos;
    if (s.op === 'at') {
      stmt = `s[${P}]`;
      if (P >= n) err = `الخانة ${P} برا النص. آخر رقم ${n - 1}.`;
      else { src[P] = 'hi'; res = `'${w[P] === ' ' ? ' ' : w[P]}'`; }
    } else if (s.op === 'len') { stmt = 's.length()'; res = String(n); for (let i = 0; i < n; i++) src[i] = 'hi'; }
    else if (s.op === 'substr') {
      stmt = `s.substr(${P}, ${s.len})`;
      if (P > n) err = `pos أكبر من طول النص، فيطلع خطأ (out_of_range).`;
      else { const take = Math.min(s.len, n - P); for (let i = P; i < P + take; i++) src[i] = 'hi'; from = P; res = lit(w.substr(P, take)); if (s.len > n - P) badge = `${s.len} أكبر من الباقي (${n - P})، فأخذ لين الآخر.`; }
    } else if (s.op === 'find' || s.op === 'find2') {
      const start = s.op === 'find2' ? P : 0;
      stmt = s.op === 'find2' ? `s.find(${lit(s.x)}, ${P})` : `s.find(${lit(s.x)})`;
      const r = start > n ? -1 : w.indexOf(s.x, start);
      if (s.op === 'find2') from = P;
      if (r >= 0) for (let i = r; i < r + s.x.length; i++) src[i] = 'hi';
      res = String(r);
      badge = r < 0 ? 'ما لقت شي، فترجع -1.' : (s.op === 'find2' ? `بدأ يدور من الخانة ${P}، والرقم ${r} محسوب من بداية النص.` : '');
    } else if (s.op === 'replace') {
      stmt = `s.replace(${P}, ${s.len}, ${lit(s.str)});`;
      if (P > n) err = `pos أكبر من طول النص، فيطلع خطأ (out_of_range).`;
      else { const take = Math.min(s.len, n - P); for (let i = P; i < P + take; i++) src[i] = 'del'; after = {w: w.slice(0, P) + s.str + w.slice(P + take), a: P, b: P + s.str.length}; if (s.len > n - P) badge = `${s.len} أكبر من الباقي، فشال لين الآخر.`; }
    } else if (s.op === 'insert') {
      stmt = `s.insert(${P}, ${lit(s.str)});`;
      if (P > n) err = `pos أكبر من طول النص، فيطلع خطأ (out_of_range).`;
      else { from = P; after = {w: w.slice(0, P) + s.str + w.slice(P), a: P, b: P + s.str.length}; }
    } else if (s.op === 'app') { stmt = `s = s + ${lit(s.str)};`; after = {w: w + s.str, a: n, b: n + s.str.length}; }
    h += cells(w, src, from);
    h += `<div class="res"><div class="stmt"><code>${esc(stmt)}</code>${err || after ? '' : ARR + `<span class="val">${esc(res)}</span>`}</div>`;
    if (err) h += `<span class="badge err">${esc(err)}</span>`;
    else if (after) {
      const cls = {}; for (let i = after.a; i < after.b; i++) cls[i] = 'add';
      h += `${cells(after.w, cls)}<div class="mute small">الطول كان ${n}، وصار ${after.w.length}</div>`;
    }
    if (badge && !err) h += `<div class="small mute">${esc(badge)}</div>`;
    h += `</div>`;
    body.innerHTML = h;
  }
  body.addEventListener('click', e => {
    const t = e.target.closest('button'); if (!t) return;
    if (t.dataset.w != null) { s.word = t.dataset.w; s.x = (FINDX[s.word] || [s.word[0]])[0]; }
    else if (t.dataset.op) s.op = t.dataset.op;
    else if (t.dataset.k) s[t.dataset.k] += +t.dataset.d;
    else if (t.dataset.x != null) s.x = t.dataset.x;
    else if (t.dataset.s != null) s.str = t.dataset.s;
    draw();
  });
  draw();
}

/* ---------- rooms lab ---------- */
function showVal(v) {
  if (v.k === 'array') return null;
  if (v.v == null) return '<span class="u">؟</span>';
  if (v.k === 'string') return esc('"' + v.v + '"');
  if (v.k === 'char') return esc("'" + v.v + "'");
  return esc(v.v);
}
function fieldVal(f, q) {
  if (f.k === 'array') return `<span class="arr">${f.it.map((x, i) => `<span class="${q && q.it && q.it[i] !== x ? 'chg' : ''}">${x == null ? '؟' : esc(x)}<small>${i}</small></span>`).join('')}</span>`;
  return f.v == null ? '<span class="u">؟</span>' : showVal(f);
}
function objHTML(o, p) {
  const pf = p && p.f ? Object.fromEntries(p.f.map(x => [x.n, x])) : {};
  const rows = o.f.length ? o.f.map(f => {
    const q = pf[f.n];
    const ch = q && JSON.stringify([q.v, q.it]) !== JSON.stringify([f.v, f.it]);
    return `<div class="of ${ch ? 'chg' : ''}"><span class="fk">${esc(f.n)}</span><span class="fv">${fieldVal(f, q)}</span></div>`;
  }).join('') : '<div class="of none" dir="rtl">(ما فيه attributes)</div>';
  return `<div class="obj">${rows}</div>`;
}
const STEPBAR = `<div class="foot2"><div class="say md"></div><div class="ctl"><div class="g"><button class="btn" data-m="reset">من البداية</button><button class="btn" data-m="prev" aria-label="الخطوة السابقة">${IC.prev} السابق</button></div><span class="cnt"></span><div class="g"><button class="btn pri" data-m="next" aria-label="الخطوة التالية">التالي ${IC.next}</button><button class="btn" data-m="jump" hidden></button><button class="btn" data-m="end">للآخر</button></div></div></div>`;
// a long line wraps under itself, so nothing is cut off at the edge of the panel
const codeLine = (l, inner) => { const n = l.match(/^ */)[0].length + 4; return `<span class="tx" style="padding-left:${n}ch;text-indent:-${n}ch">${inner || ' '}</span>`; };
// the running line is always inside the panel
const follow = (cp, ex, end = ex) => {
  if (!ex) return;
  const a = ex.offsetTop, b = end.offsetTop + end.offsetHeight, h = cp.clientHeight;
  if (a < cp.scrollTop + 20 || b > cp.scrollTop + h - 14) cp.scrollTop = Math.max(0, Math.min(a - 20, Math.max(a - h / 3, b - h + 14)));
};
// after a tap: the running line and what it has just changed are both on the screen, not under the note bar or the top bar
const settle = host => {
  const at = e => e.getBoundingClientRect(), from = window.scrollY;
  const line = $('.ln.ex', host) || $('.ln.nx', host), room = $('.room.cur .rt', host);
  const low = Math.max(0, ...[room, ...$$('.lt td.now, .con .new, .runs .sample, .solve .ln.ex', host)].filter(Boolean).map(e => Math.min(at(e).bottom, at(e).top + 40)));
  const under = low + 8 - at($('.foot2', host)).top;
  if (under > 0) window.scrollBy(0, under);
  const above = at($('.top')).bottom + 8 - Math.min(...[line, room].filter(Boolean).map(e => at(e).top));
  if (above > 0) window.scrollBy(0, -above);
  const to = window.scrollY;
  if (to === from || matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  window.scrollTo(0, from);
  window.scrollTo({top: to, behavior: 'smooth'});
};
function stepper(host, n, draw, jump) {
  let k = 0;
  if (jump) { const b = $('[data-m="jump"]', host); b.innerHTML = esc(jump.t).replace('main', '<code>main</code>'); b.hidden = false; }
  const show = () => {
    draw(k);
    $('.cnt', host).textContent = `${k + 1} / ${n}`;
    ['prev', 'reset'].forEach(m => { $(`[data-m="${m}"]`, host).disabled = k === 0; });
    ['next', 'jump', 'end'].forEach(m => { $(`[data-m="${m}"]`, host).disabled = k === n - 1; });
  };
  const far = () => { const j = jump && jump.at.find(x => x > k); return j === undefined ? n - 1 : j; };
  const go = m => { k = {next: Math.min(n - 1, k + 1), prev: Math.max(0, k - 1), reset: 0, end: n - 1, jump: far()}[m]; show(); settle(host); };
  $('.ctl', host).addEventListener('click', e => { const b = e.target.closest('button'); if (b) go(b.dataset.m); });
  $('.lab', host).addEventListener('keydown', e => { if (e.key === 'ArrowLeft') { go('next'); e.preventDefault(); } else if (e.key === 'ArrowRight') { go('prev'); e.preventDefault(); } });
  show();
}
function roomsLab(id, host) {
  const L = D.labs[id];
  if (!L) return;
  let k = 0;
  const has = {};
  L.steps.forEach(s => { if (s.gs.length) has.g = 1; s.fs.forEach((f, i) => { if (i) has[f.ck ? 'm' : 'f'] = 1; f.vs.forEach(v => { if (v.k === 'obj' || v.k === 'objarr') has.o = 1; if (v.p) has[v.k === 'ref' ? 'ref' : 'cp'] = 1; }); }); });
  const leg = ['<span><i class="sw ex"></i>السطر اللي انتفذ للتو</span>', '<span><b class="nxm">▸</b>السطر الجاي</span>',
    has.g ? '<span><i class="sw g"></i>الممر: المتغيرات العامة</span>' : '', '<span><i class="sw m"></i>غرفة main</span>',
    has.f || has.m ? '<span><i class="sw f"></i>غرفة الدالة اللي انتنادت</span>' : '',
    has.o ? '<span><i class="sw o"></i>object: صندوق كبير فيه صناديقه (attributes)</span>' : '',
    has.m ? '<span><i class="sw on"></i>الـobject اللي الدالة شغالة عليه</span>' : '',
    has.cp ? '<span><em class="ptag">نسخة</em>قيمة انتسخت</span>' : '', has.ref ? '<span><em class="ptag ref">عنوان</em>نفس مصفوفة الأصل</span>' : '',
    '<span><em>؟</em>ما لها قيمة للحين</span>'].join('');
  host.innerHTML = `<div class="lab rooms" tabindex="0"><div class="lh"><b class="md">${md(L.title)}</b><span>${esc(L.src)}</span></div><div class="lb2"><div class="rl"><div class="cpanel"></div><div class="state"></div></div></div>${STEPBAR}<details class="legd"><summary>وش تعني الألوان؟</summary><div class="leg">${leg}</div></details></div>`;
  const cp = $('.cpanel', host), st = $('.state', host);
  cp.innerHTML = L.code.map((l, i) => `<div class="ln" data-n="${i + 1}"><span class="no">${i + 1}</span>${codeLine(l, hl(l))}</div>`).join('');
  function keyMap(step) {
    const m = {};
    step.gs.forEach(v => { m['g:' + v.n] = v; });
    step.fs.forEach(f => f.vs.forEach(v => { m[f.inst + ':' + v.n] = v; }));
    return m;
  }
  function varBox(v, key, prev, act) {
    const p = prev[key];
    const isObj = v.k === 'obj' || v.k === 'objarr';
    const changed = p && !isObj && JSON.stringify([p.v, p.it, p.to]) !== JSON.stringify([v.v, v.it, v.to]);
    let tag = '';
    if (v.p) tag = v.k === 'ref' ? `<span class="ptag ref">عنوان</span>` : `<span class="ptag">نسخة</span>`;
    let val;
    if (v.k === 'obj') {
      return `<div class="var ovar ${act === v.n ? 'tgt' : ''}"><div class="vn">${esc(v.n)}${tag}<span class="ty">${esc(v.t)}</span></div>${objHTML(v, p && p.k === 'obj' ? p : null)}</div>`;
    }
    if (v.k === 'objarr') {
      return `<div class="var ovar"><div class="vn">${esc(v.n)}<span class="ty">${esc(v.t)} [${v.it.length}]</span></div><div class="oarr">${v.it.map((o, i) => `<div class="oel ${act === v.n + '[' + i + ']' ? 'tgt' : ''}"><small>[${i}]</small>${objHTML(o, p && p.it ? p.it[i] : null)}</div>`).join('')}</div></div>`;
    }
    if (v.k === 'array') {
      val = `<div class="arr">${v.it.map((x, i) => `<span class="${p && p.it && p.it[i] !== x ? 'chg' : ''}">${x == null ? '؟' : esc(x)}<small>${i}</small></span>`).join('')}</div>`;
    } else if (v.k === 'ref') {
      const [fn, nm] = (v.to || '.').split('.');
      val = `<div class="vv" style="font-size:14px">→ ${esc(nm)} <span class="mute" style="font-weight:400">(${fn === 'global' ? 'العامة' : 'في ' + esc(fn)})</span></div>`;
    } else val = `<div class="vv ${v.v == null ? 'u' : ''}">${showVal(v)}</div>`;
    return `<div class="var ${changed && v.k !== 'array' ? 'chg' : ''}"><div class="vn">${esc(v.n)}${tag}</div>${val}</div>`;
  }
  function draw() {
    const step = L.steps[k], prev = k ? keyMap(L.steps[k - 1]) : {};
    $$('.ln', cp).forEach(l => { const n = +l.dataset.n; l.classList.toggle('ex', n === step.x); l.classList.toggle('nx', n === step.nx && n !== step.x); });
    const ex = $('.ln.ex', cp) || $('.ln.nx', cp);
    follow(cp, ex);
    let h = '';
    if (step.gs.length) h += `<div class="room g"><div class="rt">الممر: المتغيرات العامة</div><div class="vars">${step.gs.map(v => varBox(v, 'g:' + v.n, prev)).join('')}</div></div>`;
    const topF = step.fs[step.fs.length - 1];
    const act = topF.ck ? topF.on : null;
    step.fs.forEach((f, i) => {
      const cls = f.fn === 'main' ? 'm' : 'f';
      const cur = i === step.fs.length - 1 ? 'cur' : '';
      const title = f.fn === 'main' ? 'غرفة <code dir="ltr">main</code>'
        : f.ck === 'ctor' ? `غرفة الـconstructor <code dir="ltr">${esc(f.sg || f.sh + '()')}</code><span class="onx">يبني <code dir="ltr">${esc(f.on)}</code></span>`
        : f.ck === 'member' ? `غرفة الدالة <code dir="ltr">${esc(f.sh)}()</code><span class="onx">شغالة على <code dir="ltr">${esc(f.on)}</code></span>`
        : `غرفة الدالة <code dir="ltr">${esc(f.fn)}</code>`;
      const empty = f.ck ? '(ما فيها متغيرات خاصة. الـattributes في صندوق الـobject)' : '(ما فيها متغيرات للحين)';
      h += `<div class="room ${cls} ${cur}"><div class="rt">${title}</div><div class="vars">${f.vs.length ? f.vs.map(v => varBox(v, f.inst + ':' + v.n, prev, i === step.fs.length - 1 ? null : act)).join('') : `<span class="mute small" dir="rtl">${empty}</span>`}</div></div>`;
    });
    const before = k ? L.steps[k - 1].out : '';
    const o = step.out || '';
    const neu = o.startsWith(before) ? o.slice(before.length) : '';
    h += `<div class="con">${esc(o.slice(0, o.length - neu.length))}${neu ? `<span class="new">${esc(neu)}</span>` : ''}</div>`;
    $('.say', host).innerHTML = md(step.say);
    st.innerHTML = h;
  }
  stepper(host, L.steps.length, i => { k = i; draw(); }, L.jump);
}

/* ---------- loop lab: the running part lights up and the trace table fills ---------- */
function lapsLab(id, host) {
  const L = D.labs[id];
  if (!L) return;
  host.innerHTML = `<div class="lab laps" tabindex="0"><div class="lh"><b class="md">${md(L.title)}</b><span>${esc(L.src)}</span></div><div class="lb2"><div class="rl"><div class="cpanel"></div><div class="state"></div></div></div>${STEPBAR}</div>`;
  const cp = $('.cpanel', host), st = $('.state', host);
  const lit = (t, rs) => {
    let out = '', at = 0;
    [...rs].sort((a, b) => a[0] - b[0]).forEach(([a, b]) => { out += hl(t.slice(at, a)) + `<mark>${hl(t.slice(a, b))}</mark>`; at = b; });
    return out + hl(t.slice(at));
  };
  // a new row starts when the next value belongs at or before a cell that is already filled
  function rowsAt(k) {
    const rows = [], last = {};
    L.steps.slice(0, k + 1).forEach((s, j) => s.w.forEach(([c, v]) => {
      const kind = L.cols[c][1];
      let r = rows[rows.length - 1];
      if (!r || r.some((x, i) => x && x.v != null && (i > c || (i === c && kind !== 'o')))) { r = L.cols.map((_, i) => L.cols[i][1] === 'v' && last[i] != null ? {old: last[i]} : null); rows.push(r); }
      r[c] = {v: r[c] && r[c].v != null ? r[c].v + ' ' + v : v, now: j === k};
      if (kind === 'v') last[c] = v;
    }));
    return rows;
  }
  function draw(k) {
    const s = L.steps[k], p = k ? L.steps[k - 1] : null;
    cp.innerHTML = L.code.map((l, i) => `<div class="ln ${i + 1 === s.x ? 'ex' : i + 1 === s.nx ? 'nx' : ''}"><span class="no">${i + 1}</span>${codeLine(l, i + 1 === s.x ? lit(l, s.r) : hl(l))}</div>`).join('');
    const ex = $('.ln.ex', cp) || $('.ln.nx', cp);
    follow(cp, ex);
    let h = L.in ? `<div class="typed">المستخدم يكتب: <code dir="ltr">${esc(L.in)}</code></div>` : '';
    s.a.forEach(([name, items, ptr]) => {
      const was = p && (p.a.find(x => x[0] === name) || [])[1];
      h += `<div class="la"><b>${esc(name)}</b><div class="strow">${items.map((v, i) => { const who = Object.keys(ptr).filter(n => ptr[n] === i); return `<div class="cell ${was && was[i] !== v ? 'add' : who.length ? 'hi' : ''}"><div class="v">${esc(v)}</div><div class="i">${i}</div>${who.map(n => `<div class="pt">${esc(n)}</div>`).join('')}</div>`; }).join('')}</div></div>`;
    });
    const cell = (x, c) => {
      const kind = L.cols[c][1];
      if (!x) return '<td></td>';
      if (x.v == null) return `<td class="old">${esc(x.old)}</td>`;
      return `<td class="${x.now ? 'now' : ''} ${kind === 'c' ? (x.v ? 'yes' : 'nope') : ''}">${kind === 'c' ? (x.v ? IC.ok + '<span class="vh">صح</span>' : IC.no + '<span class="vh">خطأ</span>') : esc(x.v)}</td>`;
    };
    const rows = rowsAt(k);
    h += `<div class="ltw"><table class="lt" dir="ltr"><thead><tr>${L.cols.map(([t, kind]) => `<th>${kind === 'o' ? 'ينطبع' : `<code>${esc(t)}</code>`}</th>`).join('')}</tr></thead><tbody>${rows.length ? rows.map(r => `<tr>${r.map(cell).join('')}</tr>`).join('') : `<tr>${L.cols.map(() => '<td></td>').join('')}</tr>`}</tbody></table></div>`;
    if (L.cols.some(c => c[1] === 'o') || L.steps[L.steps.length - 1].out) { const b = p ? p.out : ''; h += `<div class="con">${esc(b)}${s.out.length > b.length ? `<span class="new">${esc(s.out.slice(b.length))}</span>` : ''}</div>`; }
    st.innerHTML = h;
    const w = $('.ltw', st); w.scrollTop = w.scrollHeight;
    $('.say', host).innerHTML = md(s.say);
  }
  stepper(host, L.steps.length, draw, L.jump);
}

/* ---------- road lab: tap a value, and see which lines ran, what each test gave and what was printed ---------- */
function roadLab(id, host) {
  const L = D.labs[id];
  if (!L) return;
  host.innerHTML = `<div class="lab road"><div class="lh"><b class="md">${md(L.title)}</b><span>${esc(L.src)}</span></div><div class="lb2"><p class="rtip">توقّع وش يطبع كل كود، بعدين اضغط:</p><div class="rbar">${L.also ? `<span class="md">${md(L.also)}</span>` : ''}${L.values.map((v, i) => `<button class="chip" data-v="${i}" aria-pressed="false">${esc(L.name + ' = ' + v)}</button>`).join('')}</div><div class="rcols"></div></div></div>`;
  const word = (t, c = '') => `<span class="ck ${c}" dir="rtl">${t}</span>`;
  const tag = ([kind, words, ok]) => kind === 't' ? `<span class="ck ${ok ? 'y' : 'f'}"><code>${esc(words)}</code>${ok ? IC.ok : IC.no}<span class="vh">${ok ? 'صح' : 'خطأ'}</span></span>`
    : kind === 'v' ? `<span class="ck in"><code>${esc(words)}</code></span>`
    : kind === 'i' ? word('دخل هنا', 'in') : kind === 'f' ? word('نزل') : words ? word(words) : '';
  // before the first tap only the code shows, so the student can say what it prints
  const line = (l, n, r) => {
    const on = r && r.ln[n];
    return `<div class="ln ${!r ? '' : !on ? 'off' : on[0] === 'x' ? 'ex' : ''}"><span class="no">${n}</span>${codeLine(l, hl(l))}${on ? tag(on) : ''}</div>`;
  };
  const draw = v => {
    $$('.chip', host).forEach((b, i) => { b.classList.toggle('on', i === v); b.setAttribute('aria-pressed', i === v); });
    $('.rcols', host).innerHTML = L.codes.map(c => {
      const r = c.runs[v];
      return `<div class="rcol"><b class="md">${md(c.t)}</b><div class="cpanel">${c.code.map((l, i) => line(l, i + 1, r)).join('')}</div><div class="con">${!r ? '؟' : r.out ? esc(r.out) : '<span dir="rtl">ما طبع شي</span>'}</div>${r && r.say ? `<p class="rs md">${md(r.say)}</p>` : ''}</div>`;
    }).join('');
  };
  $('.rbar', host).addEventListener('click', e => { const b = e.target.closest('button'); if (b) draw(+b.dataset.v); });
  draw(-1);
}

/* ---------- worked example: an exam question becomes a program, one phrase at a time ---------- */
function solveLab(id, host) {
  const L = D.solves[id];
  if (!L) return;
  host.innerHTML = `<div class="lab solve" tabindex="0"><div class="lh"><b class="md">${md(L.title)}</b><span>${esc(L.src)}</span></div><div class="lb2"><div class="rl"><div class="state"><div class="qask" dir="ltr"></div><div class="runs"></div></div><div class="cpanel"></div></div></div>${STEPBAR}</div>`;
  const cp = $('.cpanel', host);
  const ask = k => {
    const at = {};
    L.steps.forEach(([ps], i) => { if (i <= k) ps.forEach(p => { at[L.ask.indexOf(p)] = [p, i === k ? 'now' : 'was']; }); });
    let out = '', from = 0;
    Object.keys(at).map(Number).sort((a, b) => a - b).forEach(a => { const [p, c] = at[a]; out += esc(L.ask.slice(from, a)) + `<mark class="${c}">${esc(p)}</mark>`; from = a + p.length; });
    return out + esc(L.ask.slice(from));
  };
  stepper(host, L.steps.length, i => {
    const k = i + 1;
    $('.qask', host).innerHTML = ask(i);
    const lines = n => L.code.filter(([from, , until]) => from <= n && !(until <= n)).map(([from, l]) => `<div class="ln ${i && from === k ? 'ex' : ''}">${codeLine(l, hl(l))}</div>`).join('');
    cp.style.minHeight = '';                     // as tall as the finished program from the start, so the buttons stay put
    cp.innerHTML = lines(L.steps.length);
    cp.style.minHeight = cp.offsetHeight + 'px';
    cp.innerHTML = lines(k);
    const fresh = $$('.ln.ex', cp);
    follow(cp, fresh[0], fresh[fresh.length - 1]);
    $('.runs', host).innerHTML = k === L.steps.length ? L.runs.map(r => `<div class="sample">${esc(r).replace(/\[\[(.*?)\]\]/g, '<b>$1</b>')}</div>`).join('') : '';
    $('.say', host).innerHTML = md(L.steps[i][1]);
  });
}

/* ---------- number line ---------- */
function numLab(host) {
  host.innerHTML = `<div class="lab"><div class="lh"><b>خط الأعداد: ceil و floor و fabs</b><span>اسحب أو اختر رقم</span></div><div class="lb2"><div class="chips">${[3.9, -3.2, 2.5, -2.5, 0.5, -0.9, 4].map(v => `<button class="chip" data-v="${v}" dir="ltr">${v}</button>`).join('')}</div><input type="range" dir="ltr" min="-5" max="5" step="0.1" value="-2.5" aria-label="x" id="nl-${Math.random().toString(36).slice(2, 7)}"><div class="fig"><svg role="img" aria-label="خط الأعداد"></svg></div><div class="nl-out"></div></div></div>`;
  const rng = $('input', host), svg = $('svg', host), out = $('.nl-out', host), fig = $('.fig', host);
  const fmt = v => { const r = Math.round(v * 10) / 10; return Object.is(r, -0) ? '0' : String(r); };
  function draw() {
    const x = +rng.value, W = fig.clientWidth, H = fig.clientHeight, m = 24;
    const X = v => m + (v + 5) / 10 * (W - 2 * m), y = H / 2 + 10;
    const c = Math.ceil(x), f = Math.floor(x), a = Math.abs(x);
    let g = `<line x1="${m}" x2="${W - m}" y1="${y}" y2="${y}" stroke="var(--mute)" stroke-width="2"/>`;
    for (let i = -5; i <= 5; i++) g += `<line x1="${X(i)}" x2="${X(i)}" y1="${y - 7}" y2="${y + 7}" stroke="var(--mute)" stroke-width="${i === 0 ? 3 : 1.5}"/><text x="${X(i)}" y="${y + 38}" text-anchor="middle" font-size="14" fill="var(--mute)" font-family="IBM Plex Mono, monospace">${i}</text>`;
    g += `<path d="M${X(x)} ${y - 4} Q ${(X(x) + X(c)) / 2} ${y - 46} ${X(c)} ${y - 10}" fill="none" stroke="var(--ok)" stroke-width="2.5"/><circle cx="${X(c)}" cy="${y}" r="7" fill="var(--ok)"/><text x="${X(c)}" y="${y - 50}" text-anchor="middle" font-size="14" fill="var(--ok)" font-weight="700">ceil</text>`;
    g += `<path d="M${X(x)} ${y + 4} Q ${(X(x) + X(f)) / 2} ${y + 30} ${X(f)} ${y + 10}" fill="none" stroke="var(--bad)" stroke-width="2.5"/><circle cx="${X(f)}" cy="${y}" r="7" fill="var(--bad)"/><text x="${X(f)}" y="${y + 60}" text-anchor="middle" font-size="14" fill="var(--bad)" font-weight="700">floor</text>`;
    if (x < 0) g += `<circle cx="${X(a)}" cy="${y}" r="6" fill="none" stroke="var(--main)" stroke-width="2.5"/><text x="${X(a)}" y="${y - 16}" text-anchor="middle" font-size="13" fill="var(--main)">fabs</text>`;
    g += `<circle cx="${X(x)}" cy="${y}" r="8" fill="var(--ink)"/>`;
    svg.innerHTML = g;
    out.innerHTML = `<div>x = <b>${fmt(x)}</b></div><div>ceil(${fmt(x)}) = <b>${fmt(c)}</b></div><div>floor(${fmt(x)}) = <b>${fmt(f)}</b></div><div>fabs(${fmt(x)}) = <b>${fmt(a)}</b></div>`;
  }
  rng.addEventListener('input', draw);
  host.addEventListener('click', e => { const b = e.target.closest('[data-v]'); if (b) { rng.value = b.dataset.v; draw(); } });
  const nlObserver = new ResizeObserver(draw); nlObserver.observe(fig);
  draw();
}

/* ---------- char table ---------- */
function charLab(host, mode) {
  const sets = ['ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz', '0123456789'];
  let c = 'm';
  host.innerHTML = `<div class="lab"><div class="lh"><b>اضغط أي حرف</b></div><div class="lb2">${sets.map(s => `<div class="cg">${[...s].map(ch => `<button data-c="${ch}">${ch}</button>`).join('')}</div>`).join('')}<div class="cinfo"></div></div></div>`;
  function draw() {
    $$('.cg button', host).forEach(b => b.classList.toggle('on', b.dataset.c === c));
    const n = c.charCodeAt(0), up = /[a-z]/.test(c) ? n - 32 : n, lo = /[A-Z]/.test(c) ? n + 32 : n;
    const ch = x => `'${esc(String.fromCharCode(x))}'`;
    $('.cinfo', host).innerHTML = (mode === 'num' ? [
      `'${c}' = <b>${n}</b>`, `'${c}' + 1 = <b>${n + 1}</b>`, `char d = '${c}' + 1; → <b>${ch(n + 1)}</b>`,
    ] : [
      `cout &lt;&lt; toupper('${c}') → <b>${up}</b>`, `char d = toupper('${c}'); → <b>${ch(up)}</b>`,
      `cout &lt;&lt; tolower('${c}') → <b>${lo}</b>`, `char d = tolower('${c}'); → <b>${ch(lo)}</b>`,
      `isupper('${c}') → <b>${/[A-Z]/.test(c)}</b>`, `islower('${c}') → <b>${/[a-z]/.test(c)}</b>`,
    ]).map(x => `<div>${x}</div>`).join('');
  }
  host.addEventListener('click', e => { const b = e.target.closest('[data-c]'); if (b) { c = b.dataset.c; draw(); } });
  draw();
}

/* ---------- views ---------- */
const main = $('#main');
function topbar() {
  const answered = ALLQ.filter(q => S.ans[q]).length;
  $('#bar i').style.width = (answered / ALLQ.length * 100).toFixed(1) + '%';
  const r = route();
  const m = Object.values(S.tags).reduce((a, b) => a + b, 0);
  $('#mcount').textContent = m ? `أغلاطي (${m})` : 'أغلاطي';
}
const hash = () => (location.hash || '#home').slice(1) || 'home';
const route = () => { const h = hash(), b = h.split('-')[0]; return IDEA[b] || b === 'sum' ? b : h; };
const stepNo = h => +(h.split('-')[1] || 1);
function blockHTML(b) {
  const [kind] = b;
  if (kind === 'p') return `<p class="md">${md(b[1])}</p>`;
  if (kind === 'rule') return `<div class="box rule md">${md(b[1])}</div>`;
  if (kind === 'trap') return `<div class="box trap md"><b class="lb">انتبه</b><span>${md(b[1])}</span></div>`;
  if (kind === 'foot') return `<p class="ft md">${md(b[1])}</p>`;
  if (kind === 'xnote') return `<p class="ft md"><span class="xt">مو في الشرائح</span>${md(b[1])}</p>`;
  if (kind === 'ol') return `<ol class="ol">${b[1].map(x => `<li class="md"><span>${md(x)}</span></li>`).join('')}</ol>`;
  if (kind === 'vs') {
    const mark = ok => ok === 'w' ? 'mid' : ok ? 'ok' : 'no';                // w: it compiles, but gives something else
    return `<div class="vs">${b[1].map(([ok, c, n]) => `<div class="vr ${mark(ok)}"><span class="vi">${IC[mark(ok)]}</span><code dir="ltr">${hl(c)}</code><span class="vn2 md">${md(n)}</span></div>`).join('')}</div>${b[1].some(x => x[0] === 'w') ? `<p class="ft vk"><span class="vi">${IC.mid}</span>يعني: يشتغل، بس يطلّع شي غير اللي تبيه.</p>` : ''}`;
  }
  if (kind === 'anno') return annoHTML(b);
  if (kind === 'fig') return `<div class="fig2 f-${b[1]}">${FIG[b[1]](b[2])}</div>`;
  if (kind === 'uml') {
    const ln = a => `<div>${a[0] === '-' || a[0] === '+' ? `<i class="${a[0] === '-' ? 'mi' : 'pl'}">${a[0]}</i>${esc(a.slice(1))}` : esc(a)}</div>`;
    return `<div class="umlw"><div class="uml" dir="ltr"><div class="us un"><b>${esc(b[1])}</b><span dir="rtl">اسم الكلاس</span></div><div class="us"><div class="ul">${b[2].map(ln).join('')}</div><span dir="rtl">الـattributes</span></div><div class="us"><div class="ul">${b[3].map(ln).join('')}</div><span dir="rtl">الدوال</span></div></div></div>`;
  }
  if (kind === 'anatomy') return `<div class="anat" dir="ltr"><div class="hd"><div class="ah">${b[1].map(([c, l]) => `<div class="ap"><code>${esc(c)}</code><span dir="rtl">${esc(l)}</span></div>`).join('')}</div>${b[2] ? '<div class="abr" dir="rtl">الترويسة (header)</div>' : ''}</div>${b[2] ? `<div class="ab"><code>{ ... }</code><span dir="rtl">${esc(b[2])} (body)</span></div>` : ''}</div>`;
  if (kind === 'code') return (b[2] ? `<div class="cap md">${md(b[2])}</div>` : '') + codeBlock(b[1]) + (b[3] != null ? `<div class="outp">${esc(b[3])}</div>` : '');
  // short code in a cell stays on one line: "grade >=" and "60" on two lines is hard to read
  const cell = c => md(c).replace(/<code dir="ltr">((?:&#?\w+;|[^<&]){1,26})<\/code>/g, '<code dir="ltr" class="nw">$1</code>');
  if (kind === 'table') return `<div class="scroll"><table class="t"><thead><tr>${b[1].map(h => `<th>${md(h)}</th>`).join('')}</tr></thead><tbody>${b[2].map(r => `<tr>${r.map(c => `<td class="md">${cell(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
  if (kind === 'side') return `<div class="sidew"><div class="side ${b.slice(1).every(x => x[0] === 'code') ? 'eq' : ''}">${b.slice(1).map(x => `<div>${blockHTML(x)}</div>`).join('')}</div></div>`;
  if (kind === 'q') return `<div class="inq" data-q="${b[1]}"></div>`;
  if (kind === 'lab') return `<div class="slot" data-k="${b[1]}" data-a="${esc(JSON.stringify(b[2]))}"></div>`;
  // the kinds below are used by the summary (see src/summary.py)
  if (kind === 'h') return `<h3 class="md">${md(b[1])}</h3>`;
  const code = c => cell('`' + c + '`').replace(/<code dir="ltr">(?=(?:&#?\w+;|[^<&]){1,40}<)/, '<code dir="ltr" class="nw2">'), text = t => AR.test(t) ? cell(t) : `<span dir="ltr">${esc(t)}</span>`;
  const tbl = (head, rows) => `<div class="scroll"><table class="t">${head ? `<thead><tr>${head.map(h => `<th>${md(h)}</th>`).join('')}</tr></thead>` : ''}<tbody>${rows.map(r => `<tr>${r.map(c => `<td class="md">${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
  if (kind === 'want') return tbl(b[1], b[2].map(([t, ...cs]) => [text(t), ...cs.map(code)]));
  if (kind === 'vals') {
    const {head, cap, each, rows} = b[1], list = v => Array.isArray(v) ? v : [v];
    const val = (v, k, i) => `<b class="vl ${v === '؟' ? 'no' : rows[i][2] == null && (i ? list(rows[i - 1][1])[k] : '؟') !== v ? 'new' : ''}" dir="ltr">${esc(v)}</b>`;
    return (cap ? `<div class="cap">${each ? 'قبل كل سطر: ' : ''}<code dir="ltr">${esc(cap)}</code></div>` : '') + tbl(head, rows.map(([c, v, why, typed], i) => [AR.test(c) ? text(c) : code(c), ...(typed ? [`<b class="vl ty2" dir="ltr">${esc(typed)}</b>`] : []), ...list(v).map((x, k) => x === '' ? 'ولا شي' : val(x, k, i)), ...(why != null ? [cell(why)] : [])]));
  }
  if (kind === 'calc') return annoHTML(['anno', b[1].map(([e], i) => (i ? '= ' : '  ') + e).join('\n'), Object.fromEntries(b[1].map((x, i) => [i + 1, x[1]]).filter(x => x[1]))]);
  if (kind === 'words') return `<details class="wd"><summary>كلمات الدرس بالإنجليزي (${b[1].length})${IC.next}</summary>${tbl(null, b[1].map(([w, m]) => [`<code dir="ltr" class="nw">${esc(w)}</code>`, md(m)]))}</details>`;
  if (kind === 'traps') return `<div class="tl">${b[1].map(([t, ex]) => `<div class="it"><div><div class="md">${md(t)}</div><div class="ex md">${md(ex)}</div></div></div>`).join('')}</div>`;
  return '';
}
const LABS = {str: strLab, rooms: roomsLab, laps: lapsLab, road: roadLab, solve: solveLab, numline: (_, h) => numLab(h), chars: (a, h) => charLab(h, a)};
const pnav = (p, n) => `<nav class="pn">${p ? `<a href="#${p[0]}"><span>السابق</span>${p[1]}</a>` : '<span></span>'}${n ? `<a class="nx" href="#${n[0]}"><span>التالي</span>${n[1]}</a>` : ''}</nav>`;
function pn(r) {
  const i = SEQ.indexOf(r); if (i < 0) return '';
  const at = x => x && [x, IDEA[x] ? md(IDEA[x].title) : esc(PAGE[x])];
  return pnav(at(SEQ[i - 1]), at(SEQ[i + 1]));
}
/* An idea is a list of steps. All of them are in the page; one shows at a time,
   unless the student turned on "all steps in one page". */
function viewIdea(id, n) {
  const I = IDEA[id];
  const steps = [];
  I.blocks.forEach(b => { if (b[0] === 'step') steps.push({t: b[1], b: []}); else steps[steps.length - 1].b.push(b); });
  if (I.quick.length) steps.push({t: 'اختبر نفسك', b: I.quick.map(q => ['q', q])});
  n = Math.min(Math.max(n, 1), steps.length);
  if (main.dataset.idea !== id || main.dataset.all !== String(ALL)) build();
  show();

  function build() {
    const list = D.ideas.filter(x => x.ch === I.ch), pos = list.indexOf(I) + 1;
    main.dataset.idea = id; main.dataset.all = String(ALL);
    main.innerHTML = `<div class="idea ch-${I.ch} ${ALL ? 'all' : ''}"><header class="ih"><div class="ihi"><div class="kicker"><span>${CH[I.ch]}</span>${I.ch === 'pre' ? '' : `<span>الفكرة ${pos} من ${list.length}</span>`}<span>${minutes(I.min)}</span></div><h1>${md(I.title)}</h1><p class="short md">${md(I.short)}</p></div></header>
    <div class="ib2"><nav class="stp" aria-label="خطوات الفكرة"><ol>${steps.map((s, i) => `<li><a href="#${id}-${i + 1}" aria-label="الخطوة ${i + 1}"><i>${i + 1}</i><span class="md">${md(s.t)}</span></a></li>`).join('')}</ol><div class="stl"><span id="stno"></span><button class="lnk" id="allbtn">${ALL ? 'خطوة خطوة' : 'كل الخطوات في صفحة'}</button></div></nav>
    <div class="ic">${steps.map((s, i) => `<section class="sec" id="sec-${i + 1}"><h2 class="md">${md(s.t)}</h2>${s.b.map(b => blockHTML(b)).join('')}${ALL ? '' : `<nav class="sn">${back(i)}${fwd(i)}</nav>`}</section>`).join('')}${ALL ? pn(id) : ''}</div></div></div>`;
    let q = 0;
    $$('.inq', main).forEach(box => { box.dataset.n = ++q; });
    $('#allbtn').addEventListener('click', () => { ALL = !ALL; try { localStorage.setItem('csc115-all', ALL ? '1' : ''); } catch (e) {} render(); });
  }
  function near(d) { const r = SEQ[SEQ.indexOf(id) + d]; return r ? [r, IDEA[r] ? md(IDEA[r].title) : esc(PAGE[r])] : null; }
  function back(i) { if (i) return `<a class="btn" href="#${id}-${i}">${IC.prev} الخطوة السابقة</a>`; const p = near(-1); return p ? `<a class="btn" href="#${p[0]}">${IC.prev} الفكرة السابقة</a>` : '<span></span>'; }
  function fwd(i) { if (i < steps.length - 1) return `<a class="btn pri go" href="#${id}-${i + 2}"><span class="md">${md(steps[i + 1].t)}</span>${IC.next}</a>`; const x = near(1); return x ? `<a class="btn pri go" href="#${x[0]}"><span class="md">خلصت الفكرة. الجاي: ${x[1]}</span>${IC.next}</a>` : ''; }
  function mount(sec) {
    if (sec.dataset.m) return; sec.dataset.m = 1;
    $$('.slot', sec).forEach(h => LABS[h.dataset.k](JSON.parse(h.dataset.a), h));
    $$('.inq', sec).forEach(b => card(b.dataset.q, +b.dataset.n, b));
  }
  function show() {
    const secs = $$('.sec', main);
    secs.forEach((x, i) => { x.hidden = !ALL && i !== n - 1; if (!x.hidden) mount(x); });
    $('.idea', main).classList.toggle('slim', !ALL && n > 1);
    $('#stno').textContent = ALL ? '' : `الخطوة ${n} من ${steps.length}`;
    $$('.stp li', main).forEach((li, i) => { li.classList.toggle('cur', i === n - 1); li.classList.toggle('was', i < n - 1); });
    if (ALL && n > 1) secs[n - 1].scrollIntoView(); else window.scrollTo(0, 0);
  }
}
function viewBank(name) {
  const ids = D.banks[name];
  const intro = {cbank: 'أسئلة على درس الشروط كامل: أسئلة جديدة على كل أفكاره، وفيها كتابة بمستوى الاختبار.', lbank: 'أسئلة على درس التكرار كامل: من فاينل 422 محلولة من جديد، وأسئلة جديدة على كل أنواع اللوب.', abank: 'أسئلة على درس المصفوفات كامل: من فاينل 2018 و1440–1441 و422 محلولة من جديد، وأسئلة جديدة.', sbank: 'أسئلة على درس النصوص كامل، فيها أسئلة من فاينل 422 محلولة من جديد، وأسئلة جديدة بنفس الأسلوب.', fbank: 'أسئلة على درس الدوال كامل: أسئلة فاينل 422 والميد القديم محلولة من جديد، وأسئلة جديدة.', obank: 'أسئلة على درس الكلاسات كامل: أسئلة الفاينلات القديمة (411 و412 و422 و2018) محلولة من جديد، وأسئلة جديدة بنفس الأسلوب.', mixed: 'أسئلة تجمع الدروس، مثل نص ينرسل لدالة، أو كلاس فيه نص.', practice: 'الأسئلة اللي آخر مرة غلطت فيها. حلها مرة ثانية.'}[name];
  const filt = [['all', 'الكل'], ['mcq', 'اختيار'], ['trace', 'تتبع'], ['table', 'جدول'], ['write', 'كتابة']];
  main.innerHTML = `<div class="wrap ch-${(CHAPS.find(c => c[3] === name) || [''])[0]}"><h1>${PAGE[name]}</h1><p class="lead">${esc(intro)}</p><div class="chips" id="flt">${filt.map(([k, l], i) => `<button class="chip ${i ? '' : 'on'}" data-f="${k}">${l}</button>`).join('')}</div><div class="qs" id="qs"></div>${ids.length ? '' : '<p class="mute">ما فيه شي هنا للحين.</p>'}${pn(name)}</div>`;
  const qs = $('#qs');
  ids.forEach((q, i) => card(q, i + 1, qs));
  $('#flt').addEventListener('click', e => {
    const b = e.target.closest('[data-f]'); if (!b) return;
    $$('#flt .chip').forEach(c => c.classList.toggle('on', c === b));
    const f = b.dataset.f;
    ids.forEach(q => { const k = D.q[q].kind; const show = f === 'all' || k === f || (f === 'write' && k === 'fill'); $('#q-' + q).style.display = show ? '' : 'none'; });
  });
}
const WORD = 'CSC115';
function viewHome() {
  const next = S.last && S.last !== 'home' ? S.last : null;
  const [nb, ns] = next ? [IDEA[next.split('-')[0]], stepNo(next)] : [IDEA.pre, 1];
  const name = nb ? md(nb.title) + (ns > 1 ? ` <small>الخطوة ${ns}</small>` : '') : esc(PAGE[next] || '');
  const solved = ALLQ.filter(q => S.ans[q]).length;
  const m = Object.values(S.tags).reduce((a, b) => a + b, 0);
  const left = ids => { const d = ids.filter(q => S.ans[q]).length; return d ? `${d} من ${ids.length}` : `${ids.length} ${ids.length > 10 ? 'سؤال' : 'أسئلة'}`; };
  const chap = (ch, label, en, bank) => {
    const ids = D.ideas.filter(i => i.ch === ch), d = ids.filter(i => done(i.id)).length, mins = ids.reduce((a, i) => a + i.min, 0);
    const quarters = Math.round(mins / 15), h = (quarters + 1) >> 2;     // "an hour and a half", the way it is said
    const time = mins < 60 ? `${mins} دقيقة` : ({1: 'ساعة', 2: 'ساعتين'}[h] || `${h} ساعات`) + ['', ' وربع', ' ونصف', ' إلا ربع'][quarters % 4];
    return `<section class="chap ch-${ch}"><header><h2>${label} <small>${en}</small></h2><p>${ids.length} أفكار · ${time}</p><div class="pb"><i style="width:${d / ids.length * 100}%"></i></div></header><ol>${ids.map((i, k) => `<li><a href="#${i.id}" class="${done(i.id) ? 'ok' : ''}"><i>${done(i.id) ? IC.ok : k + 1}</i><span class="md">${md(i.title)}</span></a></li>`).join('')}</ol><a class="bk" href="#${bank}">${PAGE[bank]}<span>${left(D.banks[bank])}</span></a></section>`;
  };
  main.innerHTML = `<div class="hero"><div class="hi2"><div class="htx"><h1>مراجعة الفاينل</h1><p>${CHAPS.map(c => c[1]).join('، و')}. كل فكرة خطوات قصيرة، وبعدها سؤال.</p>
    <a class="cont" href="#${next || 'pre'}"><span><small>${next ? 'كمّل من حيث وقفت' : 'ابدأ من هنا'}</small><b class="md">${name}</b></span>${IC.next}</a>
    <div class="pbar"><div class="pb"><i style="width:${solved / ALLQ.length * 100}%"></i></div><span>${solved ? `حليت ${solved} من ${ALLQ.length} سؤال` : `${ALLQ.length} سؤال بانتظارك`}</span></div></div>
    <div class="hword" id="hw"></div></div></div>
  <div class="hwrap"><div class="two"><a class="prea ch-pre" href="#pre"><b>قبل تبدأ</b><span>${esc(IDEA.pre.title)} · ${minutes(IDEA.pre.min)}</span>${done('pre') ? IC.ok : IC.next}</a><a class="prea" href="#sum"><b>الملخص</b><span>كل الدروس، و${NCODES} كود كتابة بحلولها</span>${IC.next}</a></div>
  <div class="chaps">${CHAPS.map(c => chap(...c)).join('')}</div>
  <h2>بعد ما تخلص الدروس</h2>
  <div class="tiles"><a class="tile big" href="#mock"><b>الاختبار التجريبي</b><span>${D.banks.mock.length} سؤال في ${MOCK_MIN} دقيقة، مثل الفاينل</span></a><a class="tile" href="#mixed"><b>أسئلة مدموجة</b><span>تجمع الدروس · ${left(D.banks.mixed)}</span></a><a class="tile" href="#traps"><b>ورقة الفخاخ</b><span>لليلة الاختبار</span></a><a class="tile" href="#mistakes"><b>أغلاطي${m ? ` (${m})` : ''}</b><span>وين غلطت، ووين ترجع</span></a><a class="tile" href="#ref"><b>المرجع</b><span>كل الدوال والقوالب</span></a><a class="tile" href="#words"><b>القاموس</b><span>${D.glossary.filter(x => x[1]).length} كلمة بمعناها</span></a></div>
  <p class="fnt">كل جواب هنا مجرّب على كومبايلر C++ حقيقي. <span class="sync" id="sync"></span></p></div>`;
  let k = 3;
  const hw = $('#hw');
  const word = () => { hw.innerHTML = `<div class="hc">${[...WORD].map((c, i) => `<button data-i="${i}" class="${i === k ? 'on' : ''}" aria-label="s[${i}]"><b>${c}</b><i>${i}</i></button>`).join('')}</div><div class="hs" dir="ltr">s[${k}] = '${WORD[k]}'</div>`; };
  hw.addEventListener('click', e => { const b = e.target.closest('button'); if (b) { k = +b.dataset.i; word(); } });
  word();
  syncLabel();
}
/* ---------- summary: one page for each lesson, then every writing question with its solution ---------- */
const SUM = D.sum.lessons, NCODES = D.sum.codes.reduce((n, g) => n + g[1].length, 0);
const SUMSEQ = [['sum', 'الملخص'], ...SUM.map(s => ['sum-' + s.id, s.title]), ['sum-codes', 'أكواد الكتابة وحلولها']];
const openQ = new Set(), sumAt = {};             // the codes left open, and how far down each page was
let withSol = true, mockShown = false;
function sumPage(id, cls, kick, title, short, jumps, body) {
  const i = SUMSEQ.findIndex(x => x[0] === id);
  const nav = [...SUM.map(s => ['sum-' + s.id, s.title, s.ch, s.n]), ['sum-codes', 'أكواد الكتابة', 'codes', '{ }']].map(([h, t, ch, n]) => `<a class="ch-${ch}" href="#${h}" ${h === id ? 'aria-current="page"' : ''}><i dir="ltr">${n}</i>${t}</a>`).join('');
  return `<div class="sum all ${cls}"><header class="ih"><div class="ihi"><div class="kicker"><a href="#sum">الملخص</a>${kick.map(x => `<span>${x}</span>`).join('')}</div><h1>${title}</h1><p class="short md">${short}</p><nav class="jump">${jumps.map(([p, t]) => `<a href="#${id}-${p}">${t}</a>`).join('')}</nav></div></header>
  <div class="ib2"><nav class="snav" aria-label="صفحات الملخص">${nav}</nav><div class="ic">${body}${pnav(SUMSEQ[i - 1], SUMSEQ[i + 1] || ['mixed', PAGE.mixed])}</div></div></div>`;
}
function sumLesson(s) {
  const id = 'sum-' + s.id, parts = [], chap = CHAPS.find(c => c[0] === s.ch), codes = D.sum.codes.find(g => g[0] === s.ch);
  s.blocks.forEach(b => { if (b[0] === 'step') parts.push({t: b[1], b: []}); else parts[parts.length - 1].b.push(b); });
  const more = [[s.to || D.ideas.find(i => i.ch === s.ch).id, 'الشرح خطوة خطوة'], ...(codes ? [['sum-codes-' + s.ch, `أكواد الكتابة (${codes[1].length})`]] : []), ...(chap ? [[chap[3], 'تدرّب على الدرس']] : [])];
  return sumPage(id, 'ch-' + s.ch, ['الدرس ' + s.n, s.en], s.title, '<b>وش جا منه؟</b> ' + md(s.exam), parts.map((p, i) => [i + 1, p.t]),
    parts.map((p, i) => `<section class="sec" id="${id}-${i + 1}"><h2>${p.t}</h2>${p.b.map(b => blockHTML(b)).join('')}</section>`).join('') + `<div class="act more">${more.map(([h, t]) => `<a class="btn" href="#${h}">${t}</a>`).join('')}</div>`);
}
function sumCodes() {
  const free = mockShown || S.mock.hist.length, name = g => ({fill: 'أكمل السطر الناقص', mock: 'من الاختبار التجريبي'})[g] || CH[g];
  const item = ([qid, t]) => {
    const q = D.q[qid], src = q.src ? (q.src.startsWith('مبني') ? '' : 'من ') + q.src : '';
    return `<details class="q cq" data-q="${qid}" ${openQ.has(qid) ? 'open' : ''}><summary><span class="md">${md(t)}</span><small>${[src && (/^(فاينل|ميد)/.test(q.src) ? `<b>${esc(src)}</b>` : esc(src)), q.marks && !src.includes(marksText(full(qid))) ? marksText(full(qid)) : ''].filter(Boolean).join(' · ')}</small>${IC.next}</summary><div class="qb"></div></details>`;
  };
  const where = id => { const s = SUM.find(x => x.id === id); return `<a href="#sum-${id}-2">${s.title}</a>`; };
  return sumPage('sum-codes', '', [`${NCODES} سؤال`], 'أكواد الكتابة وحلولها', 'كل سؤال كتابة في الصفحة ومعه حله. اضغط السؤال ويفتح.', [[1, 'قبل ما تكتب'], [2, 'من السؤال للكود'], [3, 'الأسئلة وحلولها']],
    `<section class="sec" id="sum-codes-1"><h2>قبل ما تكتب</h2>${blockHTML(['ol', D.sum.before])}</section>
    <section class="sec" id="sum-codes-2"><h2>كلمة في السؤال تقول لك وش تكتب</h2><div class="scroll"><table class="t"><thead><tr><th>في السؤال</th><th>اكتب</th><th>شكله في</th></tr></thead><tbody>${D.sum.keys.map(([k, w, id]) => `<tr><td><span dir="ltr">${esc(k)}</span></td><td class="md">${md(w)}</td><td>${where(id)}</td></tr>`).join('')}</tbody></table></div></section>
    <section class="sec" id="sum-codes-3"><h2>الأسئلة وحلولها</h2><div class="chips"><button class="chip" data-m="1">السؤال وحله</button><button class="chip" data-m="0">السؤال بس</button><button class="chip" data-a="all"></button></div></section>
    ${D.sum.codes.map(([g, items]) => `<section class="grp ch-${g}" id="sum-codes-${g}"><h3>${name(g)} <small>${items.length}</small></h3>${g === 'mock' && !free ? '<div class="paper">هذي أسئلة الاختبار التجريبي. اختبر أول، وبعدها تنفتح لك هنا.</div><div class="act"><a class="btn pri" href="#mock">روح للاختبار</a><button class="btn" data-a="mock">افتحها الحين</button></div>' : items.map(item).join('')}</section>`).join('')}`);
}
function bindCodes() {
  const box = $('.ic', main), all = () => $$('.cq', box);
  const draw = d => {
    const q = D.q[d.dataset.q], b = $('.qb', d);
    if (d.open) openQ.add(q.id); else openQ.delete(q.id);
    if (d.open && !b.innerHTML) b.innerHTML = `${qBody(q)}<div class="sol">${withSol ? answerHTML(q) : '<div class="act"><button class="btn pri" data-a="sol">وريني الحل</button></div>'}</div><p class="ft md">ما فهمت فكرته؟ <a href="#${q.idea}">${md(IDEA[q.idea].title)}</a></p>`;
    label();
  };
  const label = () => {
    $$('[data-m]', box).forEach(b => { const on = (b.dataset.m === '1') === withSol; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    $('[data-a="all"]', box).textContent = all().every(d => d.open) ? 'اقفلها كلها' : 'افتحها كلها';
  };
  box.addEventListener('toggle', e => { if (e.target.classList.contains('cq')) draw(e.target); }, true);
  box.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.a === 'sol') { const d = b.closest('.cq'); $('.sol', d).innerHTML = answerHTML(D.q[d.dataset.q]); }
    else if (b.dataset.m) { withSol = b.dataset.m === '1'; all().forEach(d => { $('.qb', d).innerHTML = ''; draw(d); }); label(); }
    else if (b.dataset.a === 'all') { const open = !all().every(d => d.open); all().forEach(d => { d.open = open; }); }
    else if (b.dataset.a === 'mock') { mockShown = true; delete main.dataset.idea; viewSum(['codes', 'mock']); }
  });
  all().forEach(draw); label();
}
function sumIndex() {
  return `<div class="sum"><header class="ih"><div class="ihi"><h1>الملخص</h1><p class="short">كل درس في صفحة وحدة: الأساس، وكيف ينكتب الكود، ووش تنتبه له.</p></div></header><div class="hwrap">
  <div class="sumi">${SUM.map(s => `<a class="ch-${s.ch}" href="#sum-${s.id}"><i>${s.n}</i><span><b>${s.title} <small>${s.en}</small></b><span class="md">${md(s.exam)}</span></span>${IC.next}</a>`).join('')}
  <a class="big" href="#sum-codes"><i dir="ltr">{ }</i><span><b>أكواد الكتابة وحلولها</b><span>${NCODES} سؤال كتابة من الاختبارات والشرائح، ومعها كيف تعرف وش تكتب من كلام السؤال.</span></span>${IC.next}</a></div>${pn('sum')}</div></div>`;
}
function viewSum([id = '', part] = [], back) {
  const at = 'sum-' + id, s = SUM.find(x => x.id === id);
  if (main.dataset.idea !== at) {
    main.dataset.idea = at;
    main.innerHTML = s ? sumLesson(s) : id === 'codes' ? sumCodes() : sumIndex();
    if (id === 'codes') bindCodes();
    const cur = $('.snav [aria-current]', main); if (cur) cur.scrollIntoView({block: 'nearest', inline: 'center'});
  }
  const to = part && document.getElementById(at + '-' + part);
  if (to) to.scrollIntoView(); else window.scrollTo(0, back ? sumAt[at] || 0 : 0);
}
function viewTraps() {
  main.innerHTML = `<div class="wrap"><h1>ورقة الفخاخ</h1><p class="lead">كل فخ في سطر، ومعه مثال يكشفه. اقرأها ليلة الاختبار.</p><div class="tl">${D.traps.map(([id, t, ex]) => `<a href="#${id}"><div><div class="md">${md(t)}</div><div class="ex md">${md(ex)}</div></div><span class="tag md">${IDEA[id] ? md(IDEA[id].title) : ''}</span></a>`).join('')}</div>${pn('traps')}</div>`;
}
function viewRef() {
  main.innerHTML = `<div class="wrap"><h1>المرجع</h1><p class="lead">اضغط أي سطر عشان تروح لشرحه.</p>${D.ref.map(([g, rows]) => `<h2>${esc(g)}</h2><div class="scroll"><table class="t"><thead><tr><th>${['الشروط', 'التكرار', 'المصفوفات', 'الكلاسات'].includes(g) ? 'الشكل' : 'الدالة'}</th><th>وش تسوي</th><th>مثال</th></tr></thead><tbody>${rows.map(([n, w, ex, id]) => `<tr><td class="md"><a href="#${id}">${md(n)}</a></td><td class="md">${md(w)}</td><td class="md">${md(ex)}</td></tr>`).join('')}</tbody></table></div>`).join('')}</div>`;
}
function viewWords() {
  main.innerHTML = `<div class="wrap"><h1>القاموس</h1><div class="scroll"><table class="t"><tbody>${D.glossary.map(([w, m]) => m ? `<tr><td dir="ltr" style="text-align:left;white-space:nowrap"><code>${esc(w)}</code></td><td class="md">${md(m)}</td></tr>` : `<tr class="gh"><th colspan="2">${esc(w)}</th></tr>`).join('')}</tbody></table></div></div>`;
}
function viewMistakes() {
  const rows = Object.entries(S.tags).filter(([, n]) => n > 0).sort((a, b) => b[1] - a[1]);
  const wrong = ALLQ.filter(q => S.ans[q] && !S.ans[q].l);
  let h = `<div class="wrap"><h1>أغلاطي</h1><p class="lead">كل مرة تغلط، الغلطة تنحفظ باسمها. ابدأ بالأكثر.</p>`;
  if (!rows.length && !wrong.length) h += `<p class="mute">ما فيه أغلاط للحين. حل أسئلة وارجع هنا.</p>`;
  if (rows.length) {
    const max = rows[0][1];
    h += `<div class="tl">${rows.map(([t, n]) => { const [name, idea] = D.tags[t] || [t, null]; return `<${idea ? `a href="#${idea}"` : 'div class="it"'}><div><div><b>${md(name)}</b></div><div class="hb" style="margin:6px 0 0"><div style="grid-template-columns:minmax(0,1fr) 3em"><span class="tr"><i style="width:${n / max * 100}%"></i></span><span class="v">${n}</span></div></div></div><span class="tag">${idea ? 'ارجع للشرح' : ''}</span></${idea ? 'a' : 'div'}>`; }).join('')}</div>`;
  }
  if (wrong.length) h += `<p><a class="btn pri" href="#practice" style="text-decoration:none">أعد الأسئلة اللي غلطت فيها (${wrong.length})</a></p>`;
  h += `<p><button class="lnk" id="reset">امسح كل تقدمي وأبدأ من جديد</button></p></div>`;
  main.innerHTML = h;
  $('#reset').addEventListener('click', () => confirmBox('تمسح كل إجاباتك وأغلاطك؟', 'امسح', () => { S = {v: 1, ans: {}, tags: {}, last: null, mock: {cur: null, hist: []}}; save(); render(); }));
}
function confirmBox(text, yes, fn) {
  const d = document.createElement('div'); d.className = 'dlg';
  d.innerHTML = `<div role="dialog" aria-modal="true"><p style="margin-top:0;font-size:18px">${esc(text)}</p><div class="act"><button class="btn pri" data-y>${esc(yes)}</button><button class="btn" data-n>رجوع</button></div></div>`;
  document.body.appendChild(d);
  d.addEventListener('click', e => { if (e.target.closest('[data-y]')) { d.remove(); fn(); } else if (e.target.closest('[data-n]') || e.target === d) d.remove(); });
  $('[data-y]', d).focus();
}

/* ---------- mock exam ---------- */
const MOCK_MIN = 60;
const newMock = () => ({k: D.mkey, qs: D.banks.mock.slice(), sel: {}, flag: {}, i: 0, end: Date.now() + MOCK_MIN * 60000});
const MOCK_FULL = D.banks.mock.reduce((a, q) => a + full(q), 0);
let tick = null;
function viewMock() {
  clearInterval(tick);
  const M = S.mock;
  if (!M.cur) {
    const last = M.hist[M.hist.length - 1];
    main.innerHTML = `<div class="wrap"><h1>الاختبار التجريبي</h1><p class="lead">${D.banks.mock.length} سؤال من ${MOCK_FULL} درجة: اختيارات وتتبع وكتابة، من كل الدروس. عندك ${MOCK_MIN} دقيقة. ما يطلع لك التصحيح إلا بعد ما تسلّم.</p><p class="md">أسئلة الكتابة: اكتب حلك في ورقة، وبعد التسليم تقارنه بالحل وتصحح نفسك.</p>${last ? `<p class="mute">آخر مرة: ${last.score} من ${last.total}.</p>` : ''}<div class="act"><button class="btn pri" id="go">ابدأ الاختبار</button>${M.last ? '<button class="btn" id="rv">راجع آخر اختبار</button>' : ''}</div>${pn('mock')}</div>`;
    $('#go').addEventListener('click', () => { M.cur = newMock(); save(); viewMock(); });
    if ($('#rv')) $('#rv').addEventListener('click', () => results(M.last));
    return;
  }
  const C = M.cur;
  const answered = q => { const v = C.sel[q], k = D.q[q].kind; if (k === 'table') return v && Object.keys(v).length === D.q[q].rows.length; if (k === 'write' || k === 'fill') return !!C.sel[q]; return v != null; };
  function draw() {
    const q = C.qs[C.i], k = D.q[q].kind;
    main.innerHTML = `<div class="wrap"><div class="kicker" style="justify-content:space-between"><span><span class="tag">الاختبار التجريبي</span> سؤال ${C.i + 1} من ${C.qs.length}</span><span class="timer" id="tm"></span></div><div class="mgrid">${C.qs.map((x, i) => `<button data-g="${i}" class="${answered(x) ? 'ans' : ''} ${i === C.i ? 'cur' : ''} ${C.flag[x] ? 'flag' : ''}">${i + 1}</button>`).join('')}</div><div class="qs" id="qs"></div><div class="act" style="justify-content:space-between"><div class="act" style="margin:0"><button class="btn" id="pv" ${C.i ? '' : 'disabled'}>${IC.prev} السابق</button><button class="btn pri" id="nx" ${C.i < C.qs.length - 1 ? '' : 'disabled'}>التالي ${IC.next}</button></div><div class="act" style="margin:0">${(k === 'write' || k === 'fill') ? `<button class="btn" id="wr">${C.sel[q] ? 'كتبت حلي ✓' : 'كتبت حلي'}</button>` : ''}<button class="btn" id="fl">${C.flag[q] ? 'شيل العلامة' : 'علّمه للمراجعة'}</button><button class="btn" id="sb" style="border-color:var(--brand);color:var(--brand)">سلّم</button></div></div></div>`;
    card(q, C.i + 1, $('#qs'), 'exam');
    $('#pv').onclick = () => { C.i--; save(); draw(); };
    $('#nx').onclick = () => { C.i++; save(); draw(); };
    $('#fl').onclick = () => { C.flag[q] = !C.flag[q]; save(); draw(); };
    if ($('#wr')) $('#wr').onclick = () => { C.sel[q] = !C.sel[q]; save(); draw(); };
    $('.mgrid').onclick = e => { const b = e.target.closest('[data-g]'); if (b) { C.i = +b.dataset.g; save(); draw(); } };
    $('#qs').addEventListener('answered', () => { $$('.mgrid button').forEach((b, i) => b.classList.toggle('ans', answered(C.qs[i]))); });
    $('#sb').onclick = () => { const left = C.qs.filter(x => !answered(x)).length; confirmBox(left ? `باقي ${left} سؤال ما جاوبتها. تسلّم؟` : 'تسلّم الاختبار؟', 'سلّم', submit); };
    clock();
  }
  function clock() {
    const t = $('#tm'); if (!t) return;
    const left = Math.max(0, C.end - Date.now()), mm = Math.floor(left / 60000), ss = Math.floor(left / 1000) % 60;
    t.textContent = left ? `${mm}:${String(ss).padStart(2, '0')}` : 'خلص الوقت';
    t.style.color = left < 300000 ? 'var(--bad)' : '';
  }
  tick = setInterval(clock, 1000);
  draw();
}
function submit() {
  clearInterval(tick);
  const C = S.mock.cur, res = {};
  C.qs.forEach(q => {
    const Q = D.q[q], v = C.sel[q];
    if (Q.kind === 'mcq' || Q.kind === 'trace') res[q] = {ok: v === Q.ans, tag: v != null && v !== Q.ans ? Q.options[v][2] : null, pts: v === Q.ans ? 1 : 0};
    else if (Q.kind === 'table') { const g = Q.rows.filter((r, i) => (v || {})[i] === r.ok).length; res[q] = {ok: g === Q.rows.length, tag: g === Q.rows.length ? null : Q.tag, pts: g / Q.rows.length}; }
    else res[q] = {ok: null, tag: null, pts: 0, self: true};
  });
  const last = {k: C.k, t: Date.now(), qs: C.qs, sel: C.sel, res};
  Object.entries(res).forEach(([q, r]) => { if (r.ok != null) record(q, r.ok, r.tag); });
  S.mock.last = last; S.mock.cur = null;
  pushHist(last); save();
  results(last);
}
function pushHist(last) {
  const score = Object.values(last.res).reduce((a, r) => a + r.pts, 0);
  const h = {t: last.t, score: Math.round(score * 10) / 10, total: last.qs.reduce((a, q) => a + full(q), 0)};
  const i = S.mock.hist.findIndex(x => x.t === last.t);
  if (i >= 0) S.mock.hist[i] = h; else S.mock.hist.push(h);
}
function results(last) {
  clearInterval(tick);
  const R = last.res, qs = last.qs;
  const score = Object.values(R).reduce((a, r) => a + r.pts, 0);
  const pendText = () => { const n = qs.filter(q => R[q].self && R[q].ok == null).length; return !n ? '' : n === 1 ? ' · باقي سؤال كتابة تصححه بنفسك تحت' : n === 2 ? ' · باقي سؤالين كتابة تصححهم بنفسك تحت' : ` · باقي ${n} أسئلة كتابة تصححها بنفسك تحت`; };
  const grp = (f) => { const ids = qs.filter(f); return [ids.reduce((a, q) => a + R[q].pts, 0), ids.reduce((a, q) => a + full(q), 0)]; };
  const bars = () => [['قبل تبدأ', grp(q => IDEA[D.q[q].idea].ch === 'pre')], ...CHAPS.map(([ch, name]) => [name, grp(q => IDEA[D.q[q].idea].ch === ch)]), ['اختيار', grp(q => D.q[q].kind === 'mcq')], ['تتبع', grp(q => D.q[q].kind === 'trace' || D.q[q].kind === 'table')], ['كتابة', grp(q => D.q[q].kind === 'write' || D.q[q].kind === 'fill')]];
  const barsHTML = () => bars().map(([n, [g, t]]) => t ? `<div><span>${n}</span><span class="tr"><i style="width:${g / t * 100}%"></i></span><span class="v">${Math.round(g * 10) / 10}/${t}</span></div>` : '').join('');
  const tags = {}; Object.values(R).forEach(r => { if (r.tag) tags[r.tag] = (tags[r.tag] || 0) + 1; });
  const top = Object.entries(tags).sort((a, b) => b[1] - a[1]).slice(0, 3);
  main.innerHTML = `<div class="wrap"><h1>نتيجة الاختبار التجريبي</h1><div class="score"><b>${Math.round(score * 10) / 10}</b><span class="lead">من ${qs.reduce((a, q) => a + full(q), 0)}<span id="pend">${pendText()}</span></span></div>
  <div class="hb" id="hb">${barsHTML()}</div>
  ${top.length ? `<h2>أكثر أغلاطك هنا</h2><div class="tl">${top.map(([t, n]) => { const [name, idea] = D.tags[t]; return `<${idea ? `a href="#${idea}"` : 'div class="it"'}><b>${md(name)}</b><span class="cnt2">${n}</span></${idea ? 'a' : 'div'}>`; }).join('')}</div>` : ''}
  <h2>راجع إجاباتك</h2><div class="qs" id="qs"></div><div class="act"><button class="btn pri" id="again">اختبار جديد</button><a class="btn" href="#home" style="text-decoration:none">الرئيسية</a></div></div>`;
  const host = $('#qs');
  qs.forEach((q, i) => {
    const Q = D.q[q], v = last.sel[q];
    const pre = Q.kind === 'table' ? (v || {}) : (Q.kind === 'write' || Q.kind === 'fill') ? 1 : (v == null ? -1 : v);
    const el = card(q, i + 1, host, 'review', pre);
    if ((Q.kind === 'mcq' || Q.kind === 'trace') && v == null) {
      const fb = $('.fbx', el); if (fb) fb.insertAdjacentHTML('afterbegin', '<div class="fb no"><div class="h">ما جاوبته</div></div>');
    }
  });
  host.addEventListener('selfmark', e => { const {qid, ok, pts} = e.detail; R[qid].ok = ok; R[qid].pts = pts; record(qid, ok, null); pushHist(last); save(); const b = $('.score b'); const sc = Object.values(R).reduce((a, r) => a + r.pts, 0); if (b) b.textContent = Math.round(sc * 10) / 10; const p = $('#pend'); if (p) p.textContent = pendText(); const h = $('#hb'); if (h) h.innerHTML = barsHTML(); });
  $('#again').onclick = () => { S.mock.cur = newMock(); save(); location.hash = '#mock'; viewMock(); };
}

/* ---------- router ---------- */
let tapped = false;                             // a link was tapped, so this is not the back button
document.addEventListener('click', e => { if (e.target.closest('a[href^="#"]')) tapped = true; }, true);
function render() {
  const r = route(), back = !tapped, from = main.dataset.idea || '';
  tapped = false;
  if (from.startsWith('sum-')) sumAt[from] = window.scrollY;
  clearInterval(tick);
  if (!IDEA[r] && r !== 'sum') { delete main.dataset.idea; window.scrollTo(0, 0); }
  if (IDEA[r]) viewIdea(r, stepNo(hash()));
  else if (BANKS.includes(r) || r === 'mixed') viewBank(r);
  else if (r === 'practice') { D.banks.practice = ALLQ.filter(q => S.ans[q] && !S.ans[q].l); viewBank('practice'); }
  else if (r === 'mock') viewMock();
  else if (r === 'sum') viewSum(hash().split('-').slice(1), back);
  else if (r === 'traps') viewTraps();
  else if (r === 'ref') viewRef();
  else if (r === 'words') viewWords();
  else if (r === 'mistakes') viewMistakes();
  else viewHome();
  if (r !== 'home' && r !== 'mistakes' && r !== 'words' && r !== 'ref' && r !== 'practice' && r !== 'sum') { S.last = hash(); save(); }
  topbar();
}
window.addEventListener('hashchange', render);

/* ---------- sync with the viewer's account (optional) ---------- */
let syncRef = null, syncTimer = null, syncBusy = false, syncDirty = false;
function syncLabel() { const e = $('#sync'); if (e) e.textContent = syncState === 'account' ? 'تقدمك محفوظ في حسابك، فتكمل من أي جهاز.' : 'تقدمك محفوظ في هذا الجهاز.'; }
function merge(o) {
  if (!o || o.v !== 1) return;
  Object.entries(o.ans || {}).forEach(([q, a]) => { const b = S.ans[q]; if (!b || (a.t || 0) > (b.t || 0)) S.ans[q] = a; });
  Object.entries(o.tags || {}).forEach(([t, n]) => { S.tags[t] = Math.max(S.tags[t] || 0, n); });
  const hist = [...(S.mock.hist || []), ...((o.mock || {}).hist || [])];
  S.mock.hist = [...new Map(hist.map(h => [h.t, h])).values()].sort((a, b) => a.t - b.t);
  if (!S.last && o.last) S.last = o.last;
}
function queueSync() { if (!syncRef) return; syncDirty = true; clearTimeout(syncTimer); syncTimer = setTimeout(pushSync, 2500); }
async function pushSync() {
  if (!syncRef || syncBusy || !syncDirty) return;
  syncBusy = true; syncDirty = false;
  try { await syncRef.set(JSON.parse(JSON.stringify({v: 1, ans: S.ans, tags: S.tags, last: S.last, mock: {hist: S.mock.hist}}))); } catch (e) {}
  syncBusy = false;
  if (syncDirty) queueSync();
}
async function initSync() {
  try {
    const c = window.claude; if (!c || !c.use) return;
    const [db, user] = await Promise.all([c.use('db'), c.use('user')]);
    if (!db || !user) return;
    const id = await user.id(); if (!id) return;
    const ref = db.collection('data/users/' + id).doc('progress');
    let unsub = null;
    const timer = setTimeout(() => { if (unsub) unsub(); }, 10000);
    unsub = ref.onSnapshot(snap => {
      if (snap.metadata && snap.metadata.fromCache) return;
      clearTimeout(timer);
      if (snap.exists) merge(snap.data());
      try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {}
      if (!syncRef) { syncRef = ref; syncState = 'account'; syncLabel(); topbar(); syncDirty = true; queueSync(); if (route() === 'home' || route() === 'mistakes') render(); }
      if (unsub) { unsub(); unsub = null; }
    }, () => clearTimeout(timer));
  } catch (e) {}
}

/* ---------- boot ---------- */
function start(hot) {
  if (hot && hot.v === 1) S = hot;
  try { window.claude?.hot?.snapshot?.(() => S); } catch (e) {}
  $('#glo').addEventListener('click', () => { location.hash = '#words'; });
  render();
  initSync();
}
const H = window.claude?.hot;
if (H && H.ready) H.ready(start); else start(H?.data ?? null);
}
