# -*- coding: utf-8 -*-
"""Questions: Functions ideas and Functions bank."""
from qlib import mcq, trace, table, write, fill, bank

# ───────────────────────────── f1 ─────────────────────────────
trace('f1_q1', 'f1', 1, 'وش يطبع؟',
      [('11 27', 'f(3) = 2×3 + 5 = 11. بعدها f(11) = 2×11 + 5 = 27.', None),
       ('11 11', 'f(y) تحسب من جديد بـ y = 11.', 'nested'),
       ('6 11', 'الدالة ترجع 2x + 5 كاملة، مو 2x بس.', 'calc'),
       ('11 22', 'لا تنسى + 5 في المرة الثانية.', 'calc')],
      0, {'t': 'out'},
      code='int f(int x) {\n    return 2 * x + 5;\n}\nint main() {\n    int y = f(3);\n    cout << y << " " << f(y);\n}')

mcq('f1_q2', 'f1', 1, 'أي دالة **ما** ترجع قيمة؟',
    [('int max(int a, int b)', 'نوعها int، فترجع رقم.', 'void_use'),
     ('float average(float sum, int count)', 'نوعها float، فترجع رقم.', 'void_use'),
     ('void printLetter(char letter)', 'void تعني ما ترجع شي.', None),
     ('char getGrade(float score)', 'نوعها char، فترجع حرف.', 'void_use')],
    2, {'t': 'manual', 'why': 'void is the only no-value return type'},
    en='Which function does not return a value?')

# ───────────────────────────── f2 ─────────────────────────────
mcq('f2_q1', 'f2', 2, 'إذا `x = -22.9`، أي واحد يعطي 23.0؟',
    [('ceil(fabs(x))', 'fabs أول: 22.9. بعدها ceil تطلع لـ23.', None),
     ('fabs(x)', 'تعطي 22.9 بس.', 'ceil_floor'),
     ('floor(fabs(x))', 'floor تنزل لـ22.', 'ceil_floor'),
     ('~None of the above.', '(a) تعطي 23.', 'ceil_floor')],
    0, {'t': 'value', 'harness': 'double x = -22.9;\ncout << (@@);', 'target': '23',
        'opts': ['ceil(fabs(x))', 'fabs(x)', 'floor(fabs(x))', None], 'meta': {3: 'none'}},
    body=True, src='فاينل 422 س11', en='Given that x = -22.9, which of the following will produce a value of 23.0?')

trace('f2_q2', 'f2', 2, 'وش يطبع؟',
      [('-2 -3 2.5 16', 'ceil تطلع فوق (-2)، floor تنزل تحت (-3)، fabs تشيل السالب، و 2⁴ = 16.', None),
       ('-3 -2 2.5 16', 'مع السالب: فوق تعني أقرب للصفر. ceil(-2.5) = -2.', 'ceil_neg'),
       ('-2 -3 -2.5 16', 'fabs ترجع قيمة موجبة.', 'ceil_floor'),
       ('-2 -3 2.5 8', 'pow(2, 4) = 2×2×2×2 = 16.', 'calc')],
      0, {'t': 'out'}, body=True,
      code='cout << ceil(-2.5) << " " << floor(-2.5) << " "\n     << fabs(-2.5) << " " << pow(2, 4);')

# ───────────────────────────── f3 ─────────────────────────────
trace('f3_q1', 'f3', 2, 'وش يطبع؟',
      [('66 B q', 'toupper ترجع رقم (66) و cout يطبعه رقم. d نوعها char فتنطبع B. و static_cast تحوّل q لحرف.', None),
       ('B B q', '`cout << toupper(c)` يطبع رقم، لأن toupper ترجع int.', 'toupper_int'),
       ('66 66 113', 'd نوعها char، فالرقم انحفظ فيها كحرف B. و static_cast تطبع حرف.', 'toupper_int'),
       ('B B Q', 'tolower تحوّل Q إلى q، و toupper ترجع رقم.', 'toupper_int')],
      0, {'t': 'out'}, body=True,
      code="char c = 'b';\nchar d = toupper(c);\ncout << toupper(c) << \" \" << d << \" \"\n     << static_cast<char>(tolower('Q'));")

trace('f3_q2', 'f3', 1, 'وش يطبع؟',
      [('2', 'الصغيرة: a و c. الحرف B كبير، و 3 رقم.', None),
       ('3', 'الرقم 3 مو حرف صغير.', 'else_branch'),
       ('1', 'c صغيرة بعد.', 'calc'),
       ('4', 'islower تعد الصغيرة بس.', 'else_branch')],
      0, {'t': 'out'}, body=True,
      code='string s = "aB3c";\nint n = 0;\nfor (int i = 0; i < s.length(); i++)\n    if (islower(s[i]))\n        n++;\ncout << n;')

# ───────────────────────────── f4 ─────────────────────────────
trace('f4_q1', 'f4', 2, 'وش يطبع؟',
      [('1', 'المجموع -1، سالب، فيرجع -(-1) = 1.', None),
       ('-1', 'الشرط s >= 0 خطأ، فينفذ else ويرجع (-s).', 'return_ends'),
       ('9', 'm + n = 4 + (-5) = -1.', 'calc'),
       ('0', 'ما فيه شي يصفّر القيمة.', 'calc')],
      0, {'t': 'out'}, src='ميد 2 (2019) س4',
      code='int a(int, int);\nint main() {\n    cout << a(4, -5);\n    return 0;\n}\nint a(int m, int n) {\n    int s = m + n;\n    if (s >= 0)\n        return s;\n    else\n        return (-s);\n}')

trace('f4_q2', 'f4', 3, 'وش يطبع؟',
      [('3 7 3', 'a / b بين int فتطلع 3. cut ترجع int فـ7.9 تصير 7. و 7.0 تتحول لـint 7 أول، فتطلع 3.', None),
       ('3.5 7.9 3.5', 'القسمة بين int، والنوع int يقص الكسر.', 'int_div'),
       ('3 7.9 3.5', 'cut نوعها int فترجع 7. والباراميتر a نوعه int، فـ7.0 تصير 7.', 'ret_type'),
       ('3.5 7 3.5', 'a / b بين int تطلع 3 قبل ما ترجع.', 'int_div')],
      0, {'t': 'out'},
      code='float half(int a, int b) {\n    return a / b;\n}\nint cut(float x) {\n    return x;\n}\nint main() {\n    cout << half(7, 2) << " " << cut(7.9) << " " << half(7.0, 2);\n}')

# ───────────────────────────── f5 ─────────────────────────────
mcq('f5_q1', 'f5', 2, 'الدالة `void func(string s, float num)`. أي نداء صحيح؟',
    [('func(2.0, "4.2");', 'الترتيب مقلوب: أول قيمة لازم string.', 'arg_order'),
     ('func(abc, 2.0);', 'abc اسم متغير مو معرّف. لو كانت "abc" بين علامات كان صح.', 'arg_type'),
     ('cout << func("2.0", 3.0);', 'النداء نفسه صحيح، بس func نوعها void فما ينطبع شي.', 'void_use'),
     ('~None', 'كل خيار فيه غلطة.', None)],
    3, {'t': 'compile', 'harness': '#include <iostream>\n#include <string>\nusing namespace std;\nvoid func(string s, float num) {}\nint main() {\n  @@\n}',
        'opts': ['func(2.0, "4.2");', 'func(abc, 2.0);', 'cout << func("2.0", 3.0);', None], 'meta': {3: 'none'}},
    src='فاينل 422 (نموذج 7)', en='Given the function header: void func(string s, float num), which of the following is a valid call to the function func?')

mcq('f5_q2', 'f5', 2, 'الدالة `void smallest(float num1, float num2, float num3)`. أي نداء صحيح؟',
    [('result = smallest(5.0, b, c);', 'smallest نوعها void، ما ترجع قيمة تنحفظ.', 'void_use'),
     ('smallest(b, 3.0);', 'تبي ثلاث قيم، وهنا اثنتين.', 'arg_count'),
     ('smallest(a, b, 3);', 'ثلاث قيم، و a و 3 int يتحولون لـfloat عادي.', None),
     ('~None of the above', '(c) صحيحة: int يدخل مكان float.', 'int_float')],
    2, {'t': 'compile', 'harness': '#include <iostream>\nusing namespace std;\nvoid smallest(float num1, float num2, float num3) {}\nint main() {\n  int a = 2, result;\n  float b = 1.5, c = 3.75;\n  @@\n}',
        'opts': ['result = smallest(5.0, b, c);', 'smallest(b, 3.0);', 'smallest(a, b, 3);', None], 'meta': {3: 'none'}},
    code='int a = 2, result;\nfloat b = 1.5, c = 3.75;', src='فاينل 422 س29',
    en='Which of the following statements is a valid calling for the function smallest?')

trace('f5_q3', 'f5', 2, 'وش يطبع؟',
      [('12', 'فيه ثلاث نداءات، مو واحد.', 'nested'),
       ('3', 'من الداخل: 24 → 12 → 6 → 3.', None),
       ('6', 'فيه ثلاث نداءات، مو اثنين.', 'nested'),
       ('~None of the above', 'الجواب 3 موجود.', 'nested')],
      1, {'t': 'out'}, src='فاينل 422 س31 (نموذج 7)',
      code='int stn(int a) {\n    return a / 2;\n}\nint main() {\n    cout << stn(stn(stn(24)));\n}')

# ───────────────────────────── f6 ─────────────────────────────
mcq('f6_q1', 'f6', 1, 'الدالة `int sum(int n1, int n2)` مكتوبة بعد main. أي سطر prototype صحيح؟',
    [('int sum(int n1, int n2)', 'الـprototype لازم ينتهي بـ;.', 'proto'),
     ('int sum(int, int);', 'الأسماء مو لازمة في الـprototype، المهم الأنواع و ;.', None),
     ('sum(int n1, int n2);', 'ناقص نوع الرجوع int.', 'proto'),
     ('int sum(n1, n2);', 'لازم تكتب نوع كل باراميتر.', 'proto')],
    1, {'t': 'compile', 'harness': '#include <iostream>\nusing namespace std;\n@@\nint main() { cout << sum(1, 2); }\nint sum(int n1, int n2) { return n1 + n2; }',
        'opts': ['int sum(int n1, int n2)', 'int sum(int, int);', 'sum(int n1, int n2);', 'int sum(n1, n2);']})

mcq('f6_q2', 'f6', 2, 'من وين نقدر ننادي `func_one`؟',
    [('من main بس', 'func_two بعد تقدر، لأن الـprototype فوق الاثنين.', 'scope'),
     ('من func_two بس', 'main بعد تقدر، لأن الـprototype قبلها.', 'scope'),
     ('من main و func_two', 'الدالة تنشاف من سطر الـprototype حقها لين آخر البرنامج.', None),
     ('ولا مكان، لأنها مكتوبة بعد main', 'الـprototype حل هالمشكلة.', 'proto')],
    2, {'t': 'compile_ok', 'program': '#include <iostream>\nusing namespace std;\nint z;\nvoid func_one(float x, int y);\nvoid func_two(int s, char r);\nint main() { func_one(1, 2); }\nvoid func_one(float x, int y) { }\nvoid func_two(int s, char r) { func_one(1, 2); }'},
    code='int z;\nvoid func_one(float x, int y);\nvoid func_two(int s, char r);\nint main() { }\nvoid func_one(float x, int y) { }\nvoid func_two(int s, char r) { }',
    src='فاينل 422 س19 (كان صح وخطأ)')

# ───────────────────────────── f7 ─────────────────────────────
mcq('f7_q1', 'f7', 1, 'وش قيم x و y بعد ما ينفذ الكود؟',
    [('x = 5, y = 5', 'generate ترجع ضعف القيمة، و y تحفظها.', 'calc'),
     ('x = 5, y = 10', 'num نسخة من x، فـx تبقى 5. و y تاخذ اللي رجع: 10.', None),
     ('x = 10, y = 5', 'x ما تتغير، و y تاخذ القيمة الراجعة.', 'copy_param'),
     ('x = 10, y = 10', 'num نسخة. تغييرها ما يوصل x.', 'copy_param')],
    1, {'t': 'out', 'opt_out': ['5 5', '5 10', '10 5', '10 10'],
        'run': 'int generate(int num) {\n    num *= 2;\n    return num;\n}\nint main() {\n    int x = 5, y;\n    y = generate(x);\n    cout << x << " " << y;\n}'},
    src='فاينل 422 س3 (نموذج 7)', en='What are the values of x and y after the following code executes?',
    code='int generate(int num) {\n    num *= 2;\n    return num;\n}\nint main() {\n    int x = 5, y;\n    y = generate(x);\n}')

trace('f7_q2', 'f7', 2, 'وش يطبع؟',
      [('11 1 22', 'داخل الدالة n نسخة صارت 11 وانطبعت. n في main باقية 1. والراجع 22.', None),
       ('11 11 22', 'n في الدالة نسخة، فـn في main ما تتغير.', 'copy_param'),
       ('11 1 2', 'الدالة ترجع n * 2 بعد ما صارت 11.', 'calc'),
       ('1 1 22', 'الدالة تطبع n بعد ما زادت 10.', 'copy_param')],
      0, {'t': 'out'},
      code='int addTen(int n) {\n    n = n + 10;\n    cout << n << " ";\n    return n * 2;\n}\nint main() {\n    int n = 1;\n    int r = addTen(n);\n    cout << n << " " << r;\n}')

# ───────────────────────────── f8 ─────────────────────────────
trace('f8_q1', 'f8', 2, 'وش يطبع؟',
      [('2 4 6 8 10', 'اللوب `<= size` يضاعف 6 خانات، والطباعة `<= 5` تطبع 6.', 'loop_bound'),
       ('1 2 3 4 5', 'المصفوفة تنرسل بعنوانها، فالتضاعف يبقى.', 'array_ref'),
       ('2 4 6 8 10 12', 'تضاعفت الخانات 0 لين 5، وانطبعت ستة أرقام.', None),
       ('1 2 3 4 5 6', 'المصفوفة ما تنسخ، الدالة غيّرت الأصل.', 'array_ref')],
      2, {'t': 'out'}, src='فاينل 422 س26', lab='q26_modify',
      code='void modify(int size, int list[], int num) {\n  int index;\n  for (index = 0; index <= size; index++)\n    list[index] = list[index] * 2;\n  num = num + 9;\n}\nint main() {\n  int array[] = {1, 2, 3, 4, 5, 6, 7, 8};\n  modify(5, array, array[2]);\n  for (int i = 0; i <= 5; i++)\n    cout << array[i] << " ";\n}')

trace('f8_q2', 'f8', 3, 'وش يطبع؟',
      [('100 2 5', 'arr عنوان a، فـa[0] صارت 100. و x نسخة كل مرة، فلا b ولا a[1] تتغيّر.', None),
       ('100 100 100', 'x باراميتر عادي، يعني نسخة.', 'copy_param'),
       ('1 2 5', 'المصفوفة تنرسل بعنوانها، فـa[0] تغيّرت.', 'array_ref'),
       ('100 100 5', 'a[1] انرسلت لحالها، فانسخت.', 'element_copy')],
      0, {'t': 'out'},
      code='void change(int arr[], int x) {\n    arr[0] = 100;\n    x = 100;\n}\nint main() {\n    int a[3] = {1, 2, 3};\n    int b = 5;\n    change(a, b);\n    change(a, a[1]);\n    cout << a[0] << " " << a[1] << " " << b;\n}')

# ───────────────────────────── f9 ─────────────────────────────
_SCOPE = '#include <iostream>\nusing namespace std;\nvoid func_1(int a, float second);\nvoid func_2(int one, char a);\nint main() {\n  int localvar;\n  %s\n}\nvoid func_1(int a, float second) {\n  int onelocal;\n  %s\n}\nvoid func_2(int one, char a) {\n  int localvar;\n  %s\n}'
table('f9_q1', 'f9', 2, 'على مثال الشرائح: مين يشوف مين؟',
      'void func_1(int a, float second);\nvoid func_2(int one, char a);\nint main() {\n    int localvar;\n}\nvoid func_1(int a, float second) {\n    int onelocal;\n}\nvoid func_2(int one, char a) {\n    int localvar;\n}',
      [('main تشوف `onelocal`؟', ['نعم', 'لا'], 'لا', 'onelocal محلي في func_1.'),
       ('func_1 تشوف `localvar` اللي في main؟', ['نعم', 'لا'], 'لا', 'محلي main ما يطلع برا main.'),
       ('func_1 تقدر تنادي `func_2`؟', ['نعم', 'لا'], 'نعم', 'الدالة تنشاف من الـprototype لين آخر البرنامج.'),
       ('func_2 تشوف `second`؟', ['نعم', 'لا'], 'لا', 'second باراميتر في func_1 بس.'),
       ('`a` في func_1 هي نفسها `a` في func_2؟', ['نعم', 'لا'], 'لا', 'نفس الاسم في دالتين = متغيرين مختلفين.')],
      {'t': 'compile_rows', 'rows': [
          _SCOPE % ('onelocal = 1;', '', ''),
          _SCOPE % ('', 'localvar = 1;', ''),
          _SCOPE % ('', 'func_2(1, \'c\');', ''),
          _SCOPE % ('', '', 'second = 1;'),
          None]})

mcq('f9_q2', 'f9', 1, 'ليش هالبرنامج ما يشتغل (compile error)؟',
    [('num1 باراميتر في one، فما تنشاف في main', 'الباراميتر ينشاف داخل دالته بس.', None),
     ('لازم الـprototype يكون بدون أسماء', 'الأسماء في الـprototype عادي.', 'proto'),
     ('لازم one تنكتب كاملة قبل main', 'الـprototype يكفي.', 'proto'),
     ('num2 ما انستخدمت داخل one', 'عادي باراميتر ما ينستخدم.', 'scope')],
    0, {'t': 'compile_error', 'contains': 'num1',
        'program': '#include <iostream>\nusing namespace std;\nvoid one(int num1, float num2);\nint main() {\n    cout << num1;\n}\nvoid one(int num1, float num2) {\n    cout << num1;\n}'},
    code='void one(int num1, float num2);\nint main() {\n    cout << num1;\n}\nvoid one(int num1, float num2) {\n    cout << num1;\n}')

# ───────────────────────────── f10 ─────────────────────────────
table('f10_q1', 'f10', 3, 'قيمة `a` (المعرّفة في السطر 5) **بعد** تنفيذ كل سطر:',
      ' 1 #include <iostream>\n 2 using namespace std;\n 3 void f1(int a);\n 4 void f2();\n 5 int a = 3;\n 6 int main()\n 7 {\n 8   f2();\n 9   for (int i = 0; i < 2; i++)\n10   {\n11     f1(a);\n12   }\n13   a = a + 2;\n14 }\n15 void f1(int a) {\n16   a++;\n17 }\n18 void f2() {\n19   a = 0;\n20 }',
      [('بعد السطر 8', ['0', '3', '1'], '0', 'f2 ما عندها a خاصة، فتصفّر العامة.'),
       ('بعد السطر 11 (أول مرة)', ['0', '1', '4'], '0', 'f1 عندها باراميتر اسمه a. a++ تزيد النسخة، والعامة تبقى 0.'),
       ('بعد السطر 11 (ثاني مرة)', ['0', '1', '2'], '0', 'نفس الشي: النسخة تزيد وتختفي.'),
       ('بعد السطر 13', ['2', '3', '4'], '2', 'main ما عندها a خاصة: 0 + 2 = 2.')],
      {'t': 'trace_global', 'lab': 'q36_global_a', 'var': 'a', 'rows': [(8, 1), (11, 1), (11, 2), (13, 1)]},
      src='فاينل 422 س36', lab='q36_global_a',
      en='The variable a (declared and initialized in line 5) changes during execution. Identify its values AFTER the execution of the following indicated line.')

table('f10_q1v', 'f10', 3, 'نفس فخ سؤال 36 بأرقام ثانية. قيمة `a` (المعرّفة في السطر 5) **بعد** تنفيذ كل سطر:',
      ' 1 #include <iostream>\n 2 using namespace std;\n 3 void f1(int a);\n 4 void f2();\n 5 int a = 4;\n 6 int main()\n 7 {\n 8   f2();\n 9   for (int i = 0; i < 2; i++)\n10   {\n11     f1(a);\n12   }\n13   a = a * 3;\n14   cout << a;\n15 }\n16 void f1(int a) {\n17   a = a + 10;\n18 }\n19 void f2() {\n20   a = 1;\n21 }',
      [('بعد السطر 8', ['1', '4', '11'], '1', 'f2 ما عندها a خاصة، فتغيّر العامة لـ1.'),
       ('بعد السطر 11 (أول مرة)', ['1', '11', '14'], '1', 'f1 عندها باراميتر اسمه a: النسخة تصير 11 وتختفي، والعامة تبقى 1.'),
       ('بعد السطر 11 (ثاني مرة)', ['1', '21', '11'], '1', 'نفس الشي، وكل مرة تنسخ 1 من جديد.'),
       ('بعد السطر 13', ['3', '33', '63'], '3', 'main ما عندها a خاصة: 1 × 3 = 3.')],
      {'t': 'trace_global', 'lab': 'q36_variant', 'var': 'a', 'rows': [(8, 1), (11, 1), (11, 2), (13, 1)]},
      lab='q36_variant')

trace('f10_q2', 'f10', 3, 'وش يطبع؟',
      [('2 3 8 5', 'قبل `int var = 5` الكلام عن العامة: 2 ثم 3. yourFunc تشتغل على العامة: 8. وآخر سطر يطبع المحلية 5.', None),
       ('2 2 10 10', 'myFunc تزيد العامة لأنها ما عندها var خاصة.', 'global_hidden'),
       ('2 3 10 10', 'yourFunc ما تشوف محلي main، تشتغل على العامة (3 + 5).', 'mid_local'),
       ('2 2 10 5', 'myFunc غيّرت العامة لـ3.', 'global_hidden')],
      0, {'t': 'out'}, src='فاينل 422 س30', lab='q30_var',
      code='int var = 2;\nvoid myFunc() {\n  var++;\n}\nint yourFunc() {\n  var += 5;\n  return var;\n}\nint main() {\n  cout << var << " ";\n  myFunc();\n  cout << var << " ";\n  int var = 5;\n  cout << yourFunc() << " ";\n  cout << var << " ";\n}')

trace('f10_q3', 'f10', 3, 'وش يطبع؟',
      [('ABBC', 'ch++ في النداء ترسل A، بس داخل الدالة ++ch تزيد قبل الطباعة.', 'pre_post'),
       ('ABCD', 'كل نداء يطبع حرفين متشابهين: ++ch ثم ch++.', 'pre_post'),
       ('BBDD', 'ch داخل الدالة نسخة، فما تغيّر العامة.', 'same_name'),
       ('BBCC', 'أول مرة ترسل A: يطبع B ثم B. ثاني مرة ترسل B: يطبع C ثم C.', None)],
      3, {'t': 'out'}, src='فاينل 422 س32', lab='q32_char',
      code="char ch = 'A';\nvoid doSomething(char ch) {\n  cout << ++ch;\n  cout << ch++;\n}\nint main() {\n  for (int n = 0; n < 2; n++)\n    doSomething(ch++);\n}")

# ───────────────────────────── Functions bank ─────────────────────────────
trace('fb1', 'f10', 2, 'وش يطبع؟',
      [('12 1', 'x تزيد a + b = 4 كل مرة: 14 ثم 18.', 'calc'),
       ('16 2', 'b في main ما تتغير، باقية 3.', 'copy_param'),
       ('15 3', 'x تزيد 4 مرتين: 10 + 4 + 4 = 18.', 'calc'),
       ('~None of the above', 'المخرج `18 3`: x عامة تتجمع، و b نسخة.', None)],
      3, {'t': 'out', 'out': '18 3'}, src='فاينل 422 س20', lab='q20_f1',
      code='int x = 10;\nvoid f1(int a, int b) {\n  x = x + a + b;\n  b++;\n}\nint main() {\n  int a = 1, b = 3;\n  for (int i = 0; i < 2; i++)\n    f1(a, b);\n  cout << x << " " << b;\n}')

trace('fb2', 'f10', 2, 'نفس السؤال بقيم ثانية. وش يطبع؟',
      [('12 1', 'x تزيد 0 + 1 مرتين: 12. و b في main باقية 1.', None),
       ('13 3', 'b++ تزيد النسخة بس، فالنداء الثاني يرسل 1 بعد.', 'copy_param'),
       ('12 3', 'b في main ما تتغير.', 'copy_param'),
       ('~None of the above', 'الجواب `12 1` موجود.', 'calc')],
      0, {'t': 'out'}, src='فاينل 422 س20 (نموذج 7)',
      code='int x = 10;\nvoid f1(int a, int b) {\n  x = x + a + b;\n  b++;\n}\nint main() {\n  int a = 0, b = 1;\n  for (int i = 0; i < 2; i++)\n    f1(a, b);\n  cout << x << " " << b;\n}')

trace('fb3', 'f2', 3, 'وش يطبع؟',
      [('12 16 23', 'أول نداء flag = 0: 3² + 1 + |4 - 4| = 10.', 'calc'),
       ('12 13 23', 'أول نداء يطلع 10، و ceil(3.2) = 4.', 'ceil_floor'),
       ('10 16 21', '10، ثم 2² + 3 × ceil(3.2) = 4 + 12 = 16، ثم 4² + 1 + |0 - 4| = 21.', None),
       ('10 13 21', 'ceil(3.2) تطلع لـ4 مو 3.', 'ceil_floor')],
      2, {'t': 'out'}, src='فاينل 422 س24',
      code='float secretKey(float num1, float num2, int flag) {\n  if (flag)\n    return pow(num1, num1) + 3 * ceil(num2);\n  return pow(num1, 2) + 1 + fabs(num2 - 4);\n}\nint main() {\n  cout << secretKey(3, 4, 0) << " ";\n  cout << secretKey(2, 3.2, 1) << " ";\n  cout << secretKey(4, 0.0, 0) << " ";\n}')

trace('fb4', 'f8', 3, 'وش يطبع؟',
      [('2 7 7 10 10\n2 5 2 8 2', 'كل خانة تنجمع مع الخانة اللي قبلها بعد ما تعدّلت: 2، 7، 3، 6، 7.', 'calc'),
       ('2 7 3 6 7\n2 5 2 8 2', 'max انحسبت قبل accumulate. و accumulate عدّلت list1 نفسها خانة خانة.', None),
       ('2 7 1 -1 4\n2 5 -4 3 1', 'max فيها الأكبر من القائمتين، مو list1.', 'calc'),
       ('2 7 1 -1 4\n2 5 2 8 2', 'الخانة السابقة تكون تعدّلت قبل ما تنجمع.', 'calc')],
      1, {'t': 'out'}, src='فاينل 422 س27', lab='q27_accumulate',
      code='int maximum(int num1, int num2) {\n  if (num1 > num2)\n    return num1;\n  else\n    return num2;\n}\nvoid accumulate(int x[], int size) {\n  for (int i = 1; i < 5; i++)\n    x[i] = x[i] + x[i-1];\n}\nvoid printArray(const int y[], int size) {\n  for (int i = 0; i < size; i++)\n    cout << y[i] << " ";\n  cout << endl;\n}\nint main() {\n  int list1[] = {2, 5, -4, 3, 1};\n  int list2[] = {-1, 5, 2, 8, 2};\n  int max[5];\n  for (int i = 0; i < 5; i++)\n    max[i] = maximum(list1[i], list2[i]);\n  accumulate(list1, 5);\n  printArray(list1, 5);\n  printArray(max, 5);\n}')

mcq('fb5', 'f4', 2, 'أي ترويسة تنفع للنداء `sumOfAll(y, z, 4.5);`؟',
    [('void sumOfAll(float a, float b, float c)', 'صحيحة، بس فيه خيار ثاني صحيح.', 'void_use'),
     ('float sumOfAll(float list[3])', 'هذي باراميتر واحد، والنداء فيه ثلاث قيم.', 'arg_count'),
     ('float sumOfAll(float a, float b, float c)', 'صحيحة، بس فيه خيار ثاني صحيح.', 'void_use'),
     ('~Both (a) and (c) are correct', 'النداء سطر لحاله، فالدالة تنفع void أو float. المهم ثلاث باراميترات.', None)],
    3, {'t': 'compile', 'harness': '#include <iostream>\nusing namespace std;\n@@ { }\nint main() {\n  float y = 12.0, z = 8.5;\n  sumOfAll(y, z, 4.5);\n}',
        'opts': ['void sumOfAll(float a, float b, float c)', 'float sumOfAll(float list[3])', 'float sumOfAll(float a, float b, float c)', None],
        'meta': {3: 'both:0,2'}},
    code='float y = 12.0, z = 8.5;\nsumOfAll(y, z, 4.5);', src='فاينل 422 س10',
    en='Which of the following statements is a valid function header for the function sumOfAll?')

mcq('fb6', 'f5', 2, 'الدالة `void func(int x, int y)`. أي نداء **غلط**؟',
    [('func(7, 25);', 'رقمين int: صح.', 'arg_type'),
     ('func(x, y);', 'x و y متغيرات int معرّفة في main. وكون أسماءها نفس أسماء الباراميترات عادي.', 'same_name'),
     ('func("7", "25");', 'النص بين علامات تنصيص مزدوجة مو رقم.', None),
     ('func(3 + 4, 25);', 'تقدر ترسل عملية: تنحسب أول (7) وتنرسل.', 'arg_type')],
    2, {'t': 'compile_fail_one', 'harness': '#include <iostream>\nusing namespace std;\nvoid func(int x, int y) {}\nint main() {\n  int x = 7, y = 25;\n  @@\n}',
        'opts': ['func(7, 25);', 'func(x, y);', 'func("7", "25");', 'func(3 + 4, 25);']},
    code='int x = 7, y = 25;', src='فاينل 422 س15 (كان صح وخطأ)')

trace('fb7', 'f10', 3, 'وش يطبع؟',
      [('2 2 4 2', 'myFunc زادت العامة لـ3.', 'global_hidden'),
       ('2 2 4 4', 'myFunc زادت العامة، و yourFunc ما تشوف محلي main.', 'mid_local'),
       ('2 3 4 4', 'yourFunc تشتغل على العامة (3 + 2 = 5)، والمحلية باقية 2.', 'mid_local'),
       ('2 3 5 2', '2، ثم العامة 3، ثم yourFunc تخليها 5، ثم المحلية 2.', None)],
      3, {'t': 'out'}, src='فاينل 422 س30 (نموذج 7)',
      code='int var = 2;\nvoid myFunc() {\n  var++;\n}\nint yourFunc() {\n  var += 2;\n  return var;\n}\nint main() {\n  cout << var << " ";\n  myFunc();\n  cout << var << " ";\n  int var = 2;\n  cout << yourFunc() << " ";\n  cout << var << " ";\n}')

trace('fb8', 'f5', 1, 'وش يطبع؟',
      [('8', 'فيه ثلاث نداءات.', 'nested'),
       ('12', 'كل نداء ينقص 2.', 'nested'),
       ('6', '12 → 10 → 8 → 6.', None),
       ('~None of the above', 'الجواب 6 موجود.', 'nested')],
      2, {'t': 'out'}, src='فاينل 422 س31', lab='stn_nested',
      code='int stn(int a) {\n    return a - 2;\n}\nint main() {\n    cout << stn(stn(stn(12)));\n}')

fill('fb9', 'f5', 2, 'أكمل بسطر واحد: اطبع مجموع a وأكبر الاثنين b و c.',
     'int max(int n1, int n2) {\n  if (n1 > n2)\n    return n1;\n  return n2;\n}\nint sum(int n1, int n2) {\n  return n1 + n2;\n}\nint main() {\n  int a, b, c;\n  cout << "Enter three numbers: ";\n  cin >> a;\n  cin >> b;\n  cin >> c;\n  cout << ______________________;\n}',
     'sum(a, max(b, c))', ['sum(max(b, c), a)'],
     ['max(b, c) داخل sum', 'ما تكتب أنواع داخل النداء', 'سطر واحد بس'],
     ['nested', 'void_use'],
     {'t': 'fill', 'template': 'int max(int n1, int n2) { if (n1 > n2) return n1; return n2; }\nint sum(int n1, int n2) { return n1 + n2; }\nint main() {\n  int a, b, c;\n  cin >> a >> b >> c;\n  cout << @@;\n}',
      'cases': [('1 7 4\n', '8'), ('5 2 9\n', '14')]},
     src='فاينل 422 س33', task_en='Given the functions max and sum, complete the main function and write a single statement that prints the summation of a and the maximum of b and c.')

trace('fb10', 'f4', 1, 'وش يطبع؟',
      [('30', '1 + 4 + 9 + 16 = 30.', None),
       ('10', 'تجمع k × k مو k.', 'calc'),
       ('16', 's تتجمع كل اللفات.', 'calc'),
       ('14', 'الشرط k <= i يشمل 4.', 'loop_bound')],
      0, {'t': 'out'}, src='ميد 2 (2019) س1',
      code='int b(int i) {\n  int k, s = 0;\n  for (k = 1; k <= i; k++)\n    s = s + k * k;\n  return s;\n}\nint main() {\n  cout << b(4);\n  return 0;\n}')

trace('fb11', 'f4', 2, 'وش يطبع؟',
      [('19', 'يجمع الخانات: 8 + 6 + 5 = 19.', None),
       ('568', 'الدالة ترجع p (المجموع)، مو الرقم.', 'calc'),
       ('865', 'ما فيه عكس، فيه جمع.', 'calc'),
       ('13', '8 + 6 + 5 = 19.', 'calc')],
      0, {'t': 'out'}, src='ميد 2 (2019) س5',
      code='int sum(int n1) {\n  int p = 0;\n  while (n1 > 0) {\n    p = p + (n1 % 10);\n    n1 = n1 / 10;\n  }\n  return p;\n}\nint main() {\n  cout << sum(568);\n  return 0;\n}')

trace('fb12', 'f7', 2, 'وش يطبع؟',
      [('5,3', 'التبديل داخل الدالة، والطباعة داخلها بعد.', None),
       ('3,5', 'الطباعة داخل الدالة بعد التبديل.', 'copy_param'),
       ('5,5', 'c حفظت القيمة القديمة قبل التبديل.', 'calc'),
       ('3,3', 'a صارت 5 و b صارت 3.', 'calc')],
      0, {'t': 'out'}, src='ميد 2 (2019) س3',
      code='void e(int, int);\nint main() {\n  e(3, 5);\n  return 0;\n}\nvoid e(int a, int b) {\n  int c;\n  c = a; a = b; b = c;\n  cout << a << "," << b;\n}')

trace('fb13', 'f8', 2, 'وش يطبع؟',
      [('Result is 35', '1×5 + 2×4 + 3×3 + 4×2 + 5×1 = 35.', None),
       ('Result is 15', 'تضرب كل خانة في الخانة المقابلة، مو تجمع وحدة.', 'calc'),
       ('Result is 55', 'c[i] × d[i] مو c[i] × c[i].', 'calc'),
       ('Result is 30', '5 + 8 + 9 + 8 + 5 = 35.', 'calc')],
      0, {'t': 'out'}, src='فاينل 1440–1441',
      code='int whatIsThis(const int c[], const int d[], int p);\nint main() {\n  int x;\n  int a[5] = {1, 2, 3, 4, 5};\n  int b[5] = {5, 4, 3, 2, 1};\n  x = whatIsThis(a, b, 5);\n  cout << "Result is " << x;\n  return 0;\n}\nint whatIsThis(const int c[], const int d[], int p) {\n  int s = 0;\n  for (int i = 0; i < p; i++)\n    s = s + c[i] * d[i];\n  return s;\n}')

write('fb14', 'f4', 2, 'اكتب برنامج فيه دالتين: وحدة تطبع مجموع رقمين، ووحدة ترجع الأكبر.',
      'Write a program in C++ using functions that give addition and maximum of two integers. Hint: void add(int, int); int max(int, int);',
      'Enter first number:10\nEnter second number : -15\nThe sum of 10 and -15 is :-5\nThe largest number is: 10',
      '#include <iostream>\nusing namespace std;\nvoid add(int, int);\nint max(int, int);\nint main() {\n    int a, b;\n    cout << "Enter first number:";\n    cin >> a;\n    cout << "Enter second number : ";\n    cin >> b;\n    cout << "The sum of " << a << " and " << b << " is :";\n    add(a, b);\n    cout << "\\nThe largest number is: " << max(a, b);\n    return 0;\n}\nvoid add(int x, int y) {\n    cout << x + y;\n}\nint max(int u, int v) {\n    if (u > v)\n        return u;\n    return v;\n}',
      ['فيه prototype للدالتين قبل main', 'add نوعها void وتطبع المجموع داخلها', 'max ترجع الأكبر بـ return، وينطبع في main', '`add(a, b);` في سطر لحاله، مو داخل cout'],
      ['void_use', 'proto', 'return_ends'],
      {'t': 'run', 'stdin': '10\n-15\n', 'out': 'Enter first number:Enter second number : The sum of 10 and -15 is :-5\nThe largest number is: 10'},
      src='ميد 2 (2019)',
      explain='الدالتين مختلفتين. `add` تطبع بنفسها، فنوعها `void` وتناديها في سطر لحالها. و `max` ترجّع الأكبر، فنوعها `int` وتناديها داخل `cout`.')

table('fb17', 'f10', 3, 'قيمة `total` **العامة** بعد كل سطر:',
      ' 1 #include <iostream>\n 2 using namespace std;\n 3 int total = 10;\n 4 void add(int total) {\n 5   total = total + 5;\n 6 }\n 7 void addGlobal(int n) {\n 8   total = total + n;\n 9 }\n10 int main() {\n11   add(total);\n12   addGlobal(3);\n13   int total = 1;\n14   addGlobal(total);\n15   total++;\n16 }',
      [('بعد السطر 11', ['10', '15', '5'], '10', 'add عندها باراميتر اسمه total، فتغيّر نسختها بس.'),
       ('بعد السطر 12', ['13', '10', '3'], '13', 'addGlobal ما عندها total خاصة، فتزيد العامة 3.'),
       ('بعد السطر 14', ['14', '2', '13'], '14', 'ترسل المحلية (1)، و addGlobal تزيدها على العامة.'),
       ('بعد السطر 15', ['14', '15', '2'], '14', 'total++ في main بعد السطر 13 تقصد المحلية.')],
      {'t': 'trace_global', 'lab': 'total_global', 'var': 'total', 'rows': [(11, 1), (12, 1), (14, 1), (15, 1)]},
      lab='total_global')

RAISE_X = """#include <iostream>
using namespace std;
int raiseSalaries(float salary[], int size);
int main() {
    float salary[5];
    for (int i = 0; i < 5; i++) {
        cout << "Enter salary " << i + 1 << ": ";
        cin >> salary[i];
    }
    int raised = raiseSalaries(salary, 5);
    cout << "Raised: " << raised << endl;
    cout << "New salaries:";
    for (int i = 0; i < 5; i++)
        cout << " " << salary[i];
    return 0;
}
int raiseSalaries(float salary[], int size) {
    int count = 0;
    for (int i = 0; i < size; i++)
        if (salary[i] < 1500) {
            salary[i] = salary[i] * 1.05;
            count++;
        }
    return count;
}"""
write('fb18', 'f8', 3, 'اكتب دالة `raiseSalaries` تزيد 5% على كل راتب أقل من 1500، وترجّع كم راتب زاد. و main تقرا 5 رواتب وتطبع النتيجة.',
      'Write a function int raiseSalaries(float salary[], int size) that adds 5% to each salary if it is less than 1500, and returns the number of salaries that were raised. In main, read 5 salaries, call the function, then print the number and the new salaries. (6 marks)',
      'Enter salary 1: 1000\nEnter salary 2: 1500\nEnter salary 3: 1400\nEnter salary 4: 3000\nEnter salary 5: 1200\nRaised: 3\nNew salaries: 1050 1500 1470 3000 1260',
      RAISE_X,
      ['الـprototype والترويسة: `int` و `float salary[]` و `int size`',
       'اللوب فيه الشرط `< 1500`، ويغيّر `salary[i]` نفسها',
       'العداد يبدأ 0، والـ`return` بعد اللوب',
       'main تقرا الرواتب بلوب',
       'النداء باسم المصفوفة بدون أقواس: `raiseSalaries(salary, 5)`، وتطبع الرواتب من نفس المصفوفة'],
      ['array_ref', 'loop_bound', 'return_ends', 'proto'],
      {'t': 'run', 'stdin': '1000\n1500\n1400\n3000\n1200\n',
       'out': 'Enter salary 1: Enter salary 2: Enter salary 3: Enter salary 4: Enter salary 5: Raised: 3\nNew salaries: 1050 1500 1470 3000 1260'},
      marks=[1, 2, 1, 1, 1], src='مبني على فاينل 2018 س3',
      explain='الدالة تسوي شغلتين: تغيّر الرواتب، وترجّع العدد. المصفوفة تنرسل بعنوانها، فالرواتب الجديدة توصل main لحالها. والـ`return` للعدد بس.',
      note='مفتاح 2018 كتب الشرط `<= 1500`، والسؤال يقول less than. الصح `<`، فاللي راتبه 1500 ما يزيد.')

GRADE_X = """#include <iostream>
using namespace std;
char getGrade(float score);
int main() {
    float score;
    int passed = 0;
    cout << "Enter score: ";
    cin >> score;
    while (score != -999) {
        char grade = getGrade(score);
        if (grade == 'X')
            cout << "Invalid input!" << endl;
        else
            cout << "Grade = " << grade << endl;
        if (grade != 'X' && grade != 'F')
            passed++;
        cout << "Enter score: ";
        cin >> score;
    }
    cout << "Passed: " << passed;
    return 0;
}
char getGrade(float score) {
    if (score >= 90 && score <= 100)
        return 'A';
    else if (score >= 80 && score < 90)
        return 'B';
    else if (score >= 70 && score < 80)
        return 'C';
    else if (score >= 60 && score < 70)
        return 'D';
    else if (score >= 0 && score < 60)
        return 'F';
    return 'X';
}"""
write('fb19', 'f4', 3, 'اكتب دالة `getGrade` ترجّع حرف التقدير، و main تقرا درجات لين يكتب المستخدم `-999`، وبعدها تطبع كم واحد نجح.',
      "Write a function char getGrade(float score) that returns 'A' (90 to 100), 'B' (80 to less than 90), 'C' (70 to less than 80), 'D' (60 to less than 70), 'F' (0 to less than 60), or 'X' if the score is invalid. The main program keeps reading scores and printing the grade until the user enters -999, then prints how many passed. (6 marks)",
      'Enter score: 85\nGrade = B\nEnter score: 120\nInvalid input!\nEnter score: 47.5\nGrade = F\nEnter score: 90\nGrade = A\nEnter score: -999\nPassed: 2',
      GRADE_X,
      ['الدالة نوعها `char`، ولها prototype قبل main',
       'الشروط فيها `&&`، وما بينها فراغ: 90 تطلع A، و 89.5 تطلع B',
       "الدرجة الغلط ترجّع `'X'`، و main تطبع Invalid input!",
       'تقرا الدرجة قبل اللوب، ومرة ثانية في آخره، واللوب يوقف عند `-999`',
       'العداد يزيد للناجح بس، وينطبع بعد اللوب'],
      ['range_and', 'return_ends', 'ret_type', 'proto'],
      {'t': 'run', 'stdin': '85\n120\n47.5\n90\n-999\n',
       'out': 'Enter score: Grade = B\nEnter score: Invalid input!\nEnter score: Grade = F\nEnter score: Grade = A\nEnter score: Passed: 2'},
      marks=[1, 2, 1, 1, 1], src='مبني على مثال getGrade في الشرائح (ج2 ش7 لين 9)',
      explain='قسّمها اثنين: الدالة تحوّل رقم لحرف بس، ما تطبع ولا تقرا. و main تقرا وتطبع وتكرر. وليش القراءة مرتين؟ عشان أول درجة تنفحص قبل ما تدخل اللوب، فلو كتب `-999` من البداية ما ينحسب شي.')

MATHOPS_X = """#include <iostream>
#include <cmath>
using namespace std;
void mathOps(double n, double r[]);
void print(double n);
int main() {
    double num;
    cout << "Enter a number: ";
    cin >> num;
    print(num);
    return 0;
}
void print(double n) {
    double r[2];
    mathOps(n, r);
    cout << "Square = " << r[0] << endl;
    cout << "Cube = " << r[1] << endl;
}
void mathOps(double n, double r[]) {
    r[0] = pow(n, 2);
    r[1] = pow(n, 3);
}"""
MATHOPS_V = """#include <iostream>
#include <cmath>
using namespace std;
double mathOps(double n, int p);
void print(double n);
int main() {
    double num;
    cout << "Enter a number: ";
    cin >> num;
    print(num);
    return 0;
}
void print(double n) {
    cout << "Square = " << mathOps(n, 2) << endl;
    cout << "Cube = " << mathOps(n, 3) << endl;
}
double mathOps(double n, int p) {
    return pow(n, p);
}"""
write('fb20', 'f8', 2, 'اكتب دالتين: `mathOps` تحسب مربع الرقم ومكعبه، و `print` تناديها وتطبع الاثنين. و main تقرا الرقم وترسله لـ`print`.',
      'Write a function called print: calls mathOps, print the square and cube. Write another function called mathOps: finds the square and cube of a number passed in the parameters (hint: use math functions). In the main method: ask user to input a number, pass this number to the print function.',
      'Enter a number: 5\nSquare = 25\nCube = 125',
      MATHOPS_X,
      ['prototype للدالتين قبل main، ومعهم `#include <cmath>`',
       '`print(num);` في سطر لحالها، لأنها `void`',
       'المصفوفة تنرسل باسمها، بدون `[]`',
       '`mathOps` تعبّي الخانتين، و `print` تطبعهم'],
      ['array_ref', 'void_use', 'proto'],
      {'t': 'run', 'stdin': '5\n', 'out': 'Enter a number: Square = 25\nCube = 125'},
      src='التمرين اللي أرسلته', variants=[MATHOPS_V],
      explain='الدالة ترجّع قيمة وحدة بس، وهنا نبي ثنتين. فـ`print` ترسل مصفوفة فيها خانتين، و `mathOps` تعبّيها. والتعبئة توصل، لأن المصفوفة تنرسل بعنوانها.',
      note='الطريقة الثانية أقصر: `p` هي الأس. تناديها مرة بـ2 تعطيك المربع، ومرة بـ3 تعطيك المكعب.')

bank('fbank', ['m10', 'm15', 'f10_q1', 'fb1', 'm19', 'fb2', 'm20', 'fb7', 'fb17', 'fb3', 'fb4', 'fb8', 'fb10', 'fb11', 'fb12', 'fb13', 'fb5', 'fb6', 'fb9', 'fb14', 'fb20', 'fb18', 'fb19'])
