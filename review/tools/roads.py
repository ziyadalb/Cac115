"""Turn the programs in src/road_data.py into the road lab: which lines ran for each value.

Every code is run once per value under gdb (tools/trace.py), so the lines that light up are the lines that ran and
the output is what was printed. This file only adds what gdb does not say: the value of each test (tools/why.py),
which case a switch entered at, and which brackets and labels belong to the road. It stops the build when a test
disagrees with where the program went, or when a sentence names a test or an output that did not happen.
"""
import concurrent.futures as cf
import json, os, re

import laps
import why
from trace import trace

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LABEL = re.compile(r'\b(case [^:]+|default)\s*:')


def program(meta, code, value):
    return laps.HEAD + meta['given'].replace('@@', value) + '\n' + code + '\n}\n'


def run(name, text):
    folder = os.path.join(ROOT, 'build', 'roads')
    os.makedirs(folder, exist_ok=True)
    src, tj = os.path.join(folder, name + '.cpp'), os.path.join(ROOT, 'build', 'traces', name + '.json')
    if not os.path.exists(tj) or not os.path.exists(src) or open(src, encoding='utf-8').read() != text:
        open(src, 'w', encoding='utf-8').write(text)
        trace(src)
    data = json.load(open(tj, encoding='utf-8'))
    if not data['ok']:
        raise SystemExit('trace output differs from a plain run: ' + name)
    return data


def road(name, lines, data, first):
    """{line: [kind, words]}: t a test (and whether it held), v the value a switch looks for, i the label it entered at,
    f a label it fell past, x a line that ran, n a bracket or else on the road. A line that is not here was skipped."""
    ran = [(s['line'] - first, laps.seen(laps.env_of(s))) for s in data['steps']]
    ran = [(n, env) for n, env in ran if 1 <= n <= len(lines)]
    out, tests, entered = {}, [], None
    for k, (n, env) in enumerate(ran):
        nx = ran[k + 1][0] if k + 1 < len(ran) else len(lines) + 1
        kind, where = laps.parts(lines[n - 1])
        text = lines[n - 1]
        if kind == 'if':
            a, b = where['cond']
            true, said = why.test(text[a:b], env)
            lo, hi = laps.body(lines, n)
            if true != (lo <= nx <= hi):
                raise SystemExit('%s line %d: %s but the program went to %d' % (name, n, said, nx))
            shown = re.match(r'الشرط: `(.*?)`', said).group(1)
            out[n] = ['t', shown, int(true)]
            tests.append((shown, true))
        elif kind == 'switch':
            a, b = where['cond']
            v = why.show(why.ev(why.parse(text[a:b]), env)[0])
            hi = laps.body(lines, n)[1]
            labels = [(i, l) for i in range(n + 1, hi + 1) for l in LABEL.findall(lines[i - 1])]
            hit = next((x for x in labels if x[1] == 'case ' + v), None) or next((x for x in labels if x[1] == 'default'), None)
            inside = [m for m, _ in ran[k + 1:] if n < m <= hi]
            out[n] = ['v', '%s = %s' % (text[a:b], v)]
            if hit:
                entered = hit[1]
                start = next(i for i in range(hit[0], hi + 1) if LABEL.sub('', lines[i - 1]).strip())
                if not inside or inside[0] != start:
                    raise SystemExit('%s: %s should start at line %d, the program ran %s' % (name, hit[1], start, inside))
                out[hit[0]] = ['i']
                for i, _ in labels:
                    if hit[0] < i <= max(inside):
                        out[i] = ['f']
            elif inside:
                raise SystemExit('%s: nothing matches %s, yet line %d ran' % (name, v, inside[0]))
        else:
            out.setdefault(n, ['x'])
            if re.match(r'\s*break\b', text):
                out[n] = ['x', 'طلع']
    seen = {n for n, _ in ran}
    for n, text in enumerate(lines, 1):
        t = text.strip()
        if n in out:
            continue
        if t.startswith('else') and n + 1 in seen:
            out[n] = ['n']
        elif t == '}':
            depth, i = 1, n
            while depth:
                i -= 1
                depth += lines[i - 1].count('}') - lines[i - 1].count('{')
            if any(i < m < n for m in seen):
                out[n] = ['n']
    return out, tests, entered


def sentence(name, say, value, text, tests, entered):
    say = say.get(value) if isinstance(say, dict) else say
    if not say:
        return ''
    first = next((t for t, true in tests if true), None)
    if '{first}' in say and first is None or '{case}' in say and entered in (None, 'default'):
        raise SystemExit('%s: nothing to put in %r' % (name, say))
    say = say.replace('{out}', text).replace('{first}', first or '').replace('{case}', entered or '')
    for t in re.findall(r'`([^`]*)`', say):
        if re.search(r'\d (?:[<>]=?|==|!=) \d', t):
            word = re.search(re.escape('`%s`' % t) + r' (صح|خطأ)', say)
            if t not in dict(tests) or word and dict(tests)[t] != (word.group(1) == 'صح'):
                raise SystemExit('%s: %r is not what happened: %s' % (name, say, tests))
    for p in re.findall(r'طبع ([A-Z]+)', say):
        if p not in text:
            raise SystemExit('%s: %r, but it printed %r' % (name, say, text))
    return say


def build(rid, meta):
    first = laps.HEAD.count('\n') + meta['given'].count('\n') + 1
    jobs = [(c, v) for c in range(len(meta['codes'])) for v in range(len(meta['values']))]

    def one(job):
        c, v = job
        code, value = meta['codes'][c], meta['values'][v]
        name = '%s_%d_%d' % (rid, c + 1, v + 1)
        data = run(name, program(meta, code['code'], value))
        ln, tests, entered = road(name, code['code'].split('\n'), data, first)
        text = data['final_out']
        return {'out': text, 'ln': ln, 'say': sentence(name, code.get('say'), value, text.strip(), tests, entered)}
    with cf.ThreadPoolExecutor(6) as ex:
        runs = dict(zip(jobs, ex.map(one, jobs)))
    return {'kind': 'road', 'title': meta['title'], 'src': meta['src'], 'name': meta['name'], 'also': meta.get('also', ''),
            'values': meta['values'],
            'codes': [{'t': c['t'], 'code': c['code'].split('\n'), 'runs': [runs[i, v] for v in range(len(meta['values']))]}
                      for i, c in enumerate(meta['codes'])]}
