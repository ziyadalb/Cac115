"""Build review/index.html: one self-contained page.

python3 tools/build.py
Re-traces any lab whose source is newer than its trace, turns each gdb stop
into a display step with an Arabic note, and embeds everything as JSON.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'src'))
sys.path.insert(0, HERE)

import qlib  # noqa: E402
import q_strings, q_functions, q_mixed  # noqa: E402,F401
import lessons  # noqa: E402
from trace import trace  # noqa: E402

TABLE_TAGS = {'f9_q1': 'scope', 'f10_q1': 'global_hidden', 'f10_q1v': 'global_hidden', 'fb17': 'global_hidden', 'm14': 'same_name', 'sb12': 'replace_ins'}


def fmtv(v):
    if v is None:
        return '؟'
    k = v.get('k')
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


def say(prev, cur, lab, lines, ex, last):
    parts = []
    for r in cur.get('ret', []):
        if r['value'] is None:
            parts.append('`%s` خلصت وانقفلت غرفتها.' % r['fn'])
        else:
            parts.append('`%s` رجّعت %s وانقفلت غرفتها.' % (r['fn'], fmtv(r['value'])))
    pinst = {f['inst'] for f in prev['frames']}
    for f in cur['frames']:
        if f['inst'] in pinst:
            continue
        ps = []
        for v in f['vars']:
            if not v['param']:
                continue
            if v['k'] == 'ref':
                ps.append('`%s` تاخذ عنوان `%s` (نفس الصناديق، مو نسخة)' % (v['name'], (v.get('to') or '').split('.')[-1]))
            else:
                ps.append('`%s` تاخذ نسخة: %s' % (v['name'], fmtv(v)))
        parts.append('نادينا `%s`، فانفتحت غرفتها' % f['fn'] + (('، و' + '، و'.join(ps) + '.') if ps else '.'))
    gnames = {g['name']: g for g in cur['globals']}
    top = cur['frames'][-1]
    refs = {v.get('to'): v['name'] for v in top['vars'] if v['k'] == 'ref'}
    pv = {(f['inst'], v['name']): v for f in prev['frames'] for v in f['vars']}
    changes = []
    for f in cur['frames']:
        if f['inst'] not in pinst:
            continue
        for v in f['vars']:
            p = pv.get((f['inst'], v['name']))
            if p is None:
                if not v['param']:
                    changes.append('انعرّف `%s`' % v['name'] + (' = ' + fmtv(v) if fmtv(v) != '؟' else ' بدون قيمة'))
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
    o = {'n': v['name'], 'k': v['k']}
    if v.get('param'):
        o['p'] = 1
    if v['k'] == 'array':
        o['it'] = v['items']
    elif v['k'] == 'ref':
        o['to'] = v.get('to')
    else:
        o['v'] = v.get('v')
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
    for k, cur in enumerate(raw):
        prev = raw[k - 1] if k else None
        ex = prev['line'] if prev else 0
        steps.append({
            'x': ex, 'nx': cur['line'],
            'fs': [{'fn': f['fn'], 'inst': f['inst'], 'vs': [compact_var(v) for v in f['vars']]} for f in cur['frames']],
            'gs': [compact_var(g) for g in cur['globals']],
            'out': cur['out'],
            'say': 'البرنامج يبدأ من `main`.' if not prev else say(prev, cur, meta, lines, ex, k == len(raw) - 1),
        })
    return {'title': meta['title'], 'src': meta['src'], 'code': lines, 'steps': steps}


def strip_q(q):
    o = {k: v for k, v in q.items() if k not in ('check', 'run', 'body') and v not in (None, [], '')}
    if q['kind'] == 'table':
        o['tag'] = TABLE_TAGS.get(q['id'])
    return o


def main():
    data = {
        'ideas': lessons.IDEAS,
        'q': {qid: strip_q(qlib.QUESTIONS[qid]) for qid in qlib.ORDER},
        'banks': qlib.BANKS,
        'tags': lessons.TAGS,
        'glossary': lessons.GLOSSARY,
        'traps': lessons.TRAPS,
        'ref': lessons.REFERENCE,
        'presets': lessons.STR_PRESETS,
        'labs': {lid: build_lab(lid, meta) for lid, meta in lessons.LABS.items()},
    }
    # every lab an idea or question points to must exist
    used = {b[2] for i in lessons.IDEAS for b in i['blocks'] if b[0] == 'lab' and b[1] == 'rooms'}
    used |= {q.get('lab') for q in qlib.QUESTIONS.values() if q.get('lab')}
    missing = used - set(data['labs'])
    if missing:
        raise SystemExit('missing labs: %s' % missing)
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    page = open(os.path.join(ROOT, 'src', 'page.html'), encoding='utf-8').read()
    css = open(os.path.join(ROOT, 'src', 'app.css'), encoding='utf-8').read()
    js = open(os.path.join(ROOT, 'src', 'app.js'), encoding='utf-8').read()
    html = page.replace('/*CSS*/', css).replace('/*DATA*/', payload).replace('/*JS*/', js)
    out = os.path.join(ROOT, 'index.html')
    open(out, 'w', encoding='utf-8').write(html)
    print('wrote', out, '%.0f KB' % (len(html.encode()) / 1024), '| labs', len(data['labs']), '| questions', len(data['q']))


if __name__ == '__main__':
    main()
