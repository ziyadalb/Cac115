"""Prove every question's answer with the compiler.

python3 tools/verify.py            -> report, exit 1 on any failure
Nothing here trusts an answer written in the exam files: each check compiles
and runs real code (or reads a gdb trace of it).
"""
import concurrent.futures as cf
import hashlib, json, os, re, subprocess, sys, tempfile, threading

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'src'))

import qlib  # noqa: E402
import q_strings, q_cond, q_loops, q_arrays, q_functions, q_mixed, q_oop  # noqa: E402,F401
import lessons  # noqa: E402
import summary  # noqa: E402
from laps_data import LAPS  # noqa: E402
from hints import HINTS  # noqa: E402
from solves import SOLVES  # noqa: E402

PRELUDE = ('#include <iostream>\n#include <string>\n#include <cmath>\n#include <cctype>\n'
           '#include <iomanip>\nusing namespace std;\n')
WORK = tempfile.mkdtemp(prefix='verify_')
CACHE = {}
LOCK = threading.Lock()
# every program starts with <iostream>, so the compiler reads that header once and reuses it:
# same programs, same checks, a third of the time
PCH = os.path.join(WORK, 'pch')
os.makedirs(PCH)
open(os.path.join(WORK, 'head.hh'), 'w').write('#include <iostream>\n')
subprocess.run(['g++', '-std=c++17', '-w', '-x', 'c++-header', os.path.join(WORK, 'head.hh'),
                '-o', os.path.join(PCH, 'iostream.gch')], check=True)
KEY_LOCKS = {}          # one lock per program, so different programs compile side by side


def norm(s):
    s = (s or '').replace('␣', ' ').replace('\r', '')
    lines = [line.rstrip() for line in s.split('\n')]
    while lines and lines[0] == '':
        lines.pop(0)
    while lines and lines[-1] == '':
        lines.pop()
    return '\n'.join(lines)


def program(code, body=False):
    if body:
        inner = '\n'.join('  ' + l for l in code.split('\n'))
        return PRELUDE + 'int main() {\n' + inner + '\n}\n'
    if '#include' not in code:
        return PRELUDE + code + '\n'
    return code


def compile_src(src, syntax_only=False):
    key = hashlib.sha1((src + str(syntax_only)).encode()).hexdigest()[:16]
    with LOCK:
        lk = KEY_LOCKS.setdefault(key, threading.Lock())
    with lk:
        return _compile(src, syntax_only)


def _compile(src, syntax_only):
    key = hashlib.sha1((src + str(syntax_only)).encode()).hexdigest()[:16]
    if key in CACHE:
        return CACHE[key]
    path = os.path.join(WORK, key + '.cpp')
    open(path, 'w', encoding='utf-8').write(src)
    exe = os.path.join(WORK, key)
    cmd = ['g++', '-std=c++17', '-w', '-I', PCH, path] + (['-fsyntax-only'] if syntax_only else ['-o', exe])
    r = subprocess.run(cmd, capture_output=True, text=True)
    res = (r.returncode == 0, exe, r.stderr)
    CACHE[key] = res
    return res


def run_src(src, stdin=''):
    ok, exe, err = compile_src(src)
    if not ok:
        raise RuntimeError('compile error:\n' + err[:800] + '\n--- source ---\n' + src)
    r = subprocess.run([exe], input=stdin, capture_output=True, text=True, timeout=10,
                       errors='backslashreplace')
    return r.stdout


def code_of(q, chk):
    if chk.get('run'):
        return program(chk['run'])
    if chk.get('run_body'):
        return program(chk['run_body'], body=True)
    if q.get('run'):
        return program(q['run'])
    return program(q['code'], body=q.get('body') or chk.get('body'))


def meta_answer(q, chk, good):
    """Which option index must be correct, given the set of code options that pass."""
    meta = chk.get('meta', {})
    good = sorted(good)
    for idx, m in meta.items():
        if m == 'none' and not good:
            return idx
        if m.startswith('both:'):
            pair = sorted(int(x) for x in m[5:].split(','))
            if good == pair:
                return idx
    if len(good) == 1:
        return good[0]
    return None


def check_q(q):
    chk = q['check']
    t = chk['t']
    kind = q['kind']
    if kind in ('mcq', 'trace'):
        opts = [o[0] for o in q['options']]
        if len(opts) != 4:
            return 'expected 4 options, got %d' % len(opts)
        if len(set(norm(o) for o in opts)) != 4:
            return 'duplicate options'
        bad_tags = [o[2] for i, o in enumerate(q['options']) if i != q['ans'] and o[2] not in lessons.TAGS]
        if bad_tags:
            return 'unknown tags %s' % bad_tags
        if q['options'][q['ans']][2] is not None:
            return 'correct option has a tag'
    if t == 'manual':
        return 'MANUAL: ' + chk['why']
    if t == 'out':
        out = run_src(code_of(q, chk), chk.get('stdin', ''))
        if 'opt_out' in chk:
            exp = chk['opt_out']
            if norm(out) != norm(exp[q['ans']]):
                return 'output %r != declared %r' % (out, exp[q['ans']])
            for i, e in enumerate(exp):
                if i != q['ans'] and e is not None and norm(e) == norm(out):
                    return 'distractor %d equals real output' % i
            return None
        target = chk.get('out', q['options'][q['ans']][0])
        if norm(out) != norm(target):
            return 'output %r != answer %r' % (out, target)
        for i, o in enumerate(q['options']):
            if i != q['ans'] and norm(o[0]) == norm(out):
                return 'distractor %d equals real output %r' % (i, out)
        return None
    if t in ('value', 'compile'):
        good = []
        for i, oc in enumerate(chk['opts']):
            if oc is None:
                continue
            src = chk['harness'].replace('@@', oc)
            if t == 'value':
                src = program(src, body=q.get('body', True) and '#include' not in src)
                try:
                    out = run_src(src, chk.get('stdin', ''))
                except RuntimeError:          # an option that does not compile cannot be the answer
                    continue
                if norm(out) == norm(chk['target']):
                    good.append(i)
            else:
                ok, _, _ = compile_src(program(src), syntax_only=True)
                if ok:
                    good.append(i)
        want = meta_answer(q, chk, good)
        if want != q['ans']:
            return 'passing options %s -> answer should be %s, declared %s' % (good, want, q['ans'])
        return None
    if t == 'compile_fail_one':
        fails = []
        for i, oc in enumerate(chk['opts']):
            ok, _, _ = compile_src(program(chk['harness'].replace('@@', oc)), syntax_only=True)
            if not ok:
                fails.append(i)
        if fails != [q['ans']]:
            return 'failing options %s, declared %s' % (fails, q['ans'])
        return None
    if t == 'run_with':
        for f in [q['model']] + q.get('variants', []):
            out = run_src(program(chk['template'].replace('@@', f)), chk.get('stdin', ''))
            if norm(out) != norm(chk['out']):
                return 'form %r gave %r, want %r' % (f[:40], out, chk['out'])
        return None
    if t == 'compile_set':
        for src, want in chk['cases']:
            ok, _, err = compile_src(program(src), syntax_only=True)
            if ok != want:
                return 'expected compiles=%s for:\n%s\n%s' % (want, src, err[:300])
        return None
    if t == 'run_has':
        out = run_src(code_of(q, chk), chk.get('stdin', ''))
        for h in chk.get('has', []):
            if h not in out:
                return 'output lacks %r: %r' % (h, out[:300])
        for h in chk.get('lacks', []):
            if h in out:
                return 'output has %r' % h
        return None
    if t == 'compile_ok':
        ok, _, err = compile_src(chk['program'], syntax_only=True)
        return None if ok else 'expected to compile: ' + err[:300]
    if t == 'compile_error':
        ok, _, err = compile_src(chk['program'], syntax_only=True)
        if ok:
            return 'expected a compile error'
        return None if chk['contains'] in err else 'error does not mention %s' % chk['contains']
    if t == 'compile_rows':
        for row, src in zip(q['rows'], chk['rows']):
            if src is None:
                continue
            ok, _, _ = compile_src(src, syntax_only=True)
            want = 'نعم' if ok else 'لا'
            if row['ok'] != want:
                return 'row %r: compiles=%s but answer %s' % (row['label'], ok, row['ok'])
        return None
    if t == 'probe':
        out = run_src(program(chk['program'], body=chk.get('body')))
        vals = out.split('|')[:-1]
        exp = [r['ok'] for r in q['rows']]
        if vals != exp:
            return 'probe %r != rows %r' % (vals, exp)
        for r in q['rows']:
            if len(set(r['choices'])) != len(r['choices']) or r['ok'] not in r['choices']:
                return 'bad chips in row %r' % r['label']
        return None
    if t == 'trace_global':
        data = json.load(open(os.path.join(ROOT, 'build', 'traces', chk['lab'] + '.json'), encoding='utf-8'))
        if not data['ok']:
            return 'trace output mismatch'
        steps = data['steps']
        for (line, k), r in zip(chk['rows'], q['rows']):
            seen, after = 0, None
            for j, st in enumerate(steps):
                top = st['frames'][-1]
                if top['fn'] == 'main' and top['line'] == line:
                    seen += 1
                    if seen == k:
                        for st2 in steps[j + 1:]:
                            if st2['frames'][-1]['fn'] == 'main':
                                after = st2
                                break
                        break
            if after is None:
                return 'no step after line %d #%d' % (line, k)
            val = [g for g in after['globals'] if g['name'] == chk['var']][0]['v']
            if val != r['ok']:
                return 'after line %d #%d %s=%s, answer %s' % (line, k, chk['var'], val, r['ok'])
            if r['ok'] not in r['choices'] or len(set(r['choices'])) != len(r['choices']):
                return 'bad chips in row %r' % r['label']
        return None
    if t == 'run':
        for form in [q['model']] + [v for v in q.get('variants') or [] if 'int main' in v]:
            out = run_src(form, chk.get('stdin', ''))
            if norm(out) != norm(chk['out']):
                return 'answer %r... prints %r != %r' % (form[:40], out, chk['out'])
        return None
    if t == 'fill':
        forms = [q['model']] + q.get('variants', [])
        for f in forms:
            line = f.rstrip(';') if '@@;' in chk['template'] or '@@)' in chk['template'] else f
            src = program(chk['template'].replace('@@', line), body=chk.get('body'))
            for stdin, want in chk['cases']:
                out = run_src(src, stdin)
                if norm(out) != norm(want):
                    return 'form %r with input %r gave %r, want %r' % (f, stdin, out, want)
        return None
    return 'unknown check ' + t


lesson_fail = []


def placement():
    """The place of the right answer must not give it away."""
    groups = [[b[1] for b in i['blocks'] if b[0] == 'q'] + i['quick'] for i in lessons.IDEAS]
    qs = qlib.arrange(groups + list(qlib.BANKS.values()))
    out = []
    for name, ids in [('ours', [i for i in qs if qlib.ours(qs[i])]), ('mock', qlib.BANKS['mock'])]:
        n, rows = [0] * 4, [0] * 3
        for i in ids:
            q, src = qs[i], qlib.QUESTIONS[i]
            if q.get('options'):
                n[q['ans']] += 1
                same = sorted(q['options'], key=str) == sorted(src['options'], key=str)
                if not same or q['options'][q['ans']] != src['options'][src['ans']]:
                    out.append('%s: arranging changed the answer' % i)
            elif q['kind'] == 'table' and q['rows'][0]['choices'][0] != 'نعم':
                for r in q['rows']:
                    rows[r['choices'].index(r['ok'])] += 1
        print('answer places, %s: a=%d b=%d c=%d d=%d | table choices %s' % ((name,) + tuple(n) + (rows,)))
        if max(n) > sum(n) * .35 or min(n) < sum(n) * .15 or max(rows) > max(2, sum(rows) * .5):
            out.append('%s: right answers are bunched in one place' % name)
    return out


def check_hints(qs):
    """A writing question has two hints: how to think about it, and a skeleton whose lines are all in the model answer."""
    out = []
    writes = {q['id']: q for q in qs if q['kind'] == 'write'}
    for qid in sorted(set(HINTS) - set(writes)):
        out.append('%s: a hint for no writing question' % qid)
    for qid, q in writes.items():
        if qid in qlib.BANKS['mock']:
            continue
        if not q.get('explain') or qid not in HINTS:
            out.append('%s: needs both an explain and a skeleton' % qid)
            continue
        code, notes = HINTS[qid]
        lines = code.split('\n')
        model = iter([l.strip() for l in q['model'].split('\n')])
        for n, line in enumerate(lines, 1):
            if '...' in line:
                if n not in notes:
                    out.append('%s: line %d leaves something out and does not say what' % (qid, n))
            elif not any(m == line.strip() for m in model):      # reads on, so the order must match too
                out.append('%s: line %d %r is not in the model answer, in this order' % (qid, n, line))
                break
        if notes and max(notes) > len(lines):
            out.append('%s: note on a line that does not exist' % qid)
    return out


def check_solve(item):
    """A worked example: the phrases come from the question, every stage compiles, the end prints the sample runs."""
    sid, s = item
    out, spans = [], []
    n = len(s['steps'])
    for phrases, _ in s['steps']:
        for p in phrases:
            if s['ask'].count(p) != 1:
                out.append('%s: %r is not in the question exactly once' % (sid, p))
            spans.append((s['ask'].find(p), s['ask'].find(p) + len(p)))
    spans.sort()
    if any(a[1] > b[0] for a, b in zip(spans, spans[1:])):
        out.append('%s: two phrases overlap' % sid)

    def stage(k):
        return '\n'.join(c[1] for c in s['code'] if c[0] <= k and not (len(c) > 2 and c[2] <= k)) + '\n'
    for k in range(1, n + 1):
        if not compile_src(stage(k), syntax_only=True)[0]:
            out.append('%s: the program does not compile at step %d' % (sid, k))
    for run in s['runs']:
        typed = '\n'.join(re.findall(r'\[\[(.*?)\]\]', run)) + '\n'
        want = re.sub(r'\[\[.*?\]\]\n?', '', run)
        got = run_src(stage(n), typed)
        if norm(got) != norm(want):
            out.append('%s: prints %r, page says %r' % (sid, got, want))
    return out


def table_checks(b):
    """The rows of a summary table as programs: (source, what is typed, what must come out or None, the row)."""
    kind, out = b[0], []
    if kind == 'table':                     # a trace: the program prints the same rows
        flat = lambda c: '1' if c.startswith('صح') else '0' if c.startswith('خطأ') else '' if re.search('[؀-ۿ]', c) else c  # noqa: E731
        return [(program(b[3], body=True), '', '\n'.join('|'.join(flat(c) for c in r) for r in b[2]), 'the trace table')]
    if kind == 'calc':                      # every line of a worked-out expression has the same value
        return [(program('cout << (%s);' % e, body=True), '', b[1][-1][0], e) for e, _ in b[1]]
    if kind == 'want':
        for row in b[2]:
            if len(b) > 4:                  # function headers and class members: they only have to compile
                out += [(program(b[4].replace('@@', c)), '', None, c) for c in row[1:]]
            else:
                lines = [c if c.endswith(';') or c.startswith('if') else '(void)(%s);' % c for c in row[1:]]
                out.append((program(b[3] + '\n{\n' + '\n'.join(lines) + '\n}', body=True), '', None, row[1]))
        return out
    v, before = b[1], ''
    for r in v['rows']:
        shown, code = r[0] if isinstance(r[0], tuple) else (r[0], r[0])
        before = before + code + '\n' if v.get('seq') else code + '\n'
        if v.get('show'):
            body = before + ' cout << "|" << '.join(['cout << ' + v['show'][0] + ';'] + [n + ';' for n in v['show'][1:]])
        elif v.get('put'):
            body = before + 'cout << %s;' % v['put']
        elif v.get('wrap'):
            body = v['wrap'].replace('@@', code)
        else:
            body = code if code.endswith(';') else 'cout << (%s);' % code
        want = r[1] if isinstance(r[1], str) else '|'.join(r[1])
        out.append((program(v.get('setup', '') + '\n' + body, body=True), r[3] + '\n' if len(r) > 3 else '', want, shown))
    return out


def check_summary():
    """The summary page: every row and every code on it is run, and no writing question of the site is missing."""
    out, rows = [], 0
    words, chapters = {w for w, m in lessons.GLOSSARY if m}, {i['ch'] for i in lessons.IDEAS}
    for s in summary.SUMMARY:
        if [b[1] for b in s['blocks'] if b[0] == 'step'] != ['الأساس', 'كيف ينكتب', 'انتبه']:
            out.append('%s: the three parts are not in order' % s['id'])
        for b in [x for b in s['blocks'] for x in (b[1:] if b[0] == 'side' else [b])]:
            if b[0] == 'words':
                out += ['%s: %r is not in the glossary' % (s['id'], w) for w in b[1] if w not in words]
            if b[0] == 'traps' and b[1] not in chapters:
                out.append('%s: no traps for %r' % (s['id'], b[1]))
            if b[0] == 'vals':
                cells = {1 + (1 if isinstance(r[1], str) else len(r[1])) + (r[2] is not None) + (len(r) > 3) for r in b[1]['rows']}
                if cells != {len(b[1]['head'])}:
                    out.append('%s: a table has %s cells under %d titles' % (s['id'], cells, len(b[1]['head'])))
            if b[0] not in ('vals', 'calc', 'want') and not (b[0] == 'table' and len(b) > 3):
                continue
            for src, typed, want, name in table_checks(b):
                rows += 1
                if want is None:
                    ok, _, err = compile_src(src, syntax_only=True)
                    if not ok:
                        out.append('%s: %r does not compile: %s' % (s['id'], name, err[:300]))
                    continue
                try:
                    got = norm(run_src(src, typed))
                except Exception as e:  # noqa: BLE001
                    out.append('%s: %s' % (s['id'], str(e)[:400])); continue
                pairs = list(zip(got.split('|'), want.split('|'))) if '؟' in want else [(got, norm(want))]
                if any(g != w and w != '؟' for g, w in pairs):
                    out.append('%s: %r gives %r, the page says %r' % (s['id'], name, got, want))
    ids = [q for _, items in summary.CODES for q, _ in items]
    should = [q['id'] for q in qlib.QUESTIONS.values() if q['kind'] in ('write', 'fill')]
    if sorted(ids) != sorted(should):
        out.append('writing questions: missing %s, extra or twice %s' % (sorted(set(should) - set(ids)), sorted(set(q for q in ids if ids.count(q) > 1 or q not in should))))
    if {q for q in should if q in qlib.BANKS['mock']} != {q for g, items in summary.CODES if g == 'mock' for q, _ in items}:
        out.append('the mock exam questions are not in their own group')
    lessons_here = {s['id'] for s in summary.SUMMARY}
    out += ['%r points to no lesson' % k for k, _, where in summary.KEYS if where not in lessons_here]
    return out, rows, len(ids)


def main():
    qs = [qlib.QUESTIONS[i] for i in qlib.ORDER]
    # every question is reachable from an idea or a bank, and every reference exists
    used = set()
    for idea in lessons.IDEAS:
        for qid in idea['quick'] + [b[1] for b in idea['blocks'] if b[0] == 'q']:
            if qid not in qlib.QUESTIONS:
                print('MISSING quick question', qid)
            used.add(qid)
    for name, ids in qlib.BANKS.items():
        for qid in ids:
            if qid not in qlib.QUESTIONS:
                print('MISSING bank question', name, qid)
            used.add(qid)
    orphans = [q['id'] for q in qs if q['id'] not in used]
    if orphans:
        print('ORPHAN questions:', orphans)
    for q in qs:
        if q.get('lab') and q['lab'] not in lessons.LABS and q['lab'] not in LAPS:
            print('UNKNOWN lab', q['id'], q['lab'])
        if q['kind'] in ('write', 'fill'):
            for m in q['mistakes']:
                if m not in lessons.TAGS:
                    print('UNKNOWN mistake tag', q['id'], m)
    # what the lessons show must be true: outputs, right/wrong lines, string results
    def bad(idea, msg):
        print('FAIL     lesson %s: %s' % (idea['id'], msg))
        lesson_fail.append(idea['id'])
    def facts(idea):
        shown = 0
        if idea['blocks'][0][0] != 'step':
            bad(idea, 'first block is not a step')
        for b in [x for b in idea['blocks'] for x in (b[1:] if b[0] == 'side' else [b])]:
            code = out_want = None
            stdin = ''
            if b[0] == 'code':
                code, out_want = b[1], b[3]
            elif b[0] == 'anno':
                code, out_want = b[1], b[4]
                stdin = (b[5] if len(b) > 5 else '') or ''
                if '[[' in (out_want or ''):                 # a sample run: what is typed is marked in it
                    stdin, out_want = summary.marked(out_want)
                if max(b[2]) > len(code.split('\n')):
                    bad(idea, 'note on a line that does not exist: %r' % code[:40])
            if code and out_want is not None:
                try:
                    whole = b[6].replace('@@', code) if len(b) > 6 else code          # the class the code needs, not shown
                    out = run_src(program(whole) if 'int main' in whole else program(whole, body=True), stdin)
                except Exception as e:  # noqa: BLE001
                    bad(idea, str(e)[:300]); continue
                shown += 1
                if norm(out) != norm(out_want):
                    bad(idea, 'code prints %r, page says %r' % (out, out_want))
            if b[0] == 'vs' and len(b) > 2:
                for k, (ok, line, _) in enumerate(b[1]):                 # 'w' = compiles, but gives something else
                    shown += 1
                    frame = b[2] if isinstance(b[2], str) else b[2][k]
                    got = compile_src(program(frame.replace('@@', line)), syntax_only=True)[0]
                    if got != bool(ok):
                        bad(idea, 'line %r compiles=%s, page says %s' % (line, got, ok))
            if b[0] == 'fig' and b[1] == 'cells':
                rows = b[2]
                for k, r in enumerate(rows):
                    line = r.get('l') or ''
                    if not line.startswith('s.'):
                        continue
                    shown += 1
                    if line.endswith(';'):
                        out = run_src(program('string s = "%s";\n%s\ncout << s;' % (r['w'], line), body=True))
                        if out != rows[k + 1]['w']:
                            bad(idea, '%s gives %r, page shows %r' % (line, out, rows[k + 1]['w']))
                    else:
                        q = '"' if r['r'].startswith('"') else ''
                        decl = 'string' if q else 'int'
                        out = q + run_src(program('string s = "%s";\n%s r = %s;\ncout << r;' % (r['w'], decl, line), body=True)) + q
                        if out != r['r']:
                            bad(idea, '%s gives %s, page shows %s' % (line, out, r['r']))
        return shown

    with cf.ThreadPoolExecutor(max_workers=(os.cpu_count() or 4) + 2) as ex:
        shown = sum(ex.map(facts, lessons.IDEAS))
        in_summary = sum(ex.map(facts, summary.SUMMARY))
    print('lesson facts checked by the compiler:', shown)
    wrong, rows, codes = check_summary()
    print('summary page: %d codes and lines, %d table rows, %d writing questions' % (in_summary, rows, codes))
    for m in wrong:
        print('FAIL     summary ' + m)
    lesson_fail.extend(wrong)
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        extra = check_hints(qs) + [m for r in ex.map(check_solve, SOLVES.items()) for m in r]
    for m in extra:
        print('FAIL     ' + m)
    print('hints: %d | worked examples: %d' % (len(HINTS), len(SOLVES)))
    lesson_fail.extend(extra)
    fails, manual = 0, 0
    with cf.ThreadPoolExecutor(max_workers=(os.cpu_count() or 4) + 2) as ex:
        results = list(ex.map(lambda q: (q, _safe(q)), qs))
    for q, res in results:
        if res is None:
            print('ok      ', q['id'])
        elif res.startswith('MANUAL'):
            manual += 1
            print('manual  ', q['id'], res[7:])
        else:
            fails += 1
            print('FAIL    ', q['id'], res)
    bunched = placement()
    for m in bunched:
        print('FAIL     placement:', m)
    print('\n%d questions, %d failed, %d manual | lesson examples failed: %d' % (len(qs), fails, manual, len(lesson_fail)))
    return 1 if fails or orphans or lesson_fail or bunched else 0


def _safe(q):
    try:
        return check_q(q)
    except Exception as e:  # noqa: BLE001
        return 'exception: %s' % e


if __name__ == '__main__':
    sys.exit(main())
