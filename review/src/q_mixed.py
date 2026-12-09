# -*- coding: utf-8 -*-
"""Questions: mixed (both chapters) and the 20-question practice exam."""
from qlib import mcq, trace, table, write, fill, bank

# ───────────────────────────── مدموج ─────────────────────────────
trace('mx1', 'f7', 2, 'وش يطبع؟',
      [('Hello! hello', 's نسخة من w: تغيّرت وانطبعت داخل الدالة. و w في main باقية hello.', None),
       ('Hello! Hello!', 'النص ينمرر نسخة مثل أي متغير عادي.', 'copy_param'),
       ('72ello! hello', 's[0] خانة حرف، فالرقم 72 ينحفظ فيها كحرف H.', 'toupper_int'),
       ('hello! hello', 'toupper تحوّل h إلى H.', 'calc')],
      0, {'t': 'out'},
      code='void shout(string s) {\n    s[0] = toupper(s[0]);\n    s = s + "!";\n    cout << s << " ";\n}\nint main() {\n    string w = "hello";\n    shout(w);\n    cout << w;\n}')

trace('mx2', 'f4', 3, 'وش يطبع؟',
      [('9 3', 'CSC115: ثلاث كبيرة (6) وثلاث أرقام (3) = 9. و Go Home: G (2) و o (1)، وعند المسافة return توقف الدالة: 3.', None),
       ('9 7', 'return عند المسافة تنهي الدالة على طول.', 'return_ends'),
       ('6 3', 'الأرقام مو كبيرة ولا مسافة، فتروح للـelse وتزيد 1.', 'else_branch'),
       ('9 2', 'o حرف صغير وتزيد 1 قبل المسافة.', 'calc')],
      0, {'t': 'out'},
      code='int score(string s) {\n    int n = 0;\n    for (int i = 0; i < s.length(); i++) {\n        if (isupper(s[i]))\n            n += 2;\n        else if (s[i] == \' \')\n            return n;\n        else\n            n++;\n    }\n    return n;\n}\nint main() {\n    cout << score("CSC115") << " " << score("Go Home");\n}')

write('mx3', 'f3', 2, 'اكتب دالة `countUpper` تستقبل نص وترجع عدد الحروف الكبيرة فيه، و main يقرأ كلمة ويطبع النتيجة.',
      'Write a function countUpper that receives a string and returns the number of uppercase letters in it. Then write main that reads a word and prints the result.',
      'Enter a word: HappyDay\nUppercase letters: 2',
      '#include <iostream>\n#include <string>\n#include <cctype>\nusing namespace std;\nint countUpper(string s);\nint main() {\n    string word;\n    cout << "Enter a word: ";\n    cin >> word;\n    cout << "Uppercase letters: " << countUpper(word);\n    return 0;\n}\nint countUpper(string s) {\n    int count = 0;\n    for (int i = 0; i < s.length(); i++)\n        if (isupper(s[i]))\n            count++;\n    return count;\n}',
      ['فيه prototype قبل main', 'نوع الباراميتر string', 'اللوب يبدأ من 0 ويوقف قبل `length()`', 'الدالة ترجّع count', 'الاستدعاء داخل cout'],
      ['proto', 'loop_bound', 'return_ends'],
      {'t': 'run', 'stdin': 'HappyDay\n', 'out': 'Enter a word: Uppercase letters: 2'})

trace('mx4', 'f3', 2, 'وش يطبع؟',
      [('7', 'value ترجع 10 كل ما جا حرف صغير.', 'calc'),
       ('8', 'آخر حرف a صغير، فـvalue ترجع 10.', 'calc'),
       ('10', 'A و X: 1 ثم 2. r صغير: 10. W: 11. a صغير: 10.', None),
       ('11', 'آخر حرف a صغير، فيرجعها 10.', 'calc')],
      2, {'t': 'out'}, src='فاينل 422 س23',
      code="int value = 0;\nvoid check(int n, bool b) {\n  if (b)\n    value++;\n  else\n    value = 10;\n}\nint main() {\n  char letters[5] = {'A', 'X', 'r', 'W', 'a'};\n  for (int i = 0; i < 5; i++)\n    check(i, isupper(letters[i]));\n  cout << value;\n}")

trace('mx5', 'f10', 3, 'وش يطبع؟',
      [('Hi** 4', 'addStar تغيّر العامة مرتين. addPlus عندها باراميتر اسمه msg، فتغيّر نسختها بس.', None),
       ('Hi*+* 5', 'msg داخل addPlus نسخة، والعامة ما تتغير.', 'same_name'),
       ('Hi* 3', 'addStar انتنادت مرتين.', 'calc'),
       ('Hi**+ 5', 'addPlus انتنادت قبل addStar الثانية، وتغيّر نسختها بس.', 'same_name')],
      0, {'t': 'out'},
      code='string msg = "Hi";\nvoid addStar() {\n    msg = msg + "*";\n}\nvoid addPlus(string msg) {\n    msg = msg + "+";\n}\nint main() {\n    addStar();\n    addPlus(msg);\n    addStar();\n    cout << msg << " " << msg.length();\n}')

fill('mx6', 's5', 3, 'أكمل سطر الـreturn عشان الدالة ترجع أول كلمة من النص.',
     'string firstWord(string s) {\n    int p = s.find(" ");\n    if (p == -1)\n        return s;\n    return ______________;\n}',
     's.substr(0, p)', ['s.substr(0, s.find(" "))'],
     ['يبدأ من 0', 'الرقم الثاني p نفسه: عدد الحروف قبل المسافة', 'ما تطرح 1 من p'],
     ['substr_end', 'find_none'],
     {'t': 'fill', 'template': 'string firstWord(string s) {\n    int p = s.find(" ");\n    if (p == -1)\n        return s;\n    return @@;\n}\nint main() { cout << firstWord("Hello there") << "," << firstWord("Single"); }',
      'cases': [('', 'Hello,Single')]})

bank('mixed', ['mx1', 'mx5', 'mx2', 'mx4', 'mx6', 'mx3'])

# ───────────────────────────── الاختبار التجريبي ─────────────────────────────
mcq('m1', 's2', 1, 'وش يطبع؟',
    [('y', 'R=0، i=1، y=2.', None),
     ('i', 'العد يبدأ من 0.', 'idx1'),
     ('a', 'الخانة 2 هي y.', 'idx1'),
     ('d', 'الخانة 2 هي y.', 'calc')],
    0, {'t': 'out'}, body=True, code='string s = "Riyadh";\ncout << s.at(2);')

trace('m2', 's5', 2, 'وش يطبع؟',
      [('8 base', 't = "database" ثم D كبيرة. الطول 8، و substr(4, 4) أربع حروف من الخانة 4.', None),
       ('8 abas', 'العد يبدأ من 0، فالخانة 4 هي b.', 'idx1'),
       ('7 base', 'data أربع و base أربع: 8.', 'calc'),
       ('8 b', 'الرقم الثاني في substr عدد حروف.', 'substr_end')],
      0, {'t': 'out'}, body=True,
      code='string s = "data";\nstring t = s + "base";\nt[0] = \'D\';\ncout << t.length() << " " << t.substr(4, 4);')

mcq('m3', 's6', 2, 'أي سطر يحوّل `s` من `"Code"` إلى `"Coding"`؟',
    [('s.replace(3, 1, "ing");', 'تشيل e (الخانة 3) وتحط ing: Cod + ing.', None),
     ('s.insert(3, "ing");', 'insert ما تشيل e: تطلع Codinge.', 'replace_ins'),
     ('s.replace(4, 0, "ing");', 'هذي تضيف في الآخر بدون ما تشيل: Codeing.', 'replace_ins'),
     ('s = s + "ing";', 'هذي تطلع Codeing.', 'replace_ins')],
    0, {'t': 'value', 'harness': 'string s = "Code";\n@@\ncout << s;', 'target': 'Coding',
        'opts': ['s.replace(3, 1, "ing");', 's.insert(3, "ing");', 's.replace(4, 0, "ing");', 's = s + "ing";']},
    body=True, code='string s = "Code";')

trace('m4', 's5', 3, 'وش يطبع؟',
      [('3', 'يلقى - في الخانات 1 و 3 و 5، وبعدها find ترجع -1 ويوقف.', None),
       ('4', 'فيه ثلاث - بس.', 'calc'),
       ('2', 'البحث يبدأ من p + 1، يعني بعد آخر وحدة لقاها، فيلقى الكل.', 'find_after'),
       ('~البرنامج ما يوقف', 'p + 1 تخلي البحث يتقدم، و find ترجع -1 في الآخر.', 'find_pos')],
      0, {'t': 'out'}, body=True,
      code='string s = "a-b-c-d";\nint count = 0;\nint p = s.find("-");\nwhile (p != -1) {\n    count++;\n    p = s.find("-", p + 1);\n}\ncout << count;')

trace('m5', 's2', 2, 'وش يطبع؟',
      [('Tvo', 'كل حرف يزيد واحد: S→T، u→v، n→o، وتنحفظ حروف.', None),
       ('Sun1', '+= على خانة حرف تزيد رقمه، ما تلزق.', 'char_num'),
       ('84118111', 'النتيجة ترجع تنحفظ في خانة حرف، فتنطبع حروف.', 'char_num'),
       ('Tun', 'اللوب يمشي على كل الحروف.', 'loop_bound')],
      0, {'t': 'out'}, body=True,
      code='string s = "Sun";\nfor (int i = 0; i < s.length(); i++)\n    s[i] += 1;\ncout << s;')

fill('m6', 's5', 2, 'أكمل السطر عشان يطبع آخر 3 حروف من الكلمة.',
     'string s;\ncin >> s;\ncout << ______________________;',
     's.substr(s.length() - 3, 3)', ['s.substr(s.length() - 3)', 's.substr(s.length() - 3, 10)'],
     ['يبدأ من `length() - 3`', 'ياخذ 3 حروف (أو أي رقم أكبر)'],
     ['substr_end', 'lastidx'],
     {'t': 'fill', 'body': True, 'template': 'string s;\ncin >> s;\ncout << @@;',
      'cases': [('Programming\n', 'ing'), ('CSC115\n', '115')]},
     sample='Programming\ning')

mcq('m7', 's7', 1, 'المستخدم كتب `King Saud`. وش يطبع؟',
    [('9', 'getline تقرأ السطر كامل مع المسافة: 9 حروف.', None),
     ('4', 'هذا لو كان cin. getline تقرأ السطر كامل.', 'cin_space'),
     ('8', 'المسافة حرف وتنحسب.', 'space'),
     ('10', 'King أربع، ومسافة، و Saud أربع: 9.', 'calc')],
    0, {'t': 'out', 'stdin': 'King Saud\n'}, body=True,
    code='string s;\ngetline(cin, s);\ncout << s.length();')

mcq('m8', 'f2', 1, 'وش يطبع؟',
    [('7 8', 'floor تنزل (7)، و ceil تطلع (8).', None),
     ('8 7', 'floor تنزل و ceil تطلع، مو العكس.', 'ceil_floor'),
     ('7 7', 'ceil(7.01) تطلع لـ8 حتى لو الكسر صغير.', 'ceil_floor'),
     ('8 8', 'floor(7.99) تنزل لـ7 حتى لو قريبة من 8.', 'ceil_floor')],
    0, {'t': 'out'}, body=True, code='cout << floor(7.99) << " " << ceil(7.01);')

mcq('m9', 'f5', 2, 'الدالة `float area(float w, float h)`. أي استدعاء صحيح؟',
    [('area(a, b);', 'قيمتين، و a الـint تتحول لـfloat.', None),
     ('area(b);', 'تبي قيمتين.', 'arg_count'),
     ('area(a, b, 1);', 'تبي قيمتين بس.', 'arg_count'),
     ('area("3", b);', '"3" نص مو رقم.', 'arg_type')],
    0, {'t': 'compile', 'harness': '#include <iostream>\nusing namespace std;\nfloat area(float w, float h) { return w * h; }\nint main() {\n  int a = 3;\n  float b = 2.5;\n  @@\n}',
        'opts': ['area(a, b);', 'area(b);', 'area(a, b, 1);', 'area("3", b);']},
    code='int a = 3;\nfloat b = 2.5;')

trace('m10', 'f4', 2, 'وش يطبع؟',
      [('5 5', 'calc(3, 8): 8 - 3 = 5. calc(10, 4) = 6، بعدها calc(6, 1) = 5.', None),
       ('-5 5', '3 أصغر من 8، فالـif خطأ ويرجع b - a.', 'return_ends'),
       ('5 6', 'فيه استدعاء ثاني: calc(6, 1).', 'nested'),
       ('5 -5', 'calc(6, 1): 6 أكبر، فيرجع 6 - 1.', 'calc')],
      0, {'t': 'out'},
      code='int calc(int a, int b) {\n    if (a > b)\n        return a - b;\n    return b - a;\n}\nint main() {\n    cout << calc(3, 8) << " " << calc(calc(10, 4), 1);\n}')

trace('m11', 'f10', 3, 'وش يطبع؟',
      [('10 10 70 7', 'f تغيّر نسختها: 10. g تغيّر العامة: 10. بعدها المحلية 7 تنرسل: 70. وآخر سطر المحلية 7.', None),
       ('10 100 70 70', 'f عندها باراميتر اسمه k، فما تلمس العامة.', 'same_name'),
       ('10 10 100 7', 'بعد `int k = 7`، k في main تقصد المحلية.', 'mid_local'),
       ('10 10 70 70', 'f تغيّر نسختها، والمحلية باقية 7.', 'copy_param')],
      0, {'t': 'out'},
      code='int k = 1;\nvoid f(int k) {\n    k = k * 10;\n    cout << k << " ";\n}\nvoid g() {\n    k = k * 10;\n    cout << k << " ";\n}\nint main() {\n    f(k);\n    g();\n    int k = 7;\n    f(k);\n    cout << k;\n}')

trace('m12', 'f8', 3, 'وش يطبع؟',
      [('6 8 8', 'أول استدعاء: 1+2+3 = 6 و x[0] صارت 6. الثاني: 6+2 = 8 و x[0] صارت 8.', None),
       ('6 3 1', 'المصفوفة تنمرر بعنوانها، فـa[0] = s تغيّر x.', 'array_ref'),
       ('6 8 6', 'الاستدعاء الثاني غيّر x[0] لـ8 قبل الطباعة.', 'array_ref'),
       ('6 3 3', 'x[0] صارت 6 بعد أول استدعاء، فالثاني يجمع 6 + 2.', 'array_ref')],
      0, {'t': 'out'},
      code='int sumArr(int a[], int n) {\n    int s = 0;\n    for (int i = 0; i < n; i++)\n        s += a[i];\n    a[0] = s;\n    return s;\n}\nint main() {\n    int x[4] = {1, 2, 3, 4};\n    int t = sumArr(x, 3);\n    int u = sumArr(x, 2);\n    cout << t << " " << u << " " << x[0];\n}')

mcq('m13', 'f6', 1, 'أي prototype صحيح لدالة تستقبل حرف وما ترجع شي؟',
    [('void show(char c);', 'void ونوع الباراميتر و ;.', None),
     ('void show(char c)', 'الـprototype ينتهي بـ;.', 'proto'),
     ('char show();', 'هذي ترجع حرف وما تستقبل شي.', 'void_use'),
     ('show(char c);', 'ناقص نوع الرجوع void.', 'proto')],
    0, {'t': 'compile', 'harness': '#include <iostream>\nusing namespace std;\n@@\nint main() { show(\'x\'); }\nvoid show(char c) { cout << c; }',
        'opts': ['void show(char c);', 'void show(char c)', 'char show();', 'show(char c);']})

table('m14', 'f10', 3, 'قيمة `g` **العامة** بعد كل سطر:',
      ' 1 #include <iostream>\n 2 using namespace std;\n 3 int g = 4;\n 4 int twice(int g) {\n 5   g = g * 2;\n 6   return g;\n 7 }\n 8 int main() {\n 9   g = twice(g);\n10   twice(g);\n11   g = g + twice(1);\n12   cout << g;\n13 }',
      [('بعد السطر 9', ['8', '4', '16'], '8', 'twice ترجع 8، و main تحفظها في العامة.'),
       ('بعد السطر 10', ['8', '16', '4'], '8', 'الراجع ما انحفظ، و g داخل twice نسخة.'),
       ('بعد السطر 11', ['10', '18', '12'], '10', 'twice(1) ترجع 2، و 8 + 2 = 10.')],
      {'t': 'trace_global', 'lab': 'mock_twice', 'var': 'g', 'rows': [(9, 1), (10, 1), (11, 1)]},
      lab='mock_twice')

trace('m15', 'f3', 2, 'وش يطبع؟',
      [('12 M', 'toupper ترجع 77، ناقص 65 = 12. و static_cast تطبع M.', None),
       ('M M', 'toupper ترجع رقم، والطرح يطلع رقم.', 'toupper_int'),
       ('77 M', 'فيه طرح `- \'A\'` بعد toupper.', 'calc'),
       ('12 m', 'toupper تحوّل m إلى M.', 'toupper_int')],
      0, {'t': 'out'}, body=True,
      code="char a = 'm';\ncout << toupper(a) - 'A' << \" \" << static_cast<char>(toupper(a));")

write('m16', 'f8', 2, 'اكتب دالة `countEven` ترجع عدد الأرقام الزوجية في مصفوفة، وجرّبها على {3, 8, 10, 7, 6}.',
      'Write a function int countEven(int list[], int size) that returns how many even numbers are in the array.',
      'Even numbers: 3',
      '#include <iostream>\nusing namespace std;\nint countEven(int list[], int size);\nint main() {\n    int nums[5] = {3, 8, 10, 7, 6};\n    cout << "Even numbers: " << countEven(nums, 5);\n    return 0;\n}\nint countEven(int list[], int size) {\n    int count = 0;\n    for (int i = 0; i < size; i++)\n        if (list[i] % 2 == 0)\n            count++;\n    return count;\n}',
      ['`list[i] % 2 == 0` للزوجي', 'العداد يرجع بـ return بعد اللوب', 'الاستدعاء يرسل المصفوفة وحجمها'],
      ['array_ref', 'loop_bound', 'return_ends'],
      {'t': 'run', 'stdin': '', 'out': 'Even numbers: 3'})

write('m17', 'f4', 2, 'اكتب دالة void اسمها `printLine` تطبع الحرف c عدد n مرات في سطر، وناديها مرتين.',
      "Write a void function printLine(char c, int n) that prints c n times then a new line. Call printLine('*', 5) then printLine('-', 3).",
      '*****\n---',
      "#include <iostream>\nusing namespace std;\nvoid printLine(char c, int n);\nint main() {\n    printLine('*', 5);\n    printLine('-', 3);\n    return 0;\n}\nvoid printLine(char c, int n) {\n    for (int i = 1; i <= n; i++)\n        cout << c;\n    cout << endl;\n}",
      ['نوع الدالة void وما فيها return بقيمة', 'اللوب يتكرر n مرة بالضبط', 'endl بعد اللوب مو داخله', 'الاستدعاء سطر لحاله'],
      ['void_use', 'loop_bound'],
      {'t': 'run', 'stdin': '', 'out': '*****\n---'})

trace('m18', 'f4', 3, 'وش يطبع؟',
      [('Fin# Final Final', 'tag(w, 3): أول 3 حروف و #. tag(w, 9): 9 أكبر من الطول فترجع s. و w ما تغيّرت.', None),
       ('Fin# Final# Final', 'return s تنهي الدالة، فما يوصل للسطر اللي بعده.', 'return_ends'),
       ('Fin# Final Fin#', 's نسخة، فـw باقية Final.', 'copy_param'),
       ('Fina# Final Final', 'substr(0, 3) تاخذ 3 حروف.', 'substr_end')],
      0, {'t': 'out'},
      code='string tag(string s, int n) {\n    if (n > s.length())\n        return s;\n    return s.substr(0, n) + "#";\n}\nint main() {\n    string w = "Final";\n    cout << tag(w, 3) << " " << tag(w, 9) << " " << w;\n}')

mcq('m19', 'f5', 2, 'وش يطبع؟',
    [('5', 'f(57) = 7. بعدها 7 + 8 = 15، و f(15) = 5.', None),
     ('15', 'الـ15 تنرسل لـf مرة ثانية.', 'nested'),
     ('7', 'هذي f(57) بس، وبعدها فيه جمع واستدعاء ثاني.', 'nested'),
     ('1', '15 % 10 = 5.', 'calc')],
    0, {'t': 'out'},
    code='int f(int x) {\n    return x % 10;\n}\nint main() {\n    cout << f(f(57) + 8);\n}')

fill('m20', 'f5', 2, 'أكمل السطر عشان `big` تاخذ الأكبر بين `a` و `b + c` باستخدام larger.',
     'float larger(float x, float y) {\n    if (x >= y)\n        return x;\n    return y;\n}\nint main() {\n    float a, b, c;\n    cin >> a >> b >> c;\n    float big = ______________;\n    cout << big;\n}',
     'larger(a, b + c)', ['larger(b + c, a)'],
     ['ترسل a و b + c كقيمتين', 'ما تكتب float داخل الاستدعاء'],
     ['arg_count', 'nested'],
     {'t': 'fill', 'template': 'float larger(float x, float y) { if (x >= y) return x; return y; }\nint main() {\n  float a, b, c;\n  cin >> a >> b >> c;\n  float big = @@;\n  cout << big;\n}',
      'cases': [('5 1 2\n', '5'), ('1 2 3\n', '5')]})

bank('mock', ['m1', 'm2', 'm3', 'm4', 'm5', 'm6', 'm7', 'm8', 'm9', 'm10', 'm11', 'm12', 'm13', 'm14', 'm15', 'm16', 'm17', 'm18', 'm19', 'm20'])
