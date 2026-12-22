# -*- coding: utf-8 -*-
"""Misconception names, glossary, traps and reference for the classes chapter.
The explanation is in ideas_oop.py."""

TAGS_OOP = {
    'oop_classobj':  ('يخلط بين الكلاس والـobject', 'o1'),
    'oop_uml':       ('يغلط في قراءة الـUML', 'o1'),
    'oop_semicolon': ('ينسى ; بعد قوس الكلاس', 'o1'),
    'oop_dot':       ('يغلط في مكان النقطة', 'o1'),
    'oop_private':   ('يحسب main تقدر تلمس الـprivate', 'o2'),
    'oop_default_private': ('ينسى إن الكلاس private تلقائيًا', 'o2'),
    'oop_scope':     ('ينسى اسم_الكلاس:: في تعريف الدالة', 'o3'),
    'oop_which_obj': ('ينسى إن الدالة تشتغل على الـobject اللي قبل النقطة', 'o3'),
    'oop_getset':    ('يغلط في getter أو setter', 'o4'),
    'oop_ctor_rule': ('يغلط في قواعد الـconstructor', 'o5'),
    'oop_ctor_auto': ('ينسى إن الـconstructor يشتغل لحاله', 'o5'),
    'oop_ctor_pick': ('يختار constructor غلط', 'o5'),
    'oop_copy':      ('يحسب النسخ يربط الـobjects ببعض', 'o6'),
    'oop_array':     ('يغلط في مصفوفة الـobjects', 'o7'),
    'oop_shadow':    ('الباراميتر بنفس اسم الـattribute', 'o8'),
    'oop_write':     ('ينسى جزء من الكلاس في الكتابة', 'o8'),
}

GLOSSARY_OOP = [
    ('الكلاسات', None),
    ('class', 'كلاس: تصميم تسوي منه objects. فيه attributes ودوال'),
    ('object', 'شي حقيقي مسوّى من الكلاس، له صناديقه وقيمه (ويسمونه instance)'),
    ('attribute', 'متغير داخل الكلاس، وكل object له صندوقه منه (ويسمونه data member)'),
    ('member function', 'دالة داخل الكلاس، تشتغل على الـobject اللي قبل النقطة (ويسمونها method)'),
    ('UML', 'رسمة الكلاس: الاسم ثم الـattributes ثم الدوال. - يعني private و + يعني public'),
    ('access modifier', 'كلمة تحدد مين يوصل للعضو: public أو private'),
    ('public', 'عضو ينشاف من أي مكان، حتى main'),
    ('private', 'عضو ما يلمسه إلا دوال الكلاس نفسه'),
    ('information hiding', 'إخفاء البيانات: الـattributes تكون private والتعامل معها بدوال public'),
    ('abstraction', 'تاخذ من الشي اللي يحتاجه برنامجك بس'),
    ('message passing', 'تنادي دالة على object، كأنك ترسل له رسالة'),
    ('::', 'scope resolution operator: يربط الدالة بكلاسها في التعريف اللي برا الكلاس'),
    ('getter', 'دالة public ترجّع قيمة attribute (وتسمى accessor)'),
    ('setter', 'دالة public تغيّر قيمة attribute (وتسمى mutator)'),
    ('constructor', 'دالة اسمها اسم الكلاس، بدون نوع رجوع، تشتغل لحالها لما ينخلق الـobject'),
    ('default constructor', 'constructor بدون باراميترات'),
]

TRAPS_OOP = [
 ('o1', 'لازم `;` بعد قوس الكلاس.', '`class A {public: int x;};`'),
 ('o1', 'النقطة بين الـobject والعضو.', '`course1.hours` مو `Course.hours`'),
 ('o2', 'main ما تلمس الـprivate، والكلاس بدون كلمة يكون private.', '`p1.name = "Norah";` غلط'),
 ('o3', 'التعريف برا الكلاس يحتاج `ClassName::`.', '`void Course::display() { ... }`'),
 ('o3', 'داخل دالة الكلاس، الـattribute يقصد الـobject اللي قبل النقطة.', '`rect1.area()` تحسب بقيم rect1'),
 ('o5', 'الـconstructor: نفس اسم الكلاس، بدون نوع رجوع، ويشتغل لحاله مع كل object.', '`Rectangle rect, rect1;` تشغّله مرتين'),
 ('o5', 'أي constructor يشتغل؟ اللي يطابق عدد القيم وأنواعها وترتيبها.', "`Test t2('A', 6);` تشغّل `Test(char x, int y)`"),
 ('o6', '`c2 = c1` تنسخ القيم، وبعدها كل واحد مستقل.', '`c2.setColor("Blue")` ما يغيّر c1'),
 ('o7', 'مصفوفة الـobjects تحتاج default constructor، والرقم قبل النقطة.', '`empArray[49].readInfo();`'),
 ('o8', 'الباراميتر بنفس اسم الـattribute يغطيه.', '`Partid[i] = Partid[i];` ما تسوي شي'),
]

# reference card group: (form, what, example, idea)
REFERENCE_OOP = ('الكلاسات', [
   ('`class X { ... };`', 'تعريف كلاس، وفي آخره `;`', '`class Course { ... };`', 'o1'),
   ('`X obj;`', 'object بالـdefault constructor', '`Course course1;`', 'o5'),
   ('`X obj(v1, v2);`', 'object بالـconstructor اللي ياخذ قيم', '`Course course2("CSC115", 3);`', 'o5'),
   ('`obj.attr`', 'صندوق داخل object (لو public)', '`course1.hours = 3;`', 'o1'),
   ('`obj.f()`', 'تنادي دالة على object', '`course1.display();`', 'o3'),
   ('`type X::f(...) { }`', 'تعريف دالة الكلاس برا الكلاس', '`void Course::display() { }`', 'o3'),
   ('`X::X() { }`', 'constructor بدون نوع رجوع', '`Course::Course() { hours = 0; }`', 'o5'),
   ('getter', 'public، بدون باراميتر، فيه return', '`int getHours() { return hours; }`', 'o4'),
   ('setter', 'public، باراميتر واحد، void', '`void setHours(int h) { hours = h; }`', 'o4'),
   ('`a = b;`', 'تنسخ كل صناديق b في a', '`myClock = yourClock;`', 'o6'),
   ('`arr[i].f()`', 'دالة على object داخل مصفوفة', '`empArray[49].readInfo();`', 'o7'),
])
