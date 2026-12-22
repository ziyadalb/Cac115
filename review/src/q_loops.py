# -*- coding: utf-8 -*-
"""Questions: the repetition chapter (6. Repetition). Ideas r1 to r8, its bank and its mock share."""
from qlib import mcq, trace, table, write, fill, bank

# ───────────────────────────── r1: ترتيب for ─────────────────────────────
trace('r1_q1', 'r1', 1, 'وش يطبع؟',
      [('3 6 9 12', 'بعد 9 تزيد i وتصير 12، فالشرط خطأ ويوقف. و `cout` الأخير برا اللوب يطبع 12.', None),
       ('3 6 9 9', 'التحديث صار بعد 9، وهو اللي خلّى الشرط خطأ.', 'lp_after'),
       ('3 6 9 10', 'i ما توقف عند 10. تزيد 3 كل مرة، فتقفز من 9 إلى 12.', 'lp_step'),
       ('3 6 9 12 15', 'لما صارت 12 وقف اللوب، فما فيه زيادة بعدها.', 'loop_bound')],
      0, {'t': 'out'}, body=True,
      code='int i;\nfor (i = 3; i < 10; i = i + 3)\n    cout << i << " ";\ncout << i;')

table('r1_q2', 'r1', 2, 'تتبّع الكود، وحط القيمة:',
      'int x = 1;\nfor (int i = 1; i <= 3; i++)\n    x = x * 2 + i;',
      [('`x` بعد اللفة 1', ['3', '2', '4'], '3', 'x = 1 × 2 + 1'),
       ('`x` بعد اللفة 2', ['8', '6', '7'], '8', 'ناخذ x الجديدة: 3 × 2 + 2'),
       ('`x` بعد اللفة 3', ['19', '16', '11'], '19', '8 × 2 + 3'),
       ('كم مرة انفحص الشرط؟', ['4', '3', '5'], '4', 'ثلاث مرات صح، والرابعة خطأ وهي اللي وقّفت اللوب.')],
      {'t': 'probe', 'body': True,
       'program': 'int x = 1, n = 0;\nfor (int i = 1; ++n && i <= 3; i++) {\n    x = x * 2 + i;\n    cout << x << "|";\n}\ncout << n << "|";'})

# ───────────────────────────── r2: كم مرة يلف ─────────────────────────────
mcq('r2_q1', 'r2', 1, 'كم نجمة تنطبع؟',
    [('5', 'قيم i: 2 و 5 و 8 و 11 و 14. خمس لفات.', None),
     ('4', '14 داخلة، لأن الشرط `<=`.', 'loop_bound'),
     ('6', 'بعد 14 تصير 17، والشرط خطأ.', 'loop_bound'),
     ('13', 'هذا لو الخطوة 1. هنا تزيد 3.', 'lp_step')],
    0, {'t': 'out', 'opt_out': ['*****', '****', '******', '*' * 13]}, body=True,
    code='for (int i = 2; i <= 14; i = i + 3)\n    cout << "*";', en='How many stars are printed?')

trace('r2_q2', 'r2', 2, 'وش يطبع؟ انتبه للسطر الثاني.',
      [('4', 'الـ`;` بعد for تعني جسم فاضي. اللوب يلف 3 مرات بدون شي، وبعده ينطبع 4 مرة وحدة.', None),
       ('1 2 3', '`cout` مو داخل اللوب، لأن الـ`;` قفلته.', 'lp_semi'),
       ('1 2 3 4', '`cout` تنفذ مرة وحدة بس.', 'lp_semi'),
       ('3', 'i تزيد مرة أخيرة وتصير 4، وبعدها يوقف.', 'lp_after')],
      0, {'t': 'out'}, body=True,
      code='int i;\nfor (i = 1; i <= 3; i++);\n    cout << i << " ";')

mcq('r2_q3', 'r2', 1, 'أي سطر يطبع `10 8 6 4 2`؟',
    [('for (int i = 10; i > 0; i = i - 2)', 'آخر قيمة تطبعها 2، وبعدها i = 0 والشرط خطأ.', None),
     ('for (int i = 10; i > 2; i = i - 2)', 'توقف قبل ما تطبع 2.', 'loop_bound'),
     ('for (int i = 10; i >= 0; i = i - 2)', 'تطبع 0 زيادة.', 'loop_bound'),
     ('for (int i = 10; i < 2; i = i - 2)', '10 مو أقل من 2، فما يدخل ولا مرة.', 'lp_step')],
    0, {'t': 'value', 'harness': '@@\n    cout << i << " ";', 'target': '10 8 6 4 2',
        'opts': ['for (int i = 10; i > 0; i = i - 2)', 'for (int i = 10; i > 2; i = i - 2)',
                 'for (int i = 10; i >= 0; i = i - 2)', 'for (int i = 10; i < 2; i = i - 2)']},
    body=True, code='____________________\n    cout << i << " ";', en='Which loop header prints 10 8 6 4 2?')

trace('r2_q4', 'r2', 1, 'وش يطبع؟',
      [('AAABC', 'بدون `{ }` اللوب ياخذ السطر اللي تحته بس. الباقي ينفذ مرة وحدة.', None),
       ('ABABABC', 'هذا لو السطرين بين `{ }`. المسافة قدام السطر ما لها أثر.', 'lp_body'),
       ('AAABBBC', 'B برا اللوب، فتنطبع مرة.', 'lp_body'),
       ('ABC', 'A تنطبع 3 مرات.', 'lp_body')],
      0, {'t': 'out'}, body=True,
      code='for (int i = 1; i <= 3; i++)\n    cout << "A";\n    cout << "B";\ncout << "C";')

# ───────────────────────────── r3: الجمع والعد ─────────────────────────────
trace('r3_q1', 'r3', 2, 'وش يطبع؟',
      [('22 4 5', 'اللي باقيهم 1: 1 و 4 و 7 و 10. المجموع 22 والعدد 4، و 22 / 4 بين int تعطي 5.', None),
       ('22 4 5.5', 's و c نوعهم int، فالكسر يروح.', 'int_div'),
       ('12 3 4', 'i توصل 10 لأن الشرط `<=`.', 'loop_bound'),
       ('18 3 6', 'هذي مضاعفات 3. الشرط يبي الباقي 1، مو 0.', 'mod')],
      0, {'t': 'out'}, body=True,
      code='int s = 0, c = 0;\nfor (int i = 1; i <= 10; i++)\n    if (i % 3 == 1) {\n        s = s + i;\n        c++;\n    }\ncout << s << " " << c << " " << s / c;')

trace('r3_q2', 'r3', 1, 'واحد كتب برنامج المضروب (factorial) وبدأ بـ `fact = 0`. وش يطبع؟',
      [('0', 'أي رقم ضرب 0 يعطي 0. الضرب يبدأ من 1، والجمع يبدأ من 0.', None),
       ('24', 'هذا لو بدأ `fact = 1`.', 'lp_acc'),
       ('4', 'أول لفة: 0 × 4 = 0.', 'lp_acc'),
       ('10', 'هذا جمع 4 + 3 + 2 + 1. الكود يضرب.', 'calc')],
      0, {'t': 'out'}, body=True,
      code='int n = 4, i, fact = 0;\nfor (i = n; i >= 1; i--)\n    fact = fact * i;\ncout << fact;')

# ───────────────────────────── r4: while ─────────────────────────────
mcq('r4_q1', 'r4', 2, 'عندنا `int i = 0;` قبل اللوب. أي while تطبع نفس هذا الـfor؟',
    [('while (i < 3) { cout << i; i++; }', 'نفس البداية ونفس الشرط، والتحديث آخر شي في الجسم.', None),
     ('while (i < 3) { i++; cout << i; }', 'تزيد قبل ما تطبع، فتطلع 123.', 'lp_place'),
     ('while (i <= 3) { cout << i; i++; }', 'تطبع 3 زيادة.', 'loop_bound'),
     ('while (i < 3) { cout << i++; i++; }', 'تزيد مرتين كل لفة، فتطلع 02.', 'pre_post')],
    0, {'t': 'value', 'harness': 'int i = 0;\n@@', 'target': '012',
        'opts': ['while (i < 3) { cout << i; i++; }', 'while (i < 3) { i++; cout << i; }',
                 'while (i <= 3) { cout << i; i++; }', 'while (i < 3) { cout << i++; i++; }']},
    body=True, code='for (int i = 0; i < 3; i++)\n    cout << i;', en='Which while loop gives the same output?')

trace('r4_q2', 'r4', 2, 'وش يطبع؟',
      [('16 8', '(1,20) ثم (2,17) ثم (4,14) ثم (8,11) ثم (16,8). هنا 16 مو أقل من 8، فيوقف.', None),
       ('8 11', '8 أقل من 11، فالشرط لسا صح ويلف مرة بعد.', 'loop_bound'),
       ('16 11', 'في كل لفة يتغيرون الاثنين.', 'calc'),
       ('32 5', 'عند (16,8) الشرط خطأ، فما يلف.', 'loop_bound')],
      0, {'t': 'out'}, body=True,
      code='int x = 1, y = 20;\nwhile (x < y) {\n    x = x * 2;\n    y = y - 3;\n}\ncout << x << " " << y;')

mcq('r4_q3', 'r4', 3, 'عندنا `int i = 1;` قبل كل واحد. أي لوب ما يوقف؟',
    [('while (i != 10) i = i + 2;', 'i تمشي 1 و 3 و 5 و 7 و 9 و 11. تقفز 10 وما تساويها أبدًا.', None),
     ('while (i < 10) i = i + 2;', 'لما تصير 11 الشرط خطأ ويوقف.', 'lp_inf'),
     ('while (i <= 9) i = i * 2;', 'توصل 16 وتوقف.', 'lp_inf'),
     ('while (i > 1) i++;', '1 مو أكبر من 1، فما يدخل أصلًا.', 'lp_order')],
    0, {'t': 'value', 'harness': 'int i = 1, n = 0;\n@@\ncout << (n > 1000 ? "inf" : "stop");', 'target': 'inf',
        'opts': ['while (n++ <= 1000 && i != 10) i = i + 2;', 'while (n++ <= 1000 && i < 10) i = i + 2;',
                 'while (n++ <= 1000 && i <= 9) i = i * 2;', 'while (n++ <= 1000 && i > 1) i++;']},
    body=True, en='Which one is an infinite loop?')

# ───────────────────────────── r5: ما أعرف كم مرة ─────────────────────────────
trace('r5_q1', 'r5', 1, 'المستخدم كتب: `5 8 3 -1 4`. وش يطبع؟',
      [('16 -1', '5 + 8 + 3 = 16. لما قرا `-1` وقف بدون ما يجمعها، والـ4 ما انقرت.', None),
       ('15 -1', '`-1` ما تنجمع: الشرط ينفحص بعد القراءة مباشرة.', 'lp_sentinel'),
       ('16 4', 'اللوب وقف عند `-1`، فـ x باقية `-1`.', 'lp_sentinel'),
       ('20 4', 'اللي بعد `-1` ما ينقرا.', 'lp_sentinel')],
      0, {'t': 'out', 'stdin': '5 8 3 -1 4'}, body=True,
      code='int x, sum = 0;\ncin >> x;\nwhile (x != -1) {\n    sum = sum + x;\n    cin >> x;\n}\ncout << sum << " " << x;')

trace('r5_q2', 'r5', 2, 'نفس الفكرة بس القراءة في مكان ثاني. المستخدم كتب: `5 8 3 -1`. وش يطبع؟',
      [('15', 'يقرا `-1` داخل اللوب ويجمعها قبل ما يفحص الشرط: 16 - 1 = 15.', None),
       ('16', 'هذا لو القراءة قبل اللوب وفي آخره. هنا الجمع ورا القراءة على طول.', 'lp_sentinel'),
       ('17', '`-1` تنقص واحد، ما تزيد.', 'calc'),
       ('13', 'الـ3 تنجمع بعد.', 'lp_order')],
      0, {'t': 'out', 'stdin': '5 8 3 -1'}, body=True,
      code='int x = 0, sum = 0;\nwhile (x != -1) {\n    cin >> x;\n    sum = sum + x;\n}\ncout << sum;')

mcq('r5_q3', 'r5', 1, 'برنامج يقرا درجات، وما نعرف كم درجة، ونعرف إنها خلصت لما ينكتب `-999`. وش نوع اللوب؟',
    [('~Sentinel-controlled while loop', 'فيه قيمة خاصة تنهي الإدخال، وهي الـsentinel.', None),
     ('~Counter-controlled while loop', 'هذا لما نعرف العدد من البداية.', 'lp_type'),
     ('~Flag-controlled while loop', 'هذا يوقف بمتغير bool يتغير من true لـ false أو العكس.', 'lp_type'),
     ('~Nested loop', 'هذا لوب داخل لوب.', 'lp_type')],
    0, {'t': 'manual', 'why': 'definition on slide 35'},
    en='Scores are read until the user enters -999. Which type of loop is this?')

trace('r5_q4', 'r5', 2, 'المستخدم كتب: `4 7 10 3`. وش يطبع؟',
      [('11', '4 + 7. لما قرا 10 صار `done` صح بدل ما يجمعها، واللوب وقف.', None),
       ('21', '10 راحت للـif، والجمع في الـelse.', 'lp_sentinel'),
       ('24', 'بعد 10 اللوب وقف، فالـ3 ما انقرت.', 'lp_sentinel'),
       ('4', '7 ما تقبل القسمة على 5، فتنجمع.', 'mod')],
      0, {'t': 'out', 'stdin': '4 7 10 3'}, body=True,
      code='int v, sum = 0;\nbool done = false;\nwhile (!done) {\n    cin >> v;\n    if (v % 5 == 0)\n        done = true;\n    else\n        sum = sum + v;\n}\ncout << sum;')

FACT_X = """#include <iostream>
using namespace std;
int main() {
    int n, fact = 1;
    cout << "Enter a positive number: ";
    cin >> n;
    while (n <= 0) {
        cout << "Enter a positive number: ";
        cin >> n;
    }
    cout << n << "! = ";
    for (int i = n; i >= 1; i--) {
        fact = fact * i;
        cout << i;
        if (i > 1)
            cout << " x ";
    }
    cout << " = " << fact;
    return 0;
}"""
write('r5_x', 'r5', 3, 'اكتب برنامج يقرا رقم ويعيد الطلب لين يكون موجب، وبعدها يطبع المضروب (factorial) بخطواته.',
      'Write a complete program that reads an integer n and keeps asking until n is greater than zero. Then calculate n! and print it as in the sample run. (5 marks)',
      'Enter a positive number: -3\nEnter a positive number: 0\nEnter a positive number: 5\n5! = 5 x 4 x 3 x 2 x 1 = 120',
      FACT_X,
      ['تقرا n أول، وبعدها `while (n <= 0)` فيها السؤال والقراءة من جديد',
       '`fact` تبدأ من 1',
       'اللوب ينزل من n لين 1 ويضرب في `fact`',
       'علامة x ما تنطبع بعد آخر رقم',
       'الناتج ينطبع بعد اللوب، مو داخله'],
      ['lp_acc', 'loop_bound', 'lp_step', 'lp_place'],
      {'t': 'run', 'stdin': '-3\n0\n5\n',
       'out': 'Enter a positive number: Enter a positive number: Enter a positive number: 5! = 5 x 4 x 3 x 2 x 1 = 120'},
      marks=[1, 1, 1, 1, 1], src='مبني على الشرائح (ش15 لين 19 و ش34)',
      explain='لوبين ورا بعض: الأول ما تعرف كم مرة يعيد، فهو while. والثاني تعرف إنه n مرة، فهو for.')

# ───────────────────────────── r6: do while ─────────────────────────────
trace('r6_q1', 'r6', 1, 'وش يطبع؟',
      [('12 15', 'نفذ الجسم أول: طبع 12 وصارت 15. بعدها فحص الشرط: خطأ، فطلع وطبع 15.', None),
       ('12', 'هذا لو كانت while: الشرط خطأ من البداية فما يدخل.', 'lp_do'),
       ('12 15 18', '15 مو أقل من 10، فما فيه لفة ثانية.', 'loop_bound'),
       ('15', 'الجسم ينفذ مرة على الأقل، فتنطبع 12.', 'lp_do')],
      0, {'t': 'out'}, body=True,
      code='int n = 12;\ndo {\n    cout << n << " ";\n    n = n + 3;\n} while (n < 10);\ncout << n;')

mcq('r6_q2', 'r6', 1, 'برنامج يعرض قائمة خيارات، ويعيدها كل مرة لين يختار المستخدم X. وش أنسب لوب؟',
    [('do while', 'القائمة لازم تطلع مرة على الأقل قبل ما نعرف اختياره.', None),
     ('for', 'for لما نعرف العدد، وهنا ما نعرف.', 'lp_type'),
     ('while (true)', 'هذا لوب ما يوقف، إلا لو حطيت `break`.', 'lp_inf'),
     ('switch', '`switch` تختار بين حالات، ما تكرر.', 'lp_type')],
    0, {'t': 'manual', 'why': 'slide 43 states it'}, en='A menu must be displayed at least once. Which loop is best?')

mcq('r6_q3', 'r6', 1, 'أي واحد مكتوب صح؟',
    [('do { x++; } while (x < 5);', 'الشرط آخر شي، وبعده `;`.', None),
     ('do { x++; } while (x < 5)', 'ناقص `;` في الآخر.', 'lp_semi'),
     ('do (x < 5) { x++; }', 'الشرط ما ينكتب بعد do.', 'lp_do'),
     ('do x++ while (x < 5);', 'ناقص `;` بعد `x++`.', 'lp_semi')],
    0, {'t': 'compile', 'harness': 'int main() {\n    int x = 0;\n    @@\n}',
        'opts': ['do { x++; } while (x < 5);', 'do { x++; } while (x < 5)', 'do (x < 5) { x++; }', 'do x++ while (x < 5);']},
    en='Which one is written correctly?')

MENU_X = """#include <iostream>
using namespace std;
int main() {
    char code;
    int num;
    float due, total = 0;
    do {
        cout << "F: First Class" << endl;
        cout << "B: Business" << endl;
        cout << "E: Economy" << endl;
        cout << "X: Exit" << endl;
        cout << "Enter the code: ";
        cin >> code;
        if (code != 'X' && code != 'x') {
            cout << "Enter the number of passengers: ";
            cin >> num;
            switch (code) {
                case 'F': due = 1500 * num; break;
                case 'B': due = 900 * num; break;
                case 'E': due = 500 * num; break;
                default: due = 0; cout << "Invalid Input" << endl;
            }
            cout << "Due amount = " << due << endl;
            total = total + due;
        }
    } while (code != 'X' && code != 'x');
    cout << "Total = " << total;
    return 0;
}"""
_MENU = 'F: First Class\nB: Business\nE: Economy\nX: Exit\n'
write('r6_x', 'r6', 3, 'اكتب برنامج حجز رحلات: يعرض القائمة، ويحسب المبلغ، ويعيد لين يختار X، وبعدها يطبع مجموع المبالغ.',
      'Write a complete program that displays the menu below and reads a code. For F, B and E it reads the number of passengers and prints the due amount (F = 1500, B = 900, E = 500 per passenger). Any other code is invalid. The program repeats until the user enters X or x, without asking for the number of passengers, then prints the total of all due amounts. (7 marks)',
      _MENU + 'Enter the code: B\nEnter the number of passengers: 2\nDue amount = 1800\n' +
      _MENU + 'Enter the code: E\nEnter the number of passengers: 3\nDue amount = 1500\n' +
      _MENU + 'Enter the code: X\nTotal = 3300',
      MENU_X,
      ['`do { ... } while (...);` والقائمة والقراءة داخلها',
       "شرط الاستمرار `code != 'X' && code != 'x'` بـ`&&`",
       'مع X ما يسأل عن عدد الركاب',
       '`switch` فيها `break` بعد كل حالة، و `default` للغلط',
       '`total` تبدأ 0 قبل اللوب، وتزيد داخله، وتنطبع بعده'],
      ['lp_do', 'fallthrough', 'lp_acc', 'lp_reset'],
      {'t': 'run', 'stdin': 'B\n2\nE\n3\nX\n',
       'out': (_MENU + 'Enter the code: Enter the number of passengers: Due amount = 1800\n' +
               _MENU + 'Enter the code: Enter the number of passengers: Due amount = 1500\n' +
               _MENU + 'Enter the code: Total = 3300')},
      marks=[2, 1, 1, 2, 1], src='مبني على مثال الرحلات في الشرائح (ش43 لين 45)',
      explain='القائمة لازم تطلع مرة على الأقل، عشان كذا `do while`. و `switch` جوا اللوب تختار السعر، والـ`break` اللي فيها تطلّعك من `switch` بس، مو من اللوب.',
      note='في الشرائح البرنامج يسأل عن عدد الركاب حتى لو كتبت X. هنا صلّحناها.')

# ───────────────────────────── r7: break و continue ─────────────────────────────
mcq('r7_q1', 'r7', 2, 'وش يسوي هاللوب؟',
    [('~Print 2 3 4', '5 تنطبع قبل ما يوصل للـ`if`.', 'lp_order'),
     ('~Print 2 3 4 5', 'يطبع أول وبعدها يفحص. لما x = 5 طبعها، ثم 5 > 4 فطلع بـ`break`.', None),
     ('~Print 2 3 4 5 6', '`break` طلّعته عند 5، فما وصل 6.', 'lp_break'),
     ('~Not print anything', '2 أقل من 6، فيدخل.', 'lp_order')],
    1, {'t': 'out', 'opt_out': ['2\t3\t4', '2\t3\t4\t5', '2\t3\t4\t5\t6', '']}, body=True,
    code='int x = 2;\nwhile (x <= 6) {\n    cout << x << "\\t";\n    if (x > 4)\n        break;\n    x++;\n}',
    src='فاينل 422 س5', en='The following loop will:')

trace('r7_q2', 'r7', 2, 'وش يطبع؟',
      [('1 2 4 5', '3 و 6 تنطّ بـ`continue`. وعند 7 `break` تطلّع قبل الطباعة.', None),
       ('1 2', '`continue` تنطّ اللفة بس، ما توقف اللوب.', 'lp_break'),
       ('1 2 4 5 8', '`break` توقف اللوب كله، فما يوصل 8.', 'lp_break'),
       ('1 2 4 5 7', '`break` جات قبل `cout`، فـ7 ما تنطبع.', 'lp_order')],
      0, {'t': 'out'}, body=True,
      code='for (int i = 1; i <= 8; i++) {\n    if (i % 3 == 0)\n        continue;\n    if (i == 7)\n        break;\n    cout << i << " ";\n}')

trace('r7_q3', 'r7', 3, 'وش يطبع؟',
      [('$*$', 'i = 0 تروح default: $. و i = 2 تطبع *. و i = 4 تروح default: $. و `break` هنا تطلّع من `switch` بس.', None),
       ('*#$', 'i تاخذ 0 و 2 و 4 بس.', 'lp_step'),
       ('$#', 'i ما تصير 3 أبدًا، لأنها تزيد 2.', 'lp_step'),
       ('*$', 'أول قيمة 0، وما لها case، فتروح default.', 'fallthrough')],
      0, {'t': 'out'},
      code="int main() {\n    int i = 0;\n    while (i <= 5) {\n        switch (i) {\n            case 1: case 2: cout << '*';\n                break;\n            case 3: cout << '#';\n                break;\n            default: cout << '$';\n        }\n        i = i + 2;\n    }\n}",
      src='فاينل 422 س28')

mcq('r7_q4', 'r7', 3, 'وش يصير لما يشتغل هالكود؟',
    [('يطبع 1 2 وما يوقف أبدًا', 'لما i = 3 `continue` ترجع للشرط قبل `i++`، فتبقى i = 3 على طول.', None),
     ('يطبع 1 2 4 5', 'هذا لو كان for، لأن `continue` في for تروح للتحديث أول.', 'lp_break'),
     ('يطبع 1 2 ويطلع', 'اللي يطلّع هو `break`.', 'lp_break'),
     ('يطبع 1 2 3 4 5', '`continue` تنطّ الطباعة عند 3.', 'lp_break')],
    0, {'t': 'out',
        'run_body': 'int i = 1, n = 0;\nwhile (i <= 5 && n++ < 1000) {\n    if (i == 3)\n        continue;\n    cout << i << " ";\n    i++;\n}\nif (n > 1000) cout << "forever";',
        'opt_out': ['1 2 forever', '1 2 4 5', '1 2', '1 2 3 4 5']},
    code='int i = 1;\nwhile (i <= 5) {\n    if (i == 3)\n        continue;\n    cout << i << " ";\n    i++;\n}', en='What happens when this code runs?')

# ───────────────────────────── r8: لوب داخل لوب ─────────────────────────────
trace('r8_q1', 'r8', 2, 'وش يطبع؟',
      [('10', 'j تبدأ من i كل مرة، فاللفات 4 + 3 + 2 + 1 = 10.', None),
       ('16', 'هذا لو j تبدأ من 1 كل مرة: 4 × 4.', 'lp_inner'),
       ('4', 'هذي لفات اللوب الخارجي بس.', 'lp_inner'),
       ('6', 'j توصل 4 لأن الشرط `<=`.', 'loop_bound')],
      0, {'t': 'out'}, body=True,
      code='int n = 0;\nfor (int i = 1; i <= 4; i++)\n    for (int j = i; j <= 4; j++)\n        n++;\ncout << n;')

trace('r8_q2', 'r8', 2, 'وش يطبع؟',
      [('123\n12\n1', 'الخارجي يحدد كم رقم في السطر: 3 ثم 2 ثم 1. والداخلي يبدأ من 1 كل سطر.', None),
       ('1\n12\n123', 'i تبدأ من 3 وتنزل.', 'lp_step'),
       ('333\n22\n1', 'المطبوع j، مو i.', 'lp_inner'),
       ('321\n21\n1', 'j تطلع من 1 وتزيد.', 'lp_inner')],
      0, {'t': 'out'}, body=True,
      code='for (int i = 3; i >= 1; i--) {\n    for (int j = 1; j <= i; j++)\n        cout << j;\n    cout << endl;\n}')

trace('r8_q3', 'r8', 3, 'وش يطبع؟',
      [('11 21 31', '`break` تطلّع من اللوب الداخلي بس. الخارجي يكمل، والداخلي يبدأ من جديد.', None),
       ('11', 'الخارجي ما وقف.', 'lp_inner'),
       ('11 13 21 23 31 33', 'هذا لو كانت `continue`.', 'lp_break'),
       ('11 12 21 22 31 32', '`break` جات قبل الطباعة.', 'lp_order')],
      0, {'t': 'out'}, body=True,
      code='for (int i = 1; i <= 3; i++)\n    for (int j = 1; j <= 3; j++) {\n        if (j == 2)\n            break;\n        cout << i << j << " ";\n    }')

trace('r8_q4', 'r8', 3, 'وش يطبع؟ انتبه وين انكتب `total = 0`.',
      [('3 9 18', '`total` ما ترجع صفر، فكل مقرر ينجمع على اللي قبله: 3 ثم 3 + 6 ثم 9 + 9.', None),
       ('3 6 9', 'هذا لو `total = 0` داخل اللوب الخارجي.', 'lp_reset'),
       ('18', '`cout` داخل اللوب الخارجي، فتطبع 3 مرات.', 'lp_body'),
       ('1 3 6', 'الداخلي يلف مرتين لكل c.', 'lp_inner')],
      0, {'t': 'out'}, body=True,
      code='int total = 0;\nfor (int c = 1; c <= 3; c++) {\n    for (int e = 1; e <= 2; e++)\n        total = total + e * c;\n    cout << total << " ";\n}')

STARS_X = """#include <iostream>
using namespace std;
int main() {
    int n;
    cout << "Enter the number of lines: ";
    cin >> n;
    for (int line = n; line >= 1; line--) {
        cout << line << " ";
        for (int star = 1; star <= line; star++)
            cout << "*";
        cout << endl;
    }
    return 0;
}"""
write('r8_x', 'r8', 3, 'اكتب برنامج يقرا عدد السطور ويطبع هالشكل.',
      'Write a complete program that reads the number of lines n, then produces the following output using nested loops. (5 marks)',
      'Enter the number of lines: 4\n4 ****\n3 ***\n2 **\n1 *',
      STARS_X,
      ['اللوب الخارجي للسطور: من n لين 1 وينقص',
       'اللوب الداخلي للنجوم، وشرطه مربوط بالسطر: `star <= line`',
       'رقم السطر ينطبع في الخارجي قبل النجوم',
       '`endl` بعد اللوب الداخلي وداخل الخارجي'],
      ['lp_inner', 'lp_step', 'lp_body', 'loop_bound'],
      {'t': 'run', 'stdin': '4\n', 'out': 'Enter the number of lines: 4 ****\n3 ***\n2 **\n1 *'},
      marks=[1, 2, 1, 1], src='مبني على مثال النجوم في الشرائح (ش50 لين 52)',
      explain='اسأل نفسك سؤالين: كم سطر؟ هذا الخارجي. ووش فيه كل سطر؟ هذا الداخلي.')

# ───────────────────────────── bank ─────────────────────────────
_NUMS = [('~Print all elements except the first element.', 'آخر خانة تنطبع لما i = -1، وهي الخانة 0. فالأول ينطبع.', 'lp_index')]
mcq('lb1', 'r2', 3, 'وش تطبع هالأسطر؟',
    _NUMS + [('~Print all elements except the last element.', 'i = 3 تطبع الخانة 4، وتنزل لين i = -1 تطبع الخانة 0. الخانة 5 (آخر وحدة) ما تنطبع.', None),
             ('~Print all elements.', 'أول خانة ينطبع رقمها 3 + 1 = 4، والمصفوفة آخرها 5.', 'lp_index'),
             ('~Print all elements except the last two elements.', 'المطبوع `nums[i+1]`، فالخانة 4 تنطبع.', 'lp_index')],
    1, {'t': 'out', 'opt_out': ['1 30 26 15 4', '30 26 15 4 10', '1 30 26 15 4 10', '26 15 4 10'],
        'run_body': 'int nums[] = {10,4,15,26,30,1};\nfor (int i = 3; i >= -1; i--)\n    cout << nums[i+1] << " ";'},
    code='int nums[] = {10,4,15,26,30,1};\nfor (int i = 3; i >= -1; i--)\n    cout << nums[i+1] << "\\t";',
    src='فاينل 422 س12', en='The above statements will:')

mcq('lb2', 'r2', 3, 'نفس السؤال، بس i تبدأ من 4. وش تطبع؟',
    _NUMS + [('~Print all elements except the last element.', 'هذا لو i تبدأ من 3. هنا أول خانة 4 + 1 = 5، وهي الأخيرة.', 'lp_index'),
             ('~Print all elements.', 'من الخانة 5 لين الخانة 0: كلها، بالعكس.', None),
             ('~Print all elements except the last two elements.', 'المطبوع `nums[i+1]`، فالخانة 5 تنطبع.', 'lp_index')],
    2, {'t': 'out', 'opt_out': ['1 30 26 15 4', '30 26 15 4 10', '1 30 26 15 4 10', '26 15 4 10'],
        'run_body': 'int nums[] = {10,4,15,26,30,1};\nfor (int i = 4; i >= -1; i--)\n    cout << nums[i+1] << " ";'},
    code='int nums[] = {10,4,15,26,30,1};\nfor (int i = 4; i >= -1; i--)\n    cout << nums[i+1] << "\\t";',
    src='فاينل 422 س12 (نموذج 7)', en='The above statements will:')

trace('lb3', 'r7', 2, 'وش يطبع؟',
      [('$*$', 'i تبدأ من 1، فأول شي *.', 'lp_order'),
       ('*#$', 'i ما تصير 3: من 1 إلى 4.', 'lp_step'),
       ('$#', 'i تاخذ 1 و 4 بس.', 'lp_step'),
       ('*$', 'i = 1 تطبع *. و i = 4 تروح default: $. وبعدها 7 ويوقف.', None)],
      3, {'t': 'out'},
      code="int main() {\n    int i = 1;\n    while (i <= 5) {\n        switch (i) {\n            case 1: case 2: cout << '*';\n                break;\n            case 3: cout << '#';\n                break;\n            default: cout << '$';\n        }\n        i = i + 3;\n    }\n}",
      src='فاينل 422 س28 (نموذج 7)')

mcq('lb4', 'r7', 1, 'أي أمر يترك باقي أسطر اللفة ويروح للفة اللي بعدها؟',
    [('continue', 'تنطّ باقي اللفة وتكمل اللوب.', None),
     ('break', 'تطلّع من اللوب كله. وهذي جات في نموذج 1: تطلّع من اللوب بدري، أو تتجاوز باقي `switch`.', 'lp_break'),
     ('return', 'تنهي الدالة كلها.', 'return_ends'),
     ('default', 'هذي جزء من `switch`.', 'fallthrough')],
    0, {'t': 'manual', 'why': 'slide 61, same words'},
    en='Which statement skips the remaining statements in the loop and proceeds with the next iteration of the loop?',
    src='فاينل 422 س17 (كان صح وخطأ)')

trace('lb5', 'r2', 1, 'المستخدم كتب: `11 15 9 0 31`. وش يطبع؟',
      [('31\n0\n9\n15\n11', 'اللوب الأول يعبّي من 0 لين 4، والثاني يطبع من 4 لين 0: بالعكس.', None),
       ('11\n15\n9\n0\n31', 'اللوب الثاني يبدأ من 4 وينزل.', 'lp_step'),
       ('31\n0\n9\n15', 'الشرط `i >= 0`، فالخانة 0 تنطبع.', 'loop_bound'),
       ('0\n9\n15\n11', 'أول خانة تنطبع رقمها 4، وفيها 31.', 'lp_index')],
      0, {'t': 'out', 'stdin': '11 15 9 0 31'}, body=True,
      code='int number[10], i;\nfor (i = 0; i < 5; i++)\n    cin >> number[i];\nfor (i = 4; i >= 0; i--)\n    cout << number[i] << endl;',
      src='فاينل 2018 س2 (3 درجات)')

trace('lb6', 'r2', 3, 'وش يطبع؟ انتبه: `if` الأخيرة لحالها، مو تبع الـelse.',
      [('9#7#4#30#20#50#', 'كل رقم يتعدل ثم ينفحص على 5 بقيمته الجديدة: 12 صارت 15 ثم 30، و 15 صارت 10 ثم 20، و 22 صارت 25 ثم 50.', None),
       ('9#7#4#15#10#25#', 'بعد التعديل باقي `if` ثانية: اللي يقبل القسمة على 5 ينضرب في 2.', 'calc'),
       ('9#7#4#15#20#25#', 'لو فحصت 5 على القيمة القديمة طلعت كذا. الفحص على الجديدة.', 'lp_order'),
       ('9#7#9#30#20#50#', '9 تقبل القسمة على 3، فتصير 4.', 'mod')],
      0, {'t': 'out'}, body=True,
      code='int A[] = {6, 7, 9, 12, 15, 22};\nfor (int i = 0; i < 6; i++) {\n    if (A[i] % 2 == 0)\n        A[i] += 3;\n    else\n        if (A[i] % 3 == 0)\n            A[i] -= 5;\n    if (A[i] % 5 == 0)\n        A[i] *= 2;\n}\nfor (int i = 0; i < 6; i++)\n    cout << A[i] << "#";',
      src='فاينل 1440–1441 (3 درجات)')

table('lb7', 'r4', 2, 'قيمة `r` بعد كل لفة:',
      'int n = 372, r = 0;\nwhile (n > 0) {\n    r = r * 10 + n % 10;\n    n = n / 10;\n}',
      [('بعد اللفة 1', ['2', '3', '20'], '2', 'آخر خانة في 372 هي 2، و n تصير 37.'),
       ('بعد اللفة 2', ['27', '9', '72'], '27', '2 × 10 + 7. و n تصير 3.'),
       ('بعد اللفة 3', ['273', '372', '30'], '273', '27 × 10 + 3. و n تصير 0 فيوقف. انقلب الرقم.')],
      {'t': 'probe', 'body': True,
       'program': 'int n = 372, r = 0;\nwhile (n > 0) {\n    r = r * 10 + n % 10;\n    n = n / 10;\n    cout << r << "|";\n}'})

trace('lb8', 'r5', 2, 'المستخدم كتب: `20 30 40 5`. وش يطبع؟',
      [('24000 3', '20 ثم 600 ثم 24000. هنا الشرط خطأ، فالـ5 ما انقرت.', None),
       ('600 2', '600 أقل من 10000، فيقرا رقم بعد.', 'loop_bound'),
       ('120000 4', 'وقف عند 24000 قبل ما يقرا 5.', 'loop_bound'),
       ('10000 3', 'الناتج ما يوقف عند 10000 بالضبط. يوقف أول ما يتعداها.', 'lp_after')],
      0, {'t': 'out', 'stdin': '20 30 40 5'}, body=True,
      code='int number, product = 1, count = 0;\nwhile (product < 10000) {\n    cin >> number;\n    product *= number;\n    count++;\n}\ncout << product << " " << count;')

fill('lb9', 'r5', 2, 'أكمل الشرط: البرنامج يعيد الطلب لين تكون الدرجة من 0 لين 100.',
     'int score;\ncout << "Enter score: ";\ncin >> score;\nwhile (____________________) {\n    cout << "Enter score: ";\n    cin >> score;\n}\ncout << "Score = " << score;',
     'score < 0 || score > 100', ['score > 100 || score < 0', '!(score >= 0 && score <= 100)'],
     ['الشرط يوصف الدرجة **الغلط**، لأن اللوب يعيد ما دام الشرط صح', 'بينهم `||` مو `&&`: ما فيه رقم أقل من 0 وأكبر من 100 مع بعض'],
     ['range_and', 'lp_inf'],
     {'t': 'fill', 'body': True,
      'template': 'int score;\ncout << "Enter score: ";\ncin >> score;\nwhile (@@) {\n    cout << "Enter score: ";\n    cin >> score;\n}\ncout << "Score = " << score;',
      'cases': [('-5 120 88', 'Enter score: Enter score: Enter score: Score = 88'), ('100', 'Enter score: Score = 100'), ('0', 'Enter score: Score = 0')]},
     task_en='Complete the condition so the program keeps asking until the score is between 0 and 100.')

SCORES_X = """#include <iostream>
using namespace std;
int main() {
    const int SENTINEL = -999;
    float score, sum = 0, highest = 0;
    int count = 0, passed = 0;
    cout << "Enter score (or -999 to quit): ";
    cin >> score;
    while (score != SENTINEL) {
        sum = sum + score;
        count++;
        if (score >= 60)
            passed++;
        if (score > highest)
            highest = score;
        cout << "Enter score (or -999 to quit): ";
        cin >> score;
    }
    if (count == 0)
        cout << "No scores";
    else {
        cout << "Average = " << sum / count << endl;
        cout << "Highest = " << highest << endl;
        cout << "Passed = " << passed;
    }
    return 0;
}"""
_ASK = 'Enter score (or -999 to quit): '
write('lb10', 'r5', 3, 'اكتب برنامج يقرا درجات اختبار (من 0 لين 100) لين يكتب المستخدم `-999`، ثم يطبع المتوسط وأعلى درجة وكم واحد نجح.',
      'Write a complete program that reads exam scores (0 to 100) until the user enters -999, then prints the average, the highest score, and the number of students who passed (60 or more). If no score is entered, print "No scores". (6 marks)',
      _ASK + '70\n' + _ASK + '45\n' + _ASK + '92\n' + _ASK + '-999\nAverage = 69\nHighest = 92\nPassed = 2',
      SCORES_X,
      ['تقرا أول درجة قبل اللوب، والشرط `score != -999`',
       'المجموع والعدد والناجحين تبدأ من 0 وتزيد داخل اللوب',
       'أعلى درجة: `if (score > highest)` ثم تتبدل',
       'تقرا الدرجة الجاية آخر شي داخل اللوب',
       'المتوسط ينحسب **بعد** اللوب، ومع الكسر (المجموع `float`)',
       'ما تقسم على صفر إذا ما فيه درجات'],
      ['lp_sentinel', 'lp_acc', 'int_div', 'lp_place'],
      {'t': 'run', 'stdin': '70\n45\n92\n-999\n', 'out': _ASK * 4 + 'Average = 69\nHighest = 92\nPassed = 2'},
      marks=[1, 1, 1, 1, 1, 1], src='مبني على مثال الدرجات في الشرائح (ش37 و38)',
      explain='قبل اللوب: جهّز اللي يبدأ من صفر واقرا أول درجة. داخل اللوب: استخدم الدرجة ثم اقرا اللي بعدها. بعد اللوب: احسب واطبع.')

ODD_X = """#include <iostream>
using namespace std;
int main() {
    int number = -1;
    int sumOdd = 0, sumEven = 0, skipped = 0;
    while (number != 0) {
        cout << "Enter number: ";
        cin >> number;
        if (number < 0) {
            skipped++;
            continue;
        }
        if (number % 2 == 0)
            sumEven = sumEven + number;
        else
            sumOdd = sumOdd + number;
    }
    cout << "Sum odd = " << sumOdd << ", Sum even = " << sumEven << endl;
    cout << "Skipped = " << skipped;
    return 0;
}"""
_EN = 'Enter number: '
write('lb11', 'r7', 3, 'اكتب برنامج يقرا أرقام لين يكتب 0، ويطبع مجموع الفردي ومجموع الزوجي. السالب ما ينجمع، بس يطبع كم سالب انكتب.',
      'Write a complete program that outputs the sum of odd numbers and the sum of even numbers. If a number is negative, skip it but count it. The user enters 0 to end the data entry. (6 marks)',
      _EN + '7\n' + _EN + '-4\n' + _EN + '10\n' + _EN + '3\n' + _EN + '-1\n' + _EN + '0\nSum odd = 10, Sum even = 10\nSkipped = 2',
      ODD_X,
      ['اللوب يوقف عند 0، و `number` لها قيمة قبل أول فحص',
       'القراءة داخل اللوب وقبل الشروط',
       'السالب ينعد وما يدخل في أي مجموع (`continue` أو `else`)',
       'الفردي والزوجي بـ `number % 2`',
       'المجموعين والعداد يبدون من 0، وينطبعون بعد اللوب'],
      ['lp_inf', 'mod', 'lp_acc', 'lp_break'],
      {'t': 'run', 'stdin': '7\n-4\n10\n3\n-1\n0\n', 'out': _EN * 6 + 'Sum odd = 10, Sum even = 10\nSkipped = 2'},
      marks=[1, 1, 2, 1, 1], src='مبني على الشرائح (ش63 لين 65)',
      explain='القراءة أول سطر في اللوب، فـ`continue` ما تعلّق: كل لفة جديدة تقرا رقم جديد.')

SORT_X = """#include <iostream>
using namespace std;
int main() {
    int a[7];
    for (int i = 0; i < 7; i++) {
        cout << "Enter an integer in the position " << i + 1 << ": ";
        cin >> a[i];
    }
    for (int k = 1; k < 7; k++)
        for (int i = 0; i < 6; i++)
            if (a[i] > a[i + 1]) {
                int temp = a[i];
                a[i] = a[i + 1];
                a[i + 1] = temp;
            }
    cout << "The ordering array is:";
    for (int i = 0; i < 7; i++)
        cout << " " << a[i];
    return 0;
}"""
write('lb12', 'r8', 3, 'اكتب برنامج يقرا 7 أرقام في مصفوفة ويرتبها من الأصغر للأكبر.',
      'Write a C++ Program to sort numbers from lowest to highest of 7 entries (entered by user) using an array. (6 marks)',
      ''.join('Enter an integer in the position %d: %d\n' % (i + 1, v) for i, v in enumerate([12, 15, 4, 8, 2, 17, 10])) + 'The ordering array is: 2 4 8 10 12 15 17',
      SORT_X,
      ['تقرا 7 أرقام بلوب من 0 لين 6',
       'لوب داخل لوب: الداخلي يقارن كل جارين، والخارجي يعيد المرور 6 مرات',
       'الداخلي يوقف عند 5 (`i < 6`)، عشان `a[i + 1]` ما تطلع برا المصفوفة',
       'التبديل بمتغير ثالث `temp`',
       'تطبع المصفوفة بعد ما يخلص الترتيب'],
      ['loop_bound', 'lp_inner', 'lp_index'],
      {'t': 'run', 'stdin': '12 15 4 8 2 17 10',
       'out': ''.join('Enter an integer in the position %d: ' % i for i in range(1, 8)) + 'The ordering array is: 2 4 8 10 12 15 17'},
      marks=[1, 2, 1, 1, 1], src='فاينل 1440–1441 (6 درجات)',
      explain='كل مرور يدفع أكبر رقم لآخر المصفوفة. بعد 6 مرات كل رقم في مكانه.',
      note='الترتيب مو في شرائح اللوب. جا في الاختبار مع المصفوفات.')

COURSE_X = """#include <iostream>
using namespace std;
int main() {
    int id;
    float score, total, sum;
    for (int student = 1; student <= 2; student++) {
        cout << "Enter Student ID: ";
        cin >> id;
        sum = 0;
        for (int course = 1; course <= 2; course++) {
            total = 0;
            for (int exam = 1; exam <= 3; exam++) {
                cout << "Course " << course << ", exam " << exam << ": ";
                cin >> score;
                total = total + score;
            }
            cout << "Total of course " << course << " = " << total << endl;
            sum = sum + total;
        }
        cout << "Average of student " << id << " = " << sum / 2 << endl;
    }
    return 0;
}"""


def _course(rows):
    said, asked = '', ''
    for sid, courses in rows:
        said += 'Enter Student ID: %d\n' % sid
        asked += 'Enter Student ID: '
        for c, ex in enumerate(courses, 1):
            for e, v in enumerate(ex, 1):
                said += 'Course %d, exam %d: %d\n' % (c, e, v)
                asked += 'Course %d, exam %d: ' % (c, e)
            t = 'Total of course %d = %d\n' % (c, sum(ex))
            said += t
            asked += t
        a = 'Average of student %d = %g\n' % (sid, sum(map(sum, courses)) / 2)
        said += a
        asked += a
    nums = ' '.join('%d %s' % (sid, ' '.join(str(v) for ex in cs for v in ex)) for sid, cs in rows)
    return said, asked, nums


_said, _asked, _nums = _course([(438, [[20, 25, 40], [18, 22, 35]]), (439, [[15, 20, 30], [25, 28, 40]])])
write('lb13', 'r8', 3, 'عندنا طالبين، كل طالب له مقررين، وكل مقرر 3 اختبارات. اكتب برنامج يطبع مجموع كل مقرر، ومتوسط المجموعين لكل طالب.',
      'Each student has two courses and each course has three exams. Write a program that reads the ID and the exam scores of 2 students, prints the total mark of each course, then the average of the two totals for each student. (7 marks)',
      _said.rstrip('\n'), COURSE_X,
      ['ثلاث لوبات داخل بعض: الطلاب، ثم المقررات، ثم الاختبارات',
       '`total = 0` داخل لوب المقررات وقبل لوب الاختبارات',
       '`sum = 0` داخل لوب الطلاب وقبل لوب المقررات',
       'رقم الطالب ينقرا مرة وحدة لكل طالب',
       'مجموع المقرر ينطبع بعد لوب الاختبارات، والمتوسط بعد لوب المقررات'],
      ['lp_reset', 'lp_inner', 'lp_acc', 'lp_body'],
      {'t': 'run', 'stdin': _nums, 'out': _asked},
      marks=[2, 2, 1, 1, 1], src='مبني على مثال الطلاب في الشرائح (ش53 لين 56)',
      explain='القاعدة: كل مجموع يتصفّر قبل اللوب اللي يعبّيه، وينطبع بعده.')

bank('lbank', ['lb5', 'lb1', 'lb7', 'lb3', 'lb4', 'lb8', 'lb2', 'lb6', 'lb9', 'lb10', 'lb11', 'lb12', 'lb13'])

# ───────────────────────────── the mock exam's share ─────────────────────────────
trace('m34', 'r7', 2, 'وش يطبع؟',
      [('22', '1 + 5 + 7 + 9. الـ3 تنطّ بـ`continue`، وعند 11 `break` توقف اللوب.', None),
       ('25', '3 تنطّ بـ`continue`، فما تنجمع.', 'lp_break'),
       ('1', '`continue` تنطّ اللفة بس، ما توقف اللوب.', 'lp_break'),
       ('33', '`break` توقف قبل ما تنجمع 11.', 'lp_order')],
      0, {'t': 'out'}, body=True,
      code='int s = 0;\nfor (int i = 1; i <= 15; i = i + 2) {\n    if (i == 3)\n        continue;\n    if (i > 9)\n        break;\n    s = s + i;\n}\ncout << s;')
trace('m35', 'r8', 2, 'وش يطبع؟',
      [('*\n***\n*****', 'السطور عند i = 1 و 3 و 5، وفي كل سطر i نجوم.', None),
       ('*\n**\n***', 'i تزيد 2، مو 1.', 'lp_step'),
       ('*****\n***\n*', 'i تبدأ من 1 وتزيد.', 'lp_step'),
       ('*\n***', '5 داخلة، لأن الشرط `<=`.', 'loop_bound')],
      0, {'t': 'out'}, body=True,
      code='for (int i = 1; i <= 5; i = i + 2) {\n    for (int j = 1; j <= i; j++)\n        cout << "*";\n    cout << endl;\n}')
trace('m36', 'r6', 2, 'وش يطبع؟',
      [('10 7', '(2,3) ثم (5,5) ثم (10,7). هنا 10 مو أقل من 9، فيوقف.', None),
       ('5 5', '5 أقل من 9، فيلف مرة بعد.', 'loop_bound'),
       ('17 9', 'عند a = 10 الشرط خطأ، فما فيه لفة رابعة.', 'loop_bound'),
       ('10 5', 'b تزيد 2 في نفس اللفة، بعد ما تنجمع.', 'lp_order')],
      0, {'t': 'out'}, body=True,
      code='int a = 1, b = 1;\ndo {\n    a = a + b;\n    b = b + 2;\n} while (a < 9);\ncout << a << " " << b;')
trace('m37', 'r5', 2, 'المستخدم كتب: `6 -2 9 0 5`. وش يطبع؟',
      [('15 2', '6 و 9 موجبة فتنجمع، و `-2` تنطّ، والـ0 يوقف.', None),
       ('13 3', '`-2` ما تنجمع ولا تنعد.', 'lp_sentinel'),
       ('20 3', 'اللوب وقف عند 0، فالـ5 ما انقرت.', 'lp_sentinel'),
       ('6 1', '`-2` ما توقف اللوب. اللي يوقفه 0.', 'lp_break')],
      0, {'t': 'out', 'stdin': '6 -2 9 0 5'}, body=True,
      code='int x, sum = 0, n = 0;\ncin >> x;\nwhile (x != 0) {\n    if (x > 0) {\n        sum = sum + x;\n        n++;\n    }\n    cin >> x;\n}\ncout << sum << " " << n;')
