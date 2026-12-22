# -*- coding: utf-8 -*-
"""The classes and objects (OOP) ideas. Block kinds are listed in ideas_core.py."""

COURSE = 'class Course {\nprivate:\n  string courseName;\n  int hours;\npublic:\n'

IDEAS_OOP = [
# ───────────────────────────── O1 ─────────────────────────────
{
 'id': 'o1', 'ch': 'oop', 'min': 14,
 'title': 'وش الفرق بين class و object؟',
 'short': 'الـclass **تصميم**، والـobject شي حقيقي مسوّى من هالتصميم. مثل تصميم بطاقة الطالب، وبطاقتك أنت.',
 'blocks': [
  ('step', 'تصميم واحد، وبطاقات كثيرة'),
  ('fig', 'cards', {'cls': ['Course', [['courseName', 'string'], ['hours', 'int']]],
                    'objs': [['course1', [['courseName', '"CSC 115"'], ['hours', '3']]], ['course2', [['courseName', '"CSC 111"'], ['hours', '4']]]]}),
  ('p', 'الكلاس تكتبه مرة وحدة، وما ينحجز له مكان في الذاكرة. والـobject تسوي منه قد ما تبي، وكل واحد له صناديقه (ويسمونه instance).'),

  ('step', 'الكلاس فيه شيين: بيانات ودوال'),
  ('p', 'البيانات اسمها **attributes**، والدوال هي الأشياء اللي يقدر يسويها. وفي الشرائح يرسمونه كذا، واسم الرسمة UML:'),
  ('uml', 'Rectangle', ['- width: float', '- length: float'], ['+ calculateArea(): float', '+ calculatePerimeter(): float', '+ print(): void']),
  ('p', '`-` يعني private، و `+` يعني public. نشرحهم في الفكرة الجاية.'),
  ('p', 'تطلع الرسمة من نص السؤال: الأسماء (الطول والعرض) تصير attributes، والأفعال (احسب، اطبع) تصير دوال.'),
  ('foot', 'وتاخذ اللي يحتاجه برنامجك بس، وهذا اسمه **abstraction**. الشخص في برنامج بنك: الاسم والعمر والهوية والراتب، ومعها إيداع وسحب (ش65).'),
  ('q', 'o1_q1'),
  ('q', 'o1_uml'),

  ('step', 'كيف تكتبه'),
  ('anno', 'class Course {\npublic:\n  string courseName;\n  int hours;\n};', {1: 'الكلمة class، بعدها الاسم', 2: 'اللي تحتها ينشاف من برا', 3: 'النوع، ثم الاسم', 5: 'لا تنسى `;` هنا'}, None, None),
  ('p', 'القيم ما تحطها هنا. تجي بعدين مع كل object.'),
  ('foot', 'الكومبايلرات الجديدة تقبل `int hours = 3;` داخل الكلاس، بس الشرائح تقول لا، فامش عليها في الاختبار.'),
  ('q', 'o1_q2'),

  ('step', 'سوّ object، ووصل له بالنقطة'),
  ('anno', 'Course course1;\ncourse1.hours = 3;', {1: 'مثل تعريف أي متغير: النوع ثم الاسم', 2: 'صندوق hours اللي **داخل** course1'}, None, None),
  ('vs', [
     (True, 'course1.hours = 3;', 'object، نقطة، عضو'),
     (False, 'Course.hours = 3;', 'Course اسم الكلاس، مو object'),
     (False, 'hours.course1 = 3;', 'مقلوبة'),
  ], 'class Course { public: int hours; };\nint main() { Course course1; @@ }'),
  ('q', 'o1_q3'),

  ('step', 'شوف objectين مع بعض'),
  ('p', 'hours اللي في course1 غير hours اللي في course2. كل object له صندوقه:'),
  ('lab', 'rooms', 'oop_course'),
 ],
 'quick': [],
},
# ───────────────────────────── O2 ─────────────────────────────
{
 'id': 'o2', 'ch': 'oop', 'min': 14,
 'title': 'ليش main ما تقدر تلمس `name`؟',
 'short': 'لأنها **private**: ما يوصل لها إلا دوال الكلاس نفسه، و main برا الكلاس.',
 'blocks': [
  ('step', 'الكلاس بيت: جزء مقفول وجزء مفتوح'),
  ('fig', 'wall', {'name': 'Person', 'priv': ['name', 'dateOfBirth', 'gender'], 'pub': ['email', 'calculateAge()'],
                   'io': [['p1.email', 1, 'تدخل'], ['p1.name', 0, 'ممنوع']]}),
  ('p', 'داخل البيت، دوال الكلاس توصل لكل شي. ومن برا، main ما توصل إلا للـpublic.'),
  ('p', 'ليش نقفلها؟ عشان ما أحد يخرب البيانات، مثل واحد يكتب `balance = -500`. هذا اسمه **information hiding**. والعادة: البيانات private، والدوال public.'),

  ('step', 'تمرين الشرائح: وش يصح من main؟'),
  ('p', 'القراءة بعد ممنوعة، مو بس التغيير.'),
  ('q', 'o2_person'),

  ('step', 'ما كتبت ولا كلمة؟ يصير private'),
  ('anno', 'class Rectangle {\n    int width, height;\npublic:\n    int area();\n};', {2: 'ما قبلها كلمة، فهي private', 3: 'من هنا ورايح public'}, None, None),
  ('xnote', 'جت في فاينل 411 و 412، والشرائح ما قالتها صراحة.'),
  ('q', 'o2_q2'),

  ('step', 'تأكد إنك فهمتها'),
  ('q', 'o2_q3'),
  ('q', 'o2_q1'),
 ],
 'quick': [],
},
# ───────────────────────────── O3 ─────────────────────────────
{
 'id': 'o3', 'ch': 'oop', 'min': 30,
 'title': 'كيف أكتب دوال الكلاس؟',
 'short': 'الـprototype داخل الكلاس، والتعريف برا وقبل اسمه `Course::`. وتناديها على object بالنقطة.',
 'blocks': [
  ('step', 'قبل اسم الدالة، اكتب هي حقت مين'),
  ('anatomy', [('void', 'نوع اللي يرجع'), ('Course::', 'حقت كلاس Course'), ('display', 'اسم الدالة'), ('()', 'الباراميترات')], 'الجسم'),
  ('anno', 'class Course {\npublic:\n  string courseName;\n  int hours;\n  void display();\n};\nvoid Course::display() {\n  cout << courseName << " has " << hours << " hours." << endl;\n}',
   {5: 'داخل: الـprototype بس', 7: 'برا: التعريف، ومعه `Course::`', 8: 'توصل للـattributes على طول'}, None, None),
  ('p', 'لو نسيت `Course::`، يحسبها الكومبايلر دالة عادية ما تعرف `hours`، ويطلع error.'),
  ('q', 'o3_q1'),
  ('q', 'o3_q3'),

  ('step', 'نفس الدالة، وكل مرة على object'),
  ('p', '`course1.display()` تشتغل على صناديق course1، و `course2.display()` على صناديق course2:'),
  ('lab', 'rooms', 'oop_display'),
  ('rule', '`hours` لحالها داخل الدالة = `hours` حق الـobject اللي **قبل النقطة** في النداء.'),

  ('step', 'النداء دايم على object'),
  ('vs', [
     (True, 'course1.display();', 'على object معيّن'),
     (False, 'display();', 'على مين؟'),
     (False, 'Course.display();', 'Course كلاس، مو object'),
  ], 'class Course { public: void display(); };\nint main() { Course course1; @@ }'),
  ('foot', 'والشرائح تسمي النداء على object **message passing**: كأنك ترسل له رسالة يسوي شي (ش31 و 32).'),
  ('q', 'o3_q2'),

  ('step', 'تقدر تكتبها كاملة داخل الكلاس'),
  ('anno', 'class Rectangle {\n  int width, height;\npublic:\n  int area() {\n    return width * height;\n  }\n};', {4: 'ما تحتاج `::` لأنك داخل الكلاس'}, None, None),
  ('xnote', 'هالشكل جاء في فاينل 411 و 412.'),

  ('step', 'دالة تنادي أختها'),
  ('p', 'داخل الكلاس ما تحتاج نقطة. تكتب اسمها بس، وتشتغل على نفس الـobject:'),
  ('anno', 'void Clock::incrementMinutes() {\n  min++;\n  if (min > 59) {\n    min = 0;\n    incrementHours();\n  }\n}',
   {3: 'بعد 59 ما فيه 60', 4: 'ترجع صفر', 5: 'وتنادي أختها، فالساعة تزيد'}, 'مثال Clock (ش82)', None),
  ('p', 'وكذا `incrementSeconds` تنادي `incrementMinutes`. فالساعة 23:59:59 تصير 00:00:00 بنداء واحد.'),

  ('step', 'مثال محلول: من السؤال للكود'),
  ('p', 'الأسماء في السؤال تصير attributes، والأفعال تصير دوال. اضغط «التالي»:'),
  ('lab', 'solve', 'sv_course'),

  ('step', 'اكتب كلاس بأسلوب الفاينل'),
  ('p', 'نفس قالب سؤال فاينل 411: جدولين و sample run. اكتبه كامل في ورقتك.'),
  ('foot', 'انتبه: شريحة 22 كاتبة المحيط `2 * length * width`، وهذا غلط. الصح `2 * (length + width)`.'),
  ('q', 'o3_x'),
 ],
 'quick': [],
},
# ───────────────────────────── O4 ─────────────────────────────
{
 'id': 'o4', 'ch': 'oop', 'min': 20,
 'title': 'كيف أوصل للـprivate من برا؟',
 'short': 'بدالتين تحت public: الـ**getter** يعطيك القيمة، والـ**setter** يغيّرها.',
 'blocks': [
  ('step', 'باب للقراءة وباب للتغيير'),
  ('fig', 'wall', {'name': 'Course', 'priv': ['hours'], 'pub': ['setHours(int h)', 'getHours()'],
                   'io': [['course1.setHours(3)', 1, 'تدخل القيمة'], ['course1.getHours()', 1, 'تطلع القيمة'], ['course1.hours', 0, 'ممنوع']]}),
  ('anno', 'int Course::getHours() {\n  return hours;\n}\nvoid Course::setHours(int h) {\n  hours = h;\n}',
   {1: 'الـgetter: نوعه نوع الـattribute، وبدون باراميتر', 2: 'يرجّع القيمة وما يغيّر شي', 4: 'الـsetter: نوعه void، وياخذ القيمة الجديدة', 5: 'يحطها في الصندوق'}, None, None),

  ('step', 'شوفهم يشتغلون'),
  ('lab', 'rooms', 'oop_getset'),
  ('vs', [
     (True, 'cout << course1.getHours();', 'بالأقواس، لأنها دالة'),
     (False, 'cout << course1.getHours;', 'ناقصة `()`'),
     (False, 'cout << course1.setHours(3);', 'void، ما ترجّع شي ينطبع'),
  ], '#include <iostream>\nusing namespace std;\nclass Course { int hours; public: int getHours(); void setHours(int h); };\nint main() { Course course1; @@ }'),

  ('step', 'الـsetter يقدر يحرس البيانات'),
  ('p', 'يفحص القيمة قبل لا يحطها. مثل `setTime` في الشرائح: لو الساعة مو بين 0 و 23، يحط 0.'),
  ('anno', 'if (h >= 0 && h < 24)\n  hour = h;\nelse\n  hour = 0;', {1: 'القيمة معقولة؟', 2: 'حطها', 4: 'وإلا صفر'}, None, None),
  ('p', 'وفيه نوع ثالث يجي معهم: دالة طباعة (`display` أو `print`) تطبع كل الـattributes مرة وحدة.'),
  ('q', 'o4_q3'),

  ('step', 'اطبع الوقت بصفر قدامه'),
  ('p', 'المطلوب `03:15` مو `3:15`. فقبل أي رقم أقل من 10 نطبع صفر:'),
  ('anno', 'int hour = 3, min = 15;\nif (hour < 10)\n    cout << "0";\ncout << hour << ":";\nif (min < 10)\n    cout << "0";\ncout << min;',
   {2: '3 أقل من 10', 3: 'فنطبع صفر قبله', 5: '15 مو أقل من 10، فما فيه صفر'}, None, '03:15'),
  ('foot', 'كذا `printTime` في الشرائح (ش81).'),

  ('step', 'كمّل الكود بأسلوب 2018'),
  ('p', 'الكلاس و main جاهزين، وأنت تكتب الأجسام الناقصة.'),
  ('q', 'o4_x'),
 ],
 'quick': [],
},
# ───────────────────────────── O5 ─────────────────────────────
{
 'id': 'o5', 'ch': 'oop', 'min': 36,
 'title': 'ليش طلعت أرقام غريبة؟ (الـconstructor)',
 'short': 'الـobject الجديد صناديقه فيها أي شي. الـ**constructor** دالة تشتغل لحالها أول ما ينخلق، وتعطيه قيم البداية.',
 'blocks': [
  ('step', 'object بدون قيم'),
  ('fig', 'film', [
     {'c': 'Course course1;', 'b': [{'n': 'course1', 't': 'Course', 'f': [['courseName', '""'], ['hours', '296247762', 1]]}], 'n': 'hours فيه رقم عشوائي كان في الذاكرة'},
     {'c': 'course1.display();', 'o': ' has 296247762 hours.', 'n': 'فانطبع كذا (ش53)'},
  ]),
  ('p', 'C++ ما يعطي المتغيرات قيمة بداية. الـstring بس يبدأ فاضي.'),

  ('step', 'الـconstructor: أربع قواعد'),
  ('ol', ['اسمه نفس اسم الكلاس بالضبط: `Course()`.', 'ما له نوع رجوع، ولا حتى void.', 'يشتغل **لحاله** مع كل object ينخلق. `Course course1, course2;` تشغّله مرتين.', 'ممكن يكون أكثر من واحد، إذا اختلفت الباراميترات.']),
  ('q', 'o5_q1'),

  ('step', 'نوعين: بدون قيم، وبقيم'),
  ('anno', COURSE + '  Course();\n  Course(string n, int h);\n};\nCourse::Course() {\n  courseName = "***";\n  hours = 0;\n}\nCourse::Course(string n, int h) {\n  courseName = n;\n  hours = h;\n}',
   {6: 'بدون باراميترات: default constructor', 7: 'بباراميترات', 9: 'يحط قيم من عنده', 13: 'يحط القيم اللي أرسلتها'}, None, None),
  ('fig', 'film', [
     {'c': 'Course course1;', 'b': [{'n': 'course1', 't': 'Course', 'f': [['courseName', '"***"', 1], ['hours', '0', 1]]}], 'n': 'اشتغل الأول'},
     {'c': 'Course course2("CSC115", 3);', 'b': [{'n': 'course2', 't': 'Course', 'f': [['courseName', '"CSC115"', 1], ['hours', '3', 1]]}], 'n': 'اشتغل الثاني'},
  ]),

  ('step', 'شوفهم خطوة خطوة'),
  ('lab', 'rooms', 'oop_ctor'),

  ('step', 'جرّب على سؤالين من الفاينلات'),
  ('q', 'o5_q2'),
  ('q', 'o5_q3'),
  ('foot', 'وصلت نصف الدرس. تبي توقف؟ عادي، الصفحة تحفظ مكانك.'),

  ('step', 'سؤال 422 بنسختين'),
  ('p', 'هنا constructor ومعه private و getter. نفس الكود، وكلمة وحدة تغيّر الجواب:'),
  ('q', 'o4_q1'),
  ('q', 'o4_q2'),

  ('step', 'أكثر من واحد: أي واحد يشتغل؟'),
  ('p', 'اللي باراميتراته تطابق قيمك في العدد والأنواع والترتيب:'),
  ('table', ['تكتب', 'القيم', 'يشتغل'], [
     ["`Test t(5, 'B');`", 'رقم ثم حرف', '`Test(int x, char y)`'],
     ["`Test t('B', 5);`", 'حرف ثم رقم', '`Test(char x, int y)`'],
     ['`Test t;`', 'ولا شي', '`Test()`'],
  ]),
  ('q', 'o5_q4'),

  ('step', 'حالات تلخبط'),
  ('vs', [
     (True, 'Course c;', 'الـdefault constructor بدون أقواس'),
     ('w', 'Course c();', 'يحسبها إعلان دالة، فما ينخلق object'),
     (False, 'void Course();', 'الـconstructor ما له نوع رجوع'),
  ], ['class Course { public: Course(); };\nint main() { @@ }', 'class Course { public: Course(); };\nint main() { @@ }', 'class Course { public: @@ };']),
  ('p', 'ولو ما كتبت ولا constructor، الكومبايلر يسوي واحد فاضي، والأرقام تبقى عشوائية. بس لو كتبت واحد **بباراميترات** لحاله، `Course c;` تطلع error.'),
  ('xnote', 'هذي التفاصيل زيادة عن الشرائح، وتفيدك في الكتابة.'),

  ('step', 'الـconstructor يقدر ينادي دالة'),
  ('anno', 'Clock::Clock() {\n  setTime(0, 0, 0);\n}\nClock::Clock(int h, int m, int s) {\n  setTime(h, m, s);\n}', {2: 'بدل ما يعيد كتابة نفس الفحص', 5: 'وكذا الوقت الغلط يتصلّح من البداية'}, 'من مثال Clock (ش86 و 87)', None),

  ('step', 'اكتب كلاس بالـconstructorين'),
  ('p', 'هالشكل من الأسئلة يتكرر. اكتبه كامل في ورقتك.'),
  ('q', 'ob3'),
 ],
 'quick': [],
},
# ───────────────────────────── O6 ─────────────────────────────
{
 'id': 'o6', 'ch': 'oop', 'min': 17,
 'title': 'لو كتبت `c2 = c1` وش يصير؟',
 'short': 'تنسخ كل صناديق c1 في c2، وبعدها كل واحد لحاله. لو غيّرت واحد، الثاني ما يدري.',
 'blocks': [
  ('step', 'نسخ، مو ربط'),
  ('fig', 'film', [
     {'c': 'myClock = yourClock;', 'b': [{'n': 'myClock', 't': 'Clock', 'f': [['hour', '7', 1], ['min', '26', 1], ['sec', '36', 1]]}, {'n': 'yourClock', 't': 'Clock', 'f': [['hour', '7'], ['min', '26'], ['sec', '36']]}], 'n': 'انتسخت كل القيم'},
     {'c': 'yourClock.incrementHours();', 'b': [{'n': 'myClock', 't': 'Clock', 'f': [['hour', '7'], ['min', '26'], ['sec', '36']]}, {'n': 'yourClock', 't': 'Clock', 'f': [['hour', '8', 1], ['min', '26'], ['sec', '36']]}], 'n': 'تغيّر yourClock بس'},
  ]),

  ('step', 'شوفها خطوة خطوة'),
  ('lab', 'rooms', 'oop_copy'),

  ('step', 'جرّب على سؤالين'),
  ('q', 'o6_q2'),
  ('q', 'o6_q1'),

  ('step', 'ترسل object لدالة؟ ينسخ بعد'),
  ('p', '`c1.makeCopy(c2)` تخلي c1 نسخة من c2:'),
  ('anno', 'void Clock::makeCopy(Clock c) {\n  hour = c.hour;\n  min = c.min;\n  sec = c.sec;\n}', {1: 'c نسخة من الـobject اللي أرسلته', 2: '`hour` لحالها حق اللي قبل النقطة، و `c.hour` حق المرسل'}, None, None),
  ('p', 'تقدر تقرا `c.hour` مع إنها private، لأنك داخل نفس الكلاس.'),
  ('trap', 'في `c2.makeCopy(c1)` اللي يتغيّر هو **c2**.'),
  ('q', 'o6_q3'),

  ('step', 'الدالة تقدر ترجّع object'),
  ('anno', 'Clock Clock::getCopy() {\n  Clock c(hour, min, sec);\n  return c;\n}', {1: 'Clock الأولى نوع اللي يرجع', 2: 'object جديد بنفس الوقت', 3: 'ويرجع كامل'}, None, None),
  ('p', 'و `c1 = c2.getCopy();` تنسخ اللي رجع في c1.'),
  ('q', 'o6_q4'),
 ],
 'quick': [],
},
# ───────────────────────────── O7 ─────────────────────────────
{
 'id': 'o7', 'ch': 'oop', 'min': 13,
 'title': 'كيف أسوي مصفوفة objects؟',
 'short': 'مثل أي مصفوفة، بس كل خانة فيها object كامل: `Employee empArray[100];`',
 'blocks': [
  ('step', 'اختر الـobject بالرقم، وبعده النقطة'),
  ('anatomy', [('empArray', 'المصفوفة'), ('[1]', 'أي موظف'), ('.printInfo()', 'وش يسوي')], None),
  ('vs', [
     (True, 'empArray[1].printInfo();', 'اخترت موظف، وناديت دالته'),
     (False, 'empArray.printInfo();', 'أي موظف؟'),
  ], 'class Employee { public: void printInfo(); };\nint main() { Employee empArray[3]; @@ }'),
  ('q', 'o7_q2'),

  ('step', 'شوف مصفوفة كاملة'),
  ('p', 'كل خانة اشتغل لها الـconstructor لحالها، وبعدها عبّينا الخانة 1 بس:'),
  ('lab', 'rooms', 'oop_array'),

  ('step', 'لازم default constructor'),
  ('p', '`Employee empArray[3];` تسوي 3 objects مرة وحدة، وكل واحد يشتغل له `Employee()` لحاله. لو الكلاس ما عنده إلا constructor بباراميترات، يطلع error.'),
  ('q', 'o7_q3'),

  ('step', 'لما كل object عنده مصفوفة'),
  ('p', 'لو الـattribute نفسه مصفوفة، تحتاج رقمين:'),
  ('anatomy', [('school', 'المصفوفة'), ('[i]', 'أي طالب'), ('.grades', 'درجاته'), ('[j]', 'أي درجة')], None),
  ('p', 'جرّبها على سؤال فاينل 422:'),
  ('q', 'o7_q1'),
 ],
 'quick': [],
},
# ───────────────────────────── O8 ─────────────────────────────
{
 'id': 'o8', 'ch': 'oop', 'min': 55,
 'title': 'كيف أكتب كلاس كامل في الاختبار؟',
 'short': 'امش على نفس الأربع خطوات كل مرة. السؤال عليه من 6 لين 12 درجة.',
 'blocks': [
  ('step', 'أربع خطوات بالترتيب'),
  ('ol', [
     '**الكلاس:** البيانات تحت `private:`، والـprototypes تحت `public:`، وتقفل بـ `};`.',
     '**الـconstructors:** واحد بدون باراميترات يحط قيم بداية، وواحد ياخذ القيم.',
     '**تعريف الدوال:** كل وحدة برا الكلاس، وقبل اسمها `ClassName::`.',
     '**main:** سوّ objects، ونادِ الدوال بنفس ترتيب الـsample run.',
  ]),

  ('step', 'تمرين الشرائح: كلاس Account'),
  ('p', 'اكتبه كامل في ورقتك بالأربع خطوات قبل تشوف الحل.'),
  ('q', 'o8_w1'),

  ('step', 'شوف الحل يشتغل'),
  ('lab', 'rooms', 'oop_account'),
  ('p', '`withdraw` ما تسحب إلا إذا الرصيد يكفي. النتيجة: 4600 - 200 = **4400**، و 6200 + 550 = **6750**.'),
  ('foot', 'وصلت نصف الدرس. تبي توقف؟ عادي، الصفحة تحفظ مكانك.'),

  ('step', 'شيّك قبل تسلّم، وجرّب على فاينل 411'),
  ('ol', [
     '`;` بعد قوس الكلاس.',
     '`ClassName::` قبل كل دالة برا.',
     'الـconstructor اسمه اسم الكلاس، وبدون نوع رجوع.',
     'الـgetter فيه `return`، والـsetter نوعه `void`.',
     '`Account a;` بدون أقواس، أو `Account b(111, 6200);`.',
     'كلام cout مثل الـsample run بالضبط.',
  ]),
  ('q', 'o8_q1'),

  ('step', 'فخ 2018: نفس الاسم مرتين'),
  ('p', 'هذا حل المفتاح نفسه، وفيه غلطة. جاوب قبل تقرا الشرح:'),
  ('q', 'o8_q2'),
  ('p', 'الباراميتر اسمه `Partid`، والـattribute بعد `Partid`. والاسم يروح **للأقرب**، وهو الباراميتر. فالسطر ينسخ الباراميتر في نفسه، والـattribute ما ياخذ شي.'),
  ('rule', 'سمّ الباراميترات بأسماء غير الـattributes: `int id[]` بدل `int Partid[]`.'),
  ('xnote', 'حل فاينل 411 كاتب `student obj[n];` و n من المستخدم، وهذا مو C++ قياسي. الأضمن حجم ثابت، مثل 50، وتمشي باللوب لين n.'),
 ],
 'quick': [],
},
]
