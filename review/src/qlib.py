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
          code=None, src=None, explain=None, variants=None, kind='write', note=None, spec=None, uml=None):
    """spec: {'name', 'private': [(member, type)], 'public': [(function, description)]},
    shown as the two tables an exam question gives."""
    return _add(dict(id=id, kind=kind, idea=idea, level=level, ask=ask, en=task_en,
                     sample=sample, code=code, model=model, variants=variants or [],
                     checklist=checklist, mistakes=mistakes, check=check, src=src,
                     explain=explain, note=note, spec=spec, uml=uml))


def fill(id, idea, level, ask, code, model, variants, checklist, mistakes, check, **kw):
    kw.setdefault('task_en', None)
    task_en = kw.pop('task_en')
    return write(id, idea, level, ask, task_en, kw.pop('sample', None), model, checklist,
                 mistakes, check, code=code, variants=variants, kind='fill', **kw)


# groups shown as banks and the mock exam (ideas list their own quick questions)
BANKS = {}


def bank(name, ids):
    BANKS[name] = ids
