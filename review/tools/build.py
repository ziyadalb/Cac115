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
import q_strings, q_loops, q_arrays, q_functions, q_mixed, q_oop  # noqa: E402,F401
import lessons  # noqa: E402
from laps_data import LAPS  # noqa: E402
from hints import HINTS  # noqa: E402
from solves import SOLVES  # noqa: E402
import laps  # noqa: E402
from trace import trace  # noqa: E402

TABLE_TAGS = {'r1_q2': 'lp_acc', 'lb7': 'mod', 'a2_q2': 'ar_update', 'a4_q1': 'ar_minmax', 'a5_q2': 'ar_swap', 'o2_q1': 'oop_private', 'f9_q1': 'scope', 'f10_q1': 'global_hidden', 'f10_q1v': 'global_hidden', 'fb17': 'global_hidden', 'm14': 'same_name', 'sb12': 'replace_ins'}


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


def obj_changes(name, p, v, inside):
    out = []
    pf = {x['name']: x for x in p.get('fields', [])}
    for fl in v.get('fields', []):
        q = pf.get(fl['name'])
        if q is None or fmtv(q) == fmtv(fl):
            continue
        if inside:
            out.append('`%s` صارت %s (يعني `%s.%s`)' % (fl['name'], fmtv(fl), name, fl['name']))
        else:
            out.append('`%s.%s` صارت %s' % (name, fl['name'], fmtv(fl)))
    return out


def say(prev, cur, lab, lines, ex, last, state=None):
    state = {} if state is None else state
    parts = []
    pnames = {(f['inst'], v['name']) for f in prev['frames'] for v in f['vars']}
    cinst = {f['inst'] for f in cur['frames']}
    closed = {f['fn']: f for f in prev['frames'] if f['inst'] not in cinst}
    for r in cur.get('ret', []):
        kind, short, on, cls = frame_info(closed.get(r['fn'], {'fn': r['fn'], 'vars': []}))
        if kind == 'ctor':
            parts.append('خلص الـconstructor، و`%s` جاهز بقيمه.' % on if on else 'خلص الـconstructor.')
        elif kind == 'member':
            call = '`%s.%s()`' % (on, short) if on else '`%s`' % short
            if r['value'] is None:
                parts.append('%s خلصت وانقفلت غرفتها.' % call)
            else:
                parts.append('%s رجّعت %s وانقفلت غرفتها.' % (call, fmtv(r['value'])))
        elif r['value'] is None:
            parts.append('`%s` خلصت وانقفلت غرفتها.' % r['fn'])
        else:
            parts.append('`%s` رجّعت %s وانقفلت غرفتها.' % (r['fn'], fmtv(r['value'])))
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
                ps.append('`%s` تاخذ نسخة: %s' % (v['name'], fmtv(v)))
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
    text_ex = lines[ex - 1].strip() if ex else ''
    for f in cur['frames']:
        if f['inst'] not in pinst:
            continue
        for v in f['vars']:
            p = pv.get((f['inst'], v['name']))
            if v['name'] == 'this':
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
                else:
                    changes.append('انعرّف `%s`' % v['name'] + (' = ' + fmtv(v) if fmtv(v) != '؟' else ' بدون قيمة'))
                continue
            if v['k'] == 'obj' and p['k'] == 'obj':
                inside = tkind in ('ctor', 'member') and ton == v['name'] and f is not top
                ch = obj_changes(v['name'], p, v, inside)
                m = re.match(r'^(\w+)\s*=\s*(\w+)\s*;', text_ex)
                if ch and m and m.group(1) == v['name'] and f is top:
                    changes.append('`%s = %s` نسخ كل صناديق `%s` في `%s`، وكل واحد باقي object مستقل' % (m.group(1), m.group(2), m.group(2), m.group(1)))
                changes.extend(ch)
                continue
            if v['k'] == 'objarr' and p['k'] == 'objarr':
                for i, (a, b) in enumerate(zip(p['items'], v['items'])):
                    nm = '%s[%d]' % (v['name'], i)
                    inside = tkind in ('ctor', 'member') and ton == nm and f is not top
                    changes.extend(obj_changes(nm, a, b, inside))
                continue
            if v['k'] == 'array' and p['k'] == 'array':
                via = refs.get('%s.%s' % (f['fn'], v['name']))
                for i, (a, b) in enumerate(zip(p['items'], v['items'])):
                    if a != b:
                        changes.append('`%s[%d]` صارت %s' % (v['name'], i, b) + (' (عن طريق `%s`)' % via if via and f is not top else ''))
            elif fmtv(p) != fmtv(v):
                txt = '`%s` صارت %s' % (v['name'], fmtv(v))
                if v['name'] in gnames:
                    if f['fn'] != 'main':
                        txt += ' (حقت `%s`، والعامة باقية %s)' % (f['fn'], fmtv(gnames[v['name']]))
                    else:
                        txt += ' (المحلية حقت main)'
                changes.append(txt)
    if born:
        names = ' و'.join('`%s`' % v['name'] for v in born)
        fields = '، '.join('`%s` = %s' % (x['name'], fmtv(x)) for x in born[0]['fields']) or 'ولا attribute'
        msg = ('انخلق %s (objects من نوع `%s`)، وكل واحد له صناديقه الخاصة: %s' if len(born) > 1 else 'انخلق %s (object من نوع `%s`) وفيه: %s') % (names, born[0]['t'], fields)
        if any(x.get('v') is None and x['k'] not in ('array', 'obj', 'objarr') for x in born[0]['fields']):
            msg += '. و؟ يعني قيمة عشوائية: ما فيه constructor يعطيها قيمة بداية'
        changes.insert(0, msg)
    pg = {g['name']: g for g in prev['globals']}
    for g in cur['globals']:
        p = pg.get(g['name'])
        if p and fmtv(p) != fmtv(g):
            changes.append('`%s` العامة صارت %s' % (g['name'], fmtv(g)))
    if changes:
        parts.append('، '.join(changes) + '.')
    if cur['out'] != prev['out'] and cur['out'].startswith(prev['out']):
        new = cur['out'][len(prev['out']):]
        parts.append('انطبع: `%s`' % new.replace('\n', '⏎'))
    text = lines[ex - 1].strip() if ex else ''
    word = re.match(r'(else\s+if|if|for|while)\b', text)
    if word and not cur.get('ret'):
        a, b = block_range(lines, ex)
        inside = a <= cur['line'] <= b and len(cur['frames']) == len(prev['frames'])
        if word.group(1) in ('for', 'while'):
            parts.append('شرط اللوب صح، فيدخل.' if inside else 'شرط اللوب خطأ، فيطلع من اللوب.')
        else:
            parts.append('الشرط صح، فيدخل.' if inside else 'الشرط خطأ، فما يدخل.')
    elif text.startswith('break'):
        parts.append('`break` تطلّعه من اللوب.')
    note = lab['notes'].get(ex)
    if note:
        parts.append(note)
    if not parts:
        parts.append('كمّل للسطر الجاي.')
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


def build_lab(lid, meta):
    src = os.path.join(ROOT, 'src', 'labs', lid + '.cpp')
    tj = os.path.join(ROOT, 'build', 'traces', lid + '.json')
    if not os.path.exists(tj) or os.path.getmtime(tj) < os.path.getmtime(src):
        trace(src)
    data = json.load(open(tj, encoding='utf-8'))
    if not data['ok']:
        raise SystemExit('trace output differs from a plain run: ' + lid)
    lines = open(src, encoding='utf-8').read().rstrip('\n').split('\n')
    raw = data['steps']
    steps = []
    state = {}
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
    return {'title': meta['title'], 'src': meta['src'], 'code': lines, 'steps': steps}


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
        'labs': {**{lid: build_lab(lid, meta) for lid, meta in lessons.LABS.items()},
                 **{lid: laps.build(lid, meta) for lid, meta in LAPS.items()}},
    }
    # every lab an idea or question points to must exist
    used = {b[2] for i in lessons.IDEAS for b in i['blocks'] if b[0] == 'lab' and b[1] in ('rooms', 'laps')}
    used |= {q.get('lab') for q in qlib.QUESTIONS.values() if q.get('lab')}
    missing = used - set(data['labs'])
    if missing:
        raise SystemExit('missing labs: %s' % missing)
    shown = {b[2] for i in lessons.IDEAS for b in i['blocks'] if b[0] == 'lab' and b[1] == 'solve'}
    if shown != set(SOLVES):
        raise SystemExit('worked examples: %s' % (shown ^ set(SOLVES)))
    if set(LAPS) - used:
        raise SystemExit('loop labs nobody opens: %s' % (set(LAPS) - used))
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
