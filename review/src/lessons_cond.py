# -*- coding: utf-8 -*-
"""Misconception names, glossary, traps and reference for the selection (if, switch) chapter."""

TAGS_COND = {
    'cond_op':     ('يخلط بين `<` و `<=`: الحد نفسه داخل أو لا؟', 'c1'),
    'cond_and':    ('يخلط بين `&&` و `||`', 'c1'),
    'cond_truth':  ('ينسى إن أي رقم غير الصفر يعني صح', 'c1'),
    'cond_body':   ('ينسى إن `if` بدون أقواس تاخذ أمر واحد', 'c2'),
    'cond_near':   ('يربط `else` بـ`if` ثانية، مو أقرب وحدة', 'c2'),
    'cond_semi':   ('ما ينتبه للـ`;` بعد `if`', 'c2'),
    'cond_elseif': ('يحسب `if` ورا `if` مثل `else if`', 'c3'),
    'cond_order':  ('ينسى إن أول شرط صح هو اللي ينفذ', 'c3'),
    'cond_new':    ('يكمل بالقيمة القديمة بعد ما تغيّرت', 'c3'),
    'cond_tern':   ('يقلب القيمتين في `? :`', 'c4'),
    'sw_match':    ('ما يعرف من وين يدخل في `switch`', 'c5'),
    'sw_type':     ('يحط في `switch` شي مو `int` ولا `char`', 'c5'),
}

GLOSSARY_COND = [
    ('الشروط', None),
    ('algorithm', 'خطوات الحل وترتيبها'),
    ('condition', 'شرط: جملة جوابها صح أو خطأ'),
    ('control structure', 'اللي يتحكم في مشي الكود: الاختيار والتكرار'),
    ('selection', 'اختيار وش ينفذ: `if` و `switch`'),
    ('one-way selection', '`if` لحالها'),
    ('two-way selection', '`if` ومعها `else`'),
    ('multiple selection', 'أكثر من طريقين: `else if` أو `switch`'),
    ('nested if', '`if` داخل `if` أو داخل `else`'),
    ('relational operators', '`<` و `<=` و `>` و `>=`'),
    ('equality operators', '`==` و `!=`'),
    ('logical operators', '`&&` و `||` و `!`'),
    ('conditional operator', '`? :`، ويسمونها ternary'),
    ('fall-through', '`switch` نزلت على الـ`case` اللي تحت، لأن ما فيه `break`'),
    ('default', 'اللي ينفذ في `switch` لو ولا `case` طابقت'),
    ('at least / at most', 'على الأقل `>=`، على الأكثر `<=`'),
    ('otherwise', 'غير كذا. يعني `else`'),
]

TRAPS_COND = [
    ('c1', '`>=` الحد داخل، و `>` الحد برا.', '`60 >= 60` صح، و `60 > 60` خطأ'),
    ('c1', 'داخل المدى `&&`، وبرا المدى `||`.', '`month < 1 || month > 12` تمسك الشهر الغلط'),
    ('c1', '`=` تحفظ، و `==` تقارن.', '`if (x = 5)` دايم صح، و x تصير 5'),
    ('c2', 'بدون `{ }` الـ`if` تمسك أمر واحد. و `;` بعد الشرط تقفلها.', '`if (5 < 0); cout << "A";` يطبع A'),
    ('c2', 'الـ`else` تتبع أقرب `if` فوقها، مو اللي على نفس خطها.', '`if (true) if (false) cout << "X"; else cout << "Y";` يطبع Y'),
    ('c3', '`else if`: أول شرط صح يوقف الباقي. و `if` ورا `if`: كل وحدة تنفحص لحالها.', 'الدرجة 95 تطبع A في الأول، و ABCD في الثاني'),
    ('c3', 'مع `>=` ابدأ من الأكبر.', 'لو بدأت بـ`score >= 60`، حتى الـ95 تاخذ D'),
    ('c4', 'احسب القسمة اللي داخل الشرط قبل ما تختار.', '`(9 / 4 > 2) ? 1 : 2` تعطي 2'),
    ('c5', '`switch` بدون `break` تكمل للي تحتها.', '`switch (2) { case 2: cout << "A"; case 3: cout << "B"; }` يطبع AB'),
    ('c5', '`switch` تقبل int و char بس، وبعد `case` قيمة ثابتة.', '`case x >= 90:` غلط'),
]

REFERENCE_COND = ('الشروط', [
    ('`if (cond) { ... }`', 'تنفذ لو الشرط صح', '`if (x > 0) cout << "A";`', 'c2'),
    ('`if (cond) ... else ...`', 'واحد من الاثنين ينفذ', '`if (x > 0) y = 1; else y = 2;`', 'c2'),
    ('`else if (cond)`', 'أول شرط صح يوقف الباقي', '`>= 90` ثم `>= 80` ثم `>= 70`', 'c3'),
    ('`cond ? a : b`', 'a لو صح، و b لو خطأ', '`max = (a >= b) ? a : b;`', 'c4'),
    ('`switch (x) { case 1: ... break; default: ... }`', 'تدخل من الـ`case` اللي تطابق', '`case \'Y\': case \'y\':`', 'c5'),
    ('`a && b` و `a || b` و `!a`', 'الاثنين، ثم واحد يكفي، ثم تقلب', '`x >= 1 && x <= 12`', 'c1'),
])
