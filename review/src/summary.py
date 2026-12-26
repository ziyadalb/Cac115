# -*- coding: utf-8 -*-
"""The summary page: every lesson on one page (the essentials, how its code is written, what to watch for),
then every writing question of the site with its solution.

A lesson here is a flat list of blocks, like an idea (kinds are listed in ideas_core.py), and always three
steps: الأساس، كيف ينكتب، انتبه. Kinds used only here:
  ('h', text)                    a heading inside a step
  ('vals', {...})                what you write, what comes out, why. Keys:
                                 head, rows, setup (declarations every row starts from), cap (what the page
                                 shows of the setup; '' hides it), and at most one of
                                 show  variables printed after the row, one column each
                                 put   what is printed after the row
                                 wrap  a frame with @@ for the row
                                 With none of them the row prints itself. seq: rows run one after another.
                                 A row is (code, value or [values], why[, typed]); code may be (shown, run).
                                 A value of ؟ is not checked: the variable has no value yet.
  ('want', [heads], rows, setup, frame)   what the question says and the code for it; a row is (text, code).
                                 setup declares what the codes use; frame (with @@) is for code outside main
  ('calc', [(expression, note)]) one expression worked out line by line; every line has the same value
  ('words', [term, ...])         terms with their meanings from the glossary
  ('traps', chapter)             the chapter's lines of the trap sheet
A ('table', head, rows, program) beside a code is a trace: the program prints its rows, cells split by |
(صح is 1, خطأ is 0, any other Arabic cell is empty).
An ('anno', ...) output with [[typed]] in it is a sample run: what the user types is inside the marks.
Its 7th item is a frame with @@ around the code, for tools/verify.py only.
tools/verify.py compiles and runs all of it.
"""

STUDENT = '''class Student {
  string name;
  int mark;
public:
  void readData() { cin >> name >> mark; }
  int getMark() { return mark; }
};
int main() {
@@
}'''

SUMMARY = [
# ───────────────────────────── 3. Operators ─────────────────────────────
{
 'id': 'op', 'n': 3, 'ch': 'pre', 'title': 'العمليات', 'en': 'Operators', 'to': 'pre-3',
 'exam': 'فاينل 422 س7. وتدخل في أي سؤال فيه حساب أو شرط.',
 'blocks': [
  ('step', 'الأساس'),
  ('h', 'الأنواع'),
  ('table', ['النوع', 'وش يشيل', 'مثال'], [
     ['`int`', 'عدد بدون فاصلة', '`int n = 3;`'],
     ['`double` و `float`', 'عدد فيه فاصلة', '`double price = 2.5;`'],
     ['`char`', 'حرف واحد', "`char c = 'A';`"],
     ['`string`', 'نص', '`string s = "Hello";`'],
     ['`bool`', 'صح أو خطأ', '`bool found = true;`'],
  ]),
  ('p', 'الاسم حروف وأرقام و `_`، وما يبدأ برقم ولا فيه مسافة. و `const` يعني القيمة ما تتغيّر. والمتغير اللي ما عطيته قيمة فيه رقم عشوائي.'),
  ('foot', 'شرائح المتغيرات ما وصلتني، فهذا الجزء من الواجب 2.'),

  ('h', 'القسمة والباقي'),
  ('vals', {'head': ['تكتب', 'يطلع', 'ليش'], 'rows': [
     ('7 / 4', '1', 'الاثنين int: الكسر يروح'),
     ('7.0 / 4', '1.75', 'واحد فيه فاصلة يكفي'),
     ('7 % 4', '3', 'الباقي: 4 تدخل مرة، ويبقى 3'),
     ('17 % 5', '2', '5 تدخل 3 مرات، ويبقى 2'),
  ]}),
  ('rule', '`%` مع `int` بس. والقسمة على صفر غلط: البرنامج يوقف (fatal error).'),

  ('h', 'مين ينحسب أول؟'),
  ('table', ['الدور', 'العملية', 'ملاحظة'], [
     ['1', '`( )`', 'من الأقواس الداخلية'],
     ['2', '`!` و `-x`', 'على قيمة وحدة'],
     ['3', '`*` و `/` و `%`', ''],
     ['4', '`+` و `-`', ''],
     ['5', '`<` و `<=` و `>` و `>=`', ''],
     ['6', '`==` و `!=`', ''],
     ['7', '`&&`', 'صح إذا الاثنين صح'],
     ['8', '`||`', 'صح إذا واحد صح'],
     ['9', '`=`', 'آخر شي: تحفظ الناتج'],
  ]),
  ('p', 'نفس الدور؟ من اليسار لليمين. وهذا مثال الشرائح خطوة خطوة:'),
  ('calc', [
     ('3 * 7 - 6 + 2 * 5 / 4 + 6', ''),
     ('21 - 6 + 2 * 5 / 4 + 6', 'الضرب والقسمة أول، من اليسار'),
     ('21 - 6 + 10 / 4 + 6', ''),
     ('21 - 6 + 2 + 6', '`10 / 4` = 2، لأنها int'),
     ('15 + 2 + 6', 'بعدها الجمع والطرح، من اليسار'),
     ('17 + 6', ''),
     ('23', ''),
  ]),
  ('p', 'ولو فيها مقارنة: الحساب، ثم المقارنة، ثم `&&`.'),
  ('calc', [
     ('5 + 3 >= 9 && 2 < 3', ''),
     ('8 >= 9 && 2 < 3', 'الجمع أول'),
     ('0 && 1', 'المقارنتين: الخطأ 0، والصح 1'),
     ('0', '`&&` لازم الاثنين'),
  ]),

  ('h', 'المقارنة تطلع 1 أو 0'),
  ('vals', {'head': ['تكتب', 'يطلع', 'ليش'], 'setup': 'string a = "Hello", b = "Hi", c = "Bill";', 'rows': [
     ('5 > 2 != 1', '0', '`5 > 2` أول = 1. و `1 != 1` خطأ'),
     ("'A' < 'a'", '1', 'رقم A هو 65، ورقم a هو 97'),
     ('a < b', '1', 'أول اختلاف: e قبل i'),
     ('a == "hello"', '0', 'H الكبيرة غير h'),
     ('c >= "Billy"', '0', 'نفس البداية؟ الأقصر أصغر'),
  ]}),
  ('foot', "أرقام الحروف (ASCII): المسافة 32، و `'0'` رقمه 48، و `'A'` رقمه 65، و `'a'` رقمه 97، والباقي ورا بعض."),

  ('h', '`=` والاختصارات'),
  ('p', 'اليمين ينحسب أول، وبعدها ينحفظ في المتغير اللي يسار.'),
  ('table', ['تكتب', 'يعني'], [
     ['`x += 3;`', '`x = x + 3;`'],
     ['`x /= y + 5;`', '`x = x / (y + 5);` اليمين كله بين قوسين'],
     ['`x %= 4;`', '`x = x % 4;`'],
     ['`i++;` أو `++i;` لحالها', '`i = i + 1;`'],
  ]),
  ('p', '`++` قبل المتغير تزيد أول. وبعده تستخدم القديم، وبعدها تزيد:'),
  ('vals', {'head': ['تكتب', 'j', 'i', 'ليش'], 'setup': 'int i = 2, j;', 'show': ['j', 'i'], 'rows': [
     ('j = ++i;', ['3', '3'], 'زادت، ثم انحفظت'),
     ('j = i++;', ['2', '3'], 'انحفظت، ثم زادت'),
     ('j = 2 + (++i);', ['5', '3'], '2 + 3'),
     ('j = 2 + (i++);', ['4', '3'], '2 + 2، ثم زادت'),
  ]}),

  ('h', 'تحويل النوع (casting)'),
  ('vals', {'head': ['تكتب', 'يطلع', 'ليش'], 'rows': [
     ('2 + 7.5', '9.5', 'الـ2 تحوّلت لحالها (implicit)'),
     ('static_cast<int>(7.9)', '7', 'يشيل الكسر، وما يقرّب'),
     ('static_cast<double>(15) / 2', '7.5', 'تحوّلت قبل القسمة'),
     ('static_cast<double>(15 / 2)', '7', 'القسمة صارت أول، والكسر راح'),
  ]}),

  ('h', 'تتبع المتغيرات'),
  ('p', 'عمود لكل متغير، وآخر قيمة هي اللي تبقى:'),
  ('vals', {'head': ['السطر', 'num1', 'num2', 'num3'], 'setup': 'int num1, num2, num3;', 'cap': '', 'show': ['num1', 'num2', 'num3'], 'seq': True, 'rows': [
     ('num1 = 18;', ['18', '؟', '؟'], None),
     ('num1 = num1 + 27;', ['45', '؟', '؟'], None),
     ('num2 = num1;', ['45', '45', '؟'], None),
     ('num3 = num2 / 5;', ['45', '45', '9'], None),
     ('num3 = num3 / 4;', ['45', '45', '2'], None),
  ]}),
  ('words', ['expression', 'operand', 'precedence', 'integer division', 'remainder', 'type casting', 'increment / decrement', 'compound assignment']),

  ('step', 'كيف ينكتب'),
  ('want', ['تبي', 'اكتب'], [
     ('آخر خانة في الرقم', 'n % 10'),
     ('الرقم بدون آخر خانة', 'n / 10'),
     ('زوجي؟', 'n % 2 == 0'),
     ('فردي؟', 'n % 2 != 0'),
     ('يقبل القسمة على 5؟', 'n % 5 == 0'),
     ('بين 1 و 10', 'n >= 1 && n <= 10'),
     ('زِد 5%', 'salary = salary * 1.05;'),
     ('المتوسط بكسره', 'static_cast<double>(sum) / n'),
  ], 'int n = 568, sum = 17; double salary = 100;'),
  ('h', 'متوسط ثلاث أرقام'),
  ('anno', 'int a = 7, b = 8, c = 10;\nint sum = a + b + c;\ndouble avg = static_cast<double>(sum) / 3;\ncout << sum / 3 << " " << avg;',
   {3: 'حوّل المجموع **قبل** القسمة', 4: '`sum / 3` بدون تحويل تطلع 8'}, None, '8 8.33333'),
  ('h', 'خانات الرقم'),
  ('anno', 'int n = 568;\nint last = n % 10;\nint middle = n / 10 % 10;\nint first = n / 100;\ncout << first + middle + last;',
   {2: 'آخر خانة: 8', 3: '`n / 10` = 56، وآخر خانة فيه 6', 4: '5', 5: 'مجموع الخانات'}, None, '19'),

  ('step', 'انتبه'),
  ('vs', [
     (False, 'if (x = = 5) x++;', 'مسافة بين الرمزين. ومثلها `< =` و `! =`'),
     (False, 'if (x => 5) x++;', '`=` دايم ثاني: `>=` و `<=` و `!=`'),
     (False, 'a + b = sum;', 'يسار `=` متغير واحد بس'),
     (True, 'sum = a + b;', 'الحساب يمين، والمتغير يسار'),
     (False, 'x = 7.5 % 2;', '`%` ما تشتغل مع الكسور'),
     ('w', 'if (x = 5) x++;', '`=` تحفظ 5 وما تقارن، فالشرط دايم صح'),
     ('w', 'avg = (a + b) / 2;', 'الاثنين int، فتطلع 3 مو 3.5'),
     ('w', 'avg = static_cast<double>((a + b) / 2);', 'التحويل جا متأخر، فتطلع 3'),
     (True, 'avg = (a + b) / 2.0;', 'واحد فيه فاصلة: 3.5'),
  ], 'int main() {\n    int a = 3, b = 4, sum = 0, x = 5;\n    double avg = 0;\n    @@\n}'),
 ],
},
# ───────────────────────────── 4. Input / Output ─────────────────────────────
{
 'id': 'io', 'n': 4, 'ch': 'pre', 'title': 'الإدخال والطباعة', 'en': 'Input / Output', 'to': 'pre-7',
 'exam': 'فاينل 422 س8 (عدد الخانات) و س9 (رموز `\\`).',
 'blocks': [
  ('step', 'الأساس'),
  ('h', 'وش أكتب فوق؟'),
  ('table', ['تستخدم', 'لازم فوق'], [
     ['`cout` و `cin` و `endl` و `fixed`', '`#include <iostream>`'],
     ['`setprecision`', '`#include <iomanip>`'],
     ['`string` و `getline`', '`#include <string>`'],
     ['`pow` و `sqrt` و `fabs` و `ceil` و `floor`', '`#include <cmath>`'],
     ['`toupper` و `tolower` و `isupper` و `islower`', '`#include <cctype>`'],
  ]),

  ('h', 'نص ولا حساب؟'),
  ('p', 'اللي بين `" "` ينطبع مثل ما هو. واللي بدونها ينحسب أول.'),
  ('vals', {'head': ['تكتب', 'يطبع', 'ليش'], 'rows': [
     ('cout << "4 + 7";', '4 + 7', 'نص'),
     ('cout << 4 + 7;', '11', 'حساب'),
     ('cout << "4 + 7 = " << 4 + 7;', '4 + 7 = 11', 'نص، وبعده حساب'),
     ('cout << "Hello " << "World";', 'Hello World', 'المسافة طلعت لأنك كتبتها'),
  ]}),

  ('h', 'الرموز اللي تبدأ بـ `\\`'),
  ('table', ['الرمز', 'وش يسوي'], [
     ['`\\n`', 'سطر جديد، مثل `endl`'],
     ['`\\t`', 'مسافة جدول (tab)'],
     ['`\\"`', 'يطبع `"`'],
     ["`\\'`", "يطبع `'`"],
     ['`\\\\`', 'يطبع `\\` وحدة'],
  ]),
  ('anno', 'cout << "\\"Hello there.\\"" << endl;\ncout << "C:\\\\work\\n";\ncout << "ID\\tName";',
   {1: 'كل `\\"` تطبع علامة تنصيص', 2: '`\\\\` تطبع وحدة، و `\\n` تنزل سطر', 3: 'مسافة جدول بين الكلمتين'}, None, '"Hello there."\nC:\\work\nID\tName'),

  ('h', 'شكل الكسور'),
  ('vals', {'head': ['قبل ما تطبع', '35.5 و 15.00', 'ليش'], 'setup': 'double x = 35.5, y = 15.00;', 'cap': '', 'put': 'x << "  " << y', 'rows': [
     (('ولا شي', ''), '35.5  15', 'الأصفار الأخيرة ما تطلع، وأكثر شي 6 خانات'),
     ('cout << fixed;', '35.500000  15.000000', '6 خانات بعد الفاصلة'),
     ('cout << fixed << setprecision(2);', '35.50  15.00', 'خانتين **بعد الفاصلة**'),
     ('cout << setprecision(2);', '36  15', 'بدون `fixed`: خانتين من الرقم **كله**'),
  ]}),
  ('foot', 'تكتبها مرة، وتمشي على كل الأرقام اللي بعدها.'),

  ('h', 'كيف تقرا `cin >>`؟'),
  ('p', 'تنطّ المسافات والأسطر، ونوع المتغير يحدد كم تاخذ:'),
  ('vals', {'head': ['تكتب', 'المستخدم يكتب', 'ينحفظ', 'ليش'], 'rows': [
     (('cin >> a >> b;', 'int a, b; cin >> a >> b; cout << a << ", " << b;'), '2, 5', 'رقمين، بينهم مسافة أو سطر', '2 5'),
     (('cin >> n;', 'int n; cin >> n; cout << n;'), '25', 'n نوعها int: الرقم كامل', '25'),
     (('cin >> c;', 'char c; cin >> c; cout << c;'), '2', 'c نوعها char: حرف واحد', '25'),
     (('cin >> name;', 'string name; cin >> name; cout << name;'), 'John', 'توقف عند المسافة', 'John Lewis'),
     (('getline(cin, name);', 'string name; getline(cin, name); cout << name;'), 'John Lewis', 'السطر كامل', 'John Lewis'),
  ]}),
  ('words', ['insertion operator', 'extraction operator', 'escape sequence', 'manipulator', 'prompt message', 'whitespace']),

  ('step', 'كيف ينكتب'),
  ('h', 'برنامج كامل: يسأل، يقرا، يحسب، يطبع'),
  ('anno', '#include <iostream>\n#include <iomanip>\n#include <string>\nusing namespace std;\nint main() {\n    string name;\n    double hours, rate;\n    cout << "Enter name: ";\n    getline(cin, name);\n    cout << "Enter hours and rate: ";\n    cin >> hours >> rate;\n    // total pay\n    double pay = hours * rate;\n    cout << fixed << setprecision(2);\n    cout << name << ": " << pay << " SR";\n    return 0;\n}',
   {2: 'عشان `setprecision`', 6: 'متغير لكل شي تقراه', 8: 'رسالة قبل كل قراءة (prompt)', 9: 'اسم فيه مسافة: `getline`', 11: 'رقمين في أمر واحد', 12: 'تعليق: ما ينفذ', 14: 'خانتين بعد الفاصلة', 15: 'النص بين `" "`، والمتغير بدونها'},
   None, 'Enter name: [[John Lewis]]\nEnter hours and rate: [[40 12.5]]\nJohn Lewis: 500.00 SR'),
  ('want', ['تبي', 'اكتب'], [
     ('تقرا رقمين', 'cin >> a >> b;'),
     ('تقرا سطر فيه مسافات', 'getline(cin, name);'),
     ('نص ومعه قيمة', 'cout << "Total = " << total << endl;'),
     ('خانتين بعد الفاصلة', 'cout << fixed << setprecision(2) << total;'),
     ('عناوين جدول', 'cout << "ID\\tName\\tTotal" << endl;'),
  ], 'int a, b; string name; double total = 7.5;'),

  ('step', 'انتبه'),
  ('vs', [
     (False, 'cin << x;', '`cin` معها `>>`، و `cout` معها `<<`'),
     (False, 'cout << "Sum = " x;', 'ناقص `<<` بين الاثنين'),
     (False, 'cout << "Say "Hi"";', 'العلامة داخل النص قفلته'),
     (True, 'cout << "Say \\"Hi\\"";', 'حط قبلها `\\`'),
     ('w', 'cout << "x";', 'يطبع الحرف x، مو قيمته'),
     ('w', 'cout << setprecision(2) << 3.14159;', 'يطلع 3.1. ناقص `fixed`'),
     ('w', 'cin >> name;', 'كتب John Lewis؟ تاخذ John بس'),
  ], 'int main() {\n    int x = 5;\n    string name;\n    @@\n}'),
  ('trap', '`setprecision` بدون `#include <iomanip>` ما تشتغل.'),
  ('xnote', '`getline` بعد `cin >> n` تطلع فاضية، لأن الـEnter باقي. حط بينهم `cin.ignore();`.'),
 ],
},
# ───────────────────────────── 5. Selection ─────────────────────────────
{
 'id': 'cond', 'n': 5, 'ch': 'cond', 'title': 'الشروط', 'en': 'Selection',
 'exam': 'فاينل 422 س13 (`? :`) و س22 (`switch`). والشرط داخل 8 أسئلة من 36.',
 'blocks': [
  ('step', 'الأساس'),
  ('h', 'من كلام السؤال للشرط'),
  ('want', ['في السؤال', 'الشرط'], [
     ('at least 60, 60 or more', 'x >= 60'),
     ('more than 60', 'x > 60'),
     ('at most 60, 60 or less', 'x <= 60'),
     ('less than 60', 'x < 60'),
     ('from 1 to 12', 'x >= 1 && x <= 12'),
     ('not from 1 to 12', 'x < 1 || x > 12'),
     ('Y or y', "c == 'Y' || c == 'y'"),
     ('even', 'x % 2 == 0'),
  ], "int x = 5; char c = 'Y';"),
  ('rule', 'داخل المدى `&&`، وبرا المدى `||`.'),

  ('h', 'أي واحد أستخدم؟'),
  ('table', ['عندك', 'استخدم'], [
     ['شي يصير أو ما يصير', '`if`'],
     ['يا هذا يا هذا', '`if` ومعها `else`'],
     ['مدى، مثل من 80 لين 89', '`else if`'],
     ["قيم محددة، مثل 1 و 2 أو `'+'`", '`switch`'],
     ['تختار قيمة وحدة من ثنتين', '`? :`'],
  ]),

  ('h', '`else if` ولا `if` ورا `if`؟'),
  ('side', ('code', 'int s = 95;\nif (s >= 90)\n    cout << "A ";\nelse if (s >= 80)\n    cout << "B ";', 'أول شرط صح يوقف الباقي', 'A'),
   ('code', 'int s = 95;\nif (s >= 90)\n    cout << "A ";\nif (s >= 80)\n    cout << "B ";', 'كل شرط ينفحص لحاله', 'A B')),

  ('h', 'وش تمسك الـ`if`؟'),
  ('p', 'أمر واحد، أو كل اللي بين `{ }`. والمسافات قدام السطر ما لها أثر. والـ`else` تتبع أقرب `if` فوقها ما لها `else`.'),
  ('p', 'وأي رقم غير الصفر ينحسب صح، والصفر خطأ.'),
  ('words', ['selection', 'one-way selection', 'two-way selection', 'nested if', 'relational operators', 'logical operators', 'conditional operator', 'fall-through', 'default', 'otherwise']),

  ('step', 'كيف ينكتب'),
  ('h', 'مدى: `else if`'),
  ('anno', 'int score = 85;\nif (score < 0 || score > 100)\n    cout << "Invalid";\nelse if (score >= 90)\n    cout << "A";\nelse if (score >= 80)\n    cout << "B";\nelse if (score >= 70)\n    cout << "C";\nelse if (score >= 60)\n    cout << "D";\nelse\n    cout << "F";',
   {2: 'الغلط أول', 4: 'ابدأ من الأكبر وانزل', 6: 'أكيد أقل من 90، فما تكتبها', 12: 'الباقي كله'}, None, 'B'),
  ('h', 'قيم محددة: `switch`'),
  ('anno', "int a = 12, b = 4;\nchar op = '*';\nswitch (op) {\n    case '+':\n        cout << a + b;\n        break;\n    case '*': case 'x':\n        cout << a * b;\n        break;\n    default:\n        cout << \"Invalid\";\n}",
   {3: '`int` أو `char` بس', 4: 'قيمة ثابتة، وبعدها `:`', 6: 'بدونها ينزل على اللي تحتها', 7: 'قيمتين لنفس الشغلة', 10: 'ما طابقت ولا وحدة؟ وبدونها ما ينفذ شي'}, None, '48'),
  ('h', 'قيمة من ثنتين: `? :`'),
  ('anno', 'int a = 4, b = 9;\nint max = (a >= b) ? a : b;\ncout << max << " ";\ncout << (max % 2 == 0 ? "even" : "odd");',
   {2: 'الشرط `?` لو صح `:` لو خطأ', 4: 'مع `cout` حط القوسين حولها كلها'}, None, '9 odd'),

  ('step', 'انتبه'),
  ('vs', [
     ('w', 'if (10 <= x <= 20) y++;', 'دايم صح. اكتب `x >= 10 && x <= 20`'),
     (False, 'if (x > 0) y = 1; x = 2; else y = 3;', 'أمرين بدون `{ }`، فالـ`else` ضاعت'),
     (False, 'cout << x >= 60 ? "Pass" : "Fail";', 'حط القوسين حولها كلها'),
  ], 'int main() {\n    int x = 5, y = 0;\n    @@\n}'),
  ('traps', 'cond'),
 ],
},
# ───────────────────────────── 6. Repetition ─────────────────────────────
{
 'id': 'lp', 'n': 6, 'ch': 'lp', 'title': 'التكرار', 'en': 'Repetition',
 'exam': 'فاينل 422 س5 و س17 و س28. وكل كتابة على المصفوفات تحتاجه.',
 'blocks': [
  ('step', 'الأساس'),
  ('h', 'أي لوب أستخدم؟'),
  ('table', ['اللوب', 'متى', 'يفحص الشرط'], [
     ['`for`', 'تعرف كم مرة', 'قبل كل لفة'],
     ['`while`', 'ما تعرف كم مرة', 'قبل كل لفة'],
     ['`do while`', 'لازم مرة على الأقل، مثل القائمة', 'بعد كل لفة'],
  ]),
  ('side', ('code', 'for (int i = 1; i <= 5; i++)\n    cout << i << " ";', 'نفس اللوب بـ`for`', '1 2 3 4 5'),
   ('code', 'int i = 1;\nwhile (i <= 5) {\n    cout << i << " ";\n    i++;\n}', 'وبـ`while`: البداية فوقه، والتحديث آخر سطر', '1 2 3 4 5')),
  ('p', 'ترتيب `for`: البداية مرة وحدة، ثم الشرط، ثم الجسم، ثم التحديث، وترجع للشرط.'),
  ('foot', 'أسماءها في الأسئلة: `counter-controlled` يوقف بعداد، و `sentinel-controlled` بقيمة خاصة مثل `-999`، و `flag-controlled` بمتغير bool.'),

  ('h', 'كم لفة؟'),
  ('vals', {'head': ['اللوب', 'قيم i', 'كم لفة'], 'setup': 'int i;', 'cap': '', 'wrap': '@@ cout << i << " ";', 'rows': [
     ('for (i = 0; i < 5; i++)', '0 1 2 3 4', '5'),
     ('for (i = 0; i <= 5; i++)', '0 1 2 3 4 5', '6: الـ`=` زادت لفة'),
     ('for (i = 1; i <= 5; i++)', '1 2 3 4 5', '5'),
     ('for (i = 10; i > 0; i = i - 3)', '10 7 4 1', '4. ينزل، فالشرط `>`'),
     ('for (i = 10; i < 5; i++)', '', 'ولا لفة: الشرط خطأ من أول'),
  ]}),
  ('p', 'وبعد اللوب تكون `i` متعدية الحد. في الأول تصير 5. ولو عرّفتها داخله، مثل `for (int i = 0; ...)`، ما تقدر تستخدمها بعده.'),

  ('h', 'وش يبدأ قبل اللوب؟'),
  ('want', ['تبي', 'قبله', 'داخله'], [
     ('مجموع', 'int sum = 0;', 'sum = sum + x;'),
     ('كم واحد', 'int count = 0;', 'count++;'),
     ('ضرب (factorial)', 'int p = 1;', 'p = p * x;'),
     ('الأعلى', 'int max = 0;', 'if (x > max) max = x;'),
  ], 'int x = 5;'),
  ('foot', 'الأعلى من 0 تمشي مع الدرجات. لو ممكن يجي سالب، ابدأ بأول رقم.'),

  ('h', '`break` و `continue`'),
  ('side', ('code', 'for (int i = 1; i <= 5; i++) {\n    if (i == 3)\n        break;\n    cout << i << " ";\n}', '`break` تطلّعك من اللوب كله', '1 2'),
   ('code', 'for (int i = 1; i <= 5; i++) {\n    if (i == 3)\n        continue;\n    cout << i << " ";\n}', '`continue` تنطّ باقي هاللفة بس', '1 2 4 5')),
  ('foot', 'في لوب داخل لوب، `break` توقف الداخلي بس.'),
  ('words', ['iteration', 'loop control variable', 'initial statement', 'loop condition', 'update statement', 'infinite loop', 'sentinel', 'flag', 'nested loops']),

  ('step', 'كيف ينكتب'),
  ('h', 'تعرف العدد: متوسط، وكم ناجح، والأعلى'),
  ('anno', 'int score, sum = 0, passed = 0, highest = 0;\nfor (int i = 1; i <= 4; i++) {\n    cin >> score;\n    sum = sum + score;\n    if (score >= 60)\n        passed++;\n    if (score > highest)\n        highest = score;\n}\ncout << "Average = " << sum / 4.0 << endl;\ncout << "Passed = " << passed << endl;\ncout << "Highest = " << highest;',
   {1: 'كلها تبدأ قبل اللوب', 2: 'أمرين أو أكثر؟ لازم `{ }`', 4: 'المجموع', 6: 'العداد', 8: 'لقى أعلى؟ يبدّل', 10: 'الطباعة بعد اللوب. و `4.0` عشان الكسر'},
   None, '[[70 95 40 88]]\nAverage = 73.25\nPassed = 3\nHighest = 95'),
  ('h', 'لين يكتب -999 (sentinel)'),
  ('anno', 'float x, sum = 0;\nint count = 0;\ncin >> x;\nwhile (x != -999) {\n    sum = sum + x;\n    count++;\n    cin >> x;\n}\nif (count > 0)\n    cout << "Average = " << sum / count;\nelse\n    cout << "No numbers";',
   {3: 'أول قراءة قبل اللوب', 4: 'يكمل ما دام مو قيمة التوقف', 7: 'والقراءة الثانية آخر سطر داخله', 9: 'عشان ما تقسم على صفر'},
   None, '[[10 20 45 -999]]\nAverage = 25'),
  ('h', 'أعد السؤال لين يكتب صح'),
  ('anno', 'int n;\ncout << "Enter a number (1 to 10): ";\ncin >> n;\nwhile (n < 1 || n > 10) {\n    cout << "Enter a number (1 to 10): ";\n    cin >> n;\n}\ncout << "OK";',
   {4: 'الشرط يوصف الرقم **الغلط**', 5: 'نفس السؤال ونفس القراءة'},
   None, 'Enter a number (1 to 10): [[15]]\nEnter a number (1 to 10): [[0]]\nEnter a number (1 to 10): [[7]]\nOK'),
  ('h', 'قائمة تتكرر لين يختار خروج'),
  ('anno', 'int choice;\ndo {\n    cout << "1 Play, 2 Exit: ";\n    cin >> choice;\n    switch (choice) {\n        case 1: cout << "Playing\\n"; break;\n        case 2: cout << "Bye\\n"; break;\n        default: cout << "Invalid\\n";\n    }\n} while (choice != 2);',
   {2: 'القائمة لازم تطلع مرة على الأقل', 6: '`break` هنا تطلّعه من `switch` بس', 10: 'يعيد ما دام ما اختار خروج. ومعها `;`'},
   None, '1 Play, 2 Exit: [[1]]\nPlaying\n1 Play, 2 Exit: [[5]]\nInvalid\n1 Play, 2 Exit: [[2]]\nBye'),
  ('trap', "يعيد لين يكتب n أو N؟ الشرط `c != 'n' && c != 'N'`. مع `||` ما يوقف أبدًا."),
  ('h', 'لوب داخل لوب: الأشكال'),
  ('anno', 'for (int line = 1; line <= 3; line++) {\n    for (int star = 1; star <= line; star++)\n        cout << "*";\n    cout << endl;\n}',
   {1: 'الخارجي: كم سطر', 2: 'الداخلي: وش في كل سطر', 4: 'سطر جديد بعد ما يخلص الداخلي'}, None, '*\n**\n***'),
  ('h', 'مجموع خانات الرقم'),
  ('anno', 'int n = 568, sum = 0;\nwhile (n > 0) {\n    sum = sum + n % 10;\n    n = n / 10;\n}\ncout << sum;',
   {2: 'ما تدري كم خانة، فهو `while`', 3: 'خذ آخر خانة', 4: 'وشيلها من الرقم'}, None, '19'),
  ('h', 'سؤال تتبع لوب: صف لكل لفة'),
  ('side', ('code', 'int sum = 0, i;\nfor (i = 1; i <= 5; i++) {\n    if (i % 2 == 0)\n        continue;\n    sum = sum + i;\n}\ncout << sum << " " << i;', None, '9 6'),
   ('table', ['i', '`i % 2 == 0`', 'sum'], [
     ['1', 'خطأ', '1'], ['2', 'صح، فينطّ', '1'], ['3', 'خطأ', '4'], ['4', 'صح، فينطّ', '4'], ['5', 'خطأ', '9'], ['6', 'يوقف اللوب', '9'],
   ], 'int sum = 0, i;\nfor (i = 1; i <= 5; i++) {\n  bool t = i % 2 == 0;\n  if (t) { cout << i << "|1|" << sum << endl; continue; }\n  sum = sum + i;\n  cout << i << "|0|" << sum << endl;\n}\ncout << i << "||" << sum;')),

  ('step', 'انتبه'),
  ('traps', 'lp'),
 ],
},
# ───────────────────────────── 7. Arrays ─────────────────────────────
{
 'id': 'arr', 'n': 7, 'ch': 'arr', 'title': 'المصفوفات', 'en': 'Arrays',
 'exam': 'فاينل 2018: 10 درجات من 40. وفاينل 1440–1441: 10.5 من 40، منها 6 على ترتيب 7 أرقام.',
 'blocks': [
  ('step', 'الأساس'),
  ('fig', 'cells', [{'l': 'int a[5] = {4, 8, 15, 16, 23};', 'it': ['4', '8', '15', '16', '23'], 'hi': [0, 4]}]),
  ('p', 'الرقم تحت الخانة هو مكانها، واللي داخلها هو القيمة. وآخر خانة رقمها الحجم - 1. يعني `a[5]` برا المصفوفة، والبرنامج ما ينبهك.'),
  ('vals', {'head': ['تكتب', 'يطلع', 'ليش'], 'setup': 'int a[5] = {4, 8, 15, 16, 23}, i = 1;', 'cap': 'i = 1', 'rows': [
     ('a[0]', '4', 'أول خانة'),
     ('a[4]', '23', 'آخر خانة'),
     ('a[i + 1]', '15', 'زاد **المكان**: الخانة 2'),
     ('a[i] + 1', '9', 'زادت **القيمة**: 8 + 1'),
  ]}),
  ('rule', 'لوب المصفوفة دايم: `for (int i = 0; i < SIZE; i++)`. من 0، و `<`.'),
  ('vs', [
     (True, 'const int SIZE = 5; int a[SIZE];', 'الحجم رقم ثابت'),
     (True, 'int b[] = {5, 6, 7};', 'بدون حجم: ينحسب من القيم'),
     (False, 'int b[2] = {5, 6, 7};', 'ثلاث قيم في خانتين'),
     (False, 'int c[];', 'لا حجم ولا قيم'),
  ], 'int main() {\n    @@\n}'),
  ('foot', 'المصفوفة اللي ما عطيتها قيم فيها أرقام عشوائية.'),
  ('words', ['element', 'subscript', 'parallel arrays', 'linear search', 'target', 'swap', 'sort']),

  ('step', 'كيف ينكتب'),
  ('h', 'اقرا، واحسب المتوسط، واطبع بالعكس'),
  ('anno', 'const int SIZE = 4;\nfloat a[SIZE], sum = 0;\nfor (int i = 0; i < SIZE; i++) {\n    cin >> a[i];\n    sum = sum + a[i];\n}\ncout << "Average = " << sum / SIZE << endl;\nfor (int i = SIZE - 1; i >= 0; i--)\n    cout << a[i] << " ";',
   {4: 'كل رقم في خانته', 7: '`sum` نوعها `float`، فالكسر يطلع', 8: 'من آخر خانة وينزل لين 0'},
   None, '[[3 8 5 2]]\nAverage = 4.5\n2 5 8 3'),
  ('h', 'الأكبر ومكانه'),
  ('anno', 'int a[5] = {14, 62, 35, 80, 27};\nint max = a[0], sub = 0;\nfor (int i = 1; i < 5; i++)\n    if (a[i] > max) {\n        max = a[i];\n        sub = i;\n    }\ncout << "a[" << sub << "] = " << max;',
   {2: 'ابدأ بأول خانة، مو بـ0', 4: 'تبي الأصغر؟ `<`', 6: 'القيمة ومكانها مع بعض'}, None, 'a[3] = 80'),
  ('h', 'دوّر على رقم'),
  ('anno', 'int id[4] = {433, 437, 440, 451};\nint target = 440, index;\nbool found = false;\nfor (int i = 0; i < 4; i++)\n    if (id[i] == target) {\n        index = i;\n        found = true;\n        break;\n    }\nif (found)\n    cout << "Found at " << index;\nelse\n    cout << "Not found";',
   {3: 'ما لقيناه للحين', 6: 'احفظ المكان', 8: 'لقيته؟ وقّف. وبدونها يطلع آخر مكان لو تكرر', 10: 'القرار **بعد** اللوب'}, None, 'Found at 2'),
  ('foot', 'مصفوفتين مع بعض (parallel arrays)؟ المكان نفسه في الثنتين لنفس الشخص: `cout << gpa[index];`'),
  ('h', 'رتّب من الأصغر للأكبر'),
  ('anno', 'int a[4] = {74, 45, 83, 16}, temp, index_min;\nfor (int current = 0; current < 3; current++) {\n    index_min = current;\n    for (int i = current + 1; i < 4; i++)\n        if (a[i] < a[index_min])\n            index_min = i;\n    temp = a[index_min];\n    a[index_min] = a[current];\n    a[current] = temp;\n}\nfor (int i = 0; i < 4; i++)\n    cout << a[i] << " ";',
   {2: 'الخانة اللي تبي تعبّيها. توقف قبل آخر وحدة', 5: 'لقيت أصغر؟ احفظ مكانه. ومن الأكبر للأصغر اقلبها `>`', 7: 'التبديل: ثلاث أسطر، بعد ما يخلص الداخلي'},
   None, '16 45 74 83'),
  ('h', 'كم مرة طلع كل رقم؟ مصفوفة عدّادات'),
  ('anno', 'int votes[6] = {2, 0, 1, 2, 2, 0};\nint count[3];\nfor (int i = 0; i < 3; i++)\n    count[i] = 0;\nfor (int i = 0; i < 6; i++)\n    count[votes[i]]++;\nfor (int i = 0; i < 3; i++)\n    cout << i << ": " << count[i] << endl;',
   {4: 'صفّرها أول', 6: 'القيمة هي رقم العداد'}, None, '0: 2\n1: 1\n2: 3'),
  ('h', 'ما تدري كم رقم بيدخل'),
  ('anno', 'int a[20], items = 0, x;\ncin >> x;\nwhile (x != -999 && items < 20) {\n    a[items] = x;\n    items++;\n    cin >> x;\n}\nfor (int i = 0; i < items; i++)\n    cout << a[i] << " ";',
   {3: 'يوقف لو كتب -999، أو امتلت', 4: 'أول خانة فاضية رقمها `items`', 8: 'لين `items`، مو 20'},
   None, '[[5 8 2 -999]]\n5 8 2'),
  ('h', 'سؤال تتبع مصفوفة: خذ القيمة الجديدة'),
  ('side', ('code', 'int a[4] = {1, 2, 3, 4};\nfor (int i = 1; i < 4; i++)\n    a[i] = a[i] + a[i - 1];\ncout << a[3];', None, '10'),
   ('table', ['i', '`a[i]` قبل', '`a[i - 1]`', '`a[i]` بعد'], [['1', '2', '1', '3'], ['2', '3', '3', '6'], ['3', '4', '6', '10']],
    'int a[4] = {1, 2, 3, 4};\nfor (int i = 1; i < 4; i++) {\n  cout << i << "|" << a[i] << "|" << a[i - 1] << "|";\n  a[i] = a[i] + a[i - 1];\n  cout << a[i] << endl;\n}')),

  ('step', 'انتبه'),
  ('traps', 'arr'),
 ],
},
# ───────────────────────────── 8. Strings ─────────────────────────────
{
 'id': 'str', 'n': 8, 'ch': 'str', 'title': 'النصوص', 'en': 'Strings',
 'exam': 'فاينل 422: 4 أسئلة من 36 (س4 و س21 و س22 و س34).',
 'blocks': [
  ('step', 'الأساس'),
  ('fig', 'cells', [{'l': 'string s = "Welcome";', 'w': 'Welcome'}]),
  ('p', "كل حرف في خانة، والعد من 0. والمسافة حرف بعد. النص بين `\" \"`، والحرف الواحد بين `' '`."),
  ('h', 'دوال تجاوبك، وما تغيّر النص'),
  ('vals', {'head': ['تكتب', 'يطلع', 'ليش'], 'setup': 'string s = "Welcome";', 'cap': '', 'rows': [
     ('s.length()', '7', 'عدد الحروف. وآخر خانة رقمها 6'),
     ('s[3]', 'c', 'ومثلها `s.at(3)`'),
     ('s.substr(3, 2)', 'co', 'من الخانة 3، **حرفين**'),
     ('s.find("e")', '1', 'أول مكان'),
     ('s.find("e", 2)', '6', 'دوّر من الخانة 2 وطالع'),
     (('s.find("z")', 'int p = s.find("z"); cout << p;'), '-1', 'ما لقت، بعد ما تحفظها في `int`'),
     ('s[0] + 1', '88', 'الحرف في الحساب يصير رقمه: 87 + 1'),
  ]}),
  ('h', 'دوال تغيّر النص نفسه'),
  ('vals', {'head': ['تكتب', 's بعدها', 'ليش'], 'setup': 'string s = "Welcome", t = "Hi";', 'cap': '', 'put': 's', 'rows': [
     ("s[0] = 'w';", 'welcome', 'حرف واحد'),
     ('s[0] += 1;', 'Xelcome', 'الحرف اللي بعد W'),
     ('s = s + "!";', 'Welcome!', 'لزق في الآخر'),
     ('s.replace(2, 3, "**");', 'We**me', 'شيل 3 من الخانة 2، وحط النجمتين'),
     ('s.insert(3, "xxx");', 'Welxxxcome', 'ادخل قبل الخانة 3، وما تشيل شي'),
     (('s.swap(t);', 's.swap(t);'), 'Hi', 'تبادلوا: t كانت Hi، وصارت Welcome'),
  ]}),
  ('foot', '`t = s;` تنسخ النص، وبعدها تغيير واحد ما يوصل الثاني.'),
  ('h', 'متى تلزق `+`؟'),
  ('vs', [
     (True, 's = s + "a" + "b";', 'أول جمع من اليسار فيه متغير string'),
     (False, 's = "a" + "b" + s;', 'أول جمع بين نصين مكتوبين'),
  ], 'int main() {\n    string s = "x";\n    @@\n}'),
  ('words', ['string', 'index', 'uppercase / lowercase']),

  ('step', 'كيف ينكتب'),
  ('want', ['تبي', 'اكتب'], [
     ('آخر حرف', 's[s.length() - 1]'),
     ('أول 3 حروف', 's.substr(0, 3)'),
     ('من الخانة p لين الآخر', 's.substr(p, s.length() - p)'),
     ('حرف كبير؟', "s[i] >= 'A' && s[i] <= 'Z'"),
     ('رقم؟', "s[i] >= '0' && s[i] <= '9'"),
     ('خلّ الحرف كبير', 's[i] = toupper(s[i]);'),
     ('اقرا سطر كامل', 'getline(cin, s);'),
  ], 'string s = "Welcome"; int i = 1, p = 2;'),
  ('h', 'مر على كل حرف وعُد'),
  ('anno', "string s = \"Final Exam 2026\";\nint upper = 0, digits = 0;\nfor (int i = 0; i < s.length(); i++) {\n    if (s[i] >= 'A' && s[i] <= 'Z')\n        upper++;\n    else if (s[i] >= '0' && s[i] <= '9')\n        digits++;\n}\ncout << upper << \" \" << digits;",
   {3: 'من أول حرف لآخر حرف', 4: 'كبير؟ أو `isupper(s[i])`', 6: "الرقم هنا حرف: `'0'` مو 0"}, None, '2 4'),
  ('h', 'اقلب النص'),
  ('anno', 'string s = "abc", r = "";\nfor (int i = s.length() - 1; i >= 0; i--)\n    r = r + s[i];\ncout << r;',
   {1: 'النص الجديد يبدأ فاضي', 2: 'من آخر حرف وينزل', 3: 'يلزق كل حرف ورا'}, None, 'cba'),
  ('foot', 'ولو بدأت من أول حرف، الزق قدام: `r = s[i] + r;`'),
  ('h', 'افصل الاسم عند المسافة'),
  ('anno', 'string full = "Tim John";\nint p = full.find(" ");\nstring first = full.substr(0, p);\nint rest = full.length() - p - 1;\nstring last = full.substr(p + 1, rest);\ncout << last << ", " << first;',
   {2: 'مكان المسافة: 3', 3: 'من البداية، 3 حروف', 4: 'كم حرف بعد المسافة: 4', 5: 'من بعد المسافة'}, None, 'John, Tim'),
  ('h', 'دوّر على كلمة وبدّلها'),
  ('anno', 'string s = "I like tea";\nstring a = "tea", b = "coffee";\nint p = s.find(a);\nif (p != -1)\n    s.replace(p, a.length(), b);\ncout << s;',
   {3: 'وين تبدأ الكلمة', 4: 'لقاها؟', 5: 'شيل على قد طولها، وحط الجديدة'}, None, 'I like coffee'),

  ('step', 'انتبه'),
  ('traps', 'str'),
 ],
},
# ───────────────────────────── 9. Functions ─────────────────────────────
{
 'id': 'fn', 'n': 9, 'ch': 'fn', 'title': 'الدوال', 'en': 'Functions',
 'exam': 'أكثر درس يجي: 19 سؤال من 36 في فاينل 422، و9 درجات من 40 في 2018.',
 'blocks': [
  ('step', 'الأساس'),
  ('h', 'من كلام السؤال للترويسة'),
  ('want', ['في السؤال', 'الترويسة'], [
     ('returns the larger of two integers', 'int larger(int a, int b)'),
     ('returns the letter grade of a score', 'char getGrade(float score)'),
     ('returns the average of an array', 'float average(int a[], int size)'),
     ('prints a line of n stars', 'void printStars(int n)'),
     ('displays the menu', 'void menu()'),
  ], '', '@@;'),
  ('rule', 'returns: نوع الدالة هو نوع اللي ترجّعه. prints أو displays: نوعها `void`.'),

  ('h', 'الدالة تنكتب في ثلاث أماكن'),
  ('table', ['وين', 'الشكل', '`;`'], [
     ['فوق main (prototype)', '`int larger(int a, int b);`', 'لازم'],
     ['تحت main (التعريف)', '`int larger(int a, int b) {`', 'لا'],
     ['النداء', '`x = larger(4, 9);`', 'لازم، والقيم بدون أنواع'],
  ]),
  ('p', 'القيم لازم تطابق الباراميترات في العدد والترتيب والنوع. و int يدخل مكان float عادي.'),
  ('xnote', 'تقدر تكتب الـprototype بدون أسماء: `int larger(int, int);`. جت في ميد 2 (2019).'),

  ('h', 'نسخة ولا الأصل؟'),
  ('table', ['ترسل', 'الدالة تاخذ', 'التغيير يوصل main؟'], [
     ['متغير `x`', 'نسخة', 'لا'],
     ['خانة وحدة `a[2]`', 'نسخة', 'لا'],
     ['المصفوفة `a`', 'العنوان', '**نعم**'],
  ]),

  ('h', 'محلي ولا عام؟'),
  ('p', 'المحلي والباراميتر تشوفهم دالتهم بس. والعام (برا كل الدوال) يشوفه الكل.'),
  ('rule', 'الدالة عندها متغير أو باراميتر بنفس الاسم؟ فهو حقها. وإلا فهو العام.'),

  ('h', 'الدوال الجاهزة'),
  ('vals', {'head': ['تكتب', 'يطلع', 'ليش'], 'rows': [
     ('pow(2, 3)', '8', '2 أس 3'),
     ('sqrt(16.0)', '4', 'الجذر'),
     ('fabs(-5.67)', '5.67', 'يشيل السالب. و `abs` لـint'),
     ('ceil(22.1)', '23', 'تطلع لأقرب عدد صحيح فوق'),
     ('ceil(-22.9)', '-22', 'مع السالب، فوق يعني أقرب للصفر'),
     ('floor(-22.9)', '-23', 'تنزل لأقرب عدد صحيح تحت'),
     ("toupper('a')", '65', 'ترجّع **رقم** الحرف'),
     ("static_cast<char>(toupper('a'))", 'A', 'حوّلها لحرف'),
     ('pow(floor(2.7), 2)', '4', 'دالة داخل دالة؟ ابدأ من الداخل: 2'),
  ]}),
  ('foot', 'و `cos(x)` جيب التمام، و `exp(x)` يعني e أس x.'),
  ('words', ['function', 'formal parameter', 'actual parameter', 'prototype', 'header', 'return', 'void', 'local', 'global', 'scope', 'value parameter', 'reference parameter']),

  ('step', 'كيف ينكتب'),
  ('h', 'دالة ترجّع، ودالة تطبع'),
  ('anno', '#include <iostream>\nusing namespace std;\nint larger(int a, int b);\nvoid printStars(int n);\nint main() {\n    int x = 4, y = 9;\n    int big = larger(x, y);\n    cout << big << endl;\n    printStars(big);\n    return 0;\n}\nint larger(int a, int b) {\n    if (a > b)\n        return a;\n    return b;\n}\nvoid printStars(int n) {\n    for (int i = 1; i <= n; i++)\n        cout << "*";\n}',
   {3: 'prototype: الترويسة ومعها `;`', 7: 'ترجّع قيمة؟ احفظها أو اطبعها', 9: '`void`؟ سطر لحالها', 12: 'نفس الترويسة، بدون `;`', 14: '`return` ترجّع وتنهي الدالة', 17: 'تطبع بنفسها، وما ترجّع شي'},
   None, '9\n*********'),
  ('h', 'دالة تاخذ مصفوفة'),
  ('anno', 'void addBonus(int a[], int size, int b) {\n    for (int i = 0; i < size; i++)\n        a[i] = a[i] + b;\n}\nfloat average(int a[], int size) {\n    float sum = 0;\n    for (int i = 0; i < size; i++)\n        sum = sum + a[i];\n    return sum / size;\n}\nint main() {\n    int marks[3] = {70, 80, 90};\n    addBonus(marks, 3, 5);\n    cout << average(marks, 3);\n}',
   {1: 'الأقواس فاضية، ومعها الحجم', 3: 'تغيّر المصفوفة الأصلية', 9: 'بعد اللوب، مو داخله', 13: 'اسم المصفوفة بدون `[]`'}, None, '85'),
  ('xnote', '`const int a[]` في الترويسة يعني الدالة تقرا المصفوفة وما تغيّرها. جت في سؤالين.'),
  ('foot', '`return` ترجّع قيمة وحدة. تبي ثنتين؟ حطهم في مصفوفة، مثل كود `mathOps` في «أكواد الكتابة».'),
  ('h', 'سؤال تتبع دوال: كيف تحله'),
  ('ol', ['عمود لكل متغير عام، وعمود لكل متغير في main.',
          'ناديت دالة؟ زِد أعمدة لباراميتراتها، وانسخ فيها القيم.',
          'الاسم له عمود في الدالة؟ غيّره هناك. وإلا غيّر العام.',
          'خلصت الدالة؟ اشطب أعمدتها، وحط اللي رجّعته مكان النداء.']),
  ('foot', '`f(x++)` ترسل القيمة القديمة، وبعدها x تزيد. و `f(++x)` تزيد أول.'),

  ('step', 'انتبه'),
  ('traps', 'fn'),
 ],
},
# ───────────────────────────── 10. OOP ─────────────────────────────
{
 'id': 'oop', 'n': 10, 'ch': 'oop', 'title': 'الكلاسات', 'en': 'OOP',
 'exam': 'كتابة كلاس كامل: 10 درجات في 411 و1440–1441، و12 في 412. وفي 422 خمس أسئلة.',
 'blocks': [
  ('step', 'الأساس'),
  ('h', 'من جدول السؤال للكلاس'),
  ('want', ['في السؤال', 'داخل الكلاس'], [
     ('name, string (private)', 'string name;'),
     ('Default constructor', 'Student();'),
     ('constructor with parameters', 'Student(string n, int m);'),
     ('set the mark', 'void setMark(int m);'),
     ('get the mark, returns the mark', 'int getMark();'),
     ('accept values from the user', 'void readData();'),
     ('display all the data', 'void display();'),
     ('calculate …, float return type', 'float total();'),
  ], '', 'class Student {\npublic:\n  @@\n};'),
  ('foot', 'وفي رسمة UML: `-` يعني private، و `+` يعني public.'),

  ('h', 'مين يوصل لوش؟'),
  ('vs', [
     (True, 's1.display();', 'public من main: عادي'),
     (False, 's1.mark = 90;', '`mark` private، وmain برا الكلاس'),
     (True, 's1.setMark(90);', 'غيّره بالـsetter'),
     (True, 'cout << s1.getMark();', 'واقراه بالـgetter'),
     (False, 'Student.display();', 'Student كلاس. تحتاج object'),
     (False, 'display();', 'على مين؟'),
  ], '#include <iostream>\nusing namespace std;\nclass Student { int mark; public: void display(); void setMark(int m); int getMark(); };\nint main() { Student s1; @@ }'),
  ('foot', 'ما كتبت `private` ولا `public`؟ يصير private.'),

  ('h', 'قواعد تتكرر'),
  ('table', ['الشي', 'القاعدة'], [
     ['constructor', 'اسمه اسم الكلاس، وبدون نوع، ويشتغل لحاله مع كل object'],
     ['قيم البداية', 'في الـconstructor، مو داخل الكلاس'],
     ['أكثر من constructor', 'يشتغل اللي يطابق قيمك في العدد والنوع والترتيب'],
     ['`c2 = c1;`', 'تنسخ كل القيم. وبعدها تغيير واحد ما يوصل الثاني'],
     ['`int compare(Circle c)`', 'داخلها `radius` حق اللي نادى، و `c.radius` حق اللي انرسل'],
     ['`int mark[3];` attribute', 'كل object له مصفوفته، وتعبّيها بلوب داخل دالته'],
     ['`Student list[50];`', 'تحتاج default constructor. وبعدها `list[i].display();`'],
  ]),
  ('words', ['class', 'object', 'attribute', 'member function', 'access modifier', 'information hiding', 'abstraction', 'message passing', 'getter', 'setter', 'constructor', 'default constructor']),

  ('step', 'كيف ينكتب'),
  ('h', 'كلاس كامل'),
  ('anno', '#include <iostream>\n#include <string>\nusing namespace std;\nclass Student {\nprivate:\n  string name;\n  int mark;\npublic:\n  Student();\n  Student(string n, int m);\n  void setMark(int m);\n  int getMark();\n  void display();\n};\nStudent::Student() {\n  name = "none";\n  mark = 0;\n}\nStudent::Student(string n, int m) {\n  name = n;\n  mark = m;\n}\nvoid Student::setMark(int m) {\n  if (m >= 0 && m <= 100)\n    mark = m;\n}\nint Student::getMark() {\n  return mark;\n}\nvoid Student::display() {\n  cout << name << ": " << mark << endl;\n}\nint main() {\n  Student s1;\n  Student s2("Sara", 90);\n  s1.setMark(75);\n  s1.display();\n  s2.display();\n  cout << s1.getMark() + s2.getMark();\n  return 0;\n}',
   {5: 'البيانات', 8: 'الدوال: الـprototypes بس', 14: 'لا تنسى `;`', 15: 'constructor: بدون نوع، ويحط قيم البداية', 19: 'والثاني ياخذ القيم', 20: 'اسم الباراميتر غير اسم الـattribute', 23: 'النوع، ثم `Student::`، ثم الاسم', 24: 'setter يفحص قبل ما يحط', 27: 'getter: نوعه نوع الـattribute، وفيه `return`', 31: 'داخل الكلاس بدون نقطة', 34: 'بدون أقواس: يشتغل الأول', 35: 'بقيم: يشتغل الثاني', 36: 'object، نقطة، دالة'},
   None, 'none: 75\nSara: 90\n165'),
  ('foot', 'تقدر تكتب الدالة كاملة داخل الكلاس، ووقتها ما تحتاج `Student::`.'),
  ('foot', 'مطلوب وقت مثل `09:05`؟ قبل الدقايق اكتب `if (m < 10) cout << "0";`، ومثلها قبل الساعات.'),
  ('h', 'مصفوفة objects في main'),
  ('anno', 'Student list[50];\nint n;\nfloat sum = 0;\ncout << "How many students? ";\ncin >> n;\nfor (int i = 0; i < n; i++)\n  list[i].readData();\nfor (int i = 0; i < n; i++)\n  sum = sum + list[i].getMark();\ncout << "Average = " << sum / n;',
   {1: 'حجم ثابت يكفي', 6: 'لين n، مو 50', 7: 'رقم الخانة قبل النقطة', 9: 'الـprivate تاخذه بالـgetter'},
   None, 'How many students? [[2]]\n[[Ali 80]]\n[[Sara 91]]\nAverage = 85.5', None, STUDENT),
  ('h', 'قبل ما تسلّم'),
  ('ol', ['`;` بعد قوس الكلاس.',
          '`Student::` قبل كل دالة برا الكلاس.',
          'الـconstructor بدون نوع، ولا حتى `void`.',
          'رسائل `cout` مثل الـsample run بالضبط.',
          'main تنادي كل دالة طلبها السؤال.']),

  ('step', 'انتبه'),
  ('traps', 'oop'),
 ],
},
]

# ───────────────────────────── the writing questions ─────────────────────────────
BEFORE = [
    'وش يدخل؟ سوّ متغير لكل شي يقراه البرنامج، وحدد نوعه.',
    'وش يطلع؟ انسخ رسائل الـsample run بالحرف، وحط المتغيرات مكان الأرقام.',
    'وش يتكرر؟ هذا لوب. ووش اللي يختلف حسب القيمة؟ هذا `if` أو `switch`.',
    'مطلوب دالة أو كلاس؟ انقل اسمها ونوعها وباراميتراتها من السؤال مثل ما هي.',
    'خلصت؟ راجع `#include` و `;` و `{ }`، وامش على الكود بأرقام الـsample run.',
]

# (words in the question, what they mean in code, the lesson that shows it)
KEYS = [
    ('average', 'اجمع في `float`، واقسم بعد اللوب', 'lp'),
    ('how many, number of', 'عداد يبدأ من 0، و `count++` داخل الشرط', 'lp'),
    ('until the user enters -999', 'اقرا قبل `while`، واقرا مرة ثانية آخر سطر داخلها', 'lp'),
    ('keeps asking, must be from 1 to 10', '`while` وشرطها الرقم **الغلط**', 'lp'),
    ('menu, repeat until exit', '`do while`، وداخلها `switch`', 'lp'),
    ('letter grade, range', '`else if` من الأكبر وانزل', 'cond'),
    ('highest, largest, smallest', 'ابدأ بأول رقم، ولقيت أكبر؟ بدّل', 'arr'),
    ('search, look for', '`found = false`، ثم لوب، والقرار بعده', 'arr'),
    ('sort, from lowest to highest', 'لوبين، وتبديل بـ`temp`', 'arr'),
    ('report, count each one', 'مصفوفة عدّادات تبدأ كلها من 0', 'arr'),
    ('function that returns …', 'نوعها نوع اللي ترجّعه، وفيها `return`', 'fn'),
    ('function that prints, displays', '`void`، وتناديها في سطر لحالها', 'fn'),
    ('class with the following specification', 'الجدول الأول private، والثاني public', 'oop'),
    ('two decimal places', '`fixed << setprecision(2)` ومعها `<iomanip>`', 'io'),
    ('full name', '`getline(cin, name);`', 'io'),
]

# (group, [(question id, short title)]); every writing and fill-in question of the site is here once
CODES = [
    ('cond', [
        ('c3_x', 'ثلاث درجات: المتوسط والتقدير'),
        ('c5_x', 'قائمة البنك: إيداع أو سحب'),
        ('cb7', 'تاريخين: نفس اليوم؟ ومين قبل؟'),
        ('cb6', 'كم يوم في الشهر؟'),
    ]),
    ('lp', [
        ('r5_x', 'رقم موجب، وبعده المضروب'),
        ('lb10', 'درجات لين `-999`: المتوسط والأعلى والناجحين'),
        ('r6_x', 'حجز رحلات: قائمة تتكرر'),
        ('lb11', 'مجموع الفردي ومجموع الزوجي'),
        ('r8_x', 'شكل النجوم'),
        ('lb13', 'طالبين، ومقررين، و3 اختبارات'),
    ]),
    ('arr', [
        ('a2_h15', 'اطبع المصفوفة ومتوسطها'),
        ('ab8', 'رواتب 25 موظف: زيادة 5%'),
        ('a3_x', 'دوّر على طالب برقمه'),
        ('a4_x', 'أكبر رقم ومكانه'),
        ('a5_x', 'رتّب 7 أرقام'),
        ('a6_x', 'كم طالب جاب كل تقدير؟'),
    ]),
    ('str', [
        ('sb13', 'افصل الاسم الملزوق: SaraAhmed'),
    ]),
    ('fn', [
        ('fb14', '`add` تطبع، و `max` ترجّع'),
        ('fb19', '`getGrade`: الدرجة تصير حرف'),
        ('fb20', '`print` تنادي `mathOps`: المربع والمكعب'),
        ('fb18', '`raiseSalaries`: دالة تغيّر المصفوفة'),
        ('mx8', '`countUpper` و `fixName`: دوال على نص'),
    ]),
    ('oop', [
        ('o3_x', 'كلاس Rectangle'),
        ('o4_x', 'كمّل كلاس Clock'),
        ('ob3', 'كلاس Student ومعه constructorين'),
        ('o8_w1', 'كلاس Account ومعه setters و getters'),
        ('o8_q1', 'كلاس student وجدول الطلاب'),
        ('ob2', 'كلاس bank: كشف وعمليات'),
    ]),
    ('fill', [
        ('c1_h13', 'شرط العمر الغلط'),
        ('cb5', 'الأكبر بين ثلاثة، بـ`? :`'),
        ('r4_h13', 'حوّل `while` إلى `for`'),
        ('lb9', 'أعد السؤال لين تصير الدرجة صح'),
        ('ab7', 'شرط البحث: يوقف أول ما يلقى'),
        ('sb14', 'عُد الأرقام اللي في النص'),
        ('sb3', 'ادخل نص في وسط نص'),
        ('mx6', 'أول كلمة من النص'),
        ('fb9', 'مجموع a وأكبر الاثنين'),
        ('m20', 'الأكبر بين `a` و `b + c`'),
        ('o6_q3', 'مساحة الدائرة اللي انرسلت'),
        ('o7_q1', 'أقسام كل كلية: مصفوفة داخل object'),
        ('ob12', 'constructor ينسخ مصفوفة'),
    ]),
    ('mock', [
        ('m32', 'المتوسط، وكم درجة أعلى منه'),
        ('m33', 'كلاس Worker ومجموع الأجور'),
        ('m6', 'أكمل السطر: آخر 3 حروف'),
    ]),
]


def marked(out):
    """A sample run with [[typed]] marks, as (what the user types, what the program prints)."""
    import re
    typed = ''.join(t + '\n' for t in re.findall(r'\[\[(.*?)\]\]', out))
    return typed, re.sub(r'\[\[.*?\]\]\n?', '', out)


def page_data(glossary, traps, ideas):
    """What the page needs: glossary words and trap lines filled in, the parts only verify.py uses left out."""
    words, chapter = dict(glossary), {i['id']: i['ch'] for i in ideas}

    def block(b):
        if b[0] == 'words':
            return ('words', [(w, words[w]) for w in b[1]])
        if b[0] == 'traps':
            return ('traps', [t[1:] for t in traps if chapter[t[0]] == b[1]])
        if b[0] == 'vals':
            v = b[1]
            rows = [((r[0][0] if isinstance(r[0], tuple) else r[0]),) + tuple(r[1:]) for r in v['rows']]
            each = bool(v.get('show') and not v.get('seq'))           # every row starts from the setup again
            return ('vals', {'head': v['head'], 'cap': v.get('cap', v.get('setup', '')), 'each': each, 'rows': rows})
        if b[0] in ('want', 'table'):
            return b[:3]
        if b[0] in ('vs', 'anno'):
            return b[:2] if b[0] == 'vs' else b[:6]
        if b[0] == 'side':
            return (b[0],) + tuple(block(x) for x in b[1:])
        return b
    return {'lessons': [dict(s, blocks=[block(b) for b in s['blocks']]) for s in SUMMARY],
            'before': BEFORE, 'keys': KEYS, 'codes': CODES}
