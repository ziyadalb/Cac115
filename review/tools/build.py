"""Build review/index.html: one self-contained page.

python3 tools/build.py
Re-traces any lab whose source is newer than its trace, turns each gdb stop
into a display step with an Arabic note, and embeds everything as JSON.
"""
import hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'src'))
sys.path.insert(0, HERE)

import qlib  # noqa: E402
import q_strings, q_cond, q_loops, q_arrays, q_functions, q_mixed, q_oop  # noqa: E402,F401
import lessons  # noqa: E402
import summary  # noqa: E402
from laps_data import LAPS  # noqa: E402
from road_data import ROADS  # noqa: E402
from hints import HINTS  # noqa: E402
from solves import SOLVES  # noqa: E402
import laps  # noqa: E402
import roads  # noqa: E402
import why  # noqa: E402
from trace import trace  # noqa: E402

TABLE_TAGS = {'c2_q1': 'cond_body', 'cb3': 'cond_elseif', 'c5_h9': 'fallthrough', 'r1_q2': 'lp_acc', 'lb7': 'mod', 'a2_q2': 'ar_update', 'a4_q1': 'ar_minmax', 'a5_q2': 'ar_swap', 'o2_q1': 'oop_private', 'f9_q1': 'scope', 'f10_q1': 'global_hidden', 'f10_q1v': 'global_hidden', 'fb17': 'global_hidden', 'm14': 'same_name', 'sb12': 'replace_ins'}


def fmtv(v):
    if v is None:
        return '؟'
    k = v.get('k')
    if k == 'obj':
        return '{' + '، '.join('%s = %s' % (f['name'], fmtv(f)) for f in v['fields']) + '}'
    if k == 'objarr':
        return '[' + '، '.join(fmtv(x) for x in v['items']) + ']'
    if k == 'array':
        return '{' + ', '.join('؟' if x is None else x for x in v['items']) + '}'
    if k == 'ref':
        return 'عنوان ' + (v.get('to') or '').split('.')[-1]
    if v.get('v') is None:
        return '؟'
    if k == 'string':
        return '"' + v['v'] + '"'
    if k == 'char':
        return "'" + v['v'] + "'"
    return v['v']


def worded(v):
    """A value inside an Arabic sentence: text and characters go in code marks, so their quotes stay put."""
    return '`%s`' % fmtv(v) if v and v.get('k') in ('string', 'char') and v.get('v') is not None else fmtv(v)


def block_range(lines, i):
    """Body lines (1-based, inclusive) of the for/while/if that starts on line i."""
    text = lines[i - 1]
    j = i
    if text.rstrip().endswith('{'):
        start = i
    elif i < len(lines) and lines[i].strip() == '{':
        start = i + 1
    else:
        return (i + 1, i + 1)
    depth = 0
    for n in range(start, len(lines) + 1):
        depth += lines[n - 1].count('{') - lines[n - 1].count('}')
        if depth == 0:
            return (i + 1, n)
    return (i + 1, len(lines))


def frame_info(f):
    """(kind, short name, object it works on, class) for a frame."""
    parts = f['fn'].split('::')
    this = next((v for v in f['vars'] if v['name'] == 'this'), None)
    on = (this.get('to') or '').split('.', 1)[-1] if this else None
    if len(parts) >= 2:
        return ('ctor' if parts[-1] == parts[-2] else 'member'), parts[-1], on, parts[-2]
    return ('main' if f['fn'] == 'main' else 'fn'), f['fn'], None, None


def sig(cls, f):
    ps = [v for v in f['vars'] if v['param'] and v['name'] != 'this']
    return '%s(%s)' % (cls, ', '.join('%s %s' % (v.get('ty', ''), v['name']) for v in ps))


def find(step, to):
    """The array or object that a reference such as main.empArray[1] points at."""
    fn, name = to.split('.', 1)
    m = re.match(r'(\w+)(?:\[(\d+)\])?$', name)
    pool = step['globals'] if fn == 'global' else next(f['vars'] for f in step['frames'] if f['fn'] == fn)
    v = next(x for x in pool if x['name'] == m.group(1))
    return v['items'][int(m.group(2))] if m.group(2) else v


def scope(step, f):
    """The values a line running in frame f can see: the globals, then the object's own, then f's variables."""
    env = {}

    def put(v):
        if v['k'] == 'array':
            env[v['name']] = ('array', v['items'])
        elif v['k'] not in ('obj', 'objarr', 'ref'):
            env[v['name']] = (v['k'], v.get('v'))
    for g in step['globals']:
        put(g)
    for v in f['vars']:
        if v['name'] == 'this':
            for x in find(step, v['to'])['fields']:
                put(x)
        elif v['k'] == 'ref':
            env[v['name']] = ('array', find(step, v['to'])['items'])
        else:
            put(v)
    return env


def became(name, v, work, where='', tail='', kind=None):
    """A variable has a new value: with the working when the line shows one. The working has to come to what gdb saw."""
    w = work.get(name)
    if not w:
        return '`%s`%s صارت %s%s' % (name, where and ' ' + where, worded(v), tail)
    if not why.same(w['val'], kind or v['k'], v.get('v')):
        raise SystemExit('%s should be %s, gdb says %s' % (name, why.show(w['val']), v.get('v')))
    return why.tell(w, fmtv(v) if w['how'] == 'calc' else worded(v), where) + tail


def obj_changes(name, p, v, inside, work):
    out = []
    pf = {x['name']: x for x in p.get('fields', [])}
    for fl in v.get('fields', []):
        q = pf.get(fl['name'])
        if q is None or fmtv(q) == fmtv(fl):
            continue
        if inside:
            out.append(became(fl['name'], fl, work, tail=' (يعني `%s.%s`)' % (name, fl['name'])))
        else:
            out.append('`%s.%s` صارت %s' % (name, fl['name'], worded(fl)))
    return out


def say(prev, cur, lab, lines, ex, last, state=None):
    state = {} if state is None else state
    parts = []
    text_ex = lines[ex - 1].strip() if ex else ''
    ran = prev['frames'][-1]                                     # the frame the line ran in
    env = scope(prev, ran)
    giving = ''
    if cur.get('ret') and cur['ret'][0]['value'] is not None and text_ex.startswith('return'):
        r = cur['ret'][0]['value']
        try:
            v, working, name = why.returned(text_ex, env)
            if not why.same(v, r['k'], r['v']):
                raise SystemExit('%s should give %s, gdb says %s' % (text_ex, why.show(v), r['v']))
            giving = '`%s = %s`' % (working, fmtv(r)) if working else '%s (قيمة `%s`)' % (worded(r), name) if name else ''
        except why.Unknown:
            pass
    pnames = {(f['inst'], v['name']) for f in prev['frames'] for v in f['vars']}
    cinst = {f['inst'] for f in cur['frames']}
    closed = {f['fn']: f for f in prev['frames'] if f['inst'] not in cinst}
    for n, r in enumerate(cur.get('ret', [])):
        gave = giving if giving and n == 0 else worded(r['value'])
        kind, short, on, cls = frame_info(closed.get(r['fn'], {'fn': r['fn'], 'vars': []}))
        if kind == 'ctor':
            parts.append('خلص الـconstructor، و`%s` جاهز بقيمه.' % on if on else 'خلص الـconstructor.')
        elif kind == 'member':
            call = '`%s.%s()`' % (on, short) if on else '`%s`' % short
            if r['value'] is None:
                parts.append('%s خلصت وانقفلت غرفتها.' % call)
            else:
                parts.append('%s رجّعت %s وانقفلت غرفتها.' % (call, gave))
        elif r['value'] is None:
            parts.append('`%s` خلصت وانقفلت غرفتها.' % r['fn'])
        else:
            parts.append('`%s` رجّعت %s وانقفلت غرفتها.' % (r['fn'], gave))
    pinst = {f['inst'] for f in prev['frames']}
    building = set()
    for idx, f in enumerate(cur['frames']):
        if f['inst'] in pinst:
            continue
        kind, short, on, cls = frame_info(f)
        caller = frame_info(cur['frames'][idx - 1]) if idx else ('main', 'main', None, None)
        ps = []
        for v in f['vars']:
            if not v['param'] or v['name'] == 'this':
                continue
            if v['k'] == 'ref':
                ps.append('`%s` تاخذ عنوان `%s` (نفس الصناديق، مو نسخة)' % (v['name'], (v.get('to') or '').split('.')[-1]))
            elif v['k'] == 'obj':
                ps.append('`%s` تاخذ نسخة من الـobject كامل' % v['name'])
            else:
                ps.append('`%s` تاخذ نسخة: %s' % (v['name'], worded(v)))
        tail = (('، و' + '، و'.join(ps) + '.') if ps else '.')
        if kind == 'ctor':
            building.add(on)
            arr = on.split('[')[0] if on and '[' in on else None
            if arr and (cur['frames'][idx - 1]['inst'], arr) not in pnames:
                n = next((len(v['items']) for v in cur['frames'][idx - 1]['vars'] if v['name'] == arr), 0)
                parts.append('انحجزت مصفوفة `%s` فيها %d objects من نوع `%s`، والـdefault constructor `%s()` يشتغل لحاله على كل واحد بالدور. الحين على `%s`.' % (arr, n, cls, cls, on))
            elif ps:
                parts.append('انخلق `%s`، فاشتغل لحاله الـconstructor اللي باراميتراته تناسب القيم: `%s`' % (on, sig(cls, f)) + tail)
            elif arr:
                parts.append('الـdefault constructor `%s()` الحين على `%s`.' % (cls, on))
            else:
                parts.append('انخلق `%s`، فاشتغل لحاله الـconstructor `%s()` بدون ما أحد يناديه.' % (on, cls))
        elif kind == 'member':
            if caller[0] in ('member', 'ctor') and caller[2] == on:
                parts.append('`%s()` انتنادت من داخل دالة ثانية بدون نقطة، فتشتغل على نفس الـobject: `%s`' % (short, on) + tail)
            elif not state.get('member_said'):
                state['member_said'] = True
                parts.append('نادينا `%s.%s()`، فانفتحت غرفة `%s` وهي شغالة على `%s`: أي attribute ينذكر داخلها يقصد صندوق `%s`' % (on, short, short, on, on) + tail)
            else:
                parts.append('نادينا `%s.%s()`، فانفتحت غرفة `%s` على `%s`' % (on, short, short, on) + tail)
        else:
            parts.append('نادينا `%s`، فانفتحت غرفتها' % f['fn'] + tail)
    gnames = {g['name']: g for g in cur['globals']}
    top = cur['frames'][-1]
    tkind, _, ton, _ = frame_info(top)
    refs = {v.get('to'): v['name'] for v in top['vars'] if v['k'] == 'ref' and v['name'] != 'this'}
    pv = {(f['inst'], v['name']): v for f in prev['frames'] for v in f['vars']}
    changes = []
    born = []
    # the line that did the changing: after a return it is the waiting line of the caller
    doer = ran
    line = text_ex
    if cur.get('ret'):
        doer = next((f for f in prev['frames'] if f['inst'] == top['inst']), ran)
        line = lines[doer['line'] - 1].strip()
        env = dict(scope(prev, doer), **{'()': {r['fn']: (r['value']['k'], r['value'].get('v')) for r in cur['ret'] if r['value'] is not None}})
    word = re.match(r'(else\s+if|if|for|while)\b', line)
    loop = None
    if word and word.group(1) == 'for' and not cur.get('ret'):
        part = laps.parts(lines[ex - 1])[1]
        again = (ran['inst'], ex) in state.setdefault('loops', set())
        a, b = part['upd' if again else 'init']
        loop = why.work(lines[ex - 1][a:b], env)[0]
        work = {}
    else:
        work = {w['name']: w for w in why.work(line, env)}
    printed = why.printed(line, env) if not cur.get('ret') and len(cur['frames']) == len(prev['frames']) else None
    if printed and printed[0] in ('pre', 'post'):
        work[printed[1]] = {'skip': 1}
    for f in cur['frames']:
        if f['inst'] not in pinst:
            continue
        for v in f['vars']:
            p = pv.get((f['inst'], v['name']))
            if v['name'] == 'this' or (loop and f['inst'] == ran['inst'] and v['name'] == loop['name']):
                continue
            if work.get(v['name'], {}).get('skip') and f['inst'] == doer['inst'] and v['name'] == printed[1]:
                continue
            if p is None:
                if v['param']:
                    continue
                if v['k'] == 'obj':
                    if v['name'] not in building:
                        born.append(v)
                elif v['k'] == 'objarr':
                    if not any(b and b.startswith(v['name'] + '[') for b in building):
                        changes.append('انحجزت مصفوفة `%s` فيها %d objects من نوع `%s`' % (v['name'], len(v['items']), v['t']))
                elif work.get(v['name'], {}).get('how') == 'calc':
                    changes.append('انعرّف ' + became(v['name'], v, work))
                else:
                    changes.append('انعرّف `%s = %s`' % (v['name'], fmtv(v)) if fmtv(v) != '؟' else 'انعرّف `%s` بدون قيمة' % v['name'])
                continue
            if v['k'] == 'obj' and p['k'] == 'obj':
                inside = tkind in ('ctor', 'member') and ton == v['name'] and f is not top
                ch = obj_changes(v['name'], p, v, inside, work)
                m = re.match(r'^(\w+)\s*=\s*(\w+)\s*;', text_ex)
                if ch and m and m.group(1) == v['name'] and f is top:
                    changes.append('`%s = %s` نسخ كل صناديق `%s` في `%s`، وكل واحد باقي object مستقل' % (m.group(1), m.group(2), m.group(2), m.group(1)))
                changes.extend(ch)
                continue
            if v['k'] == 'objarr' and p['k'] == 'objarr':
                for i, (a, b) in enumerate(zip(p['items'], v['items'])):
                    nm = '%s[%d]' % (v['name'], i)
                    inside = tkind in ('ctor', 'member') and ton == nm and f is not top
                    changes.extend(obj_changes(nm, a, b, inside, work))
                continue
            if v['k'] == 'array' and p['k'] == 'array':
                via = refs.get('%s.%s' % (f['fn'], v['name']))
                for i, (a, b) in enumerate(zip(p['items'], v['items'])):
                    if a != b and via and f is not top:
                        changes.append(became('%s[%d]' % (via, i), {'v': b}, work, kind='array') + '، وهي نفسها `%s[%d]`' % (v['name'], i))
                    elif a != b:
                        changes.append(became('%s[%d]' % (v['name'], i), {'v': b}, work, kind='array'))
            elif fmtv(p) != fmtv(v):
                tail = ''
                if v['name'] in gnames:
                    if f['fn'] != 'main':
                        tail = ' (حقت `%s`، والعامة باقية %s)' % (f['fn'], fmtv(gnames[v['name']]))
                    else:
                        tail = ' (المحلية حقت main)'
                changes.append(became(v['name'], v, work if f['inst'] == doer['inst'] else {}, tail=tail))
    if born:
        names = ' و'.join('`%s`' % v['name'] for v in born)
        fields = '، '.join('`%s = %s`' % (x['name'], fmtv(x)) for x in born[0]['fields']) or 'ولا attribute'
        msg = ('انخلق %s (objects من نوع `%s`)، وكل واحد له صناديقه الخاصة: %s' if len(born) > 1 else 'انخلق %s (object من نوع `%s`) وفيه: %s') % (names, born[0]['t'], fields)
        if any(x.get('v') is None and x['k'] not in ('array', 'obj', 'objarr') for x in born[0]['fields']):
            msg += '. و؟ يعني قيمة عشوائية: ما فيه constructor يعطيها قيمة بداية'
        changes.insert(0, msg)
    pg = {g['name']: g for g in prev['globals']}
    for g in cur['globals']:
        p = pg.get(g['name'])
        if p and fmtv(p) != fmtv(g) and not work.get(g['name'], {}).get('skip'):
            hidden = any(v['name'] == g['name'] for v in doer['vars'])
            changes.append(became(g['name'], g, {} if hidden else work, 'العامة'))
    order = list(work)                                           # in the order the line did them
    changes.sort(key=lambda c: next((i for i, n in enumerate(order) if re.match(r'(انعرّف )?`%s( =|`)' % re.escape(n), c)), 99))
    if changes:
        parts.append('، '.join(changes) + '.')
    if loop:
        val = why.show(loop['val'])
        now = next((v for f in cur['frames'] if f['inst'] == ran['inst'] for v in f['vars'] if v['name'] == loop['name']), None)
        if now and not why.same(loop['val'], now['k'], now.get('v')):
            raise SystemExit('line %d: %s should be %s, gdb says %s' % (ex, loop['name'], val, now.get('v')))
        parts.append(('`%s = %s = %s`.' % (loop['name'], loop['text'], val)) if loop['how'] == 'calc' else '`%s` %s %s.' % (loop['name'], 'صارت' if again else 'تبدأ من', val))
        env = dict(env, **{loop['name']: ('int', val)})
    if cur['out'] != prev['out'] and cur['out'].startswith(prev['out']):
        ink = '`%s`' % cur['out'][len(prev['out']):].replace('\n', '⏎')
        if ink == '`⏎`':
            parts.append('نزل سطر جديد.')
        elif not printed:
            parts.append('انطبع: %s.' % ink)
        elif printed[0] in ('cell', 'calc'):
            parts.append(('`%s` هي %s' % (printed[1], why.quoted(printed[2])) if printed[0] == 'cell' else '`%s = %s`' % printed[1:]) + '، فانطبع: %s.' % ink)
        elif printed[0] == 'pre':
            parts.append('`%s` زادت أول وصارت %s، وبعدها انطبعت: %s.' % (printed[1], why.quoted(printed[2]), ink))
        else:
            parts.append('انطبعت القديمة أول: %s، وبعدها `%s` زادت وصارت %s.' % (ink, printed[1], why.quoted(printed[2])))
    text = text_ex
    if word and not cur.get('ret'):
        a, b = block_range(lines, ex)
        inside = a <= cur['line'] <= b and len(cur['frames']) == len(prev['frames'])
        a, b = laps.parts(lines[ex - 1])[1]['cond']
        true, said = why.test(lines[ex - 1][a:b], env)
        if true != inside:
            raise SystemExit('line %d: %s is %s but the program went to %d' % (ex, said, true, cur['line']))
        if word.group(1) in ('for', 'while'):
            (state['loops'].add if inside else state['loops'].discard)((ran['inst'], ex))
            parts.append(said + ('، فيدخل.' if inside else '، فيطلع من اللوب.'))
        else:
            end = block_range(lines, ex)[1]
            other = end < len(lines) and lines[end].strip().startswith('else') or lines[end - 1].strip().startswith('} else')
            parts.append(said + ('، فينفذ اللي تحته.' if inside else '، فيروح للـ`else`.' if other else '، فينطّ اللي تحته.'))
    elif text.startswith('break'):
        parts.append('`break` تطلّعه من اللوب.')
    if ex in state['notes']:                                     # an extra word, the first time the line runs
        parts.append(state['notes'].pop(ex))
    if not parts and text.startswith('return'):
        parts.append('`%s` آخر سطر في `main`.' % text)
    if not parts:
        raise SystemExit('nothing to say about line %d: %s' % (ex, text))
    if last:
        parts.append('**البرنامج خلص.**')
    return ' '.join(parts)


def compact_var(v):
    o = {'n': v.get('name'), 'k': v['k']}
    if v.get('param'):
        o['p'] = 1
    if v['k'] == 'obj':
        o['t'] = v['t']
        o['f'] = [compact_var(x) for x in v['fields']]
    elif v['k'] == 'objarr':
        o['t'] = v['t']
        o['it'] = [{'f': [compact_var(x) for x in it['fields']]} for it in v['items']]
    elif v['k'] == 'array':
        o['it'] = v['items']
    elif v['k'] == 'ref':
        o['to'] = v.get('to')
    else:
        o['v'] = v.get('v')
    return o


def compact_frame(f):
    kind, short, on, cls = frame_info(f)
    o = {'fn': f['fn'], 'inst': f['inst'], 'vs': [compact_var(v) for v in f['vars'] if v['name'] != 'this']}
    if kind in ('ctor', 'member'):
        o['ck'] = kind
        o['sh'] = short
        o['on'] = on
        if kind == 'ctor':
            o['sg'] = sig(cls, f)
    return o


def merged(raw, lines):
    """The stops without the ones where nothing happens: the opening line of a function, and the } after a return."""
    def state(s):
        return json.dumps([[(f['inst'], f['vars']) for f in s['frames']], s['globals'], s['out']])
    out = [raw[0]]
    for cur in raw[1:]:
        prev = out[-1]
        text = lines[prev['line'] - 1].strip()
        if state(prev) == state(cur) and not cur.get('ret') and not re.match(r'(for|while|if|else|break|continue)\b', text):
            if text.startswith('return') and cur is not raw[-1]:
                continue                                         # the } after it: the return line does the returning
            if not text.startswith('return'):
                out[-1] = dict(cur, ret=prev.get('ret', []))     # the opening line: go straight to the first statement
                continue
        out.append(cur)
    return out


def build_lab(lid, meta):
    src = os.path.join(ROOT, 'src', 'labs', lid + '.cpp')
    tj = os.path.join(ROOT, 'build', 'traces', lid + '.json')
    if not os.path.exists(tj) or os.path.getmtime(tj) < os.path.getmtime(src):
        trace(src)
    data = json.load(open(tj, encoding='utf-8'))
    if not data['ok']:
        raise SystemExit('trace output differs from a plain run: ' + lid)
    lines = open(src, encoding='utf-8').read().rstrip('\n').split('\n')
    raw = merged(data['steps'], lines)
    steps = []
    state = {'notes': why.lines_of(lid, lines, meta['notes'])}
    for k, cur in enumerate(raw):
        prev = raw[k - 1] if k else None
        ex = prev['line'] if prev else 0
        steps.append({
            'x': ex, 'nx': cur['line'],
            'fs': [compact_frame(f) for f in cur['frames']],
            'gs': [compact_var(g) for g in cur['globals']],
            'out': cur['out'],
            'say': 'البرنامج يبدأ من `main`.' if not prev else say(prev, cur, meta, lines, ex, k == len(raw) - 1, state),
        })
    # one tap for a whole lap, or for a whole call when there is no loop
    laps_of = [i for i, l in enumerate(lines, 1) if re.match(r'\s*(for|while)\b', l)]
    at = [k for k, st in enumerate(steps) if st['x'] in laps_of]
    jump = why.jump('اللفة الجاية', at, len(steps)) or why.jump('السطر الجاي في main', [k for k, st in enumerate(steps) if k and len(st['fs']) == 1], len(steps))
    return {'title': meta['title'], 'src': meta['src'], 'code': lines, 'steps': steps, **jump}


def strip_q(q):
    o = {k: v for k, v in q.items() if k not in ('check', 'run', 'body') and v not in (None, [], '')}
    if q['kind'] == 'table':
        o['tag'] = TABLE_TAGS.get(q['id'])
    if q['id'] in HINTS:
        o['hint'] = HINTS[q['id']]
    return o


def main():
    # questions placed inside an idea's explanation
    for idea in lessons.IDEAS:
        idea['inq'] = [b[1] for b in idea['blocks'] if b[0] == 'q']
        for qid in idea['inq']:
            if qid not in qlib.QUESTIONS:
                raise SystemExit('missing inline question %s in %s' % (qid, idea['id']))
            if qid in idea['quick']:
                raise SystemExit('question %s is both inline and at the end of %s' % (qid, idea['id']))
    placed = qlib.arrange([i['inq'] + i['quick'] for i in lessons.IDEAS] + list(qlib.BANKS.values()))
    # a saved mock attempt remembers option numbers, so it only fits the mock it was taken on
    mock = [[q, placed[q].get('ans'), [o[0] for o in placed[q].get('options') or []]] for q in qlib.BANKS['mock']]
    data = {
        'ideas': lessons.IDEAS,
        'mkey': hashlib.sha1(json.dumps(mock).encode()).hexdigest()[:10],
        'q': {qid: strip_q(placed[qid]) for qid in qlib.ORDER},
        'banks': qlib.BANKS,
        'tags': lessons.TAGS,
        'glossary': lessons.GLOSSARY,
        'traps': lessons.TRAPS,
        'ref': lessons.REFERENCE,
        'presets': lessons.STR_PRESETS,
        'solves': SOLVES,
        'sum': summary.page_data(lessons.GLOSSARY, lessons.TRAPS, lessons.IDEAS),
        'labs': {**{lid: build_lab(lid, meta) for lid, meta in lessons.LABS.items()},
                 **{lid: laps.build(lid, meta) for lid, meta in LAPS.items()},
                 **{lid: roads.build(lid, meta) for lid, meta in ROADS.items()}},
    }
    # every lab an idea or question points to must exist
    used = {b[2] for i in lessons.IDEAS for b in i['blocks'] if b[0] == 'lab' and b[1] in ('rooms', 'laps', 'road')}
    used |= {q.get('lab') for q in qlib.QUESTIONS.values() if q.get('lab')}
    missing = used - set(data['labs'])
    if missing:
        raise SystemExit('missing labs: %s' % missing)
    shown = {b[2] for i in lessons.IDEAS for b in i['blocks'] if b[0] == 'lab' and b[1] == 'solve'}
    if shown != set(SOLVES):
        raise SystemExit('worked examples: %s' % (shown ^ set(SOLVES)))
    if (set(LAPS) | set(ROADS)) - used:
        raise SystemExit('labs nobody opens: %s' % ((set(LAPS) | set(ROADS)) - used))
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    page = open(os.path.join(ROOT, 'src', 'page.html'), encoding='utf-8').read()
    css = open(os.path.join(ROOT, 'src', 'app.css'), encoding='utf-8').read()
    js = open(os.path.join(ROOT, 'src', 'app.js'), encoding='utf-8').read()
    figs = open(os.path.join(ROOT, 'src', 'figs.js'), encoding='utf-8').read()
    js = js.replace('/*FIGS*/', figs)
    html = page.replace('/*CSS*/', css).replace('/*DATA*/', payload).replace('/*JS*/', js)
    out = os.path.join(ROOT, 'index.html')
    open(out, 'w', encoding='utf-8').write(html)
    print('wrote', out, '%.0f KB' % (len(html.encode()) / 1024), '| labs', len(data['labs']), '| questions', len(data['q']))


if __name__ == '__main__':
    main()
