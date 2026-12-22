# -*- coding: utf-8 -*-
"""Questions: before you start, Strings ideas, Strings bank."""
from qlib import mcq, trace, table, write, fill, bank

# ───────────────────────────── قبل تبدأ ─────────────────────────────
trace('pre_q1', 'pre', 1, 'وش يطبع هاللوب؟',
      [('1 3 9', 'i تبدأ 1 ثم 3 ثم 9. الخطوة الجاية 27 أكبر من 10 فيوقف.', None),
       ('1 3 9 27', '27 أكبر من 10، فالشرط يطلع خطأ قبل ما تنطبع.', 'loop_bound'),
       ('3 9', 'أول قيمة 1 تنطبع قبل أي ضرب.', 'loop_bound'),
       ('1 4 7 10', 'الخطوة هنا ضرب في 3 مو زيادة 3.', 'loop_bound')],
      0, {'t': 'out'}, body=True,
      code='for (int i = 1; i <= 10; i = i * 3)\n    cout << i << " ";')

trace('pre_q2', 'pre', 2, 'وش قيمة v اللي تنطبع؟',
      [('10', 'ما فيه break بعد case 3، فيكمل للي تحته.', 'fallthrough'),
       ('15', 'يدخل من case 3: v تصير 10، ثم يكمل لـcase 4: 15، وbreak توقفه قبل default.', None),
       ('0', 'break اللي في case 4 توقفه قبل default.', 'fallthrough'),
       ('16', 'يبدأ من case 3 مو case 2، فـv++ ما تنفذ.', 'fallthrough')],
      1, {'t': 'out'}, body=True,
      code='int v = 1;\nswitch (3) {\n  case 2: v++;\n  case 3: v = v * 10;\n  case 4: v = v + 5;\n          break;\n  default: v = 0;\n}\ncout << v;')

mcq('pre_q3', 'pre', 1, 'وش يطبع هالسطر؟',
    [('C', 'الحرف داخل عملية حسابية يصير رقم، و cout يطبع الرقم.', 'char_num'),
     ('67', '`\'B\'` رقمه 66، وزايد 1 يصير 67، و cout يطبع رقم لأن النتيجة int.', None),
     ('66', '66 هو رقم B نفسه، وزدنا عليه 1.', 'char_num'),
     ('B1', '+ هنا جمع أرقام مو لزق نصوص.', 'char_num')],
    1, {'t': 'out'}, body=True, code="cout << 'B' + 1;")

trace('pre_q4', 'pre', 2, 'وش يطبع؟',
      [('5 3 5', 'b = a++ تاخذ 3 وبعدها a تصير 4. c = ++a تزيد a لـ5 أول وبعدها تاخذها.', None),
       ('5 4 5', 'a++ تعطي القيمة القديمة (3) لـb، والزيادة بعدها.', 'pre_post'),
       ('5 3 4', '++a تزيد أول، فـc تاخذ القيمة الجديدة 5.', 'pre_post'),
       ('4 3 4', 'a++ تزيد a بعد ما تعطي b، حتى لو كانت داخل =.', 'pre_post')],
      0, {'t': 'out'}, body=True,
      code='int a = 3;\nint b = a++;\nint c = ++a;\ncout << a << " " << b << " " << c;')

trace('pre_q5', 'pre', 1, 'وش يطبع؟',
      [('3 2 3.4', '17 / 5 بين int: 3. الباقي 17 % 5 = 2. و 17.0 / 5 فيها فاصلة: 3.4.', None),
       ('3.4 2 3.4', '17 و 5 الاثنين int، فالقسمة تشيل الكسر.', 'int_div'),
       ('3 3 3.4', '% تعطي الباقي: 17 = 5 × 3 + 2.', 'mod'),
       ('3 2 3', '17.0 فيها فاصلة، فيطلع الكسر.', 'int_div')],
      0, {'t': 'out'}, body=True,
      code='cout << 17 / 5 << " " << 17 % 5 << " " << 17.0 / 5;')

# ───────────────────────────── s1 ─────────────────────────────
mcq('s1_q1', 's1', 1, 'وش يطبع هالكود؟',
    [('d', 'الخانات: f=0، u=1، n=2، مسافة=3، d=4.', None),
     ('مسافة', 'هذا لو بدأت العد من 1. العد يبدأ من 0.', 'idx1'),
     ('a', 'هذا لو تجاهلت المسافة. المسافة حرف وتاخذ خانة.', 'space'),
     ('خطأ، لأن النص فيه مسافة', 'المسافة حرف عادي في النص.', 'space')],
    0, {'t': 'out', 'opt_out': ['d', ' ', 'a', None]}, body=True,
    code='string word = "fun day";\ncout << word[4];')

mcq('s1_q2', 's1', 1, 'وش يطبع هالكود؟',
    [('9', 'المسافة اللي بين الكلمتين حرف وتنحسب.', 'space'),
     ('10', 'Final خمسة، والمسافة واحد، و Exam أربعة: 10.', None),
     ('11', 'length() تعد الحروف بس، ما تزيد شي.', 'idx1'),
     ('2', 'length() تعد الحروف مو الكلمات.', 'space')],
    1, {'t': 'out'}, body=True,
    code='string exam = "Final Exam";\ncout << exam.length();')

mcq('s1_q3', 's1', 2, 'أي سطر يطبع آخر حرف في course؟',
    [('cout << course[6];', 'الطول 6، بس آخر رقم 5. الخانة 6 برا النص.', 'lastidx'),
     ('cout << course[course.length()];', 'length() هو الطول، وآخر رقم أقل منه بواحد.', 'lastidx'),
     ('cout << course[course.length() - 1];', 'آخر رقم = الطول ناقص 1 = 5، وفيه الحرف 5.', None),
     ('cout << course.length();', 'هذي تطبع الطول 6، مو حرف.', 'lastidx')],
    2, {'t': 'value', 'harness': 'string course = "CSC115";\n@@', 'target': '5',
        'opts': ['cout << course[6];', 'cout << course[course.length()];',
                 'cout << course[course.length() - 1];', 'cout << course.length();']},
    body=True, code='string course = "CSC115";', en='Which statement prints the last character of course?')

# ───────────────────────────── s2 ─────────────────────────────
trace('s2_q1', 's2', 2, 'وش يطبع؟',
      [('CC0', 'بعد التغييرات النص صار CSC201. الخانات 0 و 2 و 4: C و C و 0.', None),
       ('CC1', 'هذا من النص الأصلي. الأسطر اللي قبل اللوب غيّرت الخانات 3 و 4 و 5.', 'str_change'),
       ('S21', 'اللوب يبدأ من 0 مو 1.', 'idx1'),
       ('CSC201', 'الخطوة 2، فيطبع حرف ويترك حرف.', 'loop_bound')],
      0, {'t': 'out'}, body=True,
      code='string course = "CSC115";\ncourse[5] = \'1\';\ncourse[3] = \'2\';\ncourse[4] = \'0\';\nfor (int i = 0; i < 6; i = i + 2)\n    cout << course[i];')

trace('s2_q2', 's2', 3, 'وش يطبع؟',
      [('CSD115 84', '`s[2] += 1` تخلي C حرف D وتبقى حرف. بس `s[1] + 1` عملية حسابية: S رقمه 83، زايد 1 = 84.', None),
       ('CSD115 T', '`s[1] + 1` داخل cout عملية حسابية، فتنطبع رقم مو حرف.', 'char_num'),
       ('CTC115 85', 's[2] هي الخانة الثالثة (C)، مو الثانية.', 'idx1'),
       ('CSD115 S1', '+ هنا جمع رقم مو لزق.', 'char_num')],
      0, {'t': 'out'}, body=True,
      code='string s = "CSC115";\ns[2] += 1;\ncout << s << " " << s[1] + 1;')

# ───────────────────────────── s3 ─────────────────────────────
mcq('s3_q1', 's3', 2, 'أي سطر **غلط** (illegal)؟',
    [('string t = s1 + "a" + "b";', 'أول جمع s1 + "a" فيه string، والنتيجة string تنجمع مع "b".', 'concat_lr'),
     ('string t = "a" + s1 + "b";', 'أول جمع "a" + s1 فيه string، فهو صح.', 'concat_lr'),
     ('string t = "a" + "b" + s1;', 'أول جمع من اليسار "a" + "b"، ولا واحد منهم string.', None),
     ("string t = s1 + '!';", 'string زايد حرف صح.', 'concat_lr')],
    2, {'t': 'compile_fail_one', 'harness': '#include <string>\nusing namespace std;\nint main() {\n  string s1 = "Hi";\n  @@\n}',
        'opts': ['string t = s1 + "a" + "b";', 'string t = "a" + s1 + "b";', 'string t = "a" + "b" + s1;', "string t = s1 + '!';"]},
    code='string s1 = "Hi";', en='Which statement is illegal?')

trace('s3_q2', 's3', 2, 'وش يطبع؟',
      [('CSC115! 7', 'a + b = "CSC"، ثم "CSC115"، ثم نضيف "!". سبع حروف.', None),
       ('CS C 115 ! 7', '+ ما تحط مسافات من عندها.', 'concat_space'),
       ('CSC115! 6', '`!` حرف وينحسب في الطول.', 'space'),
       ('خطأ: ما ينفع نجمع حرف مع نص', 'string زايد حرف صح، لأن c متغير string.', 'concat_lr')],
      0, {'t': 'out'}, body=True,
      code='string a = "CS", b = "C";\nstring c = a + b + "115";\nc = c + \'!\';\ncout << c << " " << c.length();')

# ───────────────────────────── s4 ─────────────────────────────
trace('s4_q1', 's4', 2, 'وش يطبع؟',
      [('10', 'H حرف كبير بس مو بين A و D، فيروح للـelse وينقص.', 'else_branch'),
       ('8', 'H ما تنتجاهل: تروح للـelse وتنقص 1.', 'else_branch'),
       ('7', 'H: -1 ← a p p y: 3 ← D: +2 = 5 ← a y: 7.', None),
       ('~None of the above', 'الجواب 7 موجود.', 'else_branch')],
      2, {'t': 'out'}, src='فاينل 422 س21', lab='happyday',
      code='int main() {\n  int n = 0, i;\n  string str = "HappyDay";\n  for (i = 0; i < str.length(); i++) {\n    if (islower(str[i]))\n      n++;\n    else {\n      if (\'A\' <= str[i] && str[i] <= \'D\')\n        n = n + 2;\n      else\n        n--;\n    }\n  }\n  cout << n;\n}')

trace('s4_q2', 's4', 2, 'وش يطبع؟',
      [('4 4', 'الكبيرة: G و C و S و C. الباقي: o ومسافتين و 2.', None),
       ('4 1', 'المسافات والرقم مو حروف كبيرة، فتروح للـelse وتنعد.', 'else_branch'),
       ('4 2', 'المسافتين حروف وتنعد في other.', 'space'),
       ('3 4', 'اللوب يبدأ من 0، فـG تنحسب.', 'idx1')],
      0, {'t': 'out'}, body=True,
      code='string s = "Go 2 CSC";\nint big = 0, other = 0;\nfor (int i = 0; i < s.length(); i++) {\n    if (s[i] >= \'A\' && s[i] <= \'Z\')\n        big++;\n    else\n        other++;\n}\ncout << big << " " << other;')

mcq('s4_q3', 's4', 2, 'أي لوب يطبع `s` معكوس؟',
    [('for (int i = s.length(); i >= 0; i--)\n    cout << s[i];', 'يبدأ من الخانة 7، وهي برا النص.', 'lastidx'),
     ('for (int i = s.length() - 1; i >= 0; i--)\n    cout << s[i];', 'يبدأ من آخر خانة (6) وينزل لين 0.', None),
     ('for (int i = s.length() - 1; i > 0; i--)\n    cout << s[i];', 'يوقف قبل الخانة 0، فأول حرف ما ينطبع.', 'loop_bound'),
     ('for (int i = 0; i < s.length(); i++)\n    cout << s[i];', 'هذا يطبع من البداية للنهاية.', 'loop_order')],
    1, {'t': 'value', 'harness': 'string s = "fun day";\n@@', 'target': 'yad nuf',
        'opts': ['for (int i = s.length(); i >= 0; i--) cout << s[i];',
                 'for (int i = s.length() - 1; i >= 0; i--) cout << s[i];',
                 'for (int i = s.length() - 1; i > 0; i--) cout << s[i];',
                 'for (int i = 0; i < s.length(); i++) cout << s[i];']},
    body=True, code='string s = "fun day";')

# ───────────────────────────── s5 ─────────────────────────────
mcq('s5_q1', 's5', 2, 'وش ترجع `str.find(\'m\', 7)`؟',
    [('6', 'أول m في الخانة 6، بس البحث يبدأ من 7.', 'find_pos'),
     ('7', 'البحث يبدأ من الخانة 7 وهي نفسها m.', None),
     ('8', 'البحث يشمل الخانة 7 نفسها.', 'find_after'),
     ('-1', 'فيه m في الخانة 7.', 'find_none')],
    1, {'t': 'out', 'run_body': 'string str = "programming";\ncout << (int)str.find(\'m\', 7);'},
    body=True, src='فاينل 422 (نموذج 7)', code='string str = "programming";',
    en="Suppose that string str = \"programming\"; The statement str.find('m', 7); will return:")

mcq('s5_q2', 's5', 2, 'وش يطبع؟',
    [('lcom -1', 'substr(2, 4): أربع حروف من الخانة 2. وما فيه o من الخانة 5 وطالع.', None),
     ('lc -1', 'الرقم الثاني في substr عدد حروف، مو مكان نهاية.', 'substr_end'),
     ('lcom 4', 'البحث يبدأ من الخانة 5، والـo في الخانة 4 قبلها.', 'find_pos'),
     ('lcom 0', 'إذا ما لقت ترجع -1.', 'find_none')],
    0, {'t': 'out'}, body=True,
    code='string s = "Welcome";\nint p = s.find("o", 5);\ncout << s.substr(2, 4) << " " << p;')

trace('s5_q3', 's5', 3, 'وش يطبع؟',
      [('Program gram', 'السطر الثاني ما غيّر s. و substr(3, 10) تاخذ من الخانة 3 لين الآخر لأن 10 أكبر من الباقي.', None),
       ('Pro gram', '`s.substr(0, 3);` لحالها ما تغيّر s.', 'ask_change'),
       ('~خطأ، لأن 10 أكبر من الحروف الباقية', 'إذا الطول كبير، تاخذ لين آخر النص.', 'too_long'),
       ('Program ogram', 'العد يبدأ من 0، فالخانة 3 هي g.', 'idx1')],
      0, {'t': 'out'}, body=True,
      code='string s = "Program";\ns.substr(0, 3);\nstring t = s.substr(3, 10);\ncout << s << " " << t;')

# ───────────────────────────── s6 ─────────────────────────────
_ABCBC_OPTS = ['s.replace(3, 1, "A");', 's.insert(3, "A");', "s[3] = 'A';"]
mcq('s6_q1', 's6', 2, 'أي سطر يحوّل `s` من `"ABCBC"` إلى `"ABCABC"`؟',
    [('s.replace(3, 1, "A");', 'replace تشيل B وتحط A: تطلع ABCAC بنفس الطول.', 'replace_ins'),
     ('s.insert(3, "A");', 'insert تضيف A قبل الخانة 3 بدون ما تشيل شي: ABC + A + BC.', None),
     ("s[3] = 'A';", 'هذا يغيّر حرف واحد: ABCAC.', 'replace_ins'),
     ('~Both (a) and (c) are correct.', '(a) و (c) يطلعون ABCAC.', 'replace_ins')],
    1, {'t': 'value', 'harness': 'string s = "ABCBC";\n@@\ncout << s;', 'target': 'ABCABC',
        'opts': _ABCBC_OPTS + [None], 'meta': {3: 'both:0,2'}},
    body=True, src='فاينل 422 س4', code='string s = "ABCBC";',
    en='Which statement changes the value of s to "ABCABC"?')

mcq('s6_q2', 's6', 2, 'وهالمرة: أي سطر يحوّل `s` من `"ABCBC"` إلى `"ABCAC"`؟',
    [('s.replace(3, 1, "A");', 'صح، بس فيه خيار ثاني يسوي نفس الشي.', 'replace_ins'),
     ('s.insert(3, "A");', 'insert تطوّل النص: ABCABC.', 'replace_ins'),
     ("s[3] = 'A';", 'صح، بس فيه خيار ثاني يسوي نفس الشي.', 'replace_ins'),
     ('~Both (a) and (c) are correct.', 'الاثنين يغيّرون الخانة 3 من B إلى A بنفس الطول.', None)],
    3, {'t': 'value', 'harness': 'string s = "ABCBC";\n@@\ncout << s;', 'target': 'ABCAC',
        'opts': _ABCBC_OPTS + [None], 'meta': {3: 'both:0,2'}},
    body=True, code='string s = "ABCBC";', en='Which statement changes the value of s to "ABCAC"?')

trace('s6_q3', 's6', 3, 'وش يطبع؟',
      [('Desk Mini-puter', 'replace: Miniputer. insert عند 4: Mini-puter. وبعد swap كل واحد ياخذ قيمة الثاني.', None),
       ('Mini-puter Desk', 'swap تغيّر النصين الاثنين.', 'swap_one'),
       ('Desk Minip-uter', 'العد يبدأ من 0، فالخانة 4 بعد Mini مباشرة.', 'idx1'),
       ('Desk Mini-uter', 'replace(0, 3) تشيل 3 حروف (Com) بس.', 'replace_ins')],
      0, {'t': 'out'}, body=True,
      code='string s = "Computer";\ns.replace(0, 3, "Mini");\ns.insert(4, "-");\nstring t = "Desk";\ns.swap(t);\ncout << s << " " << t;')

# ───────────────────────────── s7 ─────────────────────────────
trace('s7_q1', 's7', 2, 'هذا مثال TimJohn بس اللوب يبدأ من 0. وش يطبع؟',
      [('Tim John', 'هذا لو اللوب بدأ من 1.', 'loop_bound'),
       ('␣TimJohn', 'i = 0 و T حرف كبير، فيوقف على طول والمسافة تنحط قبل T.', None),
       ('TimJohn␣', 'هذا لو ما لقى أي حرف كبير.', 'loop_bound'),
       ('T imJohn', 'المسافة تنحط قبل الخانة i، و i وقفت عند 0.', 'idx1')],
      1, {'t': 'out'}, body=True,
      code='string name = "TimJohn";\nint i;\nfor (i = 0; i < name.length(); i++)\n    if (name.at(i) >= \'A\' && name.at(i) <= \'Z\')\n        break;\nname.insert(i, " ");\ncout << name;')

mcq('s7_q2', 's7', 1, 'المستخدم كتب `Sara Ali`. وش يطبع؟',
    [('4', 'cin يوقف عند المسافة، فـname = "Sara".', None),
     ('8', 'هذا لو قرأ السطر كامل. cin يقرأ كلمة وحدة.', 'cin_space'),
     ('7', 'cin ما يقرأ إلا لين أول مسافة.', 'cin_space'),
     ('3', 'length() تعد كل الحروف: S a r a.', 'idx1')],
    0, {'t': 'out', 'stdin': 'Sara Ali\n'}, body=True,
    code='string name;\ncin >> name;\ncout << name.length();')

# ───────────────────────────── Strings bank ─────────────────────────────
trace('sb1', 's1', 2, 'وش يطبع؟',
      [('4', 'ما فيه break، فبعد case 9 يكمل لـcase 10 و default.', 'fallthrough'),
       ('21', 'الطول 9. يدخل case 9: 4، ثم case 10: 20، ثم default: 21.', None),
       ('11', 'FinalExam تسع حروف مو عشر.', 'space'),
       ('10', 'الطول 9، و default ينفذ بعد case 10.', 'fallthrough')],
      1, {'t': 'out'}, src='فاينل 422 س22',
      code='int main() {\n  string exam = "FinalExam";\n  int val = 2;\n  switch (exam.length()) {\n    case 7:\n      val++;\n    case 8: case 9:\n      val = val + 2;\n    case 10:\n      val = val * 5;\n    default:\n      val++;\n  }\n  cout << val;\n}')

trace('sb2', 's1', 2, 'نفس السؤال، بس النص فيه مسافة. وش يطبع؟',
      [('21', 'المسافة حرف، فالطول 10 مو 9.', 'space'),
       ('11', 'الطول 10: يدخل case 10: 10، ثم default: 11.', None),
       ('10', 'default ينفذ بعد case 10 لأن ما فيه break.', 'fallthrough'),
       ('4', 'الطول 10، فما يدخل case 8 و 9.', 'space')],
      1, {'t': 'out'},
      code='int main() {\n  string exam = "Final Exam";\n  int val = 2;\n  switch (exam.length()) {\n    case 7:\n      val++;\n    case 8: case 9:\n      val = val + 2;\n    case 10:\n      val = val * 5;\n    default:\n      val++;\n  }\n  cout << val;\n}')

fill('sb3', 's5', 3, 'أكمل السطر الناقص عشان newStr يصير s1 بعد ما ندخّل فيه s2 عند الخانة n.',
     'int main() {\n  string s1, s2, newStr = "";\n  int n;\n  cout << "Enter a string: ";\n  getline(cin, s1);\n  cout << "Enter a string to be inserted: ";\n  cin >> s2;\n  cout << "Enter the index: ";\n  cin >> n;\n  newStr += s1.substr(0, n);\n  newStr += s2;\n  ______________________\n}',
     'newStr += s1.substr(n, s1.length() - n);',
     ['newStr += s1.substr(n, s1.length());', 'newStr += s1.substr(n);', 'newStr = newStr + s1.substr(n, s1.length() - n);'],
     ['تبدأ من الخانة n نفسها، مو n + 1', 'تاخذ لين آخر s1', 'تضيف على newStr، ما تبدأ من جديد'],
     ['substr_end', 'replace_ins', 'too_long'],
     {'t': 'fill', 'template': 'int main() {\n  string s1, s2, newStr = "";\n  int n;\n  getline(cin, s1);\n  cin >> s2;\n  cin >> n;\n  newStr += s1.substr(0, n);\n  newStr += s2;\n  @@\n  cout << newStr;\n}',
      'cases': [('abcd\nxxx\n2\n', 'abxxxcd'), ('Hello\nXY\n0\n', 'XYHello'), ('Riyadh\n!\n6\n', 'Riyadh!')]},
     src='فاينل 422 س34', task_en='Construct a new string newStr from inserting a string s2 in a specific index n within another string s1. (Example: s1 = "abcd", s2 = "xxx", n = 2. Then newStr = "abxxxcd").',
     note='في 422 طالب ترك هالسؤال فاضي، والثاني كتب `newStr.insert(n, newStr);` وهذي تطلع `ababxxxxxx`.')

trace('sb4', 's4', 3, 'نفس سؤال HappyDay بس `n = n * 2`. وش يطبع؟',
      [('10', 'H تروح للـelse وتنقص: n تصير -1.', 'else_branch'),
       ('8', 'H: -1، a p p y: 3، D: ضرب في 2 = 6، a y: 8.', None),
       ('7', 'D هنا تضرب في 2 مو تزيد 2.', 'calc'),
       ('~None of the above', 'الجواب 8 موجود.', 'calc')],
      1, {'t': 'out'}, src='فاينل 422 س21 (نموذج 7)',
      code='int main() {\n  int n = 0, i;\n  string str = "HappyDay";\n  for (i = 0; i < str.length(); i++) {\n    if (islower(str[i]))\n      n++;\n    else {\n      if (\'A\' <= str[i] && str[i] <= \'D\')\n        n = n * 2;\n      else\n        n--;\n    }\n  }\n  cout << n;\n}')

trace('sb5', 's5', 3, 'وش يطبع؟',
      [('1 3 -1', 'أول an في الخانة 1. البحث الثاني يبدأ من 2 ويلقاها في 3. و x مو موجودة.', None),
       ('1 1 -1', 'find ترجع الرقم من بداية النص، مو من مكان البحث.', 'find_rel'),
       ('1 3 0', 'إذا ما لقت ترجع -1.', 'find_none'),
       ('2 4 -1', 'العد يبدأ من 0: b هي الخانة 0.', 'idx1')],
      0, {'t': 'out'}, body=True,
      code='string s = "banana";\nint a = s.find("an");\nint b = s.find("an", a + 1);\nint c = s.find("x");\ncout << a << " " << b << " " << c;')

trace('sb6', 's4', 2, 'وش يطبع؟',
      [('yaD', 'كل حرف ينحط قدام r، فآخر حرف يصير أول واحد.', None),
       ('Day', '`s[i] + r` تحط الحرف قدام، مو ورا.', 'loop_order'),
       ('y', '`r = s[i] + r` تلزق، ما تمسح r.', 'loop_order'),
       ('Dya', 'كل لفة الحرف الجديد ينحط في البداية.', 'loop_order')],
      0, {'t': 'out'}, body=True,
      code='string s = "Day", r = "";\nfor (int i = 0; i < s.length(); i++)\n    r = s[i] + r;\ncout << r;')

trace('sb7', 's4', 2, 'وش يطبع؟',
      [('optr', 'يبدأ من 1 ويقفز 2: الخانات 1 و 3 و 5 و 7.', None),
       ('cmue', 'اللوب يبدأ من 1 مو 0.', 'idx1'),
       ('opt', 'الخانة 7 أقل من الطول 8، فتنطبع.', 'loop_bound'),
       ('omptr', 'الخطوة 2، فيترك حرف بين كل حرفين.', 'loop_bound')],
      0, {'t': 'out'}, body=True,
      code='string s = "computer", t = "";\nfor (int i = 1; i < s.length(); i = i + 2)\n    t = t + s[i];\ncout << t;')

mcq('sb8', 's6', 2, 'وش يطبع؟',
    [('WelcoX', 'من الخانة 5 الباقي حرفين (me). 10 أكبر منهم، فيشيل لين الآخر ويحط X.', None),
     ('WelcoXe', 'n أكبر من الباقي، فيشيل لين الآخر.', 'too_long'),
     ('~خطأ، لأن 10 أكبر من الحروف الباقية', 'إذا n كبير يشيل لين آخر النص، بدون خطأ.', 'too_long'),
     ('WelcomX', 'الخانة 5 هي m، والعد يبدأ من 0.', 'idx1')],
    0, {'t': 'out'}, body=True,
    code='string s = "Welcome";\ns.replace(5, 10, "X");\ncout << s;')

table('sb12', 's6', 3, 'وش قيمة `s` بعد كل سطر؟',
      ' 1  string s = "fun day";\n 2  s[0] = \'F\';\n 3  s.insert(3, "!");\n 4  s.replace(5, 3, "ay");\n 5  s = s.substr(0, 4);',
      [('بعد السطر 2', ['Fun day', 'fun day', 'Fun Day'], 'Fun day', 'الخانة 0 بس تغيّرت.'),
       ('بعد السطر 3', ['Fun! day', 'Fu!n day', 'Fun !day'], 'Fun! day', '! تنحط قبل الخانة 3 (المسافة).'),
       ('بعد السطر 4', ['Fun! ay', 'Fun!ay', 'Fun! dayay'], 'Fun! ay', 'الخانة 5 هي d. نشيل 3 حروف (day) ونحط ay.'),
       ('بعد السطر 5', ['Fun!', 'Fun! ', 'Fun'], 'Fun!', 'أول 4 حروف.')],
      {'t': 'probe', 'body': True, 'program': 'string s = "fun day";\ns[0] = \'F\';\ncout << s << "|";\ns.insert(3, "!");\ncout << s << "|";\ns.replace(5, 3, "ay");\ncout << s << "|";\ns = s.substr(0, 4);\ncout << s << "|";'})

fill('sb14', 's4', 2, 'أكمل الشرط عشان البرنامج يعد الأرقام اللي في النص، ويطبع 7.',
     'string id = "CSC115-2026";\nint count = 0;\nfor (int i = 0; i < id.length(); i++)\n    if (______________________)\n        count++;\ncout << count;',
     "id[i] >= '0' && id[i] <= '9'",
     ["id.at(i) >= '0' && id.at(i) <= '9'"],
     ['فيه `&&` بين المقارنتين', "الأرقام بين علامتين: `'0'` و `'9'`، لأنها حروف في النص"],
     ['range_and', 'char_num'],
     {'t': 'fill', 'body': True, 'template': 'string id = "CSC115-2026";\nint count = 0;\nfor (int i = 0; i < id.length(); i++)\n    if (@@)\n        count++;\ncout << count;',
      'cases': [('', '7')]},
     explain="نفس فكرة الحرف الكبير: من `'A'` لين `'Z'` ورا بعض، ومن `'0'` لين `'9'` ورا بعض.")

TIMJOHN_X = """#include <iostream>
#include <string>
using namespace std;
int main() {
    string name;
    int i;
    cout << "Enter name: ";
    cin >> name;
    for (i = 1; i < name.length(); i++)
        if (name[i] >= 'A' && name[i] <= 'Z')
            break;
    int last = name.length() - i;
    name.insert(i, " ");
    cout << name << endl;
    cout << "First name: " << i << " letters" << endl;
    cout << "Last name: " << last << " letters";
    return 0;
}"""
write('sb13', 's7', 3, 'اكتب برنامج يقرا اسم ملزوق، ويفصل الأول عن الأخير بمسافة، ويطبع كم حرف في كل واحد.',
      'Write a C++ program that reads a full name combined in the format FirstnameLastname, where the last name always starts with an uppercase letter. The program prints the first name and the last name separated by a space, then the number of letters in each one. (5 marks)',
      'Enter name: SaraAhmed\nSara Ahmed\nFirst name: 4 letters\nLast name: 5 letters',
      TIMJOHN_X,
      ['تقرا الاسم، و `i` معرّفة قبل اللوب عشان تستخدمها بعده',
       "اللوب يبدأ من 1، والشرط `>= 'A' && <= 'Z'`، وبعده `break`",
       'بعد اللوب: `name.insert(i, " ")` وتطبع الاسم',
       'الأول عدد حروفه `i`، والأخير الطول ناقص `i`'],
      ['range_and', 'idx1', 'replace_ins'],
      {'t': 'run', 'stdin': 'SaraAhmed\n', 'out': 'Enter name: Sara Ahmed\nFirst name: 4 letters\nLast name: 5 letters'},
      marks=[1, 2, 1, 1], src='مبني على مثال TimJohn في الشرائح',
      explain='1. دوّر على ثاني حرف كبير، وابدأ من 1 عشان تتجاوز الأول.\n2. لما توقف، `i` هي مكان أول حرف في الاسم الأخير، وهي نفسها عدد حروف الأول.\n3. احسب طول الأخير قبل `insert`، لأن المسافة تزيد الطول واحد.')

bank('sbank', ['sb1', 'sb2', 'm5', 's4_q1', 'm4', 'sb5', 'sb6', 'sb7', 'sb8', 'sb12', 'sb3', 'sb14', 'sb13'])
