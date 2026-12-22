"""Why a line did what it did: the expression with its values in it, and what it comes to.

laps.py and build.py hand over a line of C++ and the values gdb saw before the line ran.
What is worked out here is compared with what gdb saw after the line, so a wrong
explanation stops the build. Anything this file cannot read raises Unknown, and the lab
then says only what happened.

An environment is {name: (type, text as gdb shows it) or ('array', [texts])}, and
{'()': {function: (type, text)}} for calls that have already returned.
"""
import re

TOKEN = re.compile(r'''\s*(?:(?P<str>"(?:[^"\\]|\\.)*")|(?P<char>'(?:[^'\\]|\\.)')|(?P<num>\d+\.\d*|\d+)|(?P<name>[A-Za-z_]\w*)'''
                   r'''|(?P<op>\+\+|--|[-+*/%]=|<=|>=|==|!=|&&|\|\||<<|>>|[-+*/%<>!().,\[\]=]))''')
TYPE = re.compile(r'\s*(?:const\s+)?(?:int|float|double|char|bool|string)\b(?!\s*\()')
ORDER = [('||',), ('&&',), ('==', '!='), ('<', '<=', '>', '>='), ('+', '-'), ('*', '/', '%')]
TESTS = {'islower': ('صغير', str.islower), 'isupper': ('كبير', str.isupper), 'isdigit': ('رقم', str.isdigit), 'isalpha': ('حرف', str.isalpha)}


class Unknown(Exception):
    """Something that has no value yet, or that this file does not read."""


# ── reading ──
def tokens(text):
    out, i = [], 0
    while text[i:].strip():
        m = TOKEN.match(text, i)
        if not m:
            raise Unknown(text)
        out.append((m.lastgroup, m.group(m.lastgroup)))
        i = m.end()
    return out


class Parser:
    def __init__(self, text):
        self.t, self.i = tokens(text), 0

    def peek(self):
        return self.t[self.i][1] if self.i < len(self.t) else None

    def take(self, want=None):
        if self.i >= len(self.t) or (want and self.t[self.i][1] != want):
            raise Unknown('expected %s' % want)
        self.i += 1
        return self.t[self.i - 1]

    def binary(self, level=0):
        if level == len(ORDER):
            return self.unary()
        left = self.binary(level + 1)
        while self.peek() in ORDER[level]:
            op = self.take()[1]
            left = ('bin', op, left, self.binary(level + 1))
        return left

    def unary(self):
        p = self.peek()
        if p in ('!', '-', '++', '--'):
            self.take()
            return ('un' if p in '!-' else 'pre', p, self.unary())
        return self.postfix()

    def args(self):
        out = []
        self.take('(')
        while self.peek() != ')':
            out.append(self.binary())
            if self.peek() == ',':
                self.take()
        self.take(')')
        return out

    def postfix(self):
        kind, s = self.take()
        if kind in ('num', 'str', 'char') or s in ('true', 'false'):
            node = ('lit', kind, s)
        elif s == '(':
            node = ('par', self.binary())
            self.take(')')
        elif kind == 'name':
            node = ('call', s, self.args()) if self.peek() == '(' else ('name', s)
        else:
            raise Unknown(s)
        while True:
            p = self.peek()
            if p == '[':
                self.take()
                node = ('index', node, self.binary())
                self.take(']')
            elif p == '.':
                self.take()
                f = self.take()[1]
                node = ('method', node, f, self.args()) if self.peek() == '(' else ('field', node, f)
            elif p in ('++', '--'):
                self.take()
                node = ('post', p, node)
            else:
                return node


def parse(text):
    p = Parser(text)
    n = p.binary()
    if p.peek() is not None:
        raise Unknown(text)
    return n


def bare(n):
    while n[0] == 'par':
        n = n[1]
    return n


def src(n):
    k = n[0]
    if k == 'lit':
        return n[2]
    if k == 'name':
        return n[1]
    if k == 'par':
        return '(%s)' % src(n[1])
    if k in ('un', 'pre'):
        return n[1] + src(n[2])
    if k == 'post':
        return src(n[2]) + n[1]
    if k == 'bin':
        return '%s %s %s' % (src(n[2]), n[1], src(n[3]))
    if k == 'index':
        return '%s[%s]' % (src(n[1]), src(n[2]))
    if k == 'call':
        return '%s(%s)' % (n[1], ', '.join(map(src, n[2])))
    if k == 'field':
        return '%s.%s' % (src(n[1]), n[2])
    return '%s.%s(%s)' % (src(n[1]), n[2], ', '.join(map(src, n[3])))


def split(text, sep):
    """Cut at sep, but not inside quotes or brackets."""
    out, d, quote, cur = [], 0, '', ''
    for i, c in enumerate(text):
        if quote:
            quote = '' if c == quote and text[i - 1] != '\\' else quote
        elif c in '"\'':
            quote = c
        elif c in '([{':
            d += 1
        elif c in ')]}':
            d -= 1
        if text.startswith(sep, i) and not quote and d == 0:
            out.append(cur)
            cur = ''
        elif not (cur == '' and len(sep) == 2 and i and text.startswith(sep, i - 1)):
            cur += c
    return out + [cur]


# ── values ──
def given(kind, raw):
    """The value gdb shows, with its type."""
    if raw is None:
        raise Unknown('no value yet')
    if kind in ('float', 'double'):
        return 'float', float(raw)
    if kind == 'bool':
        return 'bool', raw == 'true'
    if kind in ('char', 'string'):
        return kind, raw
    return 'int', int(raw)


def cellv(raw):
    if raw is None:
        raise Unknown('no value yet')
    return given('int' if re.fullmatch(r'-?\d+', raw) else 'float' if re.fullmatch(r'-?[\d.]+(e[-+]\d+)?', raw) else 'char', raw)


def show(v):
    t, x = v
    return '"%s"' % x if t == 'string' else "'%s'" % x if t == 'char' else ('true' if x else 'false') if t == 'bool' else '%g' % x if t == 'float' else str(x)


def quoted(t):
    """Text and characters go in code marks inside an Arabic sentence, so their quotes stay put."""
    return '`%s`' % t if t[:1] in ('"', "'") else t


def raw(v):
    return v[1] if v[0] in ('char', 'string') else show(v)


def num(v):
    if v[0] == 'string':
        raise Unknown('a string is not a number')
    return ord(v[1]) if v[0] == 'char' else int(v[1]) if v[0] == 'bool' else v[1]


def true(v):
    return bool(num(v)) if v[0] != 'bool' else v[1]


def same(v, kind, text):
    """Does the worked-out value agree with the one gdb shows?"""
    if text is None:
        return False
    if kind == 'array':
        kind = cellv(text)[0]
    g = given(kind, text)
    if kind in ('char', 'string'):
        return g[1] == (chr(num(v)) if kind == 'char' else v[1])
    if kind in ('float', 'double'):
        return abs(g[1] - num(v)) <= 1e-5 * max(1, abs(g[1]))
    return num(g) == int(num(v))


def apply(op, a, b):
    if op == '+' and 'string' in (a[0], b[0]):
        return 'string', a[1] + b[1]
    if op in ('==', '!=', '<', '<=', '>', '>='):
        x, y = (a[1], b[1]) if a[0] == b[0] == 'string' else (num(a), num(b))
        return 'bool', {'==': x == y, '!=': x != y, '<': x < y, '<=': x <= y, '>': x > y, '>=': x >= y}[op]
    x, y = num(a), num(b)
    if op in '/%' and y == 0:
        raise Unknown('division by zero')
    if 'float' in (a[0], b[0]):
        return 'float', {'+': x + y, '-': x - y, '*': x * y, '/': x / y if y else 0}[op]
    q = abs(x) // abs(y) * (1 if (x < 0) == (y < 0) else -1) if op in '/%' else 0
    return 'int', {'+': x + y, '-': x - y, '*': x * y, '/': q, '%': x - q * y}[op]


def cell(n, env):
    """The value in a[i] or s[i], and the name of that one cell: a[2]."""
    base = n[1]
    if base[0] != 'name' or base[1] not in env:
        raise Unknown(src(n))
    k, items = env[base[1]]
    i = num(ev(n[2], env)[0])
    if items is None or not 0 <= i < len(items):
        raise Unknown(src(n))
    return (('char', items[i]) if k == 'string' else cellv(items[i])), '%s[%d]' % (base[1], i)


def place(n, env):
    """The name of what is being changed or read, with the index worked out."""
    if n[0] == 'index':
        return '%s[%d]' % (src(n[1]), num(ev(n[2], env)[0]))
    if n[0] == 'method' and n[2] == 'at':
        return '%s[%d]' % (src(n[1]), num(ev(n[3][0], env)[0]))
    return src(n)


def ev(n, env):
    """((type, value), the expression with the values in it)."""
    k = n[0]
    if k == 'lit':
        if n[1] in ('str', 'char'):
            return ('string' if n[1] == 'str' else 'char', n[2][1:-1]), n[2]
        return given('bool' if n[1] == 'name' else 'float' if '.' in n[2] else 'int', n[2]), n[2]
    if k == 'par':
        v, t = ev(n[1], env)
        return v, t if bare(n[1])[0] not in ('bin', 'un') else '(%s)' % t
    if k == 'name':
        if n[1] not in env or env[n[1]][0] == 'array':
            raise Unknown(n[1])
        v = given(*env[n[1]])
        return v, show(v)
    if k == 'index':
        v = cell(n, env)[0]
        return v, show(v)
    if k == 'method':
        (t, s), _ = ev(n[1], env)
        if t != 'string':
            raise Unknown(src(n))
        if n[2] in ('length', 'size'):
            return ('int', len(s)), str(len(s))
        if n[2] == 'at':
            v = cell(('index', n[1], n[3][0]), env)[0]
            return v, show(v)
        raise Unknown(src(n))
    if k == 'call':
        done = env.get('()', {})
        if n[1] in done:
            v = given(*done[n[1]])
            return v, show(v)
        if n[1] in TESTS:
            v, t = ev(n[2][0], env)
            return ('bool', TESTS[n[1]][1](chr(num(v)))), '%s(%s)' % (n[1], t)
        raise Unknown(n[1])
    if k == 'un':
        v, t = ev(n[2], env)
        return (('bool', not true(v)) if n[1] == '!' else (v[0] if v[0] == 'float' else 'int', -num(v))), n[1] + t
    if k == 'bin':
        op = n[1]
        a, ta = ev(n[2], env)
        if op in ('&&', '||') and true(a) == (op == '||'):        # the right side does not run
            try:
                tb = ev(n[3], env)[1]
            except Unknown:
                tb = src(n[3])
            return ('bool', op == '||'), '%s %s %s' % (ta, op, tb)
        b, tb = ev(n[3], env)
        if op in ('&&', '||'):
            return ('bool', true(b)), '%s %s %s' % (ta, op, tb)
        if tb.startswith('-') and op in '+-*/%':
            tb = '(%s)' % tb
        return apply(op, a, b), '%s %s %s' % (ta, op, tb)
    raise Unknown(src(n))


# ── tests ──
def decider(n, env):
    """The one part of an && or || that settled it."""
    n = bare(n)
    if n[0] != 'bin' or n[1] not in ('&&', '||'):
        return None
    want = n[1] == '||'
    if true(ev(n, env)[0]) != want:
        return None                                               # every part had to agree
    parts = [n]
    while parts[0][0] == 'bin' and parts[0][1] == n[1]:
        parts[:1] = [bare(parts[0][2]), bare(parts[0][3])]
    return next(ev(p, env)[1] for p in parts if true(ev(p, env)[0]) == want)


def test(text, env):
    """(is it true, how to say it): الشرط: `5 < 8` صح"""
    n = bare(parse(text))
    v = true(ev(n, env)[0])
    if n[0] == 'call' and n[1] in TESTS and n[2][0][0] in ('index', 'method', 'name'):
        c = ev(n[2][0], env)[1]
        return v, '`%s` هي `%s`. %s؟ %s' % (place(n[2][0], env), c, TESTS[n[1]][0], 'إيه' if v else 'لا')
    d = decider(n, env)
    word = 'صح' if v else 'خطأ'
    said = 'الشرط: `%s` ' % ev(n, env)[1]
    if n[0] == 'bin' and n[1] not in ('&&', '||') and 'bin' in (bare(n[2])[0], bare(n[3])[0]):
        said += 'يعني `%s %s %s` ' % (show(ev(n[2], env)[0]), n[1], show(ev(n[3], env)[0]))
    return v, said + word + (' لأن `%s` %s' % (d, word) if d else '')


# ── assignments ──
def assignments(text):
    """[(target, operator, right side)] of a line; the right side is None for x++ and x--."""
    out = []
    for part in split(re.sub(r'^\s*((case [^:]+|default)\s*:\s*)+', '', re.sub(r'//.*', '', text)), ';'):
        m = TYPE.match(part)
        for one in split(part[m.end():], ',') if m else [part]:
            try:
                p = Parser(one)
                if p.peek() is None:
                    continue
                target = p.unary()
                if target[0] in ('pre', 'post') and p.peek() is None:
                    out.append((target[2], target[1], None))
                elif p.peek() in ('=', '+=', '-=', '*=', '/=', '%='):
                    op = p.take()[1]
                    rhs = p.binary()
                    if p.peek() is None:
                        out.append((target, op, rhs))
            except Unknown:
                continue
    return out


def work(text, env):
    """What each assignment on the line does, in order. The next one sees the result of the one before."""
    env, out = dict(env), []
    for target, op, rhs in assignments(text):
        try:
            name = place(target, env)
            inner = [n for n in ([target[2]] if target[0] == 'index' else []) if n[0] == 'index']
            w = {'name': name, 'via': [(place(n, env), show(ev(n, env)[0])) for n in inner]}
            if rhs is None:
                old = ev(target, env)[0]
                n = num(old) + (1 if op == '++' else -1)
                w.update(how=op, text='', val=('char', chr(n)) if old[0] == 'char' else (old[0], n))
            else:
                v, t = ev(rhs, env)
                r = bare(rhs)
                how = {'lit': 'set', 'un': 'set', 'call': 'set', 'name': 'copy', 'index': 'copy'}.get(r[0], 'calc')
                if r[0] == 'method':
                    how = 'copy' if r[2] == 'at' else 'set'
                if op != '=':
                    old, to = ev(target, env)
                    how, t = 'calc', '%s %s %s' % (to, op[0], '(%s)' % t if r[0] == 'bin' or t.startswith('-') else t)
                    v = apply(op[0], old, v)
                if op == '=' and r[0] == 'bin' and r[1] in '+-' and v[0] != 'string' and re.search('[/%]', t):
                    a, b = show(ev(r[2], env)[0]), show(ev(r[3], env)[0])
                    t += ' = %s %s %s' % (a, r[1], '(%s)' % b if b.startswith('-') else b)
                if how == 'calc' and op == '=' and '.length()' in src(r):
                    t = '%s = %s' % (src(r), t)                    # say where the number came from
                w.update(how=how, text=place(r, env) if how == 'copy' else t, val=v)
        except Unknown:
            continue
        out.append(w)
        if target[0] == 'name':
            k = env[name][0] if name in env else w['val'][0]
            env[name] = (k, str(int(num(w['val']))) if k == 'int' else chr(num(w['val'])) if k == 'char' else raw(w['val']))
        elif target[0] == 'index' and target[1][1] in env and env[target[1][1]][0] == 'array':
            items = list(env[target[1][1]][1])
            items[num(ev(target[2], env)[0])] = raw(w['val'])
            env[target[1][1]] = ('array', items)
    return out


def tell(w, now, where=''):
    """One assignment in words. now is the value gdb shows; where says whose variable it is."""
    n, how = w['name'], w['how']
    where = where and ' ' + where
    if how == 'calc':
        return '`%s = %s = %s`%s' % (n, w['text'], now, where and ' (%s)' % where.strip())
    if how == 'copy':
        return '`%s`%s أخذت قيمة `%s`: %s' % (n, where, w['text'], now)
    if how in ('++', '--'):
        return '`%s`%s %s 1 وصارت %s' % (n, where, 'زادت' if how == '++' else 'نقصت', now)
    return '`%s`%s صارت %s' % (n, where, now)


def returned(text, env):
    """(value, the working or None, the name it was read from or None) of `return ...;`"""
    n = bare(parse(re.match(r'\s*return\b(.*?);', text).group(1)))
    v, t = ev(n, env)
    return v, t if n[0] == 'bin' else None, place(n, env) if n[0] in ('name', 'index') else None


# ── printing ──
def printed(text, env):
    """What one computed or indexed piece of a cout line is, when the line has exactly one: (kind, name or text, value)."""
    m = re.match(r'\s*cout\s*<<', text)
    if not m:
        return None
    found = []
    for piece in split(text[m.end():].rstrip().rstrip(';'), '<<'):
        try:
            n = bare(parse(piece))
            if n[0] in ('pre', 'post'):
                v = num(ev(n[2], env)[0]) + (1 if n[1] == '++' else -1)
                k = ev(n[2], env)[0][0]
                found.append((n[0], src(n[2]), show(('char', chr(v)) if k == 'char' else (k, v))))
            elif n[0] == 'index' or (n[0] == 'method' and n[2] == 'at'):
                found.append(('cell', place(n, env), show(ev(n, env)[0])))
            elif n[0] == 'bin':
                v, t = ev(n, env)
                found.append(('calc', t, show(v)))
        except Unknown:
            found.append(None)
    return found[0] if len(found) == 1 else None


# ── what both kinds of lab share ──
def lines_of(lid, lines, notes):
    """{line number: note} for notes that are written against the line's own text (the first line that has it)."""
    out = {}
    for text, note in (notes or {}).items():
        at = [i for i, l in enumerate(lines, 1) if l.strip() == text]
        if not at or at[0] in out:
            raise SystemExit('%s: no line of its own for the note on %r' % (lid, text))
        out[at[0]] = note
    return out


def jump(label, at, n):
    """A long lab gets a button that skips to the next of these steps."""
    return {'jump': {'t': label, 'at': at}} if n > 12 and len(at) > 2 else {}
