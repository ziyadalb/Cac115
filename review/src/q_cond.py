# -*- coding: utf-8 -*-
"""Questions: the selection chapter (5. Selection), ideas c1 to c5, its bank and its two mock questions.

Ids with _h are questions of homework 2 with other numbers. pre_q2 was in "before you start" and kept its id.
"""
from qlib import mcq, trace, table, write, fill, bank

# ───────────────────────────── c1: الشرط ─────────────────────────────
trace('c1_q1', 'c1', 2, 'وش يطبع؟',
      [('24', '`&&` لازم الاثنين صح، و b مو أكبر من 3. و `||` يكفيها واحد. و a تساوي 5، فـ`!=` خطأ. و c مو صفر، فهي صح.', None),
       ('124', '`&&` لازم الاثنين صح، و 0 مو أكبر من 3.', 'cond_and'),
       ('2', '`if (c)` صح، لأن c مو صفر. حتى السالب.', 'cond_truth'),
       ('234', '`!=` يعني ما يساوي، و a تساوي 5 بالضبط.', 'cond_op')],
      0, {'t': 'out'}, body=True,
      code='int a = 5, b = 0, c = -3;\nif (a > 3 && b > 3)\n    cout << "1";\nif (a > 3 || b > 3)\n    cout << "2";\nif (a != 5)\n    cout << "3";\nif (c)\n    cout << "4";')

mcq('c1_q2', 'c1', 2, 'الزيادة للي راتبه 1000 وفوق، بس أقل من 1500. أي شرط صحيح؟',
    [('salary >= 1000 && salary < 1500', '1000 نفسها داخلة، و 1500 نفسها لا.', None),
     ('salary > 1000 && salary <= 1500', 'هنا 1000 طلعت و 1500 دخلت: بالعكس.', 'cond_op'),
     ('salary >= 1000 || salary < 1500', '`||` يكفيها واحد، فأي راتب يدخل.', 'cond_and'),
     ('1000 <= salary < 1500', 'لازم `&&` بين شرطين. هذي تطلع صح دايم.', 'range_and')],
    0, {'t': 'value', 'target': '1000 1200',
        'harness': 'int s[] = {999, 1000, 1200, 1500, 2000};\nfor (int i = 0; i < 5; i++) {\n    int salary = s[i];\n    if (@@)\n        cout << salary << " ";\n}',
        'opts': ['salary >= 1000 && salary < 1500', 'salary > 1000 && salary <= 1500', 'salary >= 1000 || salary < 1500', '1000 <= salary < 1500']},
    body=True, en='Which condition is true only for salaries that are at least 1000 and less than 1500?')

trace('c1_h5', 'c1', 2, 'وش يطبع؟',
      [('0 1 1', '`x` رقمه 97 و `y` رقمه 66، فـ`x < y` خطأ، ومع `&&` كله خطأ: 0. و C غير c، فالنصين مختلفين: 1. و `x == y` خطأ، و `!` تقلبه: 1.', None),
       ('1 1 1', 'الحرف الصغير رقمه أكبر من الكبير، فـ`x < y` خطأ.', 'char_num'),
       ('0 0 1', 'C الكبيرة غير c، فالنصين مو متساويين.', 'char_num'),
       ('0 1 0', '`x == y` خطأ، و `!` تقلبه لصح.', 'cond_truth')],
      0, {'t': 'out'}, body=True,
      code='char x = \'a\', y = \'B\';\nstring s1 = "Cat", s2 = "cat";\ncout << (x < y && s1 != s2) << " "\n     << (s1 != s2) << " " << !(x == y);',
      src='مبني على الواجب 2 س5')

fill('c1_h13', 'c1', 2, 'العمر الغلط: أقل من 0 أو أكبر من 120. أكمل الشرط.',
     'int age;\ncin >> age;\nif (____________________)\n    cout << "Invalid";\nelse\n    cout << "OK";',
     'age < 0 || age > 120', ['age > 120 || age < 0', '!(age >= 0 && age <= 120)'],
     ['`||` مو `&&`: يكفي واحد منهم', '`<` و `>` بدون `=`، لأن 0 و 120 نفسها صحيحة', 'اسم المتغير مكتوب في الشرطين'], ['cond_and', 'cond_op'],
     {'t': 'fill', 'body': True, 'template': 'int age;\ncin >> age;\nif (@@)\n    cout << "Invalid";\nelse\n    cout << "OK";',
      'cases': [('-1', 'Invalid'), ('0', 'OK'), ('120', 'OK'), ('121', 'Invalid')]},
     task_en='Complete the condition so that the program prints "Invalid" when age is less than 0 or greater than 120.',
     src='مبني على الواجب 2 س13')

mcq('c1_q3', 'c1', 2, 'الدرجة لازم تكون من 0 لين 100. أي شرط يمسك الدرجة **الغلط**؟',
    [('mark < 0 || mark > 100', 'الغلط يا تحت الصفر، يا فوق المية. يكفي واحد.', None),
     ('mark < 0 && mark > 100', 'ما فيه رقم تحت الصفر وفوق المية مع بعض، فعمره ما يصير صح.', 'cond_and'),
     ('mark <= 0 || mark >= 100', '0 و 100 درجات صحيحة، وهذا يمسكها.', 'cond_op'),
     ('mark >= 0 && mark <= 100', 'هذا شرط الدرجة **الصح**.', 'cond_and')],
    0, {'t': 'value', 'target': '-5 120',
        'harness': 'int s[] = {-5, 0, 50, 100, 120};\nfor (int i = 0; i < 5; i++) {\n    int mark = s[i];\n    if (@@)\n        cout << mark << " ";\n}',
        'opts': ['mark < 0 || mark > 100', 'mark < 0 && mark > 100', 'mark <= 0 || mark >= 100', 'mark >= 0 && mark <= 100']},
    body=True, en='A valid mark is from 0 to 100. Which condition is true only for an invalid mark?')

# ───────────────────────────── c2: وش ينفذ ووش ينطّ ─────────────────────────────
_P = ['if (x > 5)\n    cout << "1";\n    cout << "2";',
      'if (x % 2 == 0) {\n    cout << "1";\n    cout << "2";\n}\ncout << "3";',
      'if (x < 3)\n    cout << "1";\nelse\n    cout << "2";\ncout << "3";',
      'if (x > 3)\n    cout << "1";\nif (x > 6)\n    cout << "2";\nelse\n    cout << "3";']
table('c2_q1', 'c2', 2, 'وش تطبع كل قطعة؟',
      'int x = 4;\n' + '\n'.join('// %d\n%s' % (n, p) for n, p in enumerate(_P, 1)),
      [('القطعة 1', ['2', '12', 'ولا شي'], '2', 'بدون أقواس الـ`if` تمسك أول `cout` بس. الثانية برا، حتى لو شكلها داخل.'),
       ('القطعة 2', ['123', '12', '3'], '123', '4 زوجي، فينفذ اللي بين الأقواس. و `cout << "3"` برا، فتنفذ دايم.'),
       ('القطعة 3', ['23', '2', '13'], '23', '4 مو أقل من 3، فراح للـ`else`. وبعدها `cout << "3"` تنفذ دايم.'),
       ('القطعة 4', ['13', '1', '3'], '13', 'الـ`else` تتبع `if (x > 6)`، وهي خطأ. فتنفذ.')],
      {'t': 'probe', 'body': True, 'program': 'int x = 4;\n' + '\ncout << "|";\n'.join(_P) + '\ncout << "|";'},
      src='مبني على مقاطع الشرائح (ش24)')

trace('c2_q2', 'c2', 3, 'انتبه للـ`else`. وش يطبع؟',
      [('ZE', 'كل `else` تتبع أقرب `if` فوقها. أول خمس أسطر كلها داخل `if (a > 5)`، وهي خطأ، فانتطّت. وبعدها `c > 1` صح، و `a > b` خطأ، فطبع Z.', None),
       ('XE', 'هذا لو مشيت على المسافات. الـ`else` تتبع أقرب `if` فوقها، مو اللي على نفس خطها.', 'cond_near'),
       ('XZE', 'أول `else` تتبع `if (b > 5)`، وهذي كلها داخل `if (a > 5)`. والأولى خطأ، فما وصل لها.', 'cond_near'),
       ('E', '`c > 1` صح، فيدخل ويفحص `a > b`: خطأ. فيروح للـ`else` حقتها.', 'cond_near')],
      0, {'t': 'out'}, body=True,
      code='int a = 4, b = 9, c = 2;\nif (a > 5)\n    if (b > 5)\n        cout << "W";\nelse\n    cout << "X";\nif (c > 1)\n    if (a > b)\n        cout << "Y";\nelse\n    cout << "Z";\ncout << "E";')

mcq('c2_q3', 'c2', 2, 'أي قطعة **ما تشتغل** (error)؟',
    [('if (x > 0)\n    cout << "1";\n    cout << "2";\nelse\n    cout << "3";', 'بدون أقواس الـ`if` تاخذ أمر واحد. فلما يوصل `else` ما يلقى `if` قبلها على طول.', None),
     ('if (x > 0) {\n    cout << "1";\n    cout << "2";\n}\nelse\n    cout << "3";', 'صح. الأقواس تخلي الأمرين واحد.', 'cond_body'),
     ('if (x > 0);\ncout << "1";', 'يشتغل، بس يطبع 1 دايم: النقطة تنهي الـ`if`.', 'cond_semi'),
     ('if (x > 0)\n    cout << "1";\nif (x < 3)\n    cout << "2";\nelse\n    cout << "3";', 'صح. الـ`else` للثانية.', 'cond_near')],
    0, {'t': 'compile_fail_one', 'harness': 'int main() {\n    int x = 5;\n    @@\n}',
        'opts': ['if (x > 0)\n    cout << "1";\n    cout << "2";\nelse\n    cout << "3";', 'if (x > 0) {\n    cout << "1";\n    cout << "2";\n}\nelse\n    cout << "3";',
                 'if (x > 0);\ncout << "1";', 'if (x > 0)\n    cout << "1";\nif (x < 3)\n    cout << "2";\nelse\n    cout << "3";']},
    en='Which code segment gives a syntax error?')

# ───────────────────────────── c3: else if ─────────────────────────────
trace('c3_h8', 'c3', 2, 'وش يطبع؟',
      [('Large Even Done', '12 موجب، فدخل. وأكبر من 10: Large. وبعدها `if` جديدة: زوجي، فطبع Even. و Done برا، فتنطبع دايم.', None),
       ('Large Done', '`if (x % 2 == 0)` ما قبلها `else`، فتنفحص لحالها حتى لو طبع Large.', 'cond_elseif'),
       ('Large Even', '`cout << "Done"` برا كل الأقواس، فتنفذ دايم.', 'cond_body'),
       ('Large Even Negative Done', 'آخر `else` تتبع `x > 0` واللي بعدها. و `x > 0` صح، فانتطّت.', 'cond_near')],
      0, {'t': 'out'}, body=True,
      code='int x = 12;\nif (x > 0) {\n    if (x > 10)\n        cout << "Large ";\n    else\n        cout << "Small ";\n    if (x % 2 == 0)\n        cout << "Even ";\n}\nelse if (x == 0)\n    cout << "Zero ";\nelse\n    cout << "Negative ";\ncout << "Done";',
      src='مبني على الواجب 2 س8')

trace('c3_q1', 'c3', 2, 'وش يطبع؟',
      [('BD', '35 > 30 فطبع B، ونطّ `else if (t > 20)`. بعدها `if (t > 10)` بداية جديدة، فتنفحص لحالها وتطبع D.', None),
       ('B', 'آخر `if` ما قبلها `else`، فتنفحص حتى لو طبع B.', 'cond_elseif'),
       ('BCD', '`else if (t > 20)` ما تنفحص أصلًا، لأن اللي قبلها صح.', 'cond_elseif'),
       ('BE', '35 > 10، فما تروح للـ`else`.', 'cond_op')],
      0, {'t': 'out'}, body=True,
      code='int t = 35;\nif (t > 40)\n    cout << "A";\nelse if (t > 30)\n    cout << "B";\nelse if (t > 20)\n    cout << "C";\nif (t > 10)\n    cout << "D";\nelse\n    cout << "E";')

trace('c3_q2', 'c3', 2, 'الدرجة 95. وش يطبع؟',
      [('C', 'كل `if` تنفحص لحالها. g صارت A، ثم B، ثم C. وآخر وحدة هي اللي تبقى.', None),
       ('A', 'هذا لو مكتوبة `else if`. هنا الباقي ينفحص بعد.', 'cond_elseif'),
       ('ABC', 'g متغير واحد، يحفظ آخر حرف بس. و `cout` مرة وحدة.', 'cond_new'),
       ('F', '95 دخلت أول `if`، فتغيّرت g.', 'cond_order')],
      0, {'t': 'out'}, body=True,
      code="int score = 95;\nchar g = 'F';\nif (score >= 90)\n    g = 'A';\nif (score >= 80)\n    g = 'B';\nif (score >= 70)\n    g = 'C';\ncout << g;")

trace('c3_q3', 'c3', 3, 'وش يطبع؟',
      [('3 13', '7 فردي، و 7 > 5، فـ a = 3 و b = 3. بعدها `if (a < 5)` تشوف a **الجديدة**، فـ b = 13.', None),
       ('3 3', 'آخر `if` تفحص a بعد ما صارت 3، مو 7.', 'cond_new'),
       ('7 12', 'دخل الـ`else if`، والأقواس فيها أمرين.', 'cond_body'),
       ('3 12', '`b++` داخل الأقواس مع `a = a - 4`.', 'cond_body')],
      0, {'t': 'out'}, body=True,
      code='int a = 7, b = 2;\nif (a % 2 == 0)\n    b = b * 3;\nelse if (a > 5) {\n    a = a - 4;\n    b++;\n}\nif (a < 5)\n    b = b + 10;\ncout << a << " " << b;')

MARKS_X = """#include <iostream>
using namespace std;
int main() {
    int m1, m2, m3;
    cout << "Enter three marks: ";
    cin >> m1 >> m2 >> m3;
    if (m1 < 0 || m1 > 100 || m2 < 0 || m2 > 100 || m3 < 0 || m3 > 100)
        cout << "Invalid mark";
    else {
        float avg = (m1 + m2 + m3) / 3.0;
        cout << "Average: " << avg << endl;
        if (avg >= 90)
            cout << "Grade: A";
        else if (avg >= 80)
            cout << "Grade: B";
        else if (avg >= 70)
            cout << "Grade: C";
        else if (avg >= 60)
            cout << "Grade: D";
        else
            cout << "Grade: F";
    }
    return 0;
}"""
write('c3_x', 'c3', 3, 'اكتب برنامج يقرا ثلاث درجات. لو وحدة منها غلط يطبع رسالة، وإلا يطبع المتوسط والتقدير.',
      'Write a complete program that reads three marks. If any mark is less than 0 or greater than 100, print "Invalid mark". Otherwise print the average and the letter grade: A for 90 or more, B for 80 or more, C for 70 or more, D for 60 or more, and F otherwise. (6 marks)',
      'Enter three marks: 80 90 86\nAverage: 85.3333\nGrade: B',
      MARKS_X,
      ['القراءة: ثلاث متغيرات', 'شرط الغلط بـ`||` للثلاث درجات', 'المتوسط بـ`3.0` مو `3`', '`else if` من 90 وتنزل، و `else` الأخيرة بدون شرط', 'المتوسط والتقدير داخل `else` وبأقواس'],
      ['cond_and', 'int_div', 'cond_order', 'cond_body'],
      {'t': 'run', 'stdin': '80 90 86', 'out': 'Enter three marks: Average: 85.3333\nGrade: B'},
      marks=[1, 1, 1, 2, 1], src='مبني على مثال التقديرات في الشرائح (ش22 و23)',
      explain='افحص الغلط أول. ولو كل شي تمام، احسب المتوسط، وبعدها ابدأ من أعلى تقدير وانزل.')

# ───────────────────────────── c4: ? : ─────────────────────────────
trace('c4_h7', 'c4', 1, 'وش يطبع؟',
      [('Good B', '`82 >= 90` خطأ، فطبع Good. و `82 >= 80` صح، فأخذ اللي بعد `?`.', None),
       ('Excellent B', '82 أقل من 90، فراح للـ`else`.', 'cond_op'),
       ('Good C', 'اللي بعد `?` هو للصح، واللي بعد `:` للخطأ.', 'cond_tern'),
       ('Good', 'سطر `? :` برا الـ`if else`، فينفذ دايم.', 'cond_body')],
      0, {'t': 'out'}, body=True,
      code='int score = 82;\nif (score >= 90)\n    cout << "Excellent ";\nelse\n    cout << "Good ";\ncout << (score >= 80 ? "B" : "C");',
      src='مبني على الواجب 2 س7')

mcq('c4_q1', 'c4', 2, 'أي سطر يخلي `x` تساوي 1.0؟',
    [('float x = ((5/2)>=2.5)? 1.0: 2.0;', '`5/2` بين int و int تطلع 2، و 2 مو أكبر من 2.5. فتاخذ 2.0.', 'int_div'),
     ('float x = ((5.0/2)>=2)? 1.0: 2.0;', 'صح: 2.5 >= 2. بس فيه سطر ثاني صح.', 'calc'),
     ('float x = ((5/2.0)<=3)? 1.0: 2.0;', 'صح: 2.5 <= 3. بس فيه سطر ثاني صح.', 'calc'),
     ('~Both (b) and (c) are correct', 'الاثنين فيهم فاصلة، فالقسمة 2.5، والشرط صح.', None)],
    3, {'t': 'value', 'target': '1', 'harness': '@@ cout << x;',
        'opts': ['float x = ((5/2)>=2.5)? 1.0: 2.0;', 'float x = ((5.0/2)>=2)? 1.0: 2.0;', 'float x = ((5/2.0)<=3)? 1.0: 2.0;', None],
        'meta': {3: 'both:1,2'}},
    body=True, en='Which of the following statements make the value of x equals 1.0:', src='فاينل 422 س13')

mcq('c4_q2', 'c4', 2, 'أي سطر يسوي نفس الشي؟',
    [('r = (n % 2 == 0) ? n / 2 : 3 * n + 1;', 'الشرط، ثم قيمة الصح بعد `?`، ثم قيمة الخطأ بعد `:`.', None),
     ('r = (n % 2 == 0) ? 3 * n + 1 : n / 2;', 'القيمتين مقلوبة: اللي بعد `?` للصح.', 'cond_tern'),
     ('r = (n % 2 == 0) : n / 2 ? 3 * n + 1;', 'العلامات مقلوبة: `?` أول وبعدها `:`.', 'cond_tern'),
     ('r = (n % 2 == 0) ? n / 2;', 'لازم القيمتين. ما تنفع بدون `:`.', 'cond_tern')],
    0, {'t': 'value', 'target': '3 22',
        'harness': 'int v[] = {6, 7};\nfor (int i = 0; i < 2; i++) {\n    int n = v[i], r = 0;\n    @@\n    cout << r << " ";\n}',
        'opts': ['r = (n % 2 == 0) ? n / 2 : 3 * n + 1;', 'r = (n % 2 == 0) ? 3 * n + 1 : n / 2;', 'r = (n % 2 == 0) : n / 2 ? 3 * n + 1;', 'r = (n % 2 == 0) ? n / 2;']},
    code='if (n % 2 == 0)\n    r = n / 2;\nelse\n    r = 3 * n + 1;', body=True, en='Which statement is equivalent to this code?')

trace('c4_q3', 'c4', 3, 'وش يطبع؟',
      [('3 4', '`7 / 3` = 2، و 2 مو أكبر من 2، فـ m = b = 3. و `7 % 3` = 1، فـ k = 3 + 1.', None),
       ('7 8', '`a / b` بين int و int = 2، مو 2.33.', 'int_div'),
       ('3 2', '`7 % 3` = 1، فالشرط صح، وياخذ `m + 1`.', 'cond_tern'),
       ('7 6', 'أول شرط خطأ، فـ m تاخذ b.', 'cond_tern')],
      0, {'t': 'out'}, body=True,
      code='int a = 7, b = 3;\nint m = (a / b > 2) ? a : b;\nint k = (a % b == 1) ? m + 1 : m - 1;\ncout << m << " " << k;')

# ───────────────────────────── c5: switch ─────────────────────────────
_N = 'switch (n) {\n    case 1: cout << "A";\n    case 2: cout << "B"; break;\n    case 3: cout << "C";\n    default: cout << "D";\n}'
table('c5_h9', 'c5', 2, 'انتبه وين فيه `break` ووين ما فيه. وش يطبع لو المستخدم كتب:', 'int n;\ncin >> n;\n' + _N,
      [('`1`', ['AB', 'A', 'ABCD'], 'AB', 'دخل من `case 1`، وما لقى `break`، فنزل على B. وهناك وقف.'),
       ('`2`', ['B', 'BC', 'BCD'], 'B', '`break` بعد B على طول.'),
       ('`3`', ['CD', 'C', 'D'], 'CD', 'ما فيه `break` بعد C، فنزل على `default`.'),
       ('`8`', ['D', 'ABCD', 'ولا شي'], 'D', 'ما لها `case`، فراح للـ`default`.')],
      {'t': 'probe', 'program': 'void f(int n) {\n' + _N + '\ncout << "|";\n}\nint main() { f(1); f(2); f(3); f(8); }'},
      src='مبني على الواجب 2 س9')

trace('c5_q1', 'c5', 2, 'وش يطبع؟',
      [('235', 'دخل من `case \'b\'` وطبع 2، وما فيه `break` فنزل وطبع 3. بعدها طلع، وطبع 5.', None),
       ('25', 'بعد 2 ما فيه `break`، فينزل على اللي تحته.', 'fallthrough'),
       ('2345', '`break` بعد 3 طلّعته، فما وصل 4.', 'fallthrough'),
       ('5', "`case 'B': case 'b':` نفس المكان، فالحرف موجود.", 'sw_match')],
      0, {'t': 'out'}, body=True,
      code="char g = 'b';\nswitch (g) {\n    case 'A': case 'a': cout << \"1\";\n    case 'B': case 'b': cout << \"2\";\n    case 'C': case 'c': cout << \"3\";\n        break;\n    case 'D': cout << \"4\";\n}\ncout << \"5\";")

_SW = ["switch (c) { case 'A': cout << 1; }", 'switch (d) { case 2.5: cout << 1; }', 'switch (s) { case "A": cout << 1; }', 'switch (n) { case n > 3: cout << 1; }']
mcq('c5_q2', 'c5', 2, 'أي `switch` **صحيحة**؟',
    [(_SW[0], 'c نوعها char، والقيمة حرف واحد.', None),
     (_SW[1], '`switch` تقبل int أو char بس، و d نوعها double.', 'sw_type'),
     (_SW[2], 's نوعها string، وما تنفع في `switch`.', 'sw_type'),
     (_SW[3], 'بعد `case` قيمة ثابتة، مو شرط. المدى له `else if`.', 'sw_type')],
    0, {'t': 'compile', 'harness': "int main() {\n    int n = 5;\n    double d = 2.5;\n    string s = \"A\";\n    char c = 'A';\n    @@\n}", 'opts': _SW},
    code="int n = 5;\ndouble d = 2.5;\nstring s = \"A\";\nchar c = 'A';", en='Which switch statement is valid?')

BANK_X = """#include <iostream>
using namespace std;
int main() {
    float balance, amount;
    int choice;
    cout << "Enter your balance: ";
    cin >> balance;
    cout << "Press 1 for depositing money" << endl;
    cout << "Press 2 for withdrawing money: ";
    cin >> choice;
    switch (choice) {
        case 1:
            cout << "Enter deposit amount: ";
            cin >> amount;
            balance = balance + amount;
            break;
        case 2:
            cout << "Enter withdrawn amount: ";
            cin >> amount;
            if (amount > balance)
                cout << "Insufficient balance" << endl;
            else
                balance = balance - amount;
            break;
        default:
            cout << "Invalid choice" << endl;
    }
    cout << "Balance: " << balance << " SR";
    return 0;
}"""
write('c5_x', 'c5', 3, 'اكتب برنامج البنك: يقرا الرصيد، ويعرض القائمة، ويسوي إيداع أو سحب حسب اختيار المستخدم.',
      'Write a complete program that reads the account balance and displays the menu below. Use a switch statement: 1 reads an amount and adds it to the balance, 2 reads an amount and subtracts it, but if the amount is greater than the balance it prints "Insufficient balance". Any other choice prints "Invalid choice". Finally print the balance. (7 marks)',
      'Enter your balance: 3000\nPress 1 for depositing money\nPress 2 for withdrawing money: 2\nEnter withdrawn amount: 400\nBalance: 2600 SR',
      BANK_X,
      ['قراءة الرصيد، وطباعة القائمة، وقراءة الاختيار', '`switch (choice)` وفيها `case 1` و `case 2`', '`break` بعد كل حالة', 'السحب: `if` تقارن المبلغ بالرصيد قبل الطرح', '`default` للاختيار الغلط', 'الرصيد ينطبع بعد `switch`'],
      ['fallthrough', 'cond_op', 'sw_match'],
      {'t': 'run', 'stdin': '3000 2 400', 'out': 'Enter your balance: Press 1 for depositing money\nPress 2 for withdrawing money: Enter withdrawn amount: Balance: 2600 SR'},
      marks=[1, 1, 1, 2, 1, 1], src='مبني على سؤال bank في فاينل 412 (12 درجة)',
      explain='الاختيار رقم محدد، 1 أو 2، فـ`switch` تناسبه. والسحب قبله سؤال: المبلغ أكبر من الرصيد؟')

# ───────────────────────────── تدريب ─────────────────────────────
trace('cb1', 'c3', 2, 'وش يطبع؟',
      [('6', '12 زوجي، فـ n = 1. وأكبر من 10 وتنقسم على 3، فـ n = 6. وآخر `else` ما تنفذ.', None),
       ('5', '`n++` قبل الـ`if` الداخلية تنفذ أول.', 'cond_body'),
       ('0', 'الشرطين صح مع بعض: 12 > 10 و `12 % 3` = 0.', 'cond_and'),
       ('100', 'آخر `else` تتبع أول `if`، وهي صح.', 'cond_near')],
      0, {'t': 'out'}, body=True,
      code='int n = 0, x = 12;\nif (x % 2 == 0) {\n    n++;\n    if (x > 10 && x % 3 == 0)\n        n = n + 5;\n    else\n        n--;\n}\nelse\n    n = 100;\ncout << n;')

trace('pre_q2', 'c5', 2, 'وش قيمة v اللي تنطبع؟',
      [('10', 'ما فيه `break` بعد `case 3`، فينزل على اللي تحته.', 'fallthrough'),
       ('15', 'يدخل من `case 3`: v تصير 10. وينزل على `case 4`: 15. و `break` تطلّعه قبل `default`.', None),
       ('0', '`break` اللي في `case 4` تطلّعه قبل `default`.', 'fallthrough'),
       ('16', 'يدخل من `case 3`، فـ`v++` اللي فوقها ما تنفذ.', 'sw_match')],
      1, {'t': 'out'}, body=True,
      code='int v = 1;\nswitch (3) {\n  case 2: v++;\n  case 3: v = v * 10;\n  case 4: v = v + 5;\n          break;\n  default: v = 0;\n}\ncout << v;')

trace('cb2', 'c5', 2, 'وش يطبع؟',
      [('9', '`17 % 5` = 2، فيدخل من `case 2`: r = 3. ينزل: r = 9. ثم `break`.', None),
       ('3', 'ما فيه `break` بعد `case 2`، فينزل.', 'fallthrough'),
       ('12', 'يدخل من `case 2`، مو من أول `switch`.', 'sw_match'),
       ('0', '`break` طلّعته قبل `default`.', 'fallthrough')],
      0, {'t': 'out'}, body=True,
      code='int x = 17, r = 1;\nswitch (x % 5) {\n    case 1: r = r + 1;\n    case 2: r = r + 2;\n    case 3: r = r * 3;\n        break;\n    default: r = 0;\n}\ncout << r;')

_T = 'if (x > 10)\n    cout << "A";\nelse if (x > 5)\n    cout << "B";\nif (x % 2 == 0)\n    cout << "C";\nelse\n    cout << "D";'
table('cb3', 'c3', 2, 'وش يطبع لو المستخدم كتب:', 'int x;\ncin >> x;\n' + _T,
      [('`12`', ['AC', 'ABC', 'A'], 'AC', '12 > 10 فطبع A ونطّ الـ`else if`. وبعدها زوجي: C.'),
       ('`8`', ['BC', 'B', 'BD'], 'BC', '8 مو أكبر من 10، بس أكبر من 5: B. وزوجي: C.'),
       ('`5`', ['D', 'BD', 'C'], 'D', '5 مو أكبر من 5، فما طبع A ولا B. وفردي: D.')],
      {'t': 'probe', 'program': 'void f(int x) {\n' + _T + '\ncout << "|";\n}\nint main() { f(12); f(8); f(5); }'})

mcq('cb4', 'c5', 1, 'أي جملة عن `switch` **صحيحة**؟',
    [('ما طابق ولا `case` وما فيه `default`؟ ينطّها كلها', 'بالنص في الشرائح: the entire switch statement is skipped.', None),
     ('لازم يكون فيها `default`', '`default` اختيارية.', 'sw_match'),
     ('لو نسيت `break` يطلع error', 'ما يطلع error. ينزل على اللي تحته، وهذا الفخ.', 'fallthrough'),
     ('تنفع مع `x >= 90`، مثل `case x >= 90:`', 'بعد `case` قيمة ثابتة، مو شرط.', 'sw_type')],
    0, {'t': 'manual', 'why': 'slides 30 and 31'}, en='Which statement about switch is correct?')

fill('cb5', 'c4', 2, 'أكمل السطر بـ`? :` عشان `m` تصير الأكبر بين الثلاثة.',
     'int a, b, c, m;\ncin >> a >> b >> c;\nm = (a >= b) ? a : b;\n____________________\ncout << m;',
     'm = (m >= c) ? m : c;', ['m = (c > m) ? c : m;', 'm = m > c ? m : c;'],
     ['تقارن `m` مع `c`، لأن `m` فيها الأكبر بين a و b', 'القيمة بعد `?` هي الأكبر لو الشرط صح', 'النتيجة تنحفظ في `m`'], ['cond_tern'],
     {'t': 'fill', 'template': 'int a, b, c, m;\ncin >> a >> b >> c;\nm = (a >= b) ? a : b;\n@@\ncout << m;', 'body': True,
      'cases': [('3 9 5', '9'), ('9 3 5', '9'), ('3 5 9', '9'), ('4 4 4', '4'), ('-7 -2 -5', '-2')]},
     task_en='Fill in the missing statement, using the conditional operator, so that m becomes the largest of the three numbers.')

DAYS_X = """#include <iostream>
using namespace std;
int main() {
    int month, year, days = 0;
    cout << "Enter month and year: ";
    cin >> month >> year;
    switch (month) {
        case 4: case 6: case 9: case 11:
            days = 30;
            break;
        case 2:
            if ((year % 4 == 0 && year % 100 != 0) || year % 400 == 0)
                days = 29;
            else
                days = 28;
            break;
        case 1: case 3: case 5: case 7: case 8: case 10: case 12:
            days = 31;
            break;
    }
    if (days == 0)
        cout << "Invalid month";
    else
        cout << "Number of days: " << days;
    return 0;
}"""
write('cb6', 'c5', 3, 'اكتب برنامج يقرا رقم الشهر والسنة، ويطبع كم يوم في الشهر.',
      'Write a complete program that reads a month number and a year, then prints the number of days in that month. Use a switch statement. Months 4, 6, 9 and 11 have 30 days. February has 29 days in a leap year and 28 otherwise. A leap year is divisible by 4 but not by 100, or divisible by 400. If the month is not from 1 to 12, print "Invalid month". (7 marks)',
      'Enter month and year: 2 2024\nNumber of days: 29',
      DAYS_X,
      ['`switch (month)`، والأشهر المتشابهة `case` ورا بعض', '`break` بعد كل مجموعة', 'داخل `case 2` فيه `if else`', 'شرط الكبيسة: `&&` بين 4 و 100، ثم `||` مع 400', 'الشهر الغلط له رسالة، وما ينطبع عدد أيام'],
      ['fallthrough', 'cond_and', 'mod', 'sw_match'],
      {'t': 'run', 'stdin': '2 2024', 'out': 'Enter month and year: Number of days: 29'},
      marks=[2, 1, 1, 2, 1],
      explain='الشهر رقم محدد، فـ`switch`. والأشهر اللي لها نفس العدد تنكتب ورا بعض بدون `break` بينها. وفبراير لحاله يحتاج `if`.')

DATES_X = """#include <iostream>
using namespace std;
int main() {
    int y1, m1, d1, y2, m2, d2;
    cout << "Enter the first date (year month day): ";
    cin >> y1 >> m1 >> d1;
    cout << "Enter the second date (year month day): ";
    cin >> y2 >> m2 >> d2;
    if (y1 == y2 && m1 == m2 && d1 == d2)
        cout << "Dates are equal";
    else {
        cout << "Dates are not equal" << endl;
        if (y1 < y2 || (y1 == y2 && m1 < m2)
            || (y1 == y2 && m1 == m2 && d1 < d2))
            cout << "The first date is earlier";
        else
            cout << "The second date is earlier";
    }
    return 0;
}"""
write('cb7', 'c3', 3, 'اكتب برنامج يقرا تاريخين، ويقول هم نفس اليوم أو لا، ومين اللي قبل.',
      'Write a complete program that reads two dates (year, month and day). If the dates are equal, display "Dates are equal". Otherwise display "Dates are not equal", then display which date is earlier. (6 marks)',
      'Enter the first date (year month day): 2026 5 20\nEnter the second date (year month day): 2026 3 28\nDates are not equal\nThe second date is earlier',
      DATES_X,
      ['قراءة ست أرقام', 'المساواة: ثلاث `==` بينهم `&&`', '`==` مو `=`', 'السنة أول. ولو تساوت، الشهر. ولو تساوى، اليوم', '`else` بأقواس لأن داخلها أكثر من أمر'],
      ['cond_and', 'cond_op', 'cond_body'],
      {'t': 'run', 'stdin': '2026 5 20 2026 3 28', 'out': 'Enter the first date (year month day): Enter the second date (year month day): Dates are not equal\nThe second date is earlier'},
      marks=[1, 1, 1, 2, 1], src='مبني على فاينل 2018 س3 (5 درجات)',
      explain='قارن من الأكبر: السنة، ثم الشهر، ثم اليوم. وما تنزل للي بعده إلا إذا تساووا.',
      note='سؤال 2018 كان بـstruct ويسأل عن المساواة بس. شلت الـstruct لأنها مو في منهجك، وزدت «مين قبل».')

trace('cb8', 'c5', 3, 'وش يطبع؟',
      [('two other', '14 > 10، فـ k = `14 % 4` = 2. يدخل من `case 2`، وما فيه `break`، فينزل على `default`.', None),
       ('two', 'ما فيه `break` بعد `case 2`، فينزل.', 'fallthrough'),
       ('other', '`14 % 4` = 2، ولها `case`.', 'mod'),
       ('zero two other', 'يدخل من `case 2`، مو من أول `switch`.', 'sw_match')],
      0, {'t': 'out'}, body=True,
      code='int n = 14;\nint k = (n > 10) ? n % 4 : n;\nswitch (k) {\n    case 0: cout << "zero ";\n    case 2: cout << "two ";\n    default: cout << "other ";\n}')

# ───────────────────────────── الاختبار التجريبي ─────────────────────────────
trace('m40', 'c5', 3, 'وش يطبع؟',
      [('150', '6 لها `case`، فـ pay = 120. ما فيه `break`، فينزل: 120 + 80 = 200. وأكبر من 150، فينقص 50.', None),
       ('130', 'ما فيه `break` بعد `case 6`، فينزل على `default`.', 'fallthrough'),
       ('90', '6 لها `case`، فيبدأ منها، مو من `default`.', 'sw_match'),
       ('160', 'يا الـ`if` يا الـ`else`، مو الاثنين.', 'cond_near')],
      0, {'t': 'out'}, body=True,
      code='int day = 6, hours = 4, pay = 0;\nswitch (day) {\n    case 6: case 7: pay = hours * 30;\n    default: pay = pay + hours * 20;\n}\nif (pay > 150)\n    pay = pay - 50;\nelse\n    pay = pay + 10;\ncout << pay;')

_M = ['int x = (7 % 2 != 0) ? 10 : 20;', 'int x = (7 / 2 == 3.5) ? 10 : 20;', 'int x = (7 / 2.0 <= 3) ? 10 : 20;', 'int x = (5 > 7 || 3 > 4) ? 10 : 20;']
mcq('m41', 'c4', 2, 'أي سطر يخلي `x` تساوي 10؟',
    [(_M[0], '`7 % 2` = 1، و 1 مو صفر، فالشرط صح.', None),
     (_M[1], '`7 / 2` بين int و int تطلع 3، مو 3.5.', 'int_div'),
     (_M[2], '`7 / 2.0` = 3.5، ومو أقل من 3.', 'calc'),
     (_M[3], 'الاثنين خطأ، فـ`||` تطلع خطأ.', 'cond_and')],
    0, {'t': 'value', 'target': '10', 'harness': '@@ cout << x;', 'opts': _M},
    body=True, en='Which statement makes the value of x equal to 10?')

bank('cbank', ['c1_q3', 'cb3', 'cb1', 'cb4', 'pre_q2', 'cb2', 'cb8', 'cb5', 'cb7', 'cb6'])
