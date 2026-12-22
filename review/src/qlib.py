# -*- coding: utf-8 -*-
"""Question constructors shared by the question files.

Every question is a dict. Kinds:
  mcq    options shown at once
  trace  "what is the output": options hidden until the student taps
  table  trace table: each row picks a value from chips
  write  the student writes on paper, then reveals the model answer
  fill   complete one line on paper, then reveal

Options are (text, why, tag). The correct option's why is the solution line;
tag is None for it. Option text without Arabic letters is shown as code;
a leading "~" means plain left-to-right text (like "None of the above").
"␣" in an option shows a space that matters.

check tells tools/verify.py how to prove the answer with the compiler.
"""

import hashlib

QUESTIONS = {}
ORDER = []


def _add(q):
    if q['id'] in QUESTIONS:
        raise ValueError('duplicate question id ' + q['id'])
    QUESTIONS[q['id']] = q
    ORDER.append(q['id'])
    return q


def mcq(id, idea, level, ask, options, ans, check, code=None, en=None, src=None,
        explain=None, lab=None, kind='mcq', body=False, run=None):
    return _add(dict(id=id, kind=kind, idea=idea, level=level, ask=ask, en=en, code=code,
                     options=[list(o) for o in options], ans=ans, check=check, src=src,
                     explain=explain, lab=lab, body=body, run=run))


def trace(id, idea, level, ask, options, ans, check, code=None, **kw):
    kw.setdefault('en', 'What is the output of the following code segment?')
    return mcq(id, idea, level, ask, options, ans, check, code=code, kind='trace', **kw)


def table(id, idea, level, ask, code, rows, check, en=None, src=None, explain=None, lab=None):
    """rows: (label, [choices], correct, why)"""
    return _add(dict(id=id, kind='table', idea=idea, level=level, ask=ask, en=en, code=code,
                     rows=[dict(label=r[0], choices=r[1], ok=r[2], why=r[3]) for r in rows],
                     check=check, src=src, explain=explain, lab=lab))


def write(id, idea, level, ask, task_en, sample, model, checklist, mistakes, check,
          code=None, src=None, explain=None, variants=None, kind='write', note=None, spec=None, uml=None, marks=None):
    """spec: {'name', 'private': [(member, type)], 'public': [(function, description)]},
    shown as the two tables an exam question gives.
    marks: one number per checklist line; the student ticks what they got and the
    page adds it up. The split is ours, not an official marking scheme."""
    if marks and len(marks) != len(checklist):
        raise ValueError('%s: %d marks for %d checklist lines' % (id, len(marks), len(checklist)))
    return _add(dict(id=id, kind=kind, idea=idea, level=level, ask=ask, en=task_en,
                     sample=sample, code=code, model=model, variants=variants or [],
                     checklist=checklist, mistakes=mistakes, check=check, src=src,
                     explain=explain, note=note, spec=spec, uml=uml, marks=marks))


def fill(id, idea, level, ask, code, model, variants, checklist, mistakes, check, **kw):
    kw.setdefault('task_en', None)
    task_en = kw.pop('task_en')
    return write(id, idea, level, ask, task_en, kw.pop('sample', None), model, checklist,
                 mistakes, check, code=code, variants=variants, kind='fill', **kw)


# groups shown as banks and the mock exam (ideas list their own quick questions)
BANKS = {}


def bank(name, ids):
    BANKS[name] = ids


# ── where the correct answer sits ──
# In the source files the correct option is usually written first. The page must not
# show it that way, so every question of ours gets a fixed place chosen here: spread
# evenly inside each group, the same on every build. Questions copied from an exam keep
# the order printed on the paper.

def ours(q):
    return not q.get('src') or q['src'].startswith('مبني')


def _movable(q):
    # "Both (a) and (c)" names other options by letter, so that question stays as written
    return ours(q) and not any(o[0].startswith(('~Both', '~None')) for o in q['options'])


def _place(key, n, used, total, last):
    """Least used place so far, never the same place three times in a row."""
    free = [p for p in range(n) if last[-2:] != [p, p]]
    return min(free, key=lambda p: (used[p], total[p], hashlib.sha1(('%s/%d' % (key, p)).encode()).hexdigest()))


def _move(items, at, to):
    items = list(items)
    x = items.pop(at)
    items.insert(to, x)
    return items


def arrange(groups):
    """groups: lists of question ids in the order the student meets them.
    Returns {id: question} with options and table choices in their final places."""
    out, total, rows_total = {}, [0] * 4, [0] * 3
    for g in groups:
        used, last, rows_used, rows_last = [0] * 4, [], [0] * 3, []
        for qid in g:
            q = dict(QUESTIONS[qid])
            if qid in out:
                continue
            if q.get('options'):
                p = _place(qid, 4, used, total, last) if _movable(q) else q['ans']
                q['options'] = _move(q['options'], q['ans'], p)
                q['ans'] = p
                used[p] += 1
                total[p] += 1
                last.append(p)
            elif q['kind'] == 'table' and q['rows'][0]['choices'][0] != 'نعم':
                q['rows'] = [dict(r) for r in q['rows']]
                for i, r in enumerate(q['rows']):
                    p = _place('%s.%d' % (qid, i), len(r['choices']), rows_used, rows_total, rows_last)
                    r['choices'] = _move(r['choices'], r['choices'].index(r['ok']), p)
                    rows_used[p] += 1
                    rows_total[p] += 1
                    rows_last.append(p)
            out[qid] = q
    return out
