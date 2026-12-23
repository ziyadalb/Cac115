# -*- coding: utf-8 -*-
"""Programs for the road lab «تجربة الطريق»: the student taps a value and sees which lines ran.

ROADS[id] = {
  'title', 'src',
  'name':   the variable whose value is tapped,
  'also':   words shown beside it (optional),
  'given':  the lines that run before the code and are not shown; @@ is the tapped value,
  'values': the values, as typed in C++,
  'codes':  [{'t': title, 'code': the lines on the screen, 'say': the sentence under it}]
}
'say' is one text for every value, or {value: text}. In it {out} is what was printed, {first} the first true
test, {case} the label the switch entered at. A code with no 'say' shows only its lines and its output.
Which lines ran, what each test gave and what was printed all come from gdb (tools/roads.py).
"""

_SW = """switch (op) {
    case '+':
        cout << a + b << " ";
        break;
    case '*':
        cout << a * b << " ";
        break;
    case '/':
        cout << a / b << " ";
        break;
    default:
        cout << "Invalid";
}"""

ROADS = {
'road_near': {
 'title': 'نفس الأسطر، والفرق قوسين', 'src': 'مثال جديد',
 'name': 'a', 'also': '`b = 3`، و', 'given': 'int a = @@, b = 3;', 'values': ['7', '4'],
 'codes': [
  {'t': 'بدون أقواس',
   'code': 'if (a > 5)\n    if (b > 5)\n        cout << "X";\nelse\n    cout << "Y";\ncout << "Z";',
   'say': {'7': 'الـ`else` للـ`if` الثانية: `3 > 5` خطأ، فطبع Y.',
           '4': 'الأولى خطأ، فانتطّ كل اللي تحتها، ومعه الـ`else`.'}},
  {'t': 'الثانية بين `{ }`',
   'code': 'if (a > 5) {\n    if (b > 5)\n        cout << "X";\n}\nelse\n    cout << "Y";\ncout << "Z";',
   'say': {'7': 'الحين الـ`else` للأولى، والأولى صح. فما نفذت.',
           '4': 'الأولى خطأ، فراح للـ`else` حقتها.'}},
 ]},

# the eight pieces of slide 24, four without else and four with it
'road_body': {
 'title': 'أربعة أكواد بدون `else`', 'src': 'الشروط ش24',
 'name': 'x', 'given': 'int x = @@;', 'values': ['5', '2', '-1'],
 'codes': [
  {'t': 'الكود 1', 'code': 'if (x > 0)\ncout << "1";\ncout << "2";'},
  {'t': 'الكود 2', 'code': 'if (x < 0) {\ncout << "1";\ncout << "2";\n}'},
  {'t': 'الكود 3', 'code': 'if (x < 0)\ncout << "1";\ncout << "2";'},
  {'t': 'الكود 4', 'code': 'if (x > 0) {\ncout << "1";\ncout << "2";\n}'},
 ]},

'road_else': {
 'title': 'أربعة أكواد فيها `else`', 'src': 'الشروط ش24',
 'name': 'x', 'given': 'int x = @@;', 'values': ['5', '2', '-1'],
 'codes': [
  {'t': 'الكود 1', 'code': 'if (x > 0)\ncout << "1";\nelse\ncout << "2";\ncout << "3";'},
  {'t': 'الكود 2', 'code': 'if (x > 0)\ncout << "1";\nelse {\ncout << "2";\ncout << "3";\n}'},
  {'t': 'الكود 3', 'code': 'if (x > 0)\ncout << "1";\nif (x < 3)\ncout << "2";\nelse\ncout << "3";'},
  {'t': 'الكود 4', 'code': 'if (x < 0) {\ncout << "1";\nif (x > 3)\ncout << "2";\n}\nelse\ncout << "3";'},
 ]},

'road_chain': {
 'title': 'نفس الدرجة على كودين', 'src': 'الشروط ش25',
 'name': 'score', 'given': 'int score = @@;', 'values': ['95', '85', '72', '59'],
 'codes': [
  {'t': '`else if`',
   'code': 'if (score >= 90)\n    cout << "A";\nelse if (score >= 80)\n    cout << "B";\nelse if (score >= 70)\n    cout << "C";\nelse if (score >= 60)\n    cout << "D";\nelse\n    cout << "F";',
   'say': {'95': 'أول شرط صح، فطبع {out} ونطّ الباقي كله.',
           '85': 'أول شرط صح هو `{first}`. طبع {out} ونطّ الباقي.',
           '72': 'أول شرط صح هو `{first}`. طبع {out} ونطّ الباقي.',
           '59': 'ولا شرط صح، فراح للـ`else` الأخيرة.'}},
  {'t': '`if` ورا `if`',
   'code': 'if (score >= 90)\n    cout << "A";\nif (score >= 80)\n    cout << "B";\nif (score >= 70)\n    cout << "C";\nif (score >= 60)\n    cout << "D";\nif (score < 60)\n    cout << "F";',
   'say': 'كل شرط انفحص لحاله، فطبع {out}.'},
 ]},

'road_break': {
 'title': 'نفس الـ`switch`: مرة مع `break`، ومرة بدونها', 'src': 'الشروط ش34 بتعديل',
 'name': 'op', 'also': '`a = 12` و `b = 4`، و', 'given': "int a = 12, b = 4;\nchar op = @@;", 'values': ["'+'", "'*'", "'/'", "'-'"],
 'codes': [
  {'t': 'مع `break`', 'code': _SW,
   'say': {"'+'": 'دخل من `{case}`، ونفذ لين `break`، وطلع.',
           "'*'": 'دخل من `{case}`، ونفذ لين `break`، وطلع.',
           "'/'": 'دخل من `{case}`، ونفذ لين `break`، وطلع.',
           "'-'": 'ما طابق ولا `case`، فراح للـ`default`.'}},
  {'t': 'بدون `break`', 'code': _SW.replace('        break;\n', ''),
   'say': {"'+'": 'دخل من `{case}`، وما لقى `break`، فنزل لين الآخر.',
           "'*'": 'دخل من `{case}`، وما لقى `break`، فنزل لين الآخر.',
           "'/'": 'دخل من `{case}`، وما لقى `break`، فنزل لين الآخر.',
           "'-'": 'ما طابق ولا `case`، فراح للـ`default`.'}},
 ]},
}
