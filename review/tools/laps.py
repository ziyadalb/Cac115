"""Turn a loop-lab program into display steps.

The run itself comes from gdb (tools/trace.py): which line ran, what every variable
held after it, what was printed. This file only splits a loop's line into its parts
(start, test, update), says in Arabic what happened, and fills the trace table.
Every test is also worked out here from the values, and the build stops if that
disagrees with where the program really went.
"""
import json, os, re

from trace import trace

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HEAD = '#include <iostream>\nusing namespace std;\nint main() {\n'
SHIFT = HEAD.count('\n')

NAME = r'[A-Za-z_]\w*'
WORDS = {'true', 'false', 'int', 'float', 'double', 'char', 'bool', 'if', 'else', 'while', 'for'}


def run(lid, meta):
    folder = os.path.join(ROOT, 'build', 'laps')
    os.makedirs(folder, exist_ok=True)
    src = os.path.join(folder, lid + '.cpp')
    inp = meta.get('stdin') or ''
    text = HEAD + meta['code'] + '\n}\n// input: ' + inp + '\n'
    tj = os.path.join(ROOT, 'build', 'traces', lid + '.json')
    if not os.path.exists(tj) or not os.path.exists(src) or open(src, encoding='utf-8').read() != text:
        open(src, 'w', encoding='utf-8').write(text)
        trace(src, stdin=inp)
    data = json.load(open(tj, encoding='utf-8'))
    if not data['ok']:
        raise SystemExit('trace output differs from a plain run: ' + lid)
    return data


def close(text, i):
    """Index of the bracket that closes the one at i."""
    d = 0
    for j in range(i, len(text)):
        d += (text[j] == '(') - (text[j] == ')')
        if d == 0:
            return j
    raise SystemExit('unbalanced: ' + text)


def parts(line):
    """{'init': (a, b), 'cond': (a, b), 'upd': (a, b)} character ranges, and the kind of line."""
    m = re.match(r'\s*(?:\}\s*)?(?:else\s+)?(for|while|if|switch)\s*\(', line)
    if not m:
        return None, {}
    kind, a = m.group(1), m.end()
    b = close(line, a - 1)
    if kind == 'for':
        s1 = line.index(';', a)
        s2 = line.index(';', s1 + 1)
        r = {'init': (a, s1), 'cond': (s1 + 1, s2), 'upd': (s2 + 1, b)}
    else:
        r = {'cond': (a, b)}
    if kind == 'while' and line.strip().startswith('}'):
        kind = 'dowhile'
    out = {}
    for k, (x, y) in r.items():
        while x < y and line[x] == ' ':
            x += 1
        out[k] = (x, y)
    return kind, out


def body(lines, i):
    """Lines (1-based, inclusive) of the statement a loop, if or switch on line i holds."""
    if lines[i - 1].rstrip().endswith('{'):
        d = 0
        for n in range(i, len(lines) + 1):
            t = lines[n - 1]
            if n > i:
                t2 = t
            else:
                t2 = t[t.rindex('{'):]
            d += t2.count('{') - t2.count('}')
            if d <= 0:
                return i + 1, n
    # one statement: it may itself be a loop or an if with its own body
    j = i + 1
    k, _ = parts(lines[j - 1])
    if k in ('for', 'while', 'if', 'switch'):
        end = body(lines, j)[1]
        if k == 'if' and end < len(lines) and lines[end].strip().startswith('else'):
            end = body(lines, end + 1)[1]
        return j, end
    return j, j


def env_of(step):
    e = {}
    for v in step['frames'][0]['vars']:
        if v['k'] == 'array':
            e[v['name']] = list(v['items'])
        else:
            e[v['name']] = (v['k'], v.get('v'))
    return e


def shown(v):
    if isinstance(v, tuple):
        k, x = v
        return '؟' if x is None else "'%s'" % x if k == 'char' else x
    return v


def filled(expr, env):
    """The expression with every variable replaced by its value now."""
    def cell(m):
        arr, idx = env.get(m.group(1)), m.group(2)
        n = idx if idx.isdigit() else shown(env[idx]) if idx in env else None
        if n is None:
            i2 = re.sub(NAME, lambda x: shown(env[x.group(0)]), idx)
            n = str(eval(i2, {'__builtins__': {}}))  # noqa: S307 (our own index expressions)
        return arr[int(n)] if isinstance(arr, list) and 0 <= int(n) < len(arr) else m.group(0)
    s = re.sub(r'(%s)\[([^\[\]]+)\]' % NAME, cell, expr)
    return re.sub(r"'.'|%s" % NAME, lambda m: m.group(0) if m.group(0) in WORDS or m.group(0) not in env else shown(env[m.group(0)]), s)


def truth(text):
    """The value of a filled-in test, or None when it is not plain arithmetic."""
    s = text.replace('&&', ' and ').replace('||', ' or ').replace('true', 'True').replace('false', 'False')
    s = re.sub(r'!(?!=)', ' not ', s)
    s = re.sub(r'(?<!/)/(?!/)', '//', s)
    if '؟' in s or re.search(r"[A-Za-z_]", re.sub(r"\b(and|or|not|True|False)\b|'.'", '', s)):
        return None
    return bool(eval(s, {'__builtins__': {}}))  # noqa: S307


def after(expr, env):
    """(name, new value) of an update such as i++ or i = i + 2."""
    e = expr.strip()
    m = re.match(r'^(%s)\s*(\+\+|--)$' % NAME, e)
    if m:
        return m.group(1), str(int(shown(env[m.group(1)])) + (1 if m.group(2) == '++' else -1))
    m = re.match(r'^(?:int\s+)?(%s)\s*=\s*(.+)$' % NAME, e)
    return m.group(1), str(int(eval(filled(m.group(2), env), {'__builtins__': {}})))  # noqa: S307


def label(lines, n):
    """The case or default that line n belongs to."""
    for i in range(n, 0, -1):
        m = re.findall(r"\b(case [^:]+|default):", lines[i - 1])
        if m:
            return m
    return []


def build(lid, meta):
    data = run(lid, meta)
    lines = meta['code'].split('\n')
    raw = data['steps']
    for s in raw:
        s['line'] -= SHIFT
    while raw[0]['line'] < 1:                     # a stop on main's own line, before any code
        raw.pop(0)
    kinds = {i + 1: parts(l) for i, l in enumerate(lines)}
    spans = {i: body(lines, i) for i, (k, _) in kinds.items() if k in ('for', 'while', 'switch', 'if')}
    dos = {}
    for i, l in enumerate(lines, 1):
        if re.match(r'\s*do\b', l):
            dos[next(n for n, (k, _) in kinds.items() if k == 'dowhile' and n > i)] = i
    for w, d in dos.items():
        spans[w] = (d + 1, w)
    fast, until, cols = meta.get('fast'), meta.get('until'), meta['cols']
    arrs = meta.get('arr') or {}
    known, steps, active = {}, [], set()

    def around(n):
        """The nearest loop or switch that holds line n."""
        c = [(b - a, i) for i, (a, b) in spans.items() if a <= n <= b and kinds[i][0] != 'if']
        return min(c)[1]

    def leaves(n):
        """Which loop a failed test on line n ends."""
        if not any(a <= n <= b and kinds[i][0] in ('for', 'while', 'dowhile') for i, (a, b) in spans.items() if i != n):
            return 'خطأ، فيطلع من اللوب.'
        return 'خطأ، فيطلع من اللوب الداخلي.'

    def write(env, cond=None, out=None, force=()):
        w = []
        for c, col in enumerate(cols):
            if col == 'out':
                if out:
                    w.append([c, out])
            elif col[0] == '?':
                if cond and int(col[1:]) == cond[0]:
                    w.append([c, 1 if cond[1] else 0])
            elif col in env and env[col][1] is not None:
                if known.get(col) != env[col][1] or col in force:
                    w.append([c, shown(env[col])])
                known[col] = env[col][1]
        return w

    def add(x, ranges, env, said, w, out, nx):
        a = [[n, [('؟' if v is None else v) for v in env[n]],
              {p: int(env[p][1]) for p in ps if env.get(p) and env[p][1] is not None and 0 <= int(env[p][1]) < len(env[n])}]
             for n, ps in arrs.items() if n in env]
        steps.append({'x': x, 'r': ranges, 'nx': nx, 'say': said, 'w': w, 'a': a, 'out': out})

    env = env_of(raw[0])
    add(0, [], env, 'نبدأ من أول سطر.', [], '', raw[0]['line'])
    for k in range(1, len(raw)):
        prev, cur = raw[k - 1], raw[k]
        x, nx, text = prev['line'], cur['line'], lines[prev['line'] - 1]
        if until and x >= until:
            break
        old, env = env_of(prev), env_of(cur)
        kind, rg = kinds[x]
        new = cur['out'][len(prev['out']):]
        inside = x in spans and spans[x][0] <= nx <= spans[x][1] and (kind != 'dowhile' or nx < x)
        if kind == 'for':
            part = 'upd' if x in active else 'init'
            a, b = rg[part]
            expr = text[a:b]
            var, val = after(expr, old)
            if var in env and env[var][1] is not None and env[var][1] != val:
                raise SystemExit('%s line %d: %s should be %s, gdb says %s' % (lid, x, var, val, env[var][1]))
            mid = dict(old)
            mid[var] = ('int', val)
            env.setdefault(var, mid[var])
            cond = text[rg['cond'][0]:rg['cond'][1]]
            f = filled(cond, mid)
            if truth(f) is not None and truth(f) != inside:
                raise SystemExit('%s line %d: %s is %s but the program went to %d' % (lid, x, f, truth(f), nx))
            s1 = ('البداية: `%s = %s`. تنفذ مرة وحدة بس.' % (var, val)) if part == 'init' else 'التحديث: `%s`، فصارت %s = %s.' % (expr, var, val)
            s2 = 'الشرط: `%s` %s' % (f, 'صح، فيدخل.' if inside else leaves(x))
            if fast:
                w = write(mid, force=(var,)) + write({}, cond=(x, inside))
                add(x, [list(rg[part]), list(rg['cond'])], mid, s1.replace(' تنفذ مرة وحدة بس.', '') + ' ' + s2, w, prev['out'], nx)
            else:
                add(x, [list(rg[part])], mid, s1, write(mid, force=(var,)), prev['out'], x)
                add(x, [list(rg['cond'])], mid, s2, write({}, cond=(x, inside)), prev['out'], nx)
            (active.add if inside else active.discard)(x)
        elif kind in ('while', 'dowhile', 'if'):
            f = filled(text[rg['cond'][0]:rg['cond'][1]], old)
            if truth(f) is not None and truth(f) != inside:
                raise SystemExit('%s line %d: %s is %s but the program went to %d' % (lid, x, f, truth(f), nx))
            if kind == 'if':
                end = spans[x][1]
                other = end < len(lines) and lines[end].strip().startswith('else')
                s = 'صح، فينفذ اللي تحته.' if inside else 'خطأ، فيروح للـelse.' if other else 'خطأ، فينطّ اللي تحته.'
            elif kind == 'while':
                s = 'صح، فيدخل.' if inside else leaves(x)
            else:
                s = 'صح، فيرجع يعيد من `do`.' if inside else 'خطأ، فيطلع من اللوب.'
            add(x, [list(rg['cond'])], env, 'الشرط: `%s` %s' % (f, s), write(env, cond=(x, inside)), cur['out'], nx)
        elif kind == 'switch':
            v = filled(text[rg['cond'][0]:rg['cond'][1]], old)
            got = label(lines, nx)
            hit = next((g for g in got if g == 'case ' + v), 'default' if 'default' in got else None)
            s = 'لقى `%s`.' % hit if hit and hit != 'default' else 'ما فيه `case %s`، فيروح لـ`default`.' % v if hit else 'ما طابق شي.'
            add(x, [list(rg['cond'])], env, '`switch (%s)`: %s' % (v, s), write(env), cur['out'], nx)
        else:
            t = re.sub(r"^\s*((case [^:]+|default):\s*)+", '', text).strip()
            force = re.findall(r'^(%s)\s*(?:=|\+=|-=|\*=|/=|\+\+|--)' % NAME, t)
            say = []
            if t.startswith('break') or t.startswith('continue'):
                home = around(x)
                if t.startswith('continue'):
                    while kinds[home][0] == 'switch':
                        home = min((b - a, i) for i, (a, b) in spans.items() if a <= home <= b and kinds[i][0] not in ('if', 'switch'))[1]
                    say.append('`continue`: يترك باقي هاللفة، ويروح %s.' % ('للتحديث' if kinds[home][0] == 'for' else 'للشرط'))
                elif kinds[home][0] == 'switch':
                    say.append('`break`: يطلع من `switch` بس. اللوب مستمر.')
                else:
                    active.discard(home)
                    say.append('`break`: يطلع من اللوب كله.' if not any(a <= home <= b and kinds[i][0] in ('for', 'while') for i, (a, b) in spans.items() if i != home) else '`break`: يطلع من اللوب الداخلي بس. الخارجي مستمر.')
            else:
                ch = []
                for n, v in env.items():
                    o = old.get(n)
                    if isinstance(v, list):
                        if isinstance(o, list) and any(o_ is not None for o_ in o):
                            ch += ['`%s[%d]` صارت %s' % (n, i, b) for i, (a, b) in enumerate(zip(o, v)) if a != b]
                        elif any(b is not None for b in v):
                            ch += ['`%s[%d]` صارت %s' % (n, i, b) for i, b in enumerate(v) if b is not None] if isinstance(o, list) and '{' not in t else ['انحجزت `%s` بقيمها' % n]
                    elif v[1] is not None and (o is None or o[1] != v[1]):
                        ch.append('`%s` %s %s' % (n, '=' if re.match(r'(int|float|double|char|bool)\b', t) else 'صارت', shown(v)))
                    elif n in force:
                        ch.append('`%s` باقية %s' % (n, shown(v)))
                if t.startswith('cin') and ch:
                    say.append('قرا من المستخدم: ' + '، '.join(ch) + '.')
                elif ch:
                    say.append('، '.join(ch) + '.')
                if new == '\n':
                    say.append('ينزل سطر جديد.')
                elif new:
                    say.append('ينطبع `%s`' % new.strip().replace('\n', '⏎'))
            if not say and '=' in t:
                say.append('نفس القيمة، فما يتغيّر شي.')
            if not say:                           # a declaration without a value
                continue
            add(x, [], env, ' '.join(say), write(env, out=new.replace('\n', '⏎').strip() or None, force=force), cur['out'], nx)
    last = steps[-1]
    last['say'] += ' **خلص.**'
    last['nx'] = 0
    if not until and last['out'] != data['plain_out']:
        raise SystemExit('%s: the lab ends with %r, the program prints %r' % (lid, last['out'], data['plain_out']))
    head = [c if c[0] != '?' else lines[int(c[1:]) - 1][slice(*kinds[int(c[1:])][1]['cond'])] for c in cols]
    return {'kind': 'laps', 'title': meta['title'], 'src': meta['src'], 'code': lines, 'steps': steps,
            'cols': [[h, 'o' if c == 'out' else 'c' if c[0] == '?' else 'v'] for h, c in zip(head, cols)], 'in': meta.get('stdin') or ''}
