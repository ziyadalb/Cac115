# -*- coding: utf-8 -*-
"""Questions: the arrays chapter (7. Arrays). Ideas a1 to a6, its bank and its mock share."""
from qlib import mcq, trace, table, write, fill, bank

# ───────────────────────────── a1: وش المصفوفة ─────────────────────────────
_L = ['marks[4] = 11;\ncout << marks[5];', 'marks[5] = 11;\ncout << marks[6];', 'marks[5] = 11;\ncout << marks[5];', 'marks[4] = 11;\ncout << marks[6];']
mcq('a1_h14', 'a1', 1, 'تبي الخانة **الخامسة** تصير 11، وتطبع **آخر** خانة. وش تكتب؟',
    [(_L[0], 'العد من 0: الخامسة رقمها 4، والأخيرة 5.', None),
     (_L[1], 'الخامسة رقمها 4. و `marks[6]` برا المصفوفة.', 'ar_idx0'),
     (_L[2], '`marks[5]` هي السادسة. كذا غيّرت الأخيرة، والخامسة ما تغيّرت.', 'ar_idx0'),
     (_L[3], 'أول سطر صح، بس `marks[6]` برا المصفوفة. آخر خانة رقمها 5.', 'ar_size')],
    0, {'t': 'value', 'opts': _L, 'target': '18 11',
        'harness': 'int all[8] = {12, 7, 20, 15, 9, 18, -1, -1};\nint *marks = all;\n@@\ncout << " " << marks[4];'},
    code='int marks[6] = {12, 7, 20, 15, 9, 18};', body=True,
    en='Which statements change the fifth element to 11 and print the last element?', src='مبني على الواجب 2 س14')

mcq('a1_q1', 'a1', 1, 'عندنا `int list[25];`. أي جملة **صحيحة**؟',
    [('فيها 26 خانة، من `list[0]` لين `list[25]`', 'الرقم 25 هو العدد نفسه، مو رقم آخر خانة.', 'ar_size'),
       ('فيها 25 خانة، من `list[0]` لين `list[24]`', 'الرقم في التعريف عدد الخانات. والعد من 0، فالأخيرة 24.', None),
       ('فيها 25 خانة، من `list[1]` لين `list[25]`', 'العد يبدأ من 0 دايم.', 'ar_idx0'),
       ('فيها 24 خانة، من `list[0]` لين `list[23]`', '25 خانة. اللي ينقص واحد هو رقم الأخيرة.', 'ar_size')],
    1, {'t': 'manual', 'why': 'slide 9; the exam form was: int list[25]; will create 26 elements (False)'},
    src='فاينل 2018 و 1440–1441 (كان صح وخطأ)', en='Array declaration int list[25]; will create 26 elements. (True or False)')

trace('a1_q2', 'a1', 2, 'وش يطبع؟',
      [('9 12 7', '`a[i + 1]` هي الخانة 3 وفيها 9. و `a[i] + a[0]` = 7 + 5 = 12. و `a[2 * i - 2]` هي الخانة 2 وفيها 7.', None),
       ('8 12 7', '`a[i + 1]` تقدّم رقم الخانة. اللي يزيد القيمة هو `a[i] + 1`.', 'lp_index'),
       ('3 12 7', '`a[i + 1]` هي الخانة اللي بعد 2، مو اللي قبلها.', 'lp_index'),
       ('7 7 3', 'العد من 0: `a[2]` هي 7 مو 3.', 'ar_idx0')],
      0, {'t': 'out'}, body=True,
      code='int a[5] = {5, 3, 7, 9, 1};\nint i = 2;\ncout << a[i + 1] << " " << a[i] + a[0] << " " << a[2 * i - 2];')

mcq('a1_q3', 'a1', 2, 'أي سطر **غلط**؟',
    [('int a[3] = {1, 2, 3, 4};', 'أربع قيم في ثلاث خانات.', None),
     ('int a[] = {1, 2, 3, 4};', 'صح. الحجم ينحسب من عدد القيم: 4.', 'ar_init'),
     ('float a[50];', 'صح. 50 خانة، وتعبّيها بعدين.', 'ar_init'),
     ("char a[2] = {'A', 'E'};", 'صح. قيمتين في خانتين.', 'ar_init')],
    0, {'t': 'compile_fail_one', 'harness': 'int main() {\n    @@\n}',
        'opts': ['int a[3] = {1, 2, 3, 4};', 'int a[] = {1, 2, 3, 4};', 'float a[50];', "char a[2] = {'A', 'E'};"]},
    en='Which declaration is illegal?')

# ───────────────────────────── a2: تعبئة وطباعة ─────────────────────────────
trace('a2_q1', 'a2', 1, 'المستخدم كتب: `11 15 9 0 31`. وش يطبع؟',
      [('11\n15\n9\n0\n31', 'اللوب الثاني يبدأ من 4 وينزل.', 'lp_step'),
       ('31\n0\n9\n15', 'الشرط `i >= 0`، فالخانة 0 تنطبع.', 'loop_bound'),
       ('31\n0\n9\n15\n11', 'اللوب الأول يعبّي من 0 لين 4، والثاني يطبع من 4 لين 0: بالعكس.', None),
       ('0\n9\n15\n11', 'أول خانة تنطبع رقمها 4، وفيها 31.', 'lp_index')],
      2, {'t': 'out', 'stdin': '11 15 9 0 31'}, body=True,
      code='int number[10], i;\nfor (i = 0; i < 5; i++)\n    cin >> number[i];\nfor (i = 4; i >= 0; i--)\n    cout << number[i] << endl;',
      src='فاينل 2018 س2 (3 درجات)')

PRICES_X = """for (int i = 0; i < 5; i++) {
    cout << prices[i] << " ";
    sum = sum + prices[i];
}
cout << endl << "Average = " << sum / 5;"""
write('a2_h15', 'a2', 2, 'المصفوفة و `sum` جاهزين. اكتب لوب يطبع كل خانة ويجمعها، وبعده أمر واحد يطبع المتوسط.',
      'Write a for loop that prints each element of the array and adds it to sum. After the loop, write one statement that prints the average. (4 marks)',
      '10.5 20 7.5 12 30 \nAverage = 16',
      PRICES_X,
      ['اللوب من 0 لين 4: `i < 5`', 'يطبع `prices[i]`، وبعدها مسافة', 'يجمع: `sum = sum + prices[i]`', 'المتوسط **بعد** اللوب، مو داخله: `sum / 5`'],
      ['loop_bound', 'lp_index', 'lp_body', 'lp_acc'],
      {'t': 'run_with', 'template': 'int main() {\n    float prices[5] = {10.5, 20, 7.5, 12, 30};\n    float sum = 0;\n@@\n}', 'out': '10.5 20 7.5 12 30\nAverage = 16'},
      code='float prices[5] = {10.5, 20, 7.5, 12, 30};\nfloat sum = 0;\n// Your code here', marks=[1, 1, 1, 1], src='مبني على الواجب 2 س15',
      explain='أمرين داخل اللوب، فلازم `{ }`. و `sum` نوعها `float`، فالقسمة على 5 ما تضيّع الكسر.')

table('a2_q2', 'a2', 2, 'تتبّع الأسطر، وحط القيمة في آخر الكود:',
      'int x[4] = {16, 12, 6, 8};\nint sum = x[0] + x[1];\nsum += x[2];\nx[3] = x[3] + 1;\nx[2] = x[0] - x[1];\nx[1] = x[2];',
      [('`sum`', ['34', '32', '28'], '34', '16 + 12 = 28، ثم + 6. وبعدها تغيّرت `x[2]` بس `sum` ما تتغيّر معها.'),
       ('`x[1]`', ['4', '12', '6'], '4', 'أخذت `x[2]` **الجديدة**.'),
       ('`x[2]`', ['4', '6', '28'], '4', '16 - 12'),
       ('`x[3]`', ['9', '8', '4'], '9', '8 + 1')],
      {'t': 'probe', 'body': True,
       'program': 'int x[4] = {16, 12, 6, 8};\nint sum = x[0] + x[1];\nsum += x[2];\nx[3] = x[3] + 1;\nx[2] = x[0] - x[1];\nx[1] = x[2];\ncout << sum << "|" << x[1] << "|" << x[2] << "|" << x[3] << "|";'})

trace('a2_q3', 'a2', 3, 'وش يطبع؟',
      [('1 1 1 1 1', 'أول لفة: `a[1]` صارت 1. الثانية تاخذ `a[1]` الجديدة، وهي 1. وهكذا لين الآخر.', None),
       ('1 1 2 3 4', 'هذا لو اللوب يمشي من الآخر للأول.', 'ar_update'),
       ('1 2 3 4 5', 'كل خانة من 1 لين 4 انكتب فيها قيمة جديدة.', 'ar_update'),
       ('2 3 4 5 5', '`a[i - 1]` هي اللي قبلها، مو اللي بعدها.', 'lp_index')],
      0, {'t': 'out'}, body=True,
      code='int a[5] = {1, 2, 3, 4, 5};\nfor (int i = 1; i < 5; i++)\n    a[i] = a[i - 1];\nfor (int i = 0; i < 5; i++)\n    cout << a[i] << " ";')

# ───────────────────────────── a3: البحث ─────────────────────────────
trace('a3_q1', 'a3', 2, 'الرقم 7 موجود مرتين. وش يطبع؟',
      [('3', 'ما فيه `break`، فاللوب يكمل. لقاه في الخانة 1، ثم في 3، و `index` تاخذ الأخيرة.', None),
       ('1', 'هذا لو فيه `break` أو `!found` توقفه عند الأول.', 'ar_search'),
       ('7', '`index` تحفظ رقم الخانة، مو القيمة.', 'lp_index'),
       ('4', 'العد من 0: السبعة الثانية في الخانة 3.', 'ar_idx0')],
      0, {'t': 'out'}, body=True,
      code='int a[5] = {4, 7, 9, 7, 2};\nint target = 7, index = -1;\nfor (int i = 0; i < 5; i++)\n    if (a[i] == target)\n        index = i;\ncout << index;')

trace('a3_q2', 'a3', 2, 'وش يطبع؟',
      [('5 no', '8 مو موجودة، فـ i تزيد لين 5 ويوقف اللوب، و `found` باقية false.', None),
       ('4 no', 'بعد ما فحص الخانة 4 زادت i وصارت 5.', 'lp_after'),
       ('5 yes', '`found` ما تصير true إلا إذا لقى الرقم.', 'ar_search'),
       ('0 no', 'i تزيد كل مرة ما يلقى فيها الرقم.', 'lp_place')],
      0, {'t': 'out'}, body=True,
      code='int a[5] = {4, 7, 9, 7, 2};\nint target = 8, i = 0;\nbool found = false;\nwhile (i < 5 && !found) {\n    if (a[i] == target)\n        found = true;\n    else\n        i++;\n}\ncout << i;\nif (found)\n    cout << " yes";\nelse\n    cout << " no";')

trace('a3_q3', 'a3', 1, 'وش يطبع؟',
      [('437 451', 'المعدلات اللي 3.5 وفوق في الخانتين 1 و 3. فيطبع الرقم من نفس الخانات في `id`.', None),
       ('4.5 4.2', 'المطبوع `id[i]`، مو `gpa[i]`.', 'ar_parallel'),
       ('1 3', 'هذي أرقام الخانات. المطبوع اللي داخل `id`.', 'lp_index'),
       ('433 440', 'هذولي معدلاتهم أقل من 3.5.', 'calc')],
      0, {'t': 'out'}, body=True,
      code='int id[4] = {433, 437, 440, 451};\nfloat gpa[4] = {3.1, 4.5, 2.9, 4.2};\nfor (int i = 0; i < 4; i++)\n    if (gpa[i] >= 3.5)\n        cout << id[i] << " ";')

FIND_X = """#include <iostream>
using namespace std;
int main() {
    const int SIZE = 5;
    int id[SIZE], target, index;
    float gpa[SIZE];
    bool found = false;
    for (int i = 0; i < SIZE; i++) {
        cout << "Enter ID and GPA: ";
        cin >> id[i] >> gpa[i];
    }
    cout << "Enter the ID you are looking for: ";
    cin >> target;
    for (int i = 0; i < SIZE; i++)
        if (id[i] == target) {
            index = i;
            found = true;
            break;
        }
    if (found)
        cout << "Student " << target << " is at position " << index
             << ", GPA = " << gpa[index];
    else
        cout << "Student not found";
    return 0;
}"""
_FIN = '433 2.71\n437 3.09\n440 2.98\n451 4.5\n460 4.03\n437\n'
write('a3_x', 'a3', 3, 'اكتب برنامج يقرا أرقام 5 طلاب ومعدلاتهم في مصفوفتين، ثم يقرا رقم طالب ويطبع مكانه ومعدله، أو يقول إنه مو موجود.',
      'Write a complete program that reads the IDs and GPAs of 5 students into two parallel arrays. Then it reads an ID to search for. If it is found, print its position and the GPA; otherwise print "Student not found". (6 marks)',
      'Enter ID and GPA: 433 2.71\nEnter ID and GPA: 437 3.09\nEnter ID and GPA: 440 2.98\nEnter ID and GPA: 451 4.5\nEnter ID and GPA: 460 4.03\nEnter the ID you are looking for: 437\nStudent 437 is at position 1, GPA = 3.09',
      FIND_X,
      ['مصفوفتين بنفس الحجم: `int` للأرقام و `float` للمعدلات',
       'لوب من 0 لين 4 يقرا الاثنين في نفس الخانة',
       'البحث يقارن `id[i] == target` بـ`==` مو `=`',
       'لما يلقاه يحفظ المكان ويغيّر `found`',
       '"not found" تنطبع مرة وحدة **بعد** اللوب، مو في `else` داخله',
       'المعدل من نفس الخانة: `gpa[index]`'],
      ['ar_search', 'ar_parallel', 'loop_bound', 'lp_index'],
      {'t': 'run', 'stdin': _FIN,
       'out': 'Enter ID and GPA: ' * 5 + 'Enter the ID you are looking for: Student 437 is at position 1, GPA = 3.09'},
      marks=[1, 1, 1, 1, 1, 1], src='مبني على الشرائح (ش19 لين 24)',
      explain='ثلاث أجزاء: اقرا، دوّر، ثم قرّر بعد اللوب. ما تعرف إنه مو موجود إلا بعد ما تفحص كل الخانات.')

# ───────────────────────────── a4: الأكبر والأصغر ─────────────────────────────
table('a4_q1', 'a4', 2, 'قيمة `minimum` بعد كل لفة:',
      'int x[5] = {52, 60, 31, 47, 18};\nint minimum = x[0];\nfor (int i = 1; i < 5; i++)\n    if (x[i] < minimum)\n        minimum = x[i];',
      [('بعد i = 1', ['52', '60', '31'], '52', '60 مو أقل من 52، فما تغيّرت.'),
       ('بعد i = 2', ['31', '52', '60'], '31', '31 أقل من 52.'),
       ('بعد i = 3', ['31', '47', '18'], '31', '47 مو أقل من 31. المقارنة مع الأصغر للحين، مو مع اللي قبلها.'),
       ('بعد i = 4', ['18', '31', '47'], '18', '18 أقل من 31.')],
      {'t': 'probe', 'body': True,
       'program': 'int x[5] = {52, 60, 31, 47, 18};\nint minimum = x[0];\nfor (int i = 1; i < 5; i++) {\n    if (x[i] < minimum)\n        minimum = x[i];\n    cout << minimum << "|";\n}'})

trace('a4_q2', 'a4', 2, 'المطلوب أكبر رقم، بس واحد بدأ بـ `max = 0`. وش يطبع؟',
      [('0', 'كل الأرقام أقل من 0، فالشرط ما يصير صح أبدًا. عشان كذا نبدأ بـ `max = a[0]`.', None),
       ('-3', 'هذا الأكبر فعلًا، بس البداية 0 خربت الحل.', 'ar_minmax'),
       ('-8', 'هذي أول خانة، والكود ما بدأ منها.', 'ar_minmax'),
       ('-5', 'ولا خانة أكبر من 0، فـ `max` ما تتغيّر.', 'calc')],
      0, {'t': 'out'}, body=True,
      code='int a[3] = {-8, -3, -5};\nint max = 0;\nfor (int i = 0; i < 3; i++)\n    if (a[i] > max)\n        max = a[i];\ncout << max;')

trace('a4_q3', 'a4', 3, 'وش يطبع؟',
      [('9 1', '9 في الخانة 1 وفي الخانة 3. الثانية مو **أكبر** من 9، فـ `sub` تبقى على الأولى.', None),
       ('9 3', 'هذا لو الشرط `>=`.', 'ar_minmax'),
       ('9 2', 'العد من 0: أول 9 في الخانة 1.', 'ar_idx0'),
       ('1 9', '`max` القيمة، و `sub` رقم الخانة.', 'lp_index')],
      0, {'t': 'out'}, body=True,
      code='int a[4] = {5, 9, 2, 9};\nint max = a[0], sub = 0;\nfor (int i = 1; i < 4; i++)\n    if (a[i] > max) {\n        max = a[i];\n        sub = i;\n    }\ncout << max << " " << sub;')

MAX_X = """#include <iostream>
using namespace std;
int main() {
    int arr[20];
    int items = 0;
    char input = 'Y';
    while (input == 'Y' && items < 20) {
        cout << "Do you want to enter more items? (Y/N) ";
        cin >> input;
        if (input == 'Y') {
            cout << "Enter an integer: ";
            cin >> arr[items];
            items++;
        }
    }
    if (items > 0) {
        int max = arr[0];
        int sub = 0;
        for (int i = 1; i < items; i++)
            if (arr[i] > max) {
                max = arr[i];
                sub = i;
            }
        cout << "The maximum element is arr[" << sub << "] = " << max;
    }
    else
        cout << "No data is entered!";
    return 0;
}"""
_YN = 'Do you want to enter more items? (Y/N) '
_EI = 'Enter an integer: '
write('a4_x', 'a4', 3, 'اكتب برنامج يعبّي مصفوفة لين 20 رقم (المستخدم يوقف متى ما يبي)، ثم يطبع أكبر رقم ومكانه.',
      'Let arr be an array of 20 integers. Write a complete program that first fills the array with up to 20 input values. Then the program finds and displays the largest item in arr and its subscript. If no value is entered, print "No data is entered!". (7 marks)',
      _YN + 'Y\n' + _EI + '-4\n' + _YN + 'Y\n' + _EI + '35\n' + _YN + 'Y\n' + _EI + '12\n' + _YN + 'N\nThe maximum element is arr[1] = 35',
      MAX_X,
      ['المصفوفة 20، ومعها عداد `items` يبدأ من 0',
       "الإدخال يوقف لما يكتب N أو تمتلي: `input == 'Y' && items < 20`",
       'القيمة تنقرا في `arr[items]` وبعدها `items++`',
       '`max` تبدأ من `arr[0]`، و `sub` من 0',
       'اللوب يمشي لين `items` مو 20، ويغيّر `max` و `sub` مع بعض',
       'لو ما دخل ولا رقم يطبع الرسالة وما يلمس `arr[0]`'],
      ['ar_minmax', 'ar_items', 'loop_bound', 'lp_acc'],
      {'t': 'run', 'stdin': 'Y -4 Y 35 Y 12 N',
       'out': (_YN + _EI) * 3 + _YN + 'The maximum element is arr[1] = 35'},
      marks=[1, 1, 1, 1, 2, 1], src='مبني على المثال 1 في الشرائح (ش34 لين 40)',
      explain='المصفوفة حجمها 20، بس المعبّى منها `items` خانة. الباقي أرقام عشوائية، فلو مشيت لين 20 ممكن يطلع لك رقم ما كتبه المستخدم.')

# ───────────────────────────── a5: التبديل والترتيب ─────────────────────────────
trace('a5_q1', 'a5', 1, 'واحد يبي يبدّل خانتين بدون متغير ثالث. وش يطبع؟',
      [('8 8', 'أول سطر حط 8 في `a[0]`، فالـ5 ضاعت. والثاني رجّع 8 لنفسها.', None),
       ('8 5', 'هذا لو فيه `temp` حفظت الـ5 أول.', 'ar_swap'),
       ('5 8', '`a[0]` تغيّرت من أول سطر.', 'ar_swap'),
       ('5 5', '`a[0] = a[1]` تحط اليمين في اليسار، يعني 8 تروح لـ `a[0]`.', 'ar_swap')],
      0, {'t': 'out'}, body=True,
      code='int a[2] = {5, 8};\na[0] = a[1];\na[1] = a[0];\ncout << a[0] << " " << a[1];')

table('a5_q2', 'a5', 3, 'ترتيب الشرائح (selection sort) على `{29, 10, 14, 37, 13}`. وش شكل المصفوفة بعد كل لفة من اللوب الخارجي؟',
      'for (current = 0; current < 4; current++) {\n    index_min = current;\n    for (i = current + 1; i < 5; i++)\n        if (x[i] < x[index_min])\n            index_min = i;\n    temp = x[index_min];\n    x[index_min] = x[current];\n    x[current] = temp;\n}',
      [('بعد current = 0', ['10 29 14 37 13', '10 14 29 37 13', '10 14 37 13 29'], '10 29 14 37 13', 'الأصغر 10، تبدّل مكانه مع 29. الباقي ما تحرّك.'),
       ('بعد current = 1', ['10 13 14 37 29', '10 14 29 37 13', '10 13 29 14 37'], '10 13 14 37 29', 'أصغر واحد من الخانة 1 وطالع: 13، تبدّل مع 29.'),
       ('بعد current = 2', ['10 13 14 37 29', '10 13 14 29 37', '10 13 29 37 14'], '10 13 14 37 29', '14 في مكانها أصلًا، فما تغيّر شي.'),
       ('بعد current = 3', ['10 13 14 29 37', '10 13 14 37 29', '37 29 14 13 10'], '10 13 14 29 37', 'الأصغر من الباقي 29، تبدّل مع 37. خلصت.')],
      {'t': 'probe', 'body': True,
       'program': 'int x[5] = {29, 10, 14, 37, 13}, i, current, index_min, temp;\nfor (current = 0; current < 4; current++) {\n    index_min = current;\n    for (i = current + 1; i < 5; i++)\n        if (x[i] < x[index_min])\n            index_min = i;\n    temp = x[index_min];\n    x[index_min] = x[current];\n    x[current] = temp;\n    for (i = 0; i < 5; i++) cout << (i ? " " : "") << x[i];\n    cout << "|";\n}'})

SORT_X = """#include <iostream>
using namespace std;
int main() {
    int a[7], temp, index_min;
    for (int i = 0; i < 7; i++) {
        cout << "Enter an integer in the position " << i + 1 << ": ";
        cin >> a[i];
    }
    for (int current = 0; current < 6; current++) {
        index_min = current;
        for (int i = current + 1; i < 7; i++)
            if (a[i] < a[index_min])
                index_min = i;
        temp = a[index_min];
        a[index_min] = a[current];
        a[current] = temp;
    }
    cout << "The ordering array is:";
    for (int i = 0; i < 7; i++)
        cout << " " << a[i];
    return 0;
}"""
write('a5_x', 'a5', 3, 'اكتب برنامج يقرا 7 أرقام في مصفوفة ويرتبها من الأصغر للأكبر.',
      'Write a C++ Program to sort numbers from lowest to highest of 7 entries (entered by user) using an array. (6 marks)',
      ''.join('Enter an integer in the position %d: %d\n' % (i + 1, v) for i, v in enumerate([12, 15, 4, 8, 2, 17, 10])) + 'The ordering array is: 2 4 8 10 12 15 17',
      SORT_X,
      ['تقرا 7 أرقام بلوب من 0 لين 6',
       'لوب خارجي `current` من 0 لين 5: آخر رقم يترتب لحاله',
       'لوب داخلي يدوّر على مكان الأصغر من `current` وطالع',
       'التبديل بثلاث أسطر ومتغير `temp`، وبعد ما يخلص الداخلي',
       'تطبع المصفوفة بعد الترتيب كله'],
      ['ar_swap', 'loop_bound', 'lp_inner', 'lp_index'],
      {'t': 'run', 'stdin': '12 15 4 8 2 17 10',
       'out': ''.join('Enter an integer in the position %d: ' % i for i in range(1, 8)) + 'The ordering array is: 2 4 8 10 12 15 17'},
      marks=[1, 1, 2, 1, 1], src='فاينل 1440–1441 (6 درجات)',
      explain='كل لفة خارجية تحط رقم واحد في مكانه: جيب الأصغر من الباقي وبدّله مع أول الباقي.',
      note='السؤال ما حدد طريقة الترتيب. مفتاح الاختبار استخدم طريقة ثانية (يقارن كل جارين ويبدّلهم)، والحل هنا بطريقة الشرائح.')

# ───────────────────────────── a6: مصفوفة عدّادات ─────────────────────────────
trace('a6_q1', 'a6', 2, 'وش يطبع؟',
      [('2 0 3 1', 'كل قيمة في `a` هي **رقم الصندوق** في `c`. الـ0 جات مرتين، والـ1 ولا مرة، والـ2 ثلاث، والـ3 مرة.', None),
       ('2 0 3 2', 'السطر يزيد العداد 1، ما يحط القيمة. و 3 جات مرة وحدة.', 'ar_count'),
       ('0 0 2 2', 'العد مو ترتيب. `c[0]` تعد كم مرة جات 0.', 'ar_count'),
       ('1 1 1 1', '`c[a[i]]` مو `c[i]`: الرقم اللي داخل `a` هو اللي يختار.', 'lp_index')],
      0, {'t': 'out'}, body=True,
      code='int a[6] = {2, 0, 3, 2, 2, 0};\nint c[4];\nfor (int i = 0; i < 4; i++)\n    c[i] = 0;\nfor (int i = 0; i < 6; i++)\n    c[a[i]]++;\nfor (int i = 0; i < 4; i++)\n    cout << c[i] << " ";')

mcq('a6_q2', 'a6', 1, 'في برنامج عدّ التقديرات، وش يصير لو حذفنا اللوب اللي يحط 0 في `counter`؟',
    [('العدد يطلع غلط، لأن الخانات فيها أرقام عشوائية', '`counter[0]++` تزيد على الموجود. ولو الموجود عشوائي، النتيجة عشوائية.', None),
     ('ما يفرق، المصفوفة تبدأ أصفار لحالها', 'المصفوفة المحلية ما لها قيم بداية.', 'ar_init'),
     ('البرنامج ما يشتغل أصلًا', 'يشتغل، وهذي المشكلة: ما ينبهك.', 'ar_init'),
     ('كل العدّادات تطلع 1', '`++` تزيد 1 على القديم، ما تحط 1.', 'ar_count')],
    0, {'t': 'manual', 'why': 'reading an uninitialised local array is undefined; slide 42 zeroes it first'},
    en='What happens if the counters are not initialized to zero?')

REPORT_X = """#include <iostream>
using namespace std;
int main() {
    int counter[5];
    char letter[5] = {'A', 'B', 'C', 'D', 'F'};
    char grade = 'A';
    for (int i = 0; i < 5; i++)
        counter[i] = 0;
    while (grade != 'X') {
        cout << "Enter next grade, X to exit: ";
        cin >> grade;
        switch (grade) {
            case 'A': counter[0]++; break;
            case 'B': counter[1]++; break;
            case 'C': counter[2]++; break;
            case 'D': counter[3]++; break;
            case 'F': counter[4]++; break;
            case 'X': break;
            default: cout << "Invalid input!" << endl;
        }
    }
    for (int i = 0; i < 5; i++)
        cout << letter[i] << ": " << counter[i] << endl;
    return 0;
}"""
_NG = 'Enter next grade, X to exit: '
write('a6_x', 'a6', 3, 'اكتب برنامج يقرا التقديرات (A, B, C, D, F) لين يكتب X، ثم يطبع تقرير: كم واحد جاب كل تقدير.',
      'Write a complete program that generates a report about the number of students earning each grade (A, B, C, D, F). The instructor enters the grades one by one and enters X to exit. Any other letter is invalid. Use an array of counters. (7 marks)',
      _NG + 'B\n' + _NG + 'A\n' + _NG + 'B\n' + _NG + 'K\nInvalid input!\n' + _NG + 'F\n' + _NG + 'X\nA: 1\nB: 2\nC: 0\nD: 0\nF: 1',
      REPORT_X,
      ['مصفوفة `counter` من 5 خانات، ولوب يصفّرها قبل القراءة',
       "`while` توقف عند `'X'`، والقراءة داخلها",
       '`switch` كل حالة تزيد خانتها، وبعدها `break`',
       "`'X'` ما تنحسب غلط، وأي حرف ثاني يطبع Invalid input!",
       'التقرير بلوب بعد ما يخلص الإدخال، ومعه حرف التقدير'],
      ['ar_count', 'fallthrough', 'lp_sentinel', 'ar_init'],
      {'t': 'run', 'stdin': 'B A B K F X',
       'out': _NG * 4 + 'Invalid input!\n' + _NG * 2 + 'A: 1\nB: 2\nC: 0\nD: 0\nF: 1'},
      marks=[2, 1, 2, 1, 1], src='مبني على المثال 2 في الشرائح (ش41 لين 43)',
      explain='خمس عدّادات في مصفوفة وحدة، وكل تقدير له خانة: A في 0، و B في 1، وهكذا. و `switch` توديك للخانة.')

# ───────────────────────────── bank ─────────────────────────────
_NUMS = [('~Print all elements except the first element.', 'آخر خانة تنطبع لما i = -1، وهي الخانة 0. فالأول ينطبع.', 'lp_index')]
mcq('ab1', 'a2', 3, 'وش تطبع هالأسطر؟',
    _NUMS + [('~Print all elements except the last element.', 'i = 3 تطبع الخانة 4، وتنزل لين i = -1 تطبع الخانة 0. الخانة 5 (آخر وحدة) ما تنطبع.', None),
             ('~Print all elements.', 'أول خانة ينطبع رقمها 3 + 1 = 4، والمصفوفة آخرها 5.', 'lp_index'),
             ('~Print all elements except the last two elements.', 'المطبوع `nums[i+1]`، فالخانة 4 تنطبع.', 'lp_index')],
    1, {'t': 'out', 'opt_out': ['1 30 26 15 4', '30 26 15 4 10', '1 30 26 15 4 10', '26 15 4 10'],
        'run_body': 'int nums[] = {10,4,15,26,30,1};\nfor (int i = 3; i >= -1; i--)\n    cout << nums[i+1] << " ";'},
    code='int nums[] = {10,4,15,26,30,1};\nfor (int i = 3; i >= -1; i--)\n    cout << nums[i+1] << "\\t";',
    src='فاينل 422 س12', en='The above statements will:')

mcq('ab2', 'a2', 3, 'نفس السؤال، بس i تبدأ من 4. وش تطبع؟',
    _NUMS + [('~Print all elements except the last element.', 'هذا لو i تبدأ من 3. هنا أول خانة 4 + 1 = 5، وهي الأخيرة.', 'lp_index'),
             ('~Print all elements.', 'من الخانة 5 لين الخانة 0: كلها، بالعكس.', None),
             ('~Print all elements except the last two elements.', 'المطبوع `nums[i+1]`، فالخانة 5 تنطبع.', 'lp_index')],
    2, {'t': 'out', 'opt_out': ['1 30 26 15 4', '30 26 15 4 10', '1 30 26 15 4 10', '26 15 4 10'],
        'run_body': 'int nums[] = {10,4,15,26,30,1};\nfor (int i = 4; i >= -1; i--)\n    cout << nums[i+1] << " ";'},
    code='int nums[] = {10,4,15,26,30,1};\nfor (int i = 4; i >= -1; i--)\n    cout << nums[i+1] << "\\t";',
    src='فاينل 422 س12 (نموذج 7)', en='The above statements will:')

trace('ab3', 'a2', 3, 'وش يطبع؟ انتبه: `if` الأخيرة لحالها، مو تبع الـelse.',
      [('9#7#4#15#10#25#', 'بعد التعديل باقي `if` ثانية: اللي يقبل القسمة على 5 ينضرب في 2.', 'cond_elseif'),
       ('9#7#4#30#20#50#', 'كل رقم يتعدل ثم ينفحص على 5 بقيمته الجديدة: 12 صارت 15 ثم 30، و 15 صارت 10 ثم 20، و 22 صارت 25 ثم 50.', None),
       ('9#7#4#15#20#25#', 'لو فحصت 5 على القيمة القديمة طلعت كذا. الفحص على الجديدة.', 'lp_order'),
       ('9#7#9#30#20#50#', '9 تقبل القسمة على 3، فتصير 4.', 'mod')],
      1, {'t': 'out'}, body=True,
      code='int A[] = {6, 7, 9, 12, 15, 22};\nfor (int i = 0; i < 6; i++) {\n    if (A[i] % 2 == 0)\n        A[i] += 3;\n    else\n        if (A[i] % 3 == 0)\n            A[i] -= 5;\n    if (A[i] % 5 == 0)\n        A[i] *= 2;\n}\nfor (int i = 0; i < 6; i++)\n    cout << A[i] << "#";',
      src='فاينل 1440–1441 (3 درجات)')

mcq('ab4', 'a1', 1, 'أي جملة **صحيحة** عن المصفوفة؟',
    [('تقدر تحفظ فيها أنواع مختلفة مع بعض', 'هذي جات في الاختبار وجوابها False. الأنواع المختلفة تنجمع في كلاس.', 'ar_type'),
       ('رقم الخانة ممكن يكون `double`', 'هذي بعد جات وجوابها False. الرقم دايم `int`.', 'ar_type'),
       ('ما تنرسل لدالة', 'تنرسل عادي بعنوانها، مثل `modify(5, array)`.', 'array_ref'),
       ('كل خاناتها من نفس النوع', 'هذا معنى المصفوفة: صف خانات من نفس النوع بنفس الاسم.', None)],
    3, {'t': 'manual', 'why': 'slides 4 and 9; exam statements Q3 and Q5'},
    src='فاينل 1440–1441 (كان صح وخطأ)', en='Which statement about arrays is true?')

mcq('ab5', 'a2', 2, 'المصفوفة `int a[5];` وهذا اللوب يطبعها. وش المشكلة؟',
    [('ما يطبع أول خانة، ويطلع برا المصفوفة', 'i تاخذ 1 لين 5. الخانة 0 تفوته، والخانة 5 مو موجودة.', None),
     ('ما فيه مشكلة', 'الخانات من 0 لين 4، مو من 1 لين 5.', 'ar_size'),
     ('ما يطبع آخر خانة بس', 'الأخيرة رقمها 4، وهي داخلة.', 'ar_size'),
     ('يطبع الخانة 0 مرتين', 'i ما تصير 0 أبدًا.', 'lp_step')],
    0, {'t': 'out', 'run_body': 'for (int i = 1; i <= 5; i++) cout << i << " ";', 'opt_out': ['1 2 3 4 5', '0 1 2 3 4', '0 1 2 3', '0 0 1 2 3 4']},
    code='for (int i = 1; i <= 5; i++)\n    cout << a[i] << " ";', en='What is wrong with this loop?')

trace('ab6', 'a2', 3, 'وش يطبع؟',
      [('2', 'يقارن كل خانة مع اللي بعدها بس. المتساويين: 3 مع 3، و 5 مع 5.', None),
       ('4', 'j تبدأ من i + 1، فكل زوج ينعد مرة وحدة.', 'lp_inner'),
       ('9', 'لو j تبدأ من 0 كان كل رقم يتساوى مع نفسه بعد.', 'lp_inner'),
       ('1', 'فيه زوجين: 3 مع 3، و 5 مع 5.', 'calc')],
      0, {'t': 'out'}, body=True,
      code='int a[5] = {3, 5, 3, 8, 5};\nint n = 0;\nfor (int i = 0; i < 5; i++)\n    for (int j = i + 1; j < 5; j++)\n        if (a[i] == a[j])\n            n++;\ncout << n;')

fill('ab7', 'a3', 2, 'أكمل الشرط: البحث يوقف أول ما يلقى الرقم، أو لما تخلص المصفوفة.',
     'int a[6], target, i = 0;\nbool found = false;\n// a and target are read here\nwhile (____________________) {\n    if (a[i] == target)\n        found = true;\n    else\n        i++;\n}',
     'i < 6 && !found', ['!found && i < 6', 'i < 6 && found == false'],
     ['شرطين مع بعض: باقي خانات **و** ما لقيناه للحين', '`i < 6` مو `<= 6`', '`!found` يعني ما لقاه. لو كتبت `found` ما يدخل اللوب أصلًا'],
     ['ar_search', 'loop_bound', 'lp_inf'],
     {'t': 'fill', 'body': True,
      'template': 'int a[6], target, i = 0;\nbool found = false;\nfor (int k = 0; k < 6; k++) cin >> a[k];\ncin >> target;\nwhile (@@) {\n    if (a[i] == target)\n        found = true;\n    else\n        i++;\n}\ncout << i << " " << found;',
      'cases': [('4 7 9 7 2 1 7', '1 1'), ('4 7 9 7 2 1 8', '6 0'), ('4 7 9 7 2 1 1', '5 1')]},
     task_en='Complete the condition of this linear search (slide 24).')

SALARY_X = """#include <iostream>
using namespace std;
int main() {
    double salary[25];
    int raised = 0;
    for (int i = 0; i < 25; i++) {
        cout << "Enter the salary of employee " << i + 1 << ": ";
        cin >> salary[i];
    }
    for (int i = 0; i < 25; i++)
        if (salary[i] < 1500) {
            salary[i] = salary[i] + salary[i] * 0.05;
            raised++;
        }
    cout << "Number of employees whose salaries were raised: " << raised;
    return 0;
}"""
write('ab8', 'a2', 3, 'رواتب 25 موظف في مصفوفة. زِد 5% على كل راتب أقل من 1500، واطبع كم موظف زاد راتبه.',
      'An array stores salary of 25 employees of a company. Write lines of code to create such an array. It then adds 5% to the salary of each employee if its salary is less than 1500 and prints out the number of employees whose salaries is raised. (5 marks)',
      None, SALARY_X,
      ['مصفوفة 25 خانة من نوع فيه كسور: `double` أو `float`',
       'لوب يقرا الرواتب من 0 لين 24',
       'الشرط `< 1500`',
       'الزيادة تنحفظ في نفس الخانة: `salary[i] = ...`',
       'عداد يبدأ من 0، يزيد داخل الشرط، وينطبع بعد اللوب'],
      ['loop_bound', 'lp_acc', 'ar_update'],
      {'t': 'run', 'stdin': ' '.join(str(1000 + 50 * i) for i in range(25)),
       'out': ''.join('Enter the salary of employee %d: ' % i for i in range(1, 26)) + 'Number of employees whose salaries were raised: 10'},
      marks=[1, 1, 1, 1, 1], src='فاينل 2018 س3 (5 درجات)',
      explain='لوبين: الأول يقرا الرواتب، والثاني يفحصها. 5% من الراتب هي `salary[i] * 0.05`، وتنجمع على نفس الخانة. و «كم موظف» يعني عداد.',
      note='مفتاح 2018 كتب الشرط `<= 1500`، والسؤال يقول less than. الصح `<`.')

bank('abank', ['ab1', 'ab4', 'ab3', 'ab5', 'ab2', 'ab6', 'ab7', 'ab8'])

# ───────────────────────────── the mock exam's share ─────────────────────────────
trace('m38', 'a2', 2, 'وش يطبع؟',
      [('3 8 6 4 5', 'الزوجي انقسم على 2، والفردي زاد 3. كل خانة تنفحص مرة وحدة.', None),
       ('3 4 6 4 5', '5 صارت 8 وخلص دورها. ما ترجع تنقسم على 2.', 'ar_update'),
       ('3 5 6 4 5', 'الفردي يروح للـelse ويزيد 3، فالـ5 تصير 8.', 'calc'),
       ('9 8 15 11 13', 'الزيادة للفردي بس. الزوجي ينقسم على 2.', 'mod')],
      0, {'t': 'out'}, body=True,
      code='int a[5] = {6, 5, 12, 8, 10};\nfor (int i = 0; i < 5; i++)\n    if (a[i] % 2 == 0)\n        a[i] = a[i] / 2;\n    else\n        a[i] = a[i] + 3;\nfor (int i = 0; i < 5; i++)\n    cout << a[i] << " ";')

trace('m39', 'a4', 3, 'وش يطبع؟',
      [('4 1', 'k تحفظ **مكان** الأصغر: من 0 إلى 1 (فيها 3)، ثم إلى 4 (فيها 1).', None),
       ('1 4', '`k` المكان، و `x[k]` القيمة. والمكان ينطبع أول.', 'lp_index'),
       ('1 3', 'بعد الخانة 1 فيه أصغر منها: 1 في الخانة 4.', 'ar_minmax'),
       ('2 9', 'الشرط `<`، فيدوّر على الأصغر، مو الأكبر.', 'ar_minmax')],
      0, {'t': 'out'}, body=True,
      code='int x[6] = {7, 3, 9, 3, 1, 8};\nint k = 0;\nfor (int i = 1; i < 6; i++)\n    if (x[i] < x[k])\n        k = i;\ncout << k << " " << x[k];')
