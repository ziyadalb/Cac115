# -*- coding: utf-8 -*-
"""Misconception names, glossary, lab titles and notes, traps, reference.

The explanation itself is in ideas_loops.py, ideas_arrays.py, ideas_core.py (before you
start, strings, functions) and ideas_oop.py (classes).
Text uses a tiny markup: `code` for inline code, **bold** for emphasis.
"""

# Named mistakes. Every wrong option points at one of these, and the
# "my mistakes" page groups wrong answers by them.
TAGS = {
    'idx1':        ('يعد من 1 بدل 0', 's1'),
    'space':       ('ينسى إن المسافة والرقم حروف', 's1'),
    'lastidx':     ('يحسب length() هو آخر رقم', 's1'),
    'char_num':    ('ينسى إن الحرف في الحساب يصير رقم', 's2'),
    'concat_lr':   ('ينسى إن + يمشي من اليسار', 's3'),
    'concat_space':('يحسب + تحط مسافة من عندها', 's3'),
    'loop_bound':  ('يغلط في حد اللوب (< و <=)', 'r2'),
    'loop_order':  ('يغلط في ترتيب البناء (قدام أو ورا)', 's4'),
    'else_branch': ('ينسى إن اللي مو حرف يروح للـelse', 's4'),
    'substr_end':  ('يحسب رقم substr الثاني مكان نهاية', 's5'),
    'find_rel':    ('يحسب find يعد من pos', 's5'),
    'find_after':  ('يحسب find يبدأ بعد pos', 's5'),
    'find_none':   ('ينسى إن find ترجع -1 إذا ما لقت', 's5'),
    'ask_change':  ('يحسب substr أو find تغيّر النص', 's5'),
    'replace_ins': ('يخلط بين replace و insert', 's6'),
    'too_long':    ('ينسى قاعدة «إذا الرقم كبير يكمل للنهاية»', 's6'),
    'swap_one':    ('ينسى إن swap تغيّر النصين', 's6'),
    'cin_space':   ('ينسى إن cin يوقف عند المسافة', 's7'),
    'fallthrough': ('ينسى إن switch بدون break يكمل', 'pre'),
    'ceil_floor':  ('يخلط بين ceil و floor', 'f2'),
    'ceil_neg':    ('يغلط في ceil و floor مع السالب', 'f2'),
    'nested':      ('ما يبدأ من الدالة اللي جوا', 'f5'),
    'toupper_int': ('ينسى إن toupper ترجع رقم', 'f3'),
    'return_ends': ('ينسى إن return تنهي الدالة', 'f4'),
    'int_div':     ('ينسى إن قسمة int تشيل الكسر', 'pre'),
    'mod':         ('يغلط في % (باقي القسمة)', 'pre'),
    'ret_type':    ('ينسى إن القيمة تتحول لنوع الدالة', 'f4'),
    'void_use':    ('يستخدم دالة void كأنها ترجع قيمة', 'f5'),
    'arg_type':    ('يغلط في نوع القيمة المرسلة', 'f5'),
    'arg_count':   ('يغلط في عدد القيم المرسلة', 'f5'),
    'arg_order':   ('ينسى إن ترتيب القيم يفرق', 'f5'),
    'int_float':   ('يحسب int ما يدخل مكان float', 'f5'),
    'proto':       ('يغلط في كتابة الـprototype', 'f6'),
    'copy_param':  ('يحسب الدالة تغيّر المتغير اللي انرسل لها', 'f7'),
    'array_ref':   ('ينسى إن المصفوفة تنمرر بعنوانها', 'f8'),
    'element_copy':('يحسب عنصر المصفوفة يتغير إذا انرسل لحاله', 'f8'),
    'scope':       ('يحسب المتغير ينشاف برا دالته', 'f9'),
    'same_name':   ('يحسب نفس الاسم يعني نفس المتغير', 'f10'),
    'global_hidden':('ينسى إن المحلي أو الباراميتر يغطي العام', 'f10'),
    'mid_local':   ('يغلط في محلي main اللي انعرّف في النص', 'f10'),
    'pre_post':    ('يخلط بين ++x و x++', 'pre'),
    'str_change':  ('ينسى إن s[i] = تغيّر النص نفسه', 's2'),
    'find_pos':    ('يتجاهل pos في find', 's5'),
    'range_and':   ("يكتب 'A' <= c <= 'Z' بدون &&", 's4'),
    'calc':        ('غلطة حساب أو تتبع', None),
}

GLOSSARY = [
    ('string', 'نص: حروف ورا بعض بين علامتي تنصيص "..."'),
    ('index', 'رقم الخانة في النص أو المصفوفة، يبدأ من 0'),
    ('function', 'دالة: كود له اسم تناديه وقت ما تبي'),
    ('formal parameter', 'الباراميتر الشكلي: المتغير اللي في ترويسة الدالة ويستقبل القيمة'),
    ('actual parameter', 'الباراميتر الفعلي: القيمة اللي ترسلها وقت النداء (ويسمونها argument)'),
    ('return', 'ترجّع قيمة من الدالة وتنهيها فورًا'),
    ('void', 'نوع دالة ما ترجع قيمة'),
    ('prototype', 'سطر يعلن عن الدالة قبل main: ترويستها و ;'),
    ('header', 'ترويسة الدالة: نوع الرجوع والاسم والباراميترات'),
    ('local', 'متغير محلي: ينعرّف داخل دالة وما يشوفه غيرها'),
    ('global', 'متغير عام: ينعرّف برا كل الدوال وتشوفه كلها'),
    ('scope', 'المنطقة اللي ينشاف فيها المتغير'),
    ('value parameter', 'باراميتر ياخذ نسخة من القيمة'),
    ('reference parameter', 'باراميتر ياخذ عنوان الأصل (المصفوفات)'),
]

# Programs for the rooms lab. Steps come from gdb (tools/trace.py); the notes
# here are extra words shown when that line has just run.
LABS = {
    'salary':     {'title': 'نسخة الباراميتر: updateSalary', 'src': 'الدوال ج2 ش22',
                   'notes': {11: 'هذي s نسخة. salary اللي في main ما أحد لمسها.'}},
    'swap_e':     {'title': 'تبديل داخل الدالة', 'src': 'ميد 2019 بتعديل',
                   'notes': {11: 'التبديل صار على نسخ a و b حقت الغرفة.'}},
    'larger':     {'title': 'أكثر من return', 'src': 'الدوال ج1 ش20',
                   'notes': {10: 'x أصغر من y، فما دخل الـif.'}},
    'power':      {'title': 'ترتيب القيم يفرق: power', 'src': 'الدوال ج2 ش2',
                   'notes': {}},
    'stn_nested': {'title': 'دالة داخل دالة', 'src': 'فاينل 422 س31',
                   'notes': {}},
    'update_array': {'title': 'المصفوفة تنمرر بعنوانها', 'src': 'الدوال ج2 ش24',
                   'notes': {12: 'arr مو نسخة: هي نفس صناديق array، فالتغيير يبان في main.'}},
    'q26_modify': {'title': 'مصفوفة وعنصر وحد اللوب', 'src': 'فاينل 422 س26',
                   'notes': {7: 'num نسخة من array[2]، فتغييرها ما يوصل المصفوفة.'}},
    'q27_accumulate': {'title': 'ترتيب الاستدعاءات مع المصفوفات', 'src': 'فاينل 422 س27',
                   'notes': {}},
    'global_x':   {'title': 'متغير عام تغيّره دالة', 'src': 'الدوال ج2 ش41',
                   'notes': {12: 'one ما عندها x خاصة، فـx هنا هي العامة.'}},
    'override_x': {'title': 'محلي وباراميتر يغطون العام', 'src': 'الدوال ج2 ش42',
                   'notes': {13: 'هذي x محلية في one، تغطي العامة داخلها بس.'}},
    'scope_case4':{'title': 'نفس الاسم في دالتين', 'src': 'الدوال ج2 ش37',
                   'notes': {}},
    'q20_f1':     {'title': 'عام يتجمع وباراميتر نسخة', 'src': 'فاينل 422 س20',
                   'notes': {6: 'b هنا نسخة حقت f1. b اللي في main باقية 3.'}},
    'q30_var':    {'title': 'محلي في نص main بنفس اسم العام', 'src': 'فاينل 422 س30',
                   'notes': {15: 'من هنا ورايح، var في main تقصد المحلية. بس yourFunc ما تشوفها.'}},
    'q32_char':   {'title': 'حرف عام وباراميتر بنفس الاسم', 'src': 'فاينل 422 س32',
                   'notes': {10: 'ch++ ترسل القيمة القديمة، وبعدها العام يزيد.'}},
    'q36_global_a': {'title': 'أكبر فخ: باراميتر بنفس اسم العام', 'src': 'فاينل 422 س36',
                   'notes': {}},
    'timjohn':    {'title': 'فصل الاسم: TimJohn', 'src': 'النصوص مثال 3',
                   'notes': {9: 'لقى أول حرف كبير بعد الأول، فوقف وi باقية 3.'}},
    'alternate':  {'title': 'حرف وحرف لا', 'src': 'النصوص مثال 2',
                   'notes': {9: '+ هنا تلزق حرف في آخر str2.'}},
    'reverse':    {'title': 'طباعة النص معكوس', 'src': 'النصوص مثال 1',
                   'notes': {}},
    'happyday':   {'title': 'المرور على النص وعدّ الحروف', 'src': 'فاينل 422 س21',
                   'notes': {}},
    'str_count':  {'title': 'نص ينرسل لدالة', 'src': 'سؤال مدموج',
                   'notes': {}},
    'total_global': {'title': 'جدول تتبع: total العامة', 'src': 'سؤال جديد',
                   'notes': {5: 'total هنا باراميتر add، مو العامة.', 14: 'من السطر 13، total في main تقصد المحلية.'}},
    'mock_twice': {'title': 'جدول تتبع: g العامة', 'src': 'الاختبار التجريبي',
                   'notes': {5: 'g هنا باراميتر twice، مو العامة.'}},
    'void_menu':  {'title': 'دالة void تنادى مرتين', 'src': 'الدوال ج2 ش18 بتعديل',
                   'notes': {6: 'menu ما ترجع شي: تطبع وبس، وبعدها نرجع لـmain.'}},
    'q36_variant': {'title': 'نفس فخ سؤال 36 بأرقام ثانية', 'src': 'سؤال جديد',
                   'notes': {}},
    # ── الكلاسات ──
    'oop_course': {'title': 'objectين من نفس الكلاس', 'src': 'الكلاسات ش30',
                   'notes': {10: 'الكلاس ما ينحجز له شي. اللي ينحجز هو الـobjects: كل واحد بصناديقه.',
                             11: 'النقطة توصلك لصندوق داخل object معيّن: `course1.courseName`.'}},
    'oop_display': {'title': 'نفس الدالة، object مختلف', 'src': 'الكلاسات ش33 و34',
                   'notes': {11: 'داخل display نكتب `courseName` بدون نقطة، ويقصد صندوق الـobject اللي انتنادت عليه.'}},
    'oop_getset': {'title': 'getter و setter', 'src': 'الكلاسات ش49 و50',
                   'notes': {27: 'الـattributes هنا private: main ما تقدر تكتب `course1.hours = 3`. تمر عن طريق الدوال العامة.',
                             21: 'الـsetter ياخذ القيمة من برا ويحطها في الصندوق الخاص.',
                             15: 'الـgetter يرجّع نسخة من القيمة وما يغيّر شي.'}},
    'oop_ctor':   {'title': 'الـconstructor يشتغل لحاله', 'src': 'الكلاسات ش59 و60',
                   'notes': {26: 'القيم ("CSC115", 3): نص ثم رقم، تطابق `Course(string n, int h)`، فهو اللي يشتغل.'}},
    'oop_copy':   {'title': '`myClock = yourClock` تنسخ', 'src': 'الكلاسات ش89 بتعديل',
                   'notes': {29: 'بعد النسخ كل واحد صندوق مستقل: اللي يصير لواحد ما يوصل الثاني.'}},
    'oop_array':  {'title': 'مصفوفة objects', 'src': 'الكلاسات ش70 لين 72',
                   'notes': {31: 'الرقم بين الأقواس يختار الـobject، والنقطة بعده تنادي دالته: `empArray[i].printInfo()`.'}},
    'oop_account': {'title': 'كلاس Account كامل', 'src': 'الكلاسات ش61 لين 63',
                   'notes': {42: 'بدون قيم، فاشتغل الـdefault constructor.',
                             43: 'قيمتين (رقم ورقم)، فاشتغل الـconstructor اللي ياخذ باراميترين.'}},
    'oop_clock':  {'title': 'Clock: دالة تنادي دالة', 'src': 'الكلاسات ش81 لين 83',
                   'notes': {}},
    'oop_rect411': {'title': 'Rectangle خطوة خطوة', 'src': 'فاينل 411',
                   'notes': {25: '`Rectangle rect,rect1;` تسوي objectين، فالـconstructor بيشتغل مرتين: مرة لـrect ومرة لـrect1.',
                             28: 'rect1 ما أحد غيّره بعد الـconstructor: width = 1 و height = 2.'}},
    'oop_alpha412': {'title': 'Alpha خطوة خطوة', 'src': 'فاينل 412',
                   'notes': {23: 'بدون قيم، فاشتغل `Alpha()`.',
                             24: 'قيمتين، فاشتغل `Alpha(int, int)` و a = 1، b = 2.'}},
    'oop_test422': {'title': 'Test: أي constructor يشتغل؟', 'src': 'فاينل 422',
                   'notes': {21: '`Test t1;` بدون قيم، فاشتغل `Test()`.',
                             22: "'A' حرف و 6 رقم: الترتيب (char, int) يطابق `Test(char x, int y)` بس."}},
    'oop_car422': {'title': 'Car: نسخ object ثم تعديله', 'src': 'فاينل 422',
                   'notes': {23: 'setColor تغيّر c2 بس. c1 باقي Black.'}},
}

STR_PRESETS = ['Welcome', 'CSC115', 'programming', 'HappyDay', 'fun day', 'ABCBC', 'Hello there', 'TimJohn']

from ideas_core import IDEAS  # noqa: E402

TRAPS = [
 ('pre', '`x++` تستخدم القيمة القديمة، و`++x` تزيد أول.', '`int x = 5; cout << x++;` يطبع 5'),
 ('pre', 'قسمة int تشيل الكسر، و`%` باقي القسمة.', '`7 / 2` = 3، `7 % 2` = 1'),
 ('s1', 'أول خانة رقمها 0، وآخر خانة `length() - 1`.', '`"fun day"[4]` هي `d`'),
 ('s1', 'المسافة والأرقام حروف تنحسب.', '`"Final Exam".length()` = 10'),
 ('s2', 'الحرف داخل عملية حسابية يصير رقم.', '`cout << \'C\' + 1;` يطبع 68'),
 ('s3', '`+` من اليسار، وأول جمع لازم فيه string.', '`"a" + "b" + s1` غلط'),
 ('s4', 'شرط الحرف الكبير يحتاج `&&`.', '`c >= \'A\' && c <= \'Z\'`'),
 ('s5', 'رقم substr الثاني عدد حروف.', '`"Welcome".substr(3, 2)` = `"co"`'),
 ('s5', 'find ترجع الرقم من بداية النص، وpos داخلة، و-1 إذا ما لقت.', '`"programming".find(\'m\', 7)` = 7'),
 ('s5', 'substr و find ما يغيّرون النص.', '`s.substr(0, 3);` لحالها ما تسوي شي'),
 ('s6', 'replace ممكن تطوّل النص بعد.', '`"ABCBC".replace(3, 1, "AB")` = `"ABCABC"`'),
 ('s7', 'cin يوقف عند المسافة.', '`Tim John` → `"Tim"`'),
 ('pre', 'switch بدون break يكمل للي تحته.', '`"FinalExam"`: 2 → 4 → 20 → 21'),
 ('f2', 'ceil تطلع فوق و floor تنزل تحت، حتى مع السالب.', '`ceil(-22.9)` = -22'),
 ('f3', 'toupper ترجع رقم.', '`cout << toupper(\'a\');` يطبع 65'),
 ('f4', 'return تنهي الدالة، والقيمة تتحول لنوع الدالة.', '`int f() { return 7.9; }` ترجع 7'),
 ('f5', 'void ما تنحط في cout ولا بعد =.', '`cout << show(\'2\', 1);` غلط'),
 ('f5', 'int يدخل مكان float عادي.', '`smallest(a, b, 3)` صحيحة'),
 ('f7', 'الباراميتر نسخة.', '`f1(a, b)` ما تغيّر b حقت main'),
 ('f8', 'المصفوفة بالعنوان، وعنصرها لحاله نسخة.', '`modify(5, array, array[2])`'),
 ('f10', 'الباراميتر أو المحلي بنفس الاسم يغطي العام.', 'سؤال 36: `0 0 0 2`'),
 ('f10', 'الدالة ما تشوف محلي main.', 'سؤال 30: `2 3 8 5`'),
]

# reference card: (name, what, example, idea)
REFERENCE = [
 ('النصوص', [
   ('`s[i]` و `s.at(i)`', 'الحرف اللي في الخانة i', '`"Welcome".at(5)` → `m`', 's2'),
   ('`s.length()`', 'عدد الحروف كلها', '`"fun day".length()` → 7', 's1'),
   ('`s.substr(pos, len)`', 'نص جديد من pos طوله len', '`"Welcome".substr(3, 2)` → `"co"`', 's5'),
   ('`s.find(x)`', 'أول مكان لـx، أو -1', '`"Welcome".find("e")` → 1', 's5'),
   ('`s.find(x, pos)`', 'أول مكان لـx من pos وطالع', '`"Welcome".find("e", 2)` → 6', 's5'),
   ('`s.replace(pos, n, str)`', 'تشيل n حروف وتحط str', '`"Welcome"` → `"We*****me"`', 's6'),
   ('`s.insert(pos, str)`', 'تضيف str قبل الخانة pos', '`"Welcome"` → `"Welxxxcome"`', 's6'),
   ('`s1.swap(s2)`', 'تبدّل النصين', '`"Hello"` ↔ `"World"`', 's6'),
   ('`s1 + s2`', 'تلزق، وطرف واحد على الأقل string', '`"Hello" + str2` صح', 's3'),
   ('`getline(cin, s)`', 'تقرأ السطر كامل', '`Tim John` → `"Tim John"`', 's7'),
 ]),
 ('الدوال الجاهزة', [
   ('`pow(x, y)`', 'x أس y', '`pow(2, 3)` → 8', 'f2'),
   ('`sqrt(x)`', 'الجذر', '`sqrt(4.0)` → 2', 'f2'),
   ('`abs(x)` و `fabs(x)`', 'القيمة المطلقة (int و float)', '`fabs(-5.67)` → 5.67', 'f2'),
   ('`ceil(x)`', 'تطلع لأقرب عدد صحيح فوق', '`ceil(-22.9)` → -22', 'f2'),
   ('`floor(x)`', 'تنزل لأقرب عدد صحيح تحت', '`floor(-22.9)` → -23', 'f2'),
   ('`cos(x)` و `exp(x)`', 'جيب التمام، و e أس x', '`exp(1.0)` → 2.71828', 'f2'),
   ('`islower(c)` و `isupper(c)`', 'صح أو خطأ', '`isupper(\'t\')` → false', 'f3'),
   ('`tolower(c)` و `toupper(c)`', 'ترجع رقم الحرف الجديد', '`toupper(\'a\')` → 65', 'f3'),
 ]),
]

# ───────────────────────────── the other chapters, in the order they are studied ─────────────────────────────
from lessons_loops import TAGS_LOOPS, GLOSSARY_LOOPS, TRAPS_LOOPS, REFERENCE_LOOPS  # noqa: E402
from lessons_arrays import TAGS_ARRAYS, GLOSSARY_ARRAYS, TRAPS_ARRAYS, REFERENCE_ARRAYS  # noqa: E402
from lessons_oop import TAGS_OOP, GLOSSARY_OOP, TRAPS_OOP, REFERENCE_OOP  # noqa: E402
from ideas_loops import IDEAS_LOOPS  # noqa: E402
from ideas_arrays import IDEAS_ARRAYS  # noqa: E402
from ideas_oop import IDEAS_OOP  # noqa: E402
TAGS.update(TAGS_LOOPS)
TAGS.update(TAGS_ARRAYS)
TAGS.update(TAGS_OOP)
GLOSSARY = GLOSSARY_LOOPS + GLOSSARY_ARRAYS + GLOSSARY + GLOSSARY_OOP
IDEAS = IDEAS[:1] + IDEAS_LOOPS + IDEAS_ARRAYS + IDEAS[1:] + IDEAS_OOP          # IDEAS[0] is "before you start"
_pre = [t for t in TRAPS if t[0] == 'pre']
TRAPS = _pre + TRAPS_LOOPS + TRAPS_ARRAYS + [t for t in TRAPS if t[0] != 'pre'] + TRAPS_OOP
REFERENCE = [REFERENCE_LOOPS, REFERENCE_ARRAYS] + REFERENCE + [REFERENCE_OOP]
