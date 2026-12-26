# -*- coding: utf-8 -*-
"""Misconception names, glossary, lab titles and notes, traps, reference.

The explanation itself is in ideas_cond.py, ideas_loops.py, ideas_arrays.py, ideas_core.py (before
you start, strings, functions) and ideas_oop.py (classes).
Text uses a tiny markup: `code` for inline code, **bold** for emphasis.
"""

# Named mistakes. Every wrong option points at one of these, and the
# "my mistakes" page groups wrong answers by them.
TAGS = {
    'idx1':        ('يعد من 1 بدل 0', 's1'),
    'space':       ('ينسى إن المسافة والرقم حروف', 's1'),
    'lastidx':     ('يحسب `length()` هو آخر رقم', 's1'),
    'char_num':    ('ينسى إن الحرف في الحساب يصير رقم', 's2'),
    'concat_lr':   ('ينسى إن `+` يمشي من اليسار', 's3'),
    'concat_space':('يحسب `+` تحط مسافة من عندها', 's3'),
    'loop_bound':  ('يغلط في حد اللوب: `<` أو `<=`', 'r2'),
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
    'fallthrough': ('ينسى إن `switch` بدون `break` تكمل', 'c5'),
    'ceil_floor':  ('يخلط بين ceil و floor', 'f2'),
    'ceil_neg':    ('يغلط في ceil و floor مع السالب', 'f2'),
    'nested':      ('ما يبدأ من الدالة اللي جوا', 'f5'),
    'toupper_int': ('ينسى إن toupper ترجع رقم', 'f3'),
    'return_ends': ('ينسى إن return تنهي الدالة', 'f4'),
    'int_div':     ('ينسى إن قسمة int تشيل الكسر', 'pre'),
    'mod':         ('يغلط في `%` (باقي القسمة)', 'pre'),
    'prec':        ('يغلط في ترتيب الحساب: الضرب والقسمة قبل الجمع', 'pre'),
    'fmt':         ('يغلط في شكل الطباعة: سطر جديد أو عدد الخانات', 'pre'),
    'comment':     ('ما يفرق بين اللي ينفذ واللي ما ينفذ في البرنامج', 'pre'),
    'name_type':   ('يغلط في اسم المتغير أو نوعه', 'pre'),
    'ret_type':    ('ينسى إن القيمة تتحول لنوع الدالة', 'f4'),
    'void_use':    ('يستخدم دالة void كأنها ترجع قيمة', 'f5'),
    'arg_type':    ('يغلط في نوع القيمة المرسلة', 'f5'),
    'arg_count':   ('يغلط في عدد القيم المرسلة', 'f5'),
    'arg_order':   ('ينسى إن ترتيب القيم يفرق', 'f5'),
    'int_float':   ('يحسب int ما يدخل مكان float', 'f5'),
    'proto':       ('يغلط في كتابة الـprototype', 'f6'),
    'copy_param':  ('يحسب الدالة تغيّر المتغير اللي انرسل لها', 'f7'),
    'array_ref':   ('ينسى إن المصفوفة تنرسل بعنوانها', 'f8'),
    'element_copy':('يحسب خانة المصفوفة تتغيّر إذا انرسلت لحالها', 'f8'),
    'scope':       ('يحسب المتغير ينشاف برا دالته', 'f9'),
    'same_name':   ('يحسب نفس الاسم يعني نفس المتغير', 'f10'),
    'global_hidden':('ينسى إن المحلي أو الباراميتر يغطي العام', 'f10'),
    'mid_local':   ('يغلط في محلي main اللي انعرّف في الوسط', 'f10'),
    'pre_post':    ('يخلط بين `++x` و `x++`', 'pre'),
    'str_change':  ('ينسى إن `s[i] =` تغيّر النص نفسه', 's2'),
    'find_pos':    ('يتجاهل pos في find', 's5'),
    'range_and':   ("يكتب `'A' <= c <= 'Z'` بدون `&&`", 's4'),
    'calc':        ('غلطة حساب أو تتبع', None),
}

# (word, meaning); a word with no meaning is the heading of the group under it
GLOSSARY_EXAM = [
    ('كلمات تجي في نص السؤال', None),
    ('code segment', 'قطعة من كود'),
    ('output', 'اللي ينطبع على الشاشة. والـ`input` اللي يكتبه المستخدم'),
    ('statement', 'أمر واحد في الكود، وغالبًا آخره `;`'),
    ('declaration', 'السطر اللي تعرّف فيه متغير أو دالة، مثل `int x;`'),
    ('initialize', 'تعطي المتغير أول قيمة له، مثل `int x = 0;`'),
    ('call', 'تنادي الدالة، مثل `f(3);`'),
    ('execute', 'ينفّذ. و `after execution` يعني بعد ما يشتغل الكود'),
    ('body', 'الجسم: الأوامر اللي بين `{ }`'),
    ('valid / invalid', 'صح / غلط'),
    ('illegal', 'ما ينكتب كذا في C++'),
    ('compile error', 'غلطة كتابة تمنع البرنامج يشتغل أصلًا'),
    ('uppercase / lowercase', 'حرف كبير / حرف صغير'),
    ('average', 'المتوسط: المجموع تقسيم العدد'),
    ('until', 'لين. يعني يعيد لين يصير الشي'),
    ('identify', 'حدّد'),
    ('missing', 'ناقص. يعني كمّل الكود'),
    ('specification', 'مواصفات الكلاس: جدول فيه الـattributes والدوال المطلوبة'),
    ('sample run', 'مثال تشغيل: وش كتب المستخدم، ووش طلع له'),
]

GLOSSARY_BASE = [
    ('العمليات', None),
    ('expression', 'عملية لها ناتج، مثل `a + b * 2`'),
    ('operand', 'القيمة اللي تدخل في العملية. في `a + b` هم a و b'),
    ('precedence', 'الأولوية: أي عملية تنحسب قبل'),
    ('integer division', 'قسمة int على int، والكسر يروح'),
    ('remainder', 'باقي القسمة، وعلامته `%`'),
    ('type casting', 'تحويل القيمة لنوع ثاني: implicit لحاله، و explicit أنت تكتبه بـ`static_cast`'),
    ('increment / decrement', '`++` تزيد 1، و `--` تنقص 1. pre قبل المتغير، و post بعده'),
    ('compound assignment', 'اختصار، مثل `x += 3;`'),
    ('الإدخال والطباعة', None),
    ('insertion operator', '`<<` اللي مع `cout`'),
    ('extraction operator', '`>>` اللي مع `cin`'),
    ('escape sequence', 'رمز يبدأ بـ`\\`، مثل `\\n` لسطر جديد'),
    ('manipulator', 'كلمة تغيّر شكل الطباعة، مثل `endl` و `fixed` و `setprecision`'),
    ('prompt message', 'رسالة قبل `cin` تقول للمستخدم وش يكتب'),
    ('whitespace', 'المسافة، والـtab، والسطر الجديد'),
]

GLOSSARY = [
    ('النصوص والدوال', None),
    ('string', 'نص: حروف ورا بعض بين علامتي تنصيص "..."'),
    ('index', 'رقم الخانة في النص أو المصفوفة، يبدأ من 0'),
    ('function', 'دالة: كود له اسم تناديه وقت ما تبي'),
    ('formal parameter', 'المتغير اللي في ترويسة الدالة ويستقبل القيمة'),
    ('actual parameter', 'القيمة اللي ترسلها وقت النداء (ويسمونها argument)'),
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
# here are extra words shown the first time that line runs. A note is written against
# the line's own text, so it cannot end up under another line.
LABS = {
    'salary':     {'title': 'نسخة الباراميتر: updateSalary', 'src': 'الدوال ج2 ش22',
                   'notes': {'s = s + s * 2.5 / 100;': 'هذي `s` نسخة. `salary` اللي في main ما أحد لمسها.'}},
    'swap_e':     {'title': 'تبديل داخل الدالة', 'src': 'ميد 2019 بتعديل',
                   'notes': {'c = a; a = b; b = c;': 'التبديل صار على نسخ الغرفة، مو على `a` و `b` حقت main.'}},
    'larger':     {'title': 'أكثر من return', 'src': 'الدوال ج1 ش20',
                   'notes': {}},
    'power':      {'title': 'ترتيب القيم يفرق: power', 'src': 'الدوال ج2 ش2',
                   'notes': {}},
    'stn_nested': {'title': 'دالة داخل دالة', 'src': 'فاينل 422 س31',
                   'notes': {}},
    'update_array': {'title': 'المصفوفة تنرسل بعنوانها', 'src': 'الدوال ج2 ش24',
                   'notes': {'arr[i] *= 2;': 'يعني التغيير وصل main على طول.'}},
    'q26_modify': {'title': 'مصفوفة، وخانة منها، وحد اللوب', 'src': 'فاينل 422 س26',
                   'notes': {'num = num + 9;': '`num` نسخة من `array[2]`، فتغييرها ما يوصل المصفوفة.'}},
    'q27_accumulate': {'title': 'ترتيب النداءات مع المصفوفات', 'src': 'فاينل 422 س27',
                   'notes': {}},
    'global_x':   {'title': 'متغير عام تغيّره دالة', 'src': 'الدوال ج2 ش41',
                   'notes': {'x++;': '`one` ما عندها `x` خاصة، فـ`x` هنا هي العامة.'}},
    'override_x': {'title': 'محلي وباراميتر يغطون العام', 'src': 'الدوال ج2 ش42',
                   'notes': {'int x = 2;': 'هذي `x` محلية في `one`، تغطي العامة داخلها بس.'}},
    'scope_case4':{'title': 'نفس الاسم في دالتين', 'src': 'الدوال ج2 ش37',
                   'notes': {}},
    'q20_f1':     {'title': 'عام يتجمع وباراميتر نسخة', 'src': 'فاينل 422 س20',
                   'notes': {'b++;': '`b` هنا نسخة حقت `f1`. و `b` اللي في main باقية 3.'}},
    'q30_var':    {'title': 'محلي في وسط main بنفس اسم العام', 'src': 'فاينل 422 س30',
                   'notes': {'int var = 5;': 'من هنا ورايح، `var` في main تقصد المحلية. بس `yourFunc` ما تشوفها.'}},
    'q32_char':   {'title': 'حرف عام وباراميتر بنفس الاسم', 'src': 'فاينل 422 س32',
                   'notes': {'doSomething(ch++);': '`ch++` ترسل القيمة القديمة، وبعدها العام يزيد.'}},
    'q36_global_a': {'title': 'أكبر فخ: باراميتر بنفس اسم العام', 'src': 'فاينل 422 س36',
                   'notes': {}},
    'timjohn':    {'title': 'فصل الاسم: TimJohn', 'src': 'النصوص مثال 3',
                   'notes': {'break;': 'لقى أول حرف كبير بعد الأول، و `i` باقية 3.',
                             'name.insert(i, " ");': '`insert(3, " ")` حطت مسافة قبل الخانة 3.'}},
    'alternate':  {'title': 'حرف وحرف لا', 'src': 'النصوص مثال 2',
                   'notes': {'str2 = str2 + str1[i];': '`+` هنا تلزق الحرف في آخر `str2`.'}},
    'reverse':    {'title': 'طباعة النص معكوس', 'src': 'النصوص مثال 1',
                   'notes': {}},
    'happyday':   {'title': 'المرور على النص وعدّ الحروف', 'src': 'فاينل 422 س21',
                   'notes': {}},
    'str_count':  {'title': 'نص ينرسل لدالة', 'src': 'سؤال مدموج',
                   'notes': {}},
    'total_global': {'title': 'جدول تتبع: total العامة', 'src': 'سؤال جديد',
                   'notes': {'total = total + 5;': '`total` هنا باراميتر `add`، مو العامة.', 'addGlobal(total);': 'من السطر 13، `total` في main تقصد المحلية.'}},
    'mock_twice': {'title': 'جدول تتبع: g العامة', 'src': 'الاختبار التجريبي',
                   'notes': {'g = g * 2;': '`g` هنا باراميتر `twice`، مو العامة.'}},
    'void_menu':  {'title': 'دالة void تنادى مرتين', 'src': 'الدوال ج2 ش18 بتعديل',
                   'notes': {'menu();': '`menu` ما ترجع شي: تطبع وبس، وبعدها نرجع لـmain.'}},
    'q36_variant': {'title': 'نفس فخ سؤال 36 بأرقام ثانية', 'src': 'سؤال جديد',
                   'notes': {}},
    # ── الكلاسات ──
    'oop_course': {'title': 'objectين من نفس الكلاس', 'src': 'الكلاسات ش30',
                   'notes': {'Course course1, course2;': 'الكلاس ما ينحجز له شي. اللي ينحجز هو الـobjects: كل واحد بصناديقه.',
                             'course1.courseName = "CSC 115";': 'النقطة توصلك لصندوق داخل object معيّن: `course1.courseName`.'}},
    'oop_display': {'title': 'نفس الدالة، object مختلف', 'src': 'الكلاسات ش33 و34',
                   'notes': {'cout << courseName << " has " << hours << " hours." << endl;': 'داخل display نكتب `courseName` بدون نقطة، ويقصد صندوق الـobject اللي انتنادت عليه.'}},
    'oop_getset': {'title': 'getter و setter', 'src': 'الكلاسات ش49 و50',
                   'notes': {'Course course1;': 'الـattributes هنا private: main ما تقدر تكتب `course1.hours = 3`. تمر عن طريق الدوال العامة.',
                             'courseName = n;': 'الـsetter ياخذ القيمة من برا ويحطها في الصندوق الخاص.',
                             'return courseName;': 'الـgetter يرجّع نسخة من القيمة وما يغيّر شي.'}},
    'oop_ctor':   {'title': 'الـconstructor يشتغل لحاله', 'src': 'الكلاسات ش59 و60',
                   'notes': {'Course course2("CSC115", 3);': 'أرسلنا نص ثم رقم، وهذا ترتيب باراميتراته.'}},
    'oop_copy':   {'title': '`myClock = yourClock` تنسخ', 'src': 'الكلاسات ش89 بتعديل',
                   'notes': {'myClock = yourClock;': 'بعد النسخ كل واحد صندوق مستقل: اللي يصير لواحد ما يوصل الثاني.'}},
    'oop_array':  {'title': 'مصفوفة objects', 'src': 'الكلاسات ش70 لين 72',
                   'notes': {'empArray[i].printInfo();': 'الرقم بين الأقواس يختار الـobject، والنقطة بعده تنادي دالته: `empArray[i].printInfo()`.'}},
    'oop_account': {'title': 'كلاس Account كامل', 'src': 'الكلاسات ش61 لين 63',
                   'notes': {'Account account1;': 'ما أرسلنا قيم، فاشتغل اللي بدون باراميترات.'}},
    'oop_clock':  {'title': 'Clock: دالة تنادي دالة', 'src': 'الكلاسات ش81 لين 83',
                   'notes': {}},
    'oop_rect411': {'title': 'Rectangle خطوة خطوة', 'src': 'فاينل 411',
                   'notes': {'Rectangle rect,rect1;': 'السطر يسوي objectين، فالـconstructor بيشتغل مرتين: مرة لـ`rect` ومرة لـ`rect1`.',
                             'cout << "area: " << rect1.area();': '`rect1` ما أحد غيّره بعد الـconstructor: `width = 1` و `height = 2`.'}},
    'oop_alpha412': {'title': 'Alpha خطوة خطوة', 'src': 'فاينل 412',
                   'notes': {'Alpha obj1;': 'ما أرسلنا قيم، فاشتغل اللي بدون باراميترات.'}},
    'oop_test422': {'title': 'Test: أي constructor يشتغل؟', 'src': 'فاينل 422',
                   'notes': {'Test t1;': 'ما أرسلنا قيم، فاشتغل اللي بدون باراميترات.',
                             "Test t2('A', 6);": "`'A'` حرف و 6 رقم، وترتيب حرف ثم رقم ما يطابق إلا هذا."}},
    'oop_car422': {'title': 'Car: نسخ object ثم تعديله', 'src': 'فاينل 422',
                   'notes': {'c2.setColor("Blue");': '`setColor` تغيّر `c2` بس، و `c1` باقي Black.'}},
}

STR_PRESETS = ['Welcome', 'CSC115', 'programming', 'HappyDay', 'fun day', 'ABCBC', 'Hello there', 'TimJohn']

from ideas_core import IDEAS  # noqa: E402

TRAPS = [
 ('pre', '`x++` تستخدم القيمة القديمة، و`++x` تزيد أول.', '`int x = 5; cout << x++;` يطبع 5'),
 ('pre', 'قسمة int تشيل الكسر، و`%` باقي القسمة.', '`7 / 2` = 3، `7 % 2` = 1'),
 ('pre', 'الضرب والقسمة والباقي قبل الجمع والطرح.', '`3 + 6 / 4.0 * 3` = 7.5'),
 ('pre', '`fixed << setprecision(2)` يعني خانتين بعد الفاصلة، حتى لو أصفار.', '2.5 تنطبع `2.50`'),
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
 ('f2', 'ceil تطلع فوق و floor تنزل تحت، حتى مع السالب.', '`ceil(-22.9)` = -22'),
 ('f3', 'toupper ترجع رقم.', '`cout << toupper(\'a\');` يطبع 65'),
 ('f4', 'return تنهي الدالة، والقيمة تتحول لنوع الدالة.', '`int f() { return 7.9; }` ترجع 7'),
 ('f5', 'void ما تنحط في cout ولا بعد =.', '`cout << show(\'2\', 1);` غلط'),
 ('f5', 'int يدخل مكان float عادي.', '`smallest(a, b, 3)` صحيحة'),
 ('f7', 'الباراميتر نسخة.', '`void f(int n) { n = 9; }` بعد `f(x);` قيمة x مثل ما هي'),
 ('f8', 'المصفوفة تنرسل بعنوانها، والخانة لحالها نسخة.', '`void f(int a[], int x) { a[0] = 9; x = 9; }` بعد `f(list, list[2]);` تتغيّر `list[0]` بس'),
 ('f10', 'الباراميتر أو المحلي بنفس الاسم يغطي العام.', '`void f1(int a) { a++; }` تزيد نسختها، مو a العامة'),
 ('f10', 'الدالة ما تشوف محلي main.', 'main فيها `int var = 5;`؟ الدالة `void f() { var++; }` تزيد var العامة، مو الـ5'),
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
from lessons_cond import TAGS_COND, GLOSSARY_COND, TRAPS_COND, REFERENCE_COND  # noqa: E402
from lessons_loops import TAGS_LOOPS, GLOSSARY_LOOPS, TRAPS_LOOPS, REFERENCE_LOOPS  # noqa: E402
from lessons_arrays import TAGS_ARRAYS, GLOSSARY_ARRAYS, TRAPS_ARRAYS, REFERENCE_ARRAYS  # noqa: E402
from lessons_oop import TAGS_OOP, GLOSSARY_OOP, TRAPS_OOP, REFERENCE_OOP  # noqa: E402
from ideas_cond import IDEAS_COND  # noqa: E402
from ideas_loops import IDEAS_LOOPS  # noqa: E402
from ideas_arrays import IDEAS_ARRAYS  # noqa: E402
from ideas_oop import IDEAS_OOP  # noqa: E402
TAGS.update(TAGS_COND)
TAGS.update(TAGS_LOOPS)
TAGS.update(TAGS_ARRAYS)
TAGS.update(TAGS_OOP)
GLOSSARY = GLOSSARY_EXAM + GLOSSARY_BASE + GLOSSARY_COND + GLOSSARY_LOOPS + GLOSSARY_ARRAYS + GLOSSARY + GLOSSARY_OOP
IDEAS = IDEAS[:1] + IDEAS_COND + IDEAS_LOOPS + IDEAS_ARRAYS + IDEAS[1:] + IDEAS_OOP          # IDEAS[0] is "before you start"
_pre = [t for t in TRAPS if t[0] == 'pre']
TRAPS = _pre + TRAPS_COND + TRAPS_LOOPS + TRAPS_ARRAYS + [t for t in TRAPS if t[0] != 'pre'] + TRAPS_OOP
REFERENCE = [REFERENCE_COND, REFERENCE_LOOPS, REFERENCE_ARRAYS] + REFERENCE + [REFERENCE_OOP]
