# -*- coding: utf-8 -*-
"""Programs for the loop lab: the code runs step by step and a trace table fills row by row.

code   what the student sees (it runs inside main)
cols   the table, left to right in the order things happen:
       'i' a variable, '?2' the condition on line 2, 'out' what is printed
arr    arrays drawn as cells, each with the variables that point at a cell
fast   show a for line's update and its test as one step (for long programs)
until  stop when this line is reached (the lines from there on only print)
notes  an extra word, shown the first time that line runs
stdin  what the user types
"""
from qlib import QUESTIONS

SORT = {
    'index_min = current;': 'نفرض إن الأصغر في أول خانة باقية.',
    'index_min = i;': 'لقينا أصغر منه، فحفظنا مكانه.',
    'temp = x[index_min];': 'نحفظ الأصغر عشان ما يضيع.',
    'x[index_min] = x[current];': 'اللي كان في الأول راح مكان الأصغر.',
    'x[current] = temp;': 'والأصغر صار في مكانه. كذا تم التبديل.',
}

LAPS = {
 'lap_for': dict(
     title='`for` جزء جزء', src='التكرار ش9',
     code='int i;\nfor (i = 0; i < 3; i++)\n    cout << i * 2 << " ";\ncout << "i = " << i;',
     cols=['i', '?2', 'out']),
 'lap_fact': dict(
     title='المضروب: `4!`', src='التكرار ش19',
     code='int n = 4, i, fact = 1;\nfor (i = n; i >= 1; i--)\n    fact = fact * i;\ncout << fact;',
     cols=['i', '?2', 'fact'], fast=True),
 'lap_while': dict(
     title='`while` جزء جزء', src='التكرار ش25',
     code='int i = 0;\nwhile (i <= 20) {\n    cout << i << " ";\n    i = i + 5;\n}\ncout << "i = " << i;',
     cols=['i', '?2', 'out']),
 'lap_sentinel': dict(
     title='يوقف عند `-999`', src='التكرار ش38', stdin='70 45 92 -999',
     code='int score, sum = 0;\ncin >> score;\nwhile (score != -999) {\n    sum = sum + score;\n    cin >> score;\n}\ncout << sum;',
     cols=['score', '?3', 'sum']),
 'lap_break': dict(
     title='`break` و `continue` في لوب واحد', src='التكرار ش57 لين 62',
     code='int i;\nfor (i = 1; i <= 9; i++) {\n    if (i % 2 == 0)\n        continue;\n    if (i == 7)\n        break;\n    cout << i << " ";\n}\ncout << "end";',
     cols=['i', '?2', '?3', '?5', 'out'], fast=True),
 'lap_nested': dict(
     title='لوب داخل لوب', src='التكرار ش49',
     code='int i, j;\nfor (i = 0; i < 2; i++) {\n    for (j = 0; j < 3; j++)\n        cout << i << j << " ";\n    cout << endl;\n}',
     cols=['i', '?2', 'j', '?3', 'out'], fast=True),
 'lap_square': dict(
     title='تعبئة مصفوفة', src='المصفوفات ش15',
     code='int square[5], i;\nfor (i = 0; i < 5; i++)\n    square[i] = i * i;',
     cols=['i', '?2'], arr={'square': ['i']}, fast=True),
 'lap_shift': dict(
     title='كل خانة تاخذ من اللي قبلها', src='مثال من عندي',
     code='int a[4] = {1, 2, 3, 4}, i;\nfor (i = 3; i >= 1; i--)\n    a[i] = a[i - 1];',
     cols=['i', '?2'], arr={'a': ['i']}, fast=True),
 'lap_search': dict(
     title='البحث يوقف أول ما يلقى', src='المصفوفات ش24',
     code='int a[5] = {12, 7, 30, 9, 15};\nint target = 30, i = 0;\nbool found = false;\nwhile (i < 5 && !found) {\n    if (a[i] == target)\n        found = true;\n    else\n        i++;\n}\ncout << i;',
     cols=['i', 'found', '?4', '?5'], arr={'a': ['i']}),
 'lap_min': dict(
     title='إيجاد الأصغر', src='المصفوفات ش26',
     code='int x[4] = {74, 45, 83, 16}, i;\nint minimum = x[0];\nfor (i = 1; i < 4; i++)\n    if (x[i] < minimum)\n        minimum = x[i];\ncout << minimum;',
     cols=['i', '?3', '?4', 'minimum'], arr={'x': ['i']}, fast=True),
 'lap_sort': dict(
     title='ترتيب `74 45 83 16`', src='المصفوفات ش28 لين 33',
     code='int x[4] = {74, 45, 83, 16};\nint current, i, index_min, temp;\nfor (current = 0; current < 3; current++) {\n    index_min = current;\n    for (i = current + 1; i < 4; i++)\n        if (x[i] < x[index_min])\n            index_min = i;\n    temp = x[index_min];\n    x[index_min] = x[current];\n    x[current] = temp;\n}',
     cols=['current', 'i', '?6', 'index_min', 'temp'], arr={'x': ['current', 'index_min', 'i']}, fast=True, notes=SORT),
 'lap_count': dict(
     title='مصفوفة عدّادات', src='المصفوفات ش41 لين 43',
     code='int a[6] = {2, 0, 2, 3, 2, 0}, i;\nint c[4] = {0, 0, 0, 0};\nfor (i = 0; i < 6; i++)\n    c[a[i]]++;',
     cols=['i', '?3'], arr={'a': ['i'], 'c': []}, fast=True),
}

# questions that open the same lab on their own code after they are answered
_Q = {
 'r1_q1': dict(cols=['i', '?2', 'out']),
 'r1_q2': dict(cols=['i', '?2', 'x'], fast=True),
 'r3_q1': dict(cols=['i', '?2', '?3', 's', 'c', 'out'], fast=True),
 'r4_q2': dict(cols=['x', 'y', '?2', 'out']),
 'r5_q1': dict(cols=['x', '?3', 'sum', 'out']),
 'r5_q4': dict(cols=['v', '?5', 'done', 'sum', 'out']),
 'r6_q1': dict(cols=['out', 'n', '?5']),
 'r7_q2': dict(cols=['i', '?1', '?2', '?4', 'out'], fast=True),
 'r7_q3': dict(cols=['i', '?2', 'out'], main=True),
 'lb3': dict(cols=['i', '?2', 'out'], main=True),
 'r8_q1': dict(cols=['i', '?2', 'j', '?3', 'n'], fast=True),
 'r8_q2': dict(cols=['i', '?1', 'j', '?2', 'out'], fast=True),
 'r8_q3': dict(cols=['i', '?1', 'j', '?2', '?3', 'out'], fast=True),
 'r8_q4': dict(cols=['c', '?2', 'e', '?3', 'total', 'out'], fast=True),
 'pre_q1': dict(cols=['i', '?1', 'out']),
 'lb7': dict(cols=['?2', 'r', 'n']),
 'a2_q3': dict(cols=['i', '?2'], arr={'a': ['i']}, fast=True, until=4),
 'a3_q1': dict(cols=['i', '?3', '?4', 'index'], arr={'a': ['i']}, fast=True),
 'a3_q2': dict(cols=['i', 'found', '?4', '?5', 'out'], arr={'a': ['i']}),
 'a4_q2': dict(cols=['i', '?3', '?4', 'max'], arr={'a': ['i']}, fast=True),
 'a4_q3': dict(cols=['i', '?3', '?4', 'max', 'sub'], arr={'a': ['i', 'sub']}, fast=True),
 'a5_q2': dict(cols=['current', 'i', '?6', 'index_min', 'temp'], arr={'x': ['current', 'index_min', 'i']}, fast=True, notes=SORT),
 'a6_q1': dict(cols=['i', '?5'], arr={'a': ['i'], 'c': []}, fast=True, until=7),
 'ab6': dict(cols=['i', '?3', 'j', '?4', '?5', 'n'], arr={'a': ['i', 'j']}, fast=True),
 'm34': dict(cols=['i', '?2', '?3', '?5', 's'], fast=True),
 'm36': dict(cols=['a', 'b', '?5']),
 'm39': dict(cols=['i', '?3', '?4', 'k'], arr={'x': ['i', 'k']}, fast=True),
}
_BEFORE = {                                           # declarations the question leaves out
 'a5_q2': 'int x[5] = {29, 10, 14, 37, 13};\nint current, i, index_min, temp;\n',
}
for _id, _m in _Q.items():
    q = QUESTIONS[_id]
    code = _BEFORE.get(_id, '') + q['code']
    if _m.pop('main', None):                      # the question shows a whole main: trace its body
        body = code.split('\n')[1:-1]
        code = '\n'.join(l[4:] for l in body)
    LAPS['lap_' + _id] = dict(title='خطوة خطوة', src='', code=code, stdin=q['check'].get('stdin', ''), **_m)
    q['lab'] = 'lap_' + _id
