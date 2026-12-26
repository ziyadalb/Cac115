# -*- coding: utf-8 -*-
"""Questions: classes and objects (OOP) ideas, OOP bank, and the OOP part of the mock exam."""
from qlib import mcq, trace, table, write, fill, bank, BANKS

# ───────────────────────────── shared code ─────────────────────────────
RECT411 = '''#include <iostream>
using namespace std;
class Rectangle
{
    int width, height;
public:
    Rectangle()
    {
        width=1;
        height=2;
    }
    void set_values (int,int);
    int area()
    {
        return width*height;
    }
};
void Rectangle::set_values (int x, int y)
{
    width = x;
    height = y;
}
int main ()
{
    Rectangle rect,rect1;
    rect.set_values (3,4);
    cout << "area: " << rect.area()<<endl;
    cout << "area: " << rect1.area();
    return 0;
}'''

ALPHA412 = '''#include<iostream>
using namespace std;
class Alpha
{
    int x,y;
public:
    Alpha();//constructor
    Alpha(int,int);//constructor with arguments
    void show()
    {
        cout<<"First value "<<x;
        cout<<"\\n Second value "<<y<<endl;
    }
};
Alpha::Alpha()
{
    x=0;
    y=0;
}
Alpha::Alpha(int a, int b)
{
    x=a-b;
    y=a+b;
}
int main()
{
    Alpha obj1;
    Alpha obj2(1,2);
    obj1.show();
    obj2.show();
    return 0;
}'''

TEST422 = '''class Test {
public:
  Test();
  Test(int x, char y);
  Test(char x, int y);
};
Test::Test() {
  cout << "Default" << " ";
}
Test::Test(int x, char y) {
  cout << "Parameter-1" << " ";
  cout << x << " ";
}
Test::Test(char x, int y) {
  cout << "Parameter-2" << " ";
  cout << x << " ";
}
int main() {
  Test t1;
  Test t2(%s);
}'''

SOMETHING = '''class Something {
%s:
  int value;
public:
  Something(int v);
  int getValue();
};
Something::Something(int v) {
  value=v;
}
int main() {
  Something s(7);
}'''

CAR422 = '''class Car {
private:
  string brand;
  string color;
public:
  Car(string b, string c);
  void setColor(string c);
};
Car::Car(string b, string c) {
  brand = b;
  color = c;
}
void Car::setColor(string c) {
  color = c;
}
int main (){
  Car c1("BMW", "Black");
  Car c2("Audi", "White");
  c2 = c1;
  c2.setColor("Blue");
}'''

CIRCLE = '''class Circle
{
private:
  float radius;
public:
  Circle(float r);
  float calcArea();
  int comparesTo(Circle c);
};
Circle::Circle(float r)
{
  radius = r;
}
float Circle::calcArea()
{
  return 3.14 * radius * radius;
}
int Circle::comparesTo(Circle c)
{
  float area1, area2;
  area1 = calcArea();
  area2 = %s;
  if (area1 > area2)
    return 1;
  else if (area1 < area2)
    return -1;
  else
    return 0;
}'''

COLLEGE = '''class College
{
private:
  string name;
  int numOfStudents;
public:
  string department [4];
  College();
  void setName(string n);
  void setNumOfStudents (int num);
};
//constructor and functions implementation
int main ()
{
  string n;
  int num;
  College KSUColleges [3];
  for (int i = 0; i < 3; i++) {
    cout << "Enter college name: ";
    cin >> n;
    cout << "Enter number of students: ";
    cin >> num;
    KSUColleges[i].setName(n);
    KSUColleges[i].setNumOfStudents(num);
    cout << "Enter departments: ";
    for (int j = 0; j < 4; j++)
      %s
  }
}'''

COLLEGE_IMPL = '''College::College() { name = ""; numOfStudents = 0; }
void College::setName(string n) { name = n; }
void College::setNumOfStudents(int num) { numOfStudents = num; }
'''

PART2018 = '''#include <iostream>
using namespace std;
class Part {
private:
    int Partid[3];
    std::string PartName[3];
    int year[3];
public:
    Part (int Partid[],string PartName[],int part[]);
    void display();
};
Part::Part(int Partid[], string PartName[],int part[]) {
    for(int i=0; i<3; i++) {
        Partid[i]=Partid[i];
        PartName[i]=PartName[i];
        year[i]=part[i];
    }
}
void Part::display() {
    for(int i=0; i<3; i++) {
        cout<<"The Part id is "<<Partid[i]<<endl;
        cout<<"The Part Name is "<<PartName[i]<<endl;
        cout<<"The Part year is "<<year[i]<<endl;
    }
}
int main() {
    int Partid[3]; string PartName[3]; int year[3];
    Partid[0]=123; PartName[0]="Wheel"; year[0]=2011;
    Partid[1]=124; PartName[1]="Mirror"; year[1]=2012;
    Partid[2]=125; PartName[2]="Brake"; year[2]=2013;
    Part part(Partid,PartName,year);
    part.display();
}'''

PART_OUT = ('The Part id is 123\nThe Part Name is Wheel\nThe Part year is 2011\n'
            'The Part id is 124\nThe Part Name is Mirror\nThe Part year is 2012\n'
            'The Part id is 125\nThe Part Name is Brake\nThe Part year is 2013')

ACCOUNT = '''class Account {
private:
  int number;
  float balance;
public:
  Account();
  Account(int n, float b);
  void deposit(float amount);
  void withdraw(float amount);
  float getBalance();
};
Account::Account() {
  number = 0;
  balance = 0.0;
}
Account::Account(int n, float b) {
  number = n;
  balance = b;
}
void Account::deposit(float amount) {
  balance = balance + amount;
}
void Account::withdraw(float amount) {
  if (balance >= amount)
    balance = balance - amount;
}
float Account::getBalance() {
  return balance;
}'''

# ───────────────────────────── O1 ─────────────────────────────
mcq('o1_q1', 'o1', 1, 'الكلاس وش يقدر يشيل؟',
    [('~data', 'ناقص: الكلاس فيه دوال بعد.', 'oop_classobj'),
     ('~functions', 'ناقص: الكلاس فيه بيانات (attributes) بعد.', 'oop_classobj'),
     ('~both a & b', 'الكلاس فيه attributes (بيانات) ودوال مع بعض.', None),
     ('~none of the mentioned', 'فيه ثنتين صح.', 'oop_classobj')],
    2, {'t': 'compile_set', 'cases': [
        ('class A {\npublic:\n  int data;\n  void f() { data = 1; }\n};\nint main() { A a; a.f(); }', True)]},
    src='فاينل 412', en='What does your class can hold?')

mcq('o1_q2', 'o1', 1, 'أي واحد تعريف كلاس صحيح؟',
    [('class A {public: int x;};', 'كلمة class صغيرة، وأقواس، و`;` في الآخر.', None),
     ('class B{}', 'ناقصها `;` بعد القوس.', 'oop_semicolon'),
     ('Public class A{}', 'C++ ما فيها `Public class` (هذي من لغة ثانية)، و`;` ناقصة بعد.', 'oop_semicolon'),
     ('Object A {int x;};', 'ما فيه كلمة `Object` في C++. الكلمة `class`.', 'oop_classobj')],
    0, {'t': 'compile', 'harness': '@@\nint main() {}',
        'opts': ['class A {public: int x;};', 'class B{}', 'Public class A{}', 'Object A {int x;};']},
    src='فاينل 412', en='Which of the following is a valid class declaration?')

mcq('o1_q3', 'o1', 1, 'النقطة (dot operator) تربط بين أي اثنين (من اليسار لليمين)؟',
    [('~a class member and a class object', 'الترتيب معكوس: الـobject أول ثم العضو.', 'oop_dot'),
     ('~a class object and a class', 'بعد النقطة يجي عضو، مو كلاس.', 'oop_dot'),
     ('~a class and a member of the class', 'قبل النقطة object، مو اسم الكلاس.', 'oop_dot'),
     ('~a class object and a member of that class', '`course1.hours`: object ثم نقطة ثم عضو من كلاسه.', None)],
    3, {'t': 'compile', 'harness': 'class Course {\npublic:\n  int hours;\n};\nint main() {\n  Course course1;\n  @@ = 3;\n}',
        'opts': ['hours.course1', 'course1.Course', 'Course.hours', 'course1.hours']},
    src='فاينل 412', en='Which of the following two entities (reading from left to right) can be connected by the dot operator?')

# ───────────────────────────── O2 ─────────────────────────────
_PHONE = ('#include <iostream>\n#include <string>\nusing namespace std;\nclass Phone {\nprivate:\n  string number;\n  float price;\n'
          'public:\n  string brand;\n  void call();\n};\nint main() {\n  Phone p;\n  %s\n}')
table('o2_q1', 'o2', 1, 'على هالكلاس: أي سطر يصح نكتبه في main؟',
      'class Phone {\nprivate:\n  string number;\n  float price;\npublic:\n  string brand;\n  void call();\n};\nint main() {\n  Phone p;\n  // ?\n}',
      [('`p.brand = "Apple";`', ['نعم', 'لا'], 'نعم', 'brand تحت public.'),
       ('`p.price = 500;`', ['نعم', 'لا'], 'لا', 'price تحت private.'),
       ('`p.call();`', ['نعم', 'لا'], 'نعم', 'call دالة public.'),
       ('`cout << p.number;`', ['نعم', 'لا'], 'لا', 'number تحت private، وحتى القراءة ممنوعة من main.')],
      {'t': 'compile_rows', 'rows': [_PHONE % 'p.brand = "Apple";', _PHONE % 'p.price = 500;', _PHONE % 'p.call();', _PHONE % 'cout << p.number;']})

mcq('o2_q2', 'o2', 2, 'وش يصير لو كتبنا في main: `Box b; b.w = 5;`؟',
    [('compile error، لأن w صارت private تلقائيًا', 'ما فيه كلمة قبل `int w;`، فهي private، و main ما تلمسها.', None),
     ('يشتغل، لأن ما كتبنا private قبل w', 'الكلاس بدون كلمة يكون private تلقائيًا.', 'oop_default_private'),
     ('يشتغل، لأن setW دالة public', 'setW public، بس السطر لمس w مباشرة، مو عن طريق setW.', 'oop_private'),
     ('compile error، لأن الترتيب الصح `w.b = 5;`', 'الترتيب سليم: الـobject أول ثم العضو. المشكلة إن w صارت private.', 'oop_dot')],
    0, {'t': 'compile_set', 'cases': [
        ('class Box {\n  int w;\npublic:\n  void setW(int x) { w = x; }\n};\nint main() {\n  Box b;\n  b.w = 5;\n}', False),
        ('class Box {\n  int w;\npublic:\n  void setW(int x) { w = x; }\n};\nint main() {\n  Box b;\n  b.setW(5);\n}', True)]},
    code='class Box {\n  int w;\npublic:\n  void setW(int x) {\n    w = x;\n  }\n};')

mcq('o2_q3', 'o2', 1, 'مين يقدر يوصل لعضو تحت `private:`؟',
    [('دوال نفس الكلاس بس', 'دوال الكلاس توصل لكل أعضائه، و main وغيرها لا.', None),
     ('main بس', 'main برا الكلاس، فما توصل للـprivate.', 'oop_private'),
     ('أي دالة في البرنامج', 'هذا وصف الـpublic.', 'oop_private'),
     ('ولا أحد، حتى دوال الكلاس', 'دوال الكلاس توصل له عادي، وهذا الهدف منه.', 'oop_private')],
    0, {'t': 'compile_set', 'cases': [
        ('class A {\nprivate:\n  int x;\npublic:\n  void f() { x = 1; }\n};\nint main() { A a; a.f(); }', True),
        ('class A {\nprivate:\n  int x;\n};\nint main() { A a; a.x = 1; }', False),
        ('class A {\nprivate:\n  int x;\n};\nvoid g(A a) { a.x = 1; }\nint main() {}', False)]},
    src='فاينل 1440 (صح وخطأ، حوّلناه لاختيار)',
    en='Data members declared with access specifier private are accessible to ...')

# ───────────────────────────── O3 ─────────────────────────────
mcq('o3_q1', 'o3', 1, 'وش نستخدم عشان نعرّف دالة الكلاس برا الكلاس؟',
    [(':', 'النقطتين `:` تجي بعد public و private، مو لتعريف الدالة.', 'oop_scope'),
     ('::', '`void Course::display()`: اسم الكلاس ثم `::` ثم اسم الدالة.', None),
     ('#', '`#` للـ`#include`.', 'oop_scope'),
     ('~none of the mentioned', '`::` صح.', 'oop_scope')],
    1, {'t': 'compile', 'harness': 'class A {\npublic:\n  void f();\n};\nvoid A@@f() {}\nint main() {}',
        'opts': [':', '::', '#', None], 'meta': {3: 'none'}},
    src='فاينل 412', en='Which is used to define the member of a class extremally?',
    explain='«extremally» في الورقة يقصدون externally: يعني برا الكلاس.')

trace('o3_q2', 'o3', 2, 'وش يطبع؟',
      [('7 11', 'a صارت 0 + 5 + 2 = 7، و b صارت 10 + 1 = 11. كل نداء يغيّر الـobject اللي قبل النقطة بس.', None),
       ('8 18', 'كل نداء يغيّر الـobject اللي قبل النقطة بس، مو الاثنين.', 'oop_which_obj'),
       ('2 1', 'add تجمع على القيمة القديمة: `count = count + n`، ما تستبدلها.', 'calc'),
       ('7 10', '`b.add(1)` زادت b.', 'oop_which_obj')],
      0, {'t': 'out'},
      code='class Counter {\npublic:\n  int count;\n  void add(int n);\n};\nvoid Counter::add(int n) {\n  count = count + n;\n}\nint main() {\n  Counter a, b;\n  a.count = 0;\n  b.count = 10;\n  a.add(5);\n  b.add(1);\n  a.add(2);\n  cout << a.count << " " << b.count;\n}')

mcq('o3_q3', 'o3', 2, 'أي تعريف صحيح لدالة display برا كلاس Course؟',
    [('void Course::display() { cout << hours; }', 'نوع الرجوع، بعدين `Course::`، بعدين اسم الدالة.', None),
     ('void display() { cout << hours; }', 'بدون `Course::` تصير دالة عادية مو تبع الكلاس، وما تعرف hours.', 'oop_scope'),
     ('Course::void display() { cout << hours; }', 'نوع الرجوع يجي أول، بعدين `Course::`.', 'oop_scope'),
     ('void Course.display() { cout << hours; }', 'في التعريف نستخدم `::` مو النقطة.', 'oop_scope')],
    0, {'t': 'compile', 'harness': 'class Course {\npublic:\n  int hours;\n  void display();\n};\n@@\nint main() { Course c; c.display(); }',
        'opts': ['void Course::display() { cout << hours; }', 'void display() { cout << hours; }',
                 'Course::void display() { cout << hours; }', 'void Course.display() { cout << hours; }']},
    code='class Course {\npublic:\n  int hours;\n  void display();\n};')

# ───────────────────────────── O4 ─────────────────────────────
mcq('o4_q1', 'o5', 1, 'عشان نطبع قيمة الـattribute حق الـobject، نكتب:',
    [('cout << s.value;', 'value تحت private، فـmain ما تقدر تقراها.', 'oop_private'),
     ('cout << s.getValue();', 'الطريق الوحيد من main: الـgetter لأنه public.', None),
     ('~Both (a) and (b) are correct.', '(a) غلط لأن value private.', 'oop_private'),
     ('~None of the above.', '(b) صحيحة: الـgetter يرجّع القيمة.', 'oop_getset')],
    1, {'t': 'compile', 'harness': (SOMETHING % 'private').replace('Something s(7);', 'Something s(7);\n  @@'),
        'opts': ['cout << s.value;', 'cout << s.getValue();', None, None], 'meta': {2: 'both:0,1', 3: 'none'}},
    code=SOMETHING % 'private', src='فاينل 422 (نموذج 7)', en="To print object's attribute value, we write:",
    explain='قارن هالسؤال بالجاي: نفس الكود بالضبط، بس كلمة وحدة تغيّرت (private صارت public)، فتغيّر الجواب.')

mcq('o4_q2', 'o5', 2, 'نفس السؤال، بس هالمرة value تحت **public**:',
    [('cout << s.value;', 'صحيحة، بس (b) بعد صحيحة.', 'oop_getset'),
     ('cout << s.getValue();', 'صحيحة، بس (a) بعد صحيحة لأن value public.', 'oop_private'),
     ('~Both (a) and (b) are correct.', 'value تحت public فـmain تقراها مباشرة، و getValue دالة public ترجّعها.', None),
     ('~None of the above.', 'الاثنين يطبعون 7.', 'oop_private')],
    2, {'t': 'compile', 'harness': (SOMETHING % 'public').replace('Something s(7);', 'Something s(7);\n  @@') + '\nint Something::getValue() { return value; }',
        'opts': ['cout << s.value;', 'cout << s.getValue();', None, None], 'meta': {2: 'both:0,1', 3: 'none'}},
    code=SOMETHING % 'public', src='فاينل 422 (نموذج 1)', en="To print object's attribute value, we write:",
    explain='تعريف `getValue()` ما انكتب في الكود. السؤال يفترض إنه مكتوب (`return value;`)، ولو ما انكتب أبد، البرنامج ما يكمل بناؤه.')

trace('o4_q3', 'o4', 2, 'وش يطبع؟',
      [('85 0', 's1: 85 بين 0 و 100 فتنحفظ. s2: 120 برا المدى، فالـelse تحط 0.', None),
       ('85 120', 'الـsetter يفحص: 120 أكبر من 100، فيحط 0.', 'oop_getset'),
       ('85 100', 'الـelse تحط 0، مو 100.', 'calc'),
       ('0 0', '`s1.setGrade(85)` تغيّر s1، و 85 داخل المدى فتنحفظ.', 'oop_which_obj')],
      0, {'t': 'out'},
      code='class Student {\nprivate:\n  int grade;\npublic:\n  void setGrade(int g);\n  int getGrade();\n};\nvoid Student::setGrade(int g) {\n  if (g >= 0 && g <= 100)\n    grade = g;\n  else\n    grade = 0;\n}\nint Student::getGrade() {\n  return grade;\n}\nint main() {\n  Student s1, s2;\n  s1.setGrade(85);\n  s2.setGrade(120);\n  cout << s1.getGrade() << " " << s2.getGrade();\n}')

# ───────────────────────────── O5 ─────────────────────────────
mcq('o5_q1', 'o5', 1, 'أي عبارة صحيحة عن الـconstructor؟',
    [('~class name and constructor name is same', 'صحيحة، بس (b) بعد صحيحة.', 'oop_ctor_rule'),
     ('~Constructor does not return value', 'صحيحة، بس (a) بعد صحيحة.', 'oop_ctor_rule'),
     ('~constructor has return type', 'غلط: ما له نوع رجوع، ولا حتى void.', 'oop_ctor_rule'),
     ('~both a & b are correct', 'اسمه نفس اسم الكلاس، وما يرجّع قيمة.', None)],
    3, {'t': 'compile_set', 'cases': [
        ('class A {\npublic:\n  A() {}\n};\nint main() { A a; }', True),
        ('class A {\npublic:\n  void A() {}\n};\nint main() {}', False),
        ('class A {\npublic:\n  B() {}\n};\nint main() {}', False)]},
    src='فاينل 412', en='Which of the following in correct constructor?')

trace('o5_q2', 'o5', 2, 'وش يطبع البرنامج؟',
      [('area: 12\narea: 12', 'rect1 ما انرسل له set_values، فباقي على قيم البداية من الـconstructor، ومساحته 1 × 2 = 2.', 'oop_which_obj'),
       ('area: 2\narea: 12', 'معكوس: rect هو اللي صار 3 و 4.', 'oop_which_obj'),
       ('area: 12\narea: 2', 'مساحة rect صارت 3 × 4 = 12، و rect1 باقي على قيم البداية فمساحته 1 × 2 = 2.', None),
       ('area: 2\narea: 2', '`rect.set_values(3,4)` غيّرت rect، فصار 3 × 4 = 12.', 'oop_which_obj')],
      2, {'t': 'out'}, code=RECT411, src='فاينل 411 (3 درجات)', lab='oop_rect411',
      en='Find the output of these following programs.',
      explain='**كيف تحلها:**\n1. `int width, height;` جت قبل `public:`، فهي private. عادي، دوال الكلاس تستخدمها.\n2. `Rectangle rect,rect1;` تسوي objectين، والـconstructor `Rectangle()` يشتغل لكل واحد: width = 1 و height = 2.\n3. `rect.set_values (3,4);` تغيّر **rect بس**: width = 3 و height = 4.\n4. `rect.area()` = 3 × 4 = **12**.\n5. `rect1.area()`: rect1 ما أحد غيّره = 1 × 2 = **2**.\n6. أول cout فيه `endl` فينزل سطر، والثاني لا.')

trace('o5_q3', 'o5', 2, 'وش يطبع البرنامج؟',
      [('First value 0\n Second value 0\nFirst value 1\n Second value 2', 'obj2(1,2) ما تحط 1 و 2 مباشرة: x = a - b و y = a + b.', 'calc'),
       ('First value 0\n Second value 0\nFirst value -1\n Second value 3', 'obj1 من `Alpha()` فيه صفرين. وفي obj2: x = 1 - 2 = -1 و y = 1 + 2 = 3.', None),
       ('First value 0\n Second value 0\nFirst value 1\n Second value 3', 'x = a - b = 1 - 2 = -1، مو 1.', 'calc'),
       ('First value -1\n Second value 3\nFirst value 0\n Second value 0', 'الترتيب: `obj1.show()` أول، و obj1 قيمه صفرين.', 'oop_which_obj')],
      1, {'t': 'out'}, code=ALPHA412, src='فاينل 412 (3 درجات)', lab='oop_alpha412',
      en='Find the output of these following programs.',
      explain='**كيف تحلها:**\n1. `Alpha obj1;` بدون قيم، فيشتغل `Alpha()`: x = 0 و y = 0.\n2. `Alpha obj2(1,2);` قيمتين int، فيشتغل `Alpha(int a, int b)` و a = 1 و b = 2: x = 1 - 2 = **-1** و y = 1 + 2 = **3**.\n3. `obj1.show()` تطبع قيم obj1، بعدين `obj2.show()` تطبع قيم obj2.\n4. انتبه: `"\\n Second value "` فيها مسافة بعد السطر الجديد، فـSecond تبدأ بمسافة.')

trace('o5_q4', 'o5', 3, 'وش يطبع؟',
      [('Default Parameter-2 A', '`Test t1;` تشغّل `Test()` وتطبع Default. بعدين (\'A\', 6) حرف ثم رقم، فيشتغل `Test(char x, int y)` ويطبع x = A.', None),
       ('Parameter-1 6', 'نسيت t1: `Test t1;` تشغّل constructor وتطبع Default. و (\'A\', 6) يطابق (char, int) مو (int, char).', 'oop_ctor_auto'),
       ('Parameter-2 A', '`Test t1;` بعد يشغّل `Test()` ويطبع Default قبلها.', 'oop_ctor_auto'),
       ('Default Parameter-1 6', "('A', 6): حرف ثم رقم، يطابق `Test(char x, int y)`، مو `Test(int x, char y)`.", 'oop_ctor_pick')],
      0, {'t': 'out'}, code=TEST422 % "'A', 6", src='فاينل 422 (نموذج 1)', lab='oop_test422')

# ───────────────────────────── O6 ─────────────────────────────
mcq('o6_q1', 'o6', 2, 'قيم attributes حق c2 في الآخر:',
    [('~brand: BMW color: Black.', 'بعد النسخ، `c2.setColor("Blue")` غيّرت لون c2.', 'oop_copy'),
     ('~brand: Audi color: White.', '`c2 = c1` نسخت قيم c1 فوق قيم c2.', 'oop_copy'),
     ('~brand: BMW color: Blue.', '`c2 = c1` نسخت BMW و Black في c2. بعدين `setColor("Blue")` غيّرت لون c2 بس.', None),
     ('~brand: Audi color: Blue.', 'النسخ غيّر brand بعد لـBMW.', 'oop_copy')],
    2, {'t': 'out', 'opt_out': ['brand: BMW color: Black.', 'brand: Audi color: White.', 'brand: BMW color: Blue.', 'brand: Audi color: Blue.'],
        'run': CAR422.replace('  void setColor(string c);\n', '  void setColor(string c);\n  void show() { cout << "brand: " << brand << " color: " << color << "."; }\n')
                     .replace('c2.setColor("Blue");\n', 'c2.setColor("Blue");\n  c2.show();\n')},
    code=CAR422, src='فاينل 422', lab='oop_car422', en='The values of c2 attributes are:')

trace('o6_q2', 'o6', 2, 'وش يطبع؟',
      [('10 4 3 14', 'p2 أخذ نسخة (3 و 4). تغيير p1.x لـ10 ما يوصل p2. و p2.y = 4 + 10 = 14.', None),
       ('10 4 10 14', 'p2 أخذ نسخة قبل ما p1.x تصير 10، فـp2.x باقية 3.', 'oop_copy'),
       ('10 4 3 7', 'وقت `p2.y = p2.y + p1.x` كانت p1.x صارت 10: 4 + 10 = 14.', 'calc'),
       ('10 14 3 14', 'تغيير p2.y ما يوصل p1.', 'oop_copy')],
      0, {'t': 'out'},
      code='class Point {\npublic:\n  int x, y;\n};\nint main() {\n  Point p1, p2;\n  p1.x = 3;\n  p1.y = 4;\n  p2 = p1;\n  p1.x = 10;\n  p2.y = p2.y + p1.x;\n  cout << p1.x << " " << p1.y << " " << p2.x << " " << p2.y;\n}')

fill('o6_q3', 'o6', 2, 'كمّل السطر الناقص في comparesTo: `area2 = ...`',
     CIRCLE % '...................', 'c.calcArea()', [],
     ['تنادي calcArea على `c` (الدائرة المرسلة)، مو على نفسها', 'بأقواس `()` لأنها دالة', 'ما تكتب `Circle::` هنا: هذا نداء مو تعريف'],
     ['oop_which_obj', 'oop_dot'],
     {'t': 'fill', 'template': CIRCLE % '@@' + '\nint main() {\n  Circle a(2), b(3);\n  cout << a.comparesTo(b) << " " << b.comparesTo(a) << " " << a.comparesTo(a);\n}',
      'cases': [('', '-1 1 0')]},
     src='فاينل 422 (نموذج 7)',
     task_en='Given Class Circle, complete the missing statement in the function comparesTo. The function comparesTo accepts a circle object and then compares its area with the area of the current circle. It returns 1 if the area of the current object is greater than the area of the received object, -1 if less than, and 0 if they are equal.',
     explain='داخل comparesTo فيه دائرتين: الدائرة اللي نادت الدالة (مساحتها `calcArea()` بدون نقطة، وهذي area1)، والدائرة اللي انرسلت `c` (مساحتها `c.calcArea()`، وهذي area2).')

# ───────────────────────────── O7 ─────────────────────────────
fill('o7_q1', 'o7', 2, 'كمّل السطر الناقص عشان نقرا الأقسام الأربعة لكل كلية:',
     COLLEGE % '.....................................', 'cin >> KSUColleges[i].department[j];', [],
     ['`KSUColleges[i]` يختار الكلية من المصفوفة', '`.department[j]` القسم رقم j داخلها (public، فتوصله من main)', 'تقرا بـ`cin >>`'],
     ['oop_array', 'oop_dot'],
     {'t': 'fill', 'template': COLLEGE.replace('//constructor and functions implementation\n', COLLEGE_IMPL).replace('    for (int j = 0; j < 4; j++)\n      %s\n  }\n}',
                                               '    for (int j = 0; j < 4; j++)\n      @@\n  }\n  cout << endl << KSUColleges[2].department[3] << " " << KSUColleges[0].department[0];\n}'),
      'cases': [('CCIS 900 CS IS IT SWE ENG 700 CE EE ME IE BUS 500 ACC FIN MKT MGT\n', 'Enter college name: Enter number of students: Enter departments: Enter college name: Enter number of students: Enter departments: Enter college name: Enter number of students: Enter departments: \nMGT CS')]},
     src='فاينل 422 (س35)', task_en='Fill in the missing statement to accomplish the task. Given Class College, complete the missing statement to read all attributes value from user.',
     explain='name و numOfStudents private، فانقرت في متغيرات عادية وانحطت بالـsetters. بس department **public**، فتقرا فيها مباشرة: الكلية رقم i، بعدين القسم رقم j.')

mcq('o7_q2', 'o7', 1, 'عندك `Book shelf[5];` وكل Book فيها دالة `show()`. كيف تعرض الكتاب **الثالث**؟',
    [('shelf[2].show();', 'الثالث رقمه 2، والنقطة بعد الأقواس.', None),
     ('shelf.show(2);', 'shelf مصفوفة مو object، و show ما تاخذ رقم.', 'oop_array'),
     ('shelf[3].show();', 'العد يبدأ من 0، فالثالث رقمه 2.', 'idx1'),
     ('show(shelf[2]);', 'show دالة كلاس: تناديها على object بالنقطة.', 'oop_dot')],
    0, {'t': 'value', 'target': 'C',
        'harness': '#include <iostream>\n#include <string>\nusing namespace std;\nclass Book {\npublic:\n  string title;\n  void show() { cout << title; }\n};\nint main() {\n  Book shelf[5];\n  string t[5] = {"A", "B", "C", "D", "E"};\n  for (int i = 0; i < 5; i++)\n    shelf[i].title = t[i];\n  @@\n}',
        'opts': ['shelf[2].show();', 'shelf.show(2);', 'shelf[3].show();', 'show(shelf[2]);']})

trace('o7_q3', 'o7', 2, 'وش يطبع؟',
      [('2 10 2', 'كل خانة بدت بـ1 من الـconstructor، و b[1] صار 5. بعدين اللوب ضاعف الكل.', None),
       ('0 10 0', '`Box b[3];` تشغّل `Box()` لكل خانة، فكلهم يبدون بـ1.', 'oop_ctor_auto'),
       ('2 5 2', 'اللوب يضاعف كل الخانات، حتى b[1].', 'calc'),
       ('1 10 1', 'اللوب يضاعف كل الخانات.', 'calc')],
      0, {'t': 'out'},
      code='class Box {\npublic:\n  int size;\n  Box();\n};\nBox::Box() {\n  size = 1;\n}\nint main() {\n  Box b[3];\n  b[1].size = 5;\n  for (int i = 0; i < 3; i++)\n    b[i].size = b[i].size * 2;\n  cout << b[0].size << " " << b[1].size << " " << b[2].size;\n}')

# ───────────────────────────── O8 ─────────────────────────────
STUDENT411_MODEL = '''#include <iostream>
#include <string>
using namespace std;
class student {
private:
  int id;
  string name;
  int English, math, science;
public:
  student();
  void Take_data();
  void Show_data();
  int total();
};
student::student() {
  id = 0;
  name = "";
  English = 0;
  math = 0;
  science = 0;
}
void student::Take_data() {
  cout << "Enter Id number:";
  cin >> id;
  cout << "Enter student name: ";
  cin >> name;
  cout << "Enter marks in English, math, science: ";
  cin >> English >> math >> science;
}
int student::total() {
  return English + math + science;
}
void student::Show_data() {
  cout << id << "\\t" << name << "\\t" << English << "\\t" << math << "\\t"
       << science << "\\t" << total() << endl;
}
int main() {
  student s[50];
  int n;
  cout << "How many students in your section:";
  cin >> n;
  for (int i = 0; i < n; i++)
    s[i].Take_data();
  cout << "Your data is:" << endl;
  cout << "ID:\\tName:\\tEnglish:\\tMath:\\tScience:\\tTotal:" << endl;
  for (int i = 0; i < n; i++)
    s[i].Show_data();
  return 0;
}'''

write('o8_q1', 'o8', 3, 'اكتب كلاس student كامل حسب المواصفات، و main تقرا عدد الطلاب وتعرض جدولهم.',
      'Write a C++ program to create a class student with the following specification. (10 marks)',
      'How many students in your section:3\nEnter Id number:1437\nEnter student name: Mohamed\nEnter marks in English, math, science: 20\n18\n19\n'
      'Enter Id number:1438\nEnter student name: Salah\nEnter marks in English, math, science: 14\n15\n13\n'
      'Enter Id number:1439\nEnter student name: Faisal\nEnter marks in English, math, science: 11\n10\n8\n'
      'Your data is:\nID:     Name:      English:    Math:    Science:    Total:\n'
      '1437    Mohamed    20          18       19          57\n1438    Salah      14          15       13          42\n1439    Faisal     11          10       8           29',
      STUDENT411_MODEL,
      ['الـattributes تحت `private:` والدوال تحت `public:`، و `;` بعد قوس الكلاس',
       'الـdefault constructor `student()` بدون نوع رجوع، ويصفّر القيم',
       'كل دالة برا الكلاس قبل اسمها `student::`',
       '`total()` نوعها int وترجع `English + math + science`',
       '`Show_data()` تنادي `total()` بدون نقطة (نفس الـobject)',
       'main: مصفوفة objects، ولوب للقراءة ولوب للعرض بنفس ترتيب الـsample run'],
      ['oop_write', 'oop_scope', 'oop_array', 'oop_ctor_rule'],
      {'t': 'run', 'stdin': '3\n1437\nMohamed\n20\n18\n19\n1438\nSalah\n14\n15\n13\n1439\nFaisal\n11\n10\n8\n',
       'out': 'How many students in your section:Enter Id number:Enter student name: Enter marks in English, math, science: '
              'Enter Id number:Enter student name: Enter marks in English, math, science: '
              'Enter Id number:Enter student name: Enter marks in English, math, science: Your data is:\n'
              'ID:\tName:\tEnglish:\tMath:\tScience:\tTotal:\n'
              '1437\tMohamed\t20\t18\t19\t57\n1438\tSalah\t14\t15\t13\t42\n1439\tFaisal\t11\t10\t8\t29'},
      src='فاينل 411 (10 درجات)',
      spec={'name': 'student',
            'private': [('id', 'integer'), ('name', 'string'), ('English, math, science', 'integer')],
            'public': [('student()', 'Default constructor.'),
                       ('Take_data()', 'Function to accept values for id, name, English, math and science.'),
                       ('Show_data()', 'Function to display all the data members on the screen.'),
                       ('total()', 'Function to calculate English + math + science with integer return type.')]},
      note='المسافات بين الأعمدة ما تفرق، المهم الترتيب والقيم. و `\\t` تسوي مسافة جدول.\nحل المفتاح سمّى الدالة `ctotal` وكتب `student obj[n]` و n من المستخدم. الأسلم: نفس اسم الدالة اللي في السؤال، ومصفوفة بحجم ثابت.',
      explain='1. **الكلاس:** انقل الجدول الأول تحت private، ودوال الجدول الثاني تحت public.\n'
              '2. **الـconstructor:** يصفّر كل شي.\n'
              '3. **التعريفات:** Take_data تقرا بنفس رسائل الـsample run. و total ترجّع المجموع. و Show_data تطبع سطر الطالب وتنادي total() جواها.\n'
              '4. **main:** اسأل عن العدد، لوب يقرا كل طالب، اطبع العنوان، لوب يعرض كل طالب.')

mcq('o8_q2', 'o8', 3, 'هذا حل المفتاح لسؤال 2018. ليش `The Part Name is` يطلع فاضي، و id يطلع رقم غريب؟',
    [('الباراميتر بنفس اسم الـattribute، فالسطر ينسخ الباراميتر في نفسه والـattribute ما ينلمس', 'داخل الـconstructor، `PartName` تقصد الأقرب وهو الباراميتر، فـ`PartName[i]=PartName[i]` ما تسوي شي. و year مشت لأن باراميترها اسمه part.', None),
     ('لأن المصفوفات ما تنرسل للـconstructor', 'المصفوفات تنرسل عادي، و year وصلت صح.', 'array_ref'),
     ('لأن الـattributes private، فالـconstructor ما يقدر يغيّرها', 'الـconstructor من دوال الكلاس، يقدر يغيّر الـprivate.', 'oop_private'),
     ('لأن display تنادى قبل ما يخلص الـconstructor', 'display انتنادت بعده، وطبعت year صح.', 'calc')],
    0, {'t': 'run_has', 'run': PART2018,
        'has': ['The Part Name is \nThe Part year is 2011', 'The Part year is 2013'],
        'lacks': ['The Part Name is Wheel', 'The Part id is 123']},
    code=PART2018, src='فاينل 2018 (مفتاح الحل)',
    explain='الحل: غيّر أسماء الباراميترات، مثل `Part(int id[], string name[], int part[])`، وداخل اللوب `Partid[i] = id[i];` و `PartName[i] = name[i];`. هذا نفس فخ «الباراميتر يغطي العام» في الدوال.')

# ───────────────────────────── تدريب الكلاسات ─────────────────────────────
trace('ob1', 'o5', 3, 'نفس سؤال Test، بس هالمرة `Test t2(6, \'A\');`. وش يطبع؟',
      [('Default Parameter-1 6', '`Test t1;` تطبع Default. و (6, \'A\') رقم ثم حرف، فيشتغل `Test(int x, char y)` ويطبع x = 6.', None),
       ('Default Parameter-2 A', "(6, 'A'): رقم ثم حرف، يطابق `Test(int x, char y)`.", 'oop_ctor_pick'),
       ('Parameter-1 6', '`Test t1;` بعد يشغّل `Test()` ويطبع Default قبلها.', 'oop_ctor_auto'),
       ('Default Parameter-1 A', 'Parameter-1 يطبع x، و x هنا الرقم 6.', 'calc')],
      0, {'t': 'out'}, code=TEST422 % "6, 'A'", src='فاينل 422 (نموذج 7)')

BANK_MODEL = '''#include <iostream>
#include <string>
using namespace std;
class bank {
private:
  int account;
  float balance, cash, withdraw;
  string name;
public:
  void input();
  void display();
  void input1();
  void credit();
};
void bank::input() {
  cout << "Enter Depositor Name: ";
  cin >> name;
  cout << "Enter Account Number: ";
  cin >> account;
  cout << "Enter Depositor amount: ";
  cin >> balance;
}
void bank::display() {
  cout << "              Bank Account Statement:" << endl;
  cout << " Depositor Name:    " << name << endl;
  cout << " Account Number:   " << account << endl;
  cout << " Balance:          " << balance << " SR" << endl;
}
void bank::input1() {
  int choice;
  cout << " Press 1 for depositing money" << endl;
  cout << " Press 2 for withdrawing money:" << endl;
  cin >> choice;
  if (choice == 1) {
    cout << "Enter deposit amount: ";
    cin >> cash;
    balance = balance + cash;
  } else if (choice == 2) {
    cout << "Enter withdrawn amount: ";
    cin >> withdraw;
    if (withdraw <= balance)
      balance = balance - withdraw;
  }
}
void bank::credit() {
  int n;
  cout << " How many operations you do on your account? ";
  cin >> n;
  for (int i = 0; i < n; i++) {
    input1();
    display();
  }
  cout << "See you soon!";
}
int main() {
  bank b;
  b.input();
  b.display();
  b.credit();
  return 0;
}'''

_STMT = ('              Bank Account Statement:\n Depositor Name:    Mohamed\n Account Number:   123456789\n Balance:          %s SR\n')
write('ob2', 'o8', 3, 'اكتب كلاس bank فيه: account و balance و cash و withdraw و name، ودوال: input و display و input1 و credit. وسوّ object ونادِ الدوال.',
      'Write a C++ program to create a class bank with members: account, balance, cash, withdraw and name and for methods: input, display, input1 and credit. Also create an object and call the methods display. (12 marks)',
      'Enter Depositor Name: Mohamed\nEnter Account Number: 123456789\nEnter Depositor amount: 3000\n'
      '              Bank Account Statement:\n Depositor Name:    Mohamed\n Account Number:   123456789\n Balance:          3000 SR\n'
      ' How many operations you do on your account? 2\n Press 1 for depositing money\n Press 2 for withdrawing money:\n1\nEnter deposit amount: 1500\n'
      '              Bank Account Statement:\n Depositor Name:    Mohamed\n Account Number:   123456789\n Balance:          4500 SR\n'
      ' Press 1 for depositing money\n Press 2 for withdrawing money:\n2\nEnter withdrawn amount: 400\n'
      '              Bank Account Statement:\n Depositor Name:    Mohamed\n Account Number:   123456789\n Balance:          4100 SR\nSee you soon!',
      BANK_MODEL,
      ['الخمس attributes تحت private، والأربع دوال تحت public',
       'input تقرا الاسم والرقم والمبلغ الأول بنفس رسائل الـsample run',
       'display تطبع الكشف (الاسم والرقم والرصيد و SR)',
       'input1 عملية وحدة: 1 إيداع يزيد balance، و 2 سحب ينقص balance',
       'credit تسأل كم عملية، وتكرر input1 ثم display، وفي الآخر See you soon!',
       'main: object واحد ينادي input ثم display ثم credit'],
      ['oop_write', 'oop_scope', 'oop_which_obj'],
      {'t': 'run', 'stdin': 'Mohamed\n123456789\n3000\n2\n1\n1500\n2\n400\n',
       'out': 'Enter Depositor Name: Enter Account Number: Enter Depositor amount: ' + _STMT % '3000'
              + ' How many operations you do on your account?  Press 1 for depositing money\n Press 2 for withdrawing money:\nEnter deposit amount: ' + _STMT % '4500'
              + ' Press 1 for depositing money\n Press 2 for withdrawing money:\nEnter withdrawn amount: ' + _STMT % '4100' + 'See you soon!'},
      src='فاينل 412 (12 درجة)',
      note='السؤال ما يحدد وش تسوي كل دالة بالضبط. هذا توزيع منطقي يطابق الـsample run: input تقرا البيانات، display تطبع الكشف، input1 عملية وحدة، credit تسأل عن عدد العمليات وتكررها. لو وزّعتها بشكل ثاني يطلع نفس الـsample run، فهو صح.',
      explain='ابدأ من الـsample run واسأل: وش الأسطر اللي تتكرر؟ الكشف (Bank Account Statement) يتكرر بعد كل عملية، فهو دالة لحاله (display). وسؤال 1 أو 2 مع المبلغ يتكرر، فهو input1. وسؤال «كم عملية» يجي مرة وحدة، وبعده تكرار input1 و display، وهذا credit.')

STUDENT381_MODEL = '''#include <iostream>
#include <string>
using namespace std;
class Student {
private:
  int id;
  string studentname;
  char grade;
public:
  Student();
  Student(int i, string n, char g);
  void display();
};
Student::Student() {
  id = 0;
  studentname = "none";
  grade = '-';
}
Student::Student(int i, string n, char g) {
  id = i;
  studentname = n;
  grade = g;
}
void Student::display() {
  cout << "ID: " << id << ", Name: " << studentname
       << ", Grade: " << grade << endl;
}
int main() {
  Student s1;
  Student s2(441105, "Sara", 'A');
  s1.display();
  s2.display();
  return 0;
}'''

write('ob3', 'o8', 2, 'اكتب كلاس Student فيه id و studentname و grade، وconstructor بدون باراميترات، وconstructor بباراميترات، ودالة display.',
      'Write a c++ program to create a class Student with student id, studentname, grade as attributes and create constructor, constructor with parameters and display method. (10 Marks)',
      None,
      STUDENT381_MODEL,
      ['ثلاث attributes تحت private',
       'constructor بدون باراميترات يحط قيم افتراضية',
       'constructor بثلاث باراميترات بأسماء مختلفة عن الـattributes',
       'display تطبع الثلاثة',
       'main تجرّب الاثنين: `Student s1;` و `Student s2(441105, "Sara", \'A\');`'],
      ['oop_write', 'oop_ctor_rule', 'oop_shadow'],
      {'t': 'run', 'stdin': '', 'out': 'ID: 0, Name: none, Grade: -\nID: 441105, Name: Sara, Grade: A'},
      src='ملف 381',
      explain='أربع أجزاء: البيانات تحت private، و constructor يحط قيم من عنده، و constructor ياخذ القيم منك، ودالة تطبع. وسمّ الباراميترات بأسماء غير الـattributes.',
      note='تنبيه: الورقة اللي فيها هالسؤال مكتوب عليها ميد CS201، فمو فاينل CSC115 مؤكد. بس نفس أسلوب أسئلة الكتابة. ونوع grade ما انحدد: هنا حرف (A)، ولو تبيه درجة رقم استخدم float.')

CLOCK_CODE = open(__file__.replace('q_oop.py', 'labs/oop_clock.cpp'), encoding='utf-8').read().split('using namespace std;\n', 1)[1].rstrip('\n')
trace('ob4', 'o3', 3, 'وش يطبع؟',
      [('00:00:00', 'sec صارت 60 فتصفّر وتنادي incrementMinutes. min صارت 60 فتصفّر وتنادي incrementHours. hour صارت 24 فتصفّر. و printTime تحط 0 قدام أي رقم أقل من 10.', None),
       ('23:59:60', 'incrementSeconds تفحص: 60 أكبر من 59، فتصفّر وتزيد الدقايق.', 'calc'),
       ('24:00:00', 'incrementHours تفحص: 24 أكبر من 23، فتصير 0.', 'calc'),
       ('0:0:0', 'printTime تطبع "0" قبل أي رقم أقل من 10.', 'calc')],
      0, {'t': 'out'}, code=CLOCK_CODE, src='مبني على مثال Clock في الشرائح (ش81 لين 83)', lab='oop_clock')

trace('ob5', 'o4', 2, 'وش يطبع؟',
      [('0:30:0\n9:0:59', 'setTime تفحص كل قيمة: 25 برا المدى فتصير 0، و 60 برا فتصير 0. وفي المرة الثانية -5 برا فتصير 0.', None),
       ('25:30:60\n9:-5:59', 'setTime تفحص كل قيمة، واللي برا المدى تصير 0.', 'oop_getset'),
       ('0:30:0\n0:30:0', 'النداء الثاني يحط قيم جديدة في نفس الـobject.', 'oop_which_obj'),
       ('0:30:59\n9:0:59', '60 مو أقل من 60، فـsec = 0.', 'calc')],
      0, {'t': 'out'},
      code='class Clock {\nprivate:\n  int hour, min, sec;\npublic:\n  void setTime(int h, int m, int s);\n  void printTime();\n};\nvoid Clock::setTime(int h, int m, int s) {\n  if (h >= 0 && h < 24)\n    hour = h;\n  else\n    hour = 0;\n  if (m >= 0 && m < 60)\n    min = m;\n  else\n    min = 0;\n  if (s >= 0 && s < 60)\n    sec = s;\n  else\n    sec = 0;\n}\nvoid Clock::printTime() {\n  cout << hour << ":" << min << ":" << sec << endl;\n}\nint main() {\n  Clock c;\n  c.setTime(25, 30, 60);\n  c.printTime();\n  c.setTime(9, -5, 59);\n  c.printTime();\n}',
      src='مبني على setTime في الشرائح (ش78)')

trace('ob6', 'o5', 2, 'وش يطبع؟',
      [('1 9 10', 'b1 من `Box()`: 1 × 1. و b2 من `Box(int s)`: 3 × 3. و b3 من `Box(int a, int b)`: 2 × 5.', None),
       ('0 9 10', '`Box b1;` تشغّل `Box()` وتحط 1 و 1.', 'oop_ctor_auto'),
       ('1 3 10', '`Box(int s)` تحط s في الاثنين: 3 × 3 = 9.', 'oop_ctor_pick'),
       ('1 9 7', 'area تضرب: 2 × 5 = 10.', 'calc')],
      0, {'t': 'out'},
      code='class Box {\nprivate:\n  int w, h;\npublic:\n  Box();\n  Box(int s);\n  Box(int a, int b);\n  int area();\n};\nBox::Box() {\n  w = 1;\n  h = 1;\n}\nBox::Box(int s) {\n  w = s;\n  h = s;\n}\nBox::Box(int a, int b) {\n  w = a;\n  h = b;\n}\nint Box::area() {\n  return w * h;\n}\nint main() {\n  Box b1;\n  Box b2(3);\n  Box b3(2, 5);\n  cout << b1.area() << " " << b2.area() << " " << b3.area();\n}')

mcq('ob8', 'o3', 2, 'متغير انعرّف **داخل** دالة من دوال الكلاس (مثل `int temp;` داخل `display()`). وش يكون؟',
    [('متغير محلي: ينشاف داخل هالدالة بس', 'مثل أي متغير داخل دالة. الـattributes هي اللي تنعرّف في الكلاس نفسه.', None),
     ('attribute: كل دوال الكلاس تشوفه', 'الـattribute ينعرّف داخل الكلاس، مو داخل دالة.', 'scope'),
     ('متغير عام: كل البرنامج يشوفه', 'العام ينعرّف برا كل الدوال.', 'scope'),
     ('private attribute تلقائيًا', 'هو مو attribute أصلًا، هو محلي.', 'scope')],
    0, {'t': 'compile_set', 'cases': [
        ('class A {\npublic:\n  void display();\n  void other();\n};\nvoid A::display() {\n  int temp = 1;\n  temp++;\n}\nvoid A::other() {\n  temp = 2;\n}\nint main() {}', False),
        ('class A {\npublic:\n  void display();\n};\nvoid A::display() {\n  int temp = 1;\n  temp++;\n}\nint main() {}', True)]},
    src='فاينل 1440 (صح وخطأ، حوّلناه لاختيار)',
    en='Variables declared in the body of a particular member function are known as ...')

mcq('ob9', 'o5', 1, 'أي واحد يصلح يكون constructor لكلاس `Box`؟',
    [('Box(int s);', 'نفس اسم الكلاس، وبدون نوع رجوع.', None),
     ('void Box(int s);', 'الـconstructor ما له نوع رجوع، ولا void.', 'oop_ctor_rule'),
     ('int Box();', 'الـconstructor ما يرجّع شي.', 'oop_ctor_rule'),
     ('box(int s);', 'الاسم لازم نفس الكلاس بالضبط، والحرف الكبير يفرق.', 'oop_ctor_rule')],
    0, {'t': 'compile', 'harness': 'class Box {\npublic:\n  @@\n};\nint main() {}',
        'opts': ['Box(int s);', 'void Box(int s);', 'int Box();', 'box(int s);']},
    src='فاينل 2018 (صح وخطأ، حوّلناه لاختيار)', en='Class constructor name is user defined. (True or False)')

trace('ob10', 'o8', 2, 'على كلاس Account من الشرائح، وش يطبع؟',
      [('100 50', 'a1 = 0 + 100 = 100، والسحب 150 أكبر من الرصيد فما صار. وفي a2 الشرط 300 >= 300 صح فصار 0، بعدين 0 + 50 = 50.', None),
       ('-50 50', 'withdraw ما تسحب إذا الرصيد ما يكفي.', 'calc'),
       ('100 350', '300 >= 300 صح، فانسحبت.', 'calc'),
       ('0 50', 'a1 بدأ 0 وانضاف له 100، والسحب ما صار.', 'calc')],
      0, {'t': 'out'},
      code=ACCOUNT + '\nint main() {\n  Account a1;\n  Account a2(7, 300);\n  a1.deposit(100);\n  a1.withdraw(150);\n  a2.withdraw(300);\n  a2.deposit(50);\n  cout << a1.getBalance() << " " << a2.getBalance();\n}',
      src='مبني على مثال Account في الشرائح (ش62)')

trace('ob11', 'o6', 3, 'وش يطبع؟',
      [('1:2:3\n1:2:3', '`c2.makeCopy(c1)` تغيّر c2 (اللي قبل النقطة) وتاخذ القيم من c1. فالاثنين 1:2:3.', None),
       ('3:30:15\n3:30:15', 'الدالة تغيّر الـobject اللي قبل النقطة (c2)، والقيم تجي من الباراميتر c1.', 'oop_which_obj'),
       ('1:2:3\n3:30:15', 'makeCopy غيّرت c2.', 'oop_copy'),
       ('3:30:15\n1:2:3', 'c1 ما تغيّر، و c2 صار نسخة منه.', 'oop_which_obj')],
      0, {'t': 'out'},
      code='class Clock {\nprivate:\n  int hour, min, sec;\npublic:\n  Clock(int h, int m, int s);\n  void makeCopy(Clock c);\n  void printTime();\n};\nClock::Clock(int h, int m, int s) {\n  hour = h;\n  min = m;\n  sec = s;\n}\nvoid Clock::makeCopy(Clock c) {\n  hour = c.hour;\n  min = c.min;\n  sec = c.sec;\n}\nvoid Clock::printTime() {\n  cout << hour << ":" << min << ":" << sec << endl;\n}\nint main() {\n  Clock c1(1, 2, 3);\n  Clock c2(3, 30, 15);\n  c2.makeCopy(c1);\n  c1.printTime();\n  c2.printTime();\n}',
      src='مبني على makeCopy في الشرائح (ش84)')

_PART_FIX = PART2018.replace('Part::Part(int Partid[], string PartName[],int part[]) {\n    for(int i=0; i<3; i++) {\n        Partid[i]=Partid[i];\n        PartName[i]=PartName[i];',
                             'Part::Part(int id[], string name[], int part[]) {\n    for(int i=0; i<3; i++) {\n        %s\n        PartName[i]=name[i];')
fill('ob12', 'o8', 2, 'صلّحنا constructor حق Part: الباراميترات صار اسمها `id` و `name` و `part`. كمّل السطر الأول داخل اللوب.',
     _PART_FIX % '______________', 'Partid[i] = id[i];', ['Partid[i]=id[i];'],
     ['الـattribute `Partid[i]` على اليسار', 'الباراميتر الجديد `id[i]` على اليمين', 'نفس رقم الخانة i في الطرفين'],
     ['oop_shadow', 'oop_array'],
     {'t': 'fill', 'template': _PART_FIX % '@@', 'cases': [('', PART_OUT)]},
     src='فاينل 2018 (بعد تصحيح خطأ المفتاح)')

bank('obank', ['ob1', 'ob6', 'ob9', 'ob12', 'ob8', 'ob10', 'ob11', 'ob5', 'ob4', 'ob2'])

# ───────────────────────────── مدموج: كلاس + نصوص ─────────────────────────────
trace('mx7', 'o3', 2, 'وش يطبع؟',
      [('Sara-3', 'first() ترجّع من البداية لين المسافة: "Sara". و n2.first() = "Ali" وطوله 3.', None),
       ('Sara-4', 'n2 اسمه Ali Saad: المسافة في الخانة 3، فـfirst() = "Ali" وطوله 3.', 'calc'),
       ('Sara Ahmed-3', "substr(0, find(' ')) تاخذ لين قبل المسافة بس.", 'substr_end'),
       ('Sar-3', 'find ترجّع 4 لـ"Sara Ahmed"، و substr(0, 4) تاخذ 4 حروف: Sara.', 'substr_end')],
      0, {'t': 'out'},
      code='class Name {\nprivate:\n  string full;\npublic:\n  Name(string f);\n  string first();\n};\nName::Name(string f) {\n  full = f;\n}\nstring Name::first() {\n  return full.substr(0, full.find(\' \'));\n}\nint main() {\n  Name n1("Sara Ahmed"), n2("Ali Saad");\n  cout << n1.first() << "-" << n2.first().length();\n}')
BANKS['mixed'] = BANKS['mixed'] + ['mx7']

# ───────────────────────────── الاختبار التجريبي: جزء الكلاسات ─────────────────────────────
trace('m21', 'o5', 2, 'وش يطبع؟',
      [('red 20\nblue 70', 'p1 من `Pen()`: ink = 100 ثم 70. و p2 من `Pen(string c)`: ink = 50 ثم 20. و p2.show() انكتبت أول.', None),
       ('blue 70\nred 20', 'الترتيب: `p2.show()` انكتبت قبل `p1.show()`.', 'oop_which_obj'),
       ('red 70\nblue 20', '`Pen("red")` يحط ink = 50، مو 100.', 'oop_ctor_pick'),
       ('red 50\nblue 100', 'write تنقص ink حق الـobject اللي قبل النقطة.', 'oop_which_obj')],
      0, {'t': 'out'},
      code='class Pen {\nprivate:\n  string color;\n  int ink;\npublic:\n  Pen();\n  Pen(string c);\n  void write(int n);\n  void show();\n};\nPen::Pen() {\n  color = "blue";\n  ink = 100;\n}\nPen::Pen(string c) {\n  color = c;\n  ink = 50;\n}\nvoid Pen::write(int n) {\n  ink = ink - n;\n}\nvoid Pen::show() {\n  cout << color << " " << ink << endl;\n}\nint main() {\n  Pen p1;\n  Pen p2("red");\n  p1.write(30);\n  p2.write(30);\n  p2.show();\n  p1.show();\n}')

trace('m23', 'o6', 2, 'وش يطبع؟',
      [('15 10', 'b أخذ نسخة (5). a صارت 15، و b صارت 5 × 2 = 10.', None),
       ('15 30', 'b انسخت قبل ما a تزيد، فـb = 5 × 2.', 'oop_copy'),
       ('10 10', 'a = 5 + 10 = 15.', 'calc'),
       ('15 5', 'b.value انضربت في 2.', 'calc')],
      0, {'t': 'out'},
      code='class Score {\npublic:\n  int value;\n};\nint main() {\n  Score a, b;\n  a.value = 5;\n  b = a;\n  a.value = a.value + 10;\n  b.value = b.value * 2;\n  cout << a.value << " " << b.value;\n}')

_CAR = 'class Car {\n  int speed;\npublic:\n  string model;\n  Car(string m);\n  void setSpeed(int s);\n  int getSpeed();\n};\nint main() {\n  Car c("Camry");\n  %s\n}'
mcq('m30', 'o4', 2, 'أي سطر **صحيح** نكتبه مكان `// ?` في main؟',
    [('c.setSpeed(c.getSpeed() + 10);', 'الدالتين تحت public. getSpeed ترجّع السرعة، نزيد عليها 10، ونرسلها لـsetSpeed.', None),
     ('c.speed = c.getSpeed() + 10;', 'ما فيه كلمة قبل speed، فهي private، و main ما تلمسها.', 'oop_default_private'),
     ('cout << c.setSpeed(50);', 'setSpeed نوعها void، فما ترجّع شي ينطبع.', 'void_use'),
     ('Car.setSpeed(50);', 'Car اسم الكلاس. الدالة تناديها على object: `c.setSpeed(50);`', 'oop_classobj')],
    0, {'t': 'compile', 'harness': _CAR.replace('%s', '@@'),
        'opts': ['c.setSpeed(c.getSpeed() + 10);', 'c.speed = c.getSpeed() + 10;', 'cout << c.setSpeed(50);', 'Car.setSpeed(50);']},
    code=_CAR % '// ?', en='Which statement is valid in main?')

trace('m31', 'o7', 3, 'وش يطبع؟',
      [('7 13', 'الـconstructor يحط 2 في كل خانة، واللوب يخليهم 2 و 3 و 4. بعدين list[1] = 3 + 4 = 7. والمجموع 2 + 7 + 4 = 13.', None),
       ('3 5', '`Item list[3];` تشغّل الـconstructor لكل خانة، فالكل يبدأ من 2 مو من 0.', 'oop_ctor_auto'),
       ('3 9', '`list[1].add(list[2].getQty())` زادت list[1] أربع.', 'oop_which_obj'),
       ('9 17', 'i تبدأ من 0، فـlist[0] ما يزيد عليها شي.', 'loop_bound')],
      0, {'t': 'out'},
      code='class Item {\nprivate:\n  int qty;\npublic:\n  Item();\n  void add(int n);\n  int getQty();\n};\nItem::Item() {\n  qty = 2;\n}\nvoid Item::add(int n) {\n  qty = qty + n;\n}\nint Item::getQty() {\n  return qty;\n}\nint main() {\n  Item list[3];\n  int total = 0;\n  for (int i = 0; i < 3; i++)\n    list[i].add(i);\n  list[1].add(list[2].getQty());\n  for (int i = 0; i < 3; i++)\n    total = total + list[i].getQty();\n  cout << list[1].getQty() << " " << total;\n}')

WORKER_X = """#include <iostream>
#include <string>
using namespace std;
class Worker {
private:
  string name;
  int hours;
  float rate;
public:
  Worker();
  void setInfo(string n, int h, float r);
  float pay();
  void showInfo();
};
Worker::Worker() {
  name = "";
  hours = 0;
  rate = 0;
}
void Worker::setInfo(string n, int h, float r) {
  name = n;
  hours = h;
  rate = r;
}
float Worker::pay() {
  return hours * rate;
}
void Worker::showInfo() {
  cout << name << "\\t" << hours << "\\t" << rate << "\\t" << pay() << endl;
}
int main() {
  Worker list[50];
  int n, h;
  string name;
  float r, total = 0;
  cout << "How many workers: ";
  cin >> n;
  for (int i = 0; i < n; i++) {
    cout << "Enter name: ";
    cin >> name;
    cout << "Enter hours: ";
    cin >> h;
    cout << "Enter rate: ";
    cin >> r;
    list[i].setInfo(name, h, r);
  }
  cout << "Name\\tHours\\tRate\\tPay" << endl;
  for (int i = 0; i < n; i++) {
    list[i].showInfo();
    total = total + list[i].pay();
  }
  cout << "Total pay: " << total;
  return 0;
}"""
write('m33', 'o8', 3, 'اكتب كلاس Worker حسب الجدولين. و main تقرا عدد العمال وبياناتهم، وتعرضهم، وتطبع مجموع الأجور.',
      'Write a C++ program to create a class Worker with the following specification. In main, read the number of workers (50 at most), read the data of each worker, display all of them, then print the total pay. (10 marks)',
      'How many workers: 2\nEnter name: Ahmed\nEnter hours: 40\nEnter rate: 50\nEnter name: Sara\nEnter hours: 30\nEnter rate: 62.5\nName    Hours   Rate    Pay\nAhmed   40      50      2000\nSara    30      62.5    1875\nTotal pay: 3875',
      WORKER_X,
      ['الكلاس: البيانات تحت `private:` والدوال تحت `public:`، و `;` بعد القوس',
       'الـconstructor بدون نوع رجوع، ويحط قيم بداية',
       'setInfo و showInfo برا الكلاس، وقبل كل اسم `Worker::`',
       'pay نوعها `float` وترجّع `hours * rate`',
       'مصفوفة `Worker list[50];`، وتقرا العدد',
       'لوب يقرا في متغيرات عادية، بعدين `list[i].setInfo(name, h, r);`',
       'لوب يعرض كل عامل، ويجمع `list[i].pay()`، والمجموع ينطبع بعد اللوب'],
      ['oop_write', 'oop_scope', 'oop_array', 'oop_private', 'oop_ctor_rule'],
      {'t': 'run', 'stdin': '2\nAhmed\n40\n50\nSara\n30\n62.5\n',
       'out': 'How many workers: Enter name: Enter hours: Enter rate: Enter name: Enter hours: Enter rate: Name\tHours\tRate\tPay\nAhmed\t40\t50\t2000\nSara\t30\t62.5\t1875\nTotal pay: 3875'},
      marks=[2, 1, 2, 1, 1, 2, 1],
      spec={'name': 'Worker',
            'private': [('name', 'string'), ('hours', 'integer'), ('rate', 'float')],
            'public': [('Worker()', 'Default constructor.'),
                       ('setInfo(string n, int h, float r)', 'Function to set the values of name, hours and rate.'),
                       ('pay()', 'Function to calculate hours * rate with float return type.'),
                       ('showInfo()', 'Function to display name, hours, rate and pay on the screen.')]},
      explain='1. **الكلاس:** انقل الجدولين مثل ما هم.\n2. **main ما توصل للـprivate:** فتقرا الاسم والساعات والأجر في متغيرات عادية، وترسلها لـ`setInfo`.\n3. **المجموع:** `list[i].pay()` ترجّع رقم، فتقدر تجمعه في total.',
      note='المسافات بين الأعمدة ما تفرق. المهم الترتيب والقيم.')

BANKS['mock'] = BANKS['mock'] + ['m21', 'm30', 'm23', 'm31', 'm33']

# ───────────────────────────── تمارين داخل الشرح ─────────────────────────────
# Exam-style writing inside the explanation, plus checkpoints.

mcq('o1_uml', 'o1', 1, 'في الـUML، وش يعني السطر `- balance: float`؟',
    [('attribute اسمه balance نوعه float، وهو private', '`-` تعني private، والسطر في طبقة الـattributes: الاسم ثم `:` ثم النوع.', None),
     ('attribute اسمه balance نوعه float، وهو public', '`+` هي اللي تعني public. و `-` تعني private.', 'oop_uml'),
     ('دالة اسمها balance ترجّع float', 'الدالة فيها أقواس، مثل `+ getBalance(): float`.', 'oop_uml'),
     ('متغير قيمته سالبة اسمه balance', '`-` في الـUML مو علامة سالب، هي رمز private.', 'oop_uml')],
    0, {'t': 'manual', 'why': 'UML notation from slides 13-14 (not code)'})

_PERSON = 'class Person {\nprivate:\n  string name;\n  int dateOfBirth;\n  char gender;\npublic:\n  string email;\n  int calculateAge();\n};'
_P39 = '#include <iostream>\n#include <string>\nusing namespace std;\n' + _PERSON + '\nint main() {\n  Person p1;\n  %s\n}'
table('o2_person', 'o2', 1, 'تمرين الشرائح: على كلاس Person، أي سطر يصح نكتبه في main؟',
      _PERSON + '\nint main() {\n  Person p1;\n  // ?\n}',
      [('`p1.name = "Norah";`', ['نعم', 'لا'], 'لا', 'name تحت private.'),
       ('`p1.dateOfBirth = 1998;`', ['نعم', 'لا'], 'لا', 'dateOfBirth تحت private.'),
       ("`p1.gender = 'F';`", ['نعم', 'لا'], 'لا', 'gender تحت private.'),
       ('`p1.email = "norah@hotmail.com";`', ['نعم', 'لا'], 'نعم', 'email تحت public.'),
       ('`p1.calculateAge();`', ['نعم', 'لا'], 'نعم', 'calculateAge دالة public.')],
      {'t': 'compile_rows', 'rows': [_P39 % 'p1.name = "Norah";', _P39 % 'p1.dateOfBirth = 1998;', _P39 % "p1.gender = 'F';",
                                      _P39 % 'p1.email = "norah@hotmail.com";', _P39 % 'p1.calculateAge();']},
      src='الكلاسات ش39', en='Identify whether the following statements are valid or invalid according to the following class.')

ACCOUNT_FULL = '''#include <iostream>
using namespace std;
class Account {
private:
  int number;
  float balance;
public:
  Account();
  Account(int n, float b);
  void setNumber(int n);
  void setBalance(float b);
  int getNumber();
  float getBalance();
  void deposit(float amount);
  void withdraw(float amount);
};
Account::Account() {
  number = 0;
  balance = 0.0;
}
Account::Account(int n, float b) {
  number = n;
  balance = b;
}
void Account::deposit(float amount) {
  balance = balance + amount;
}
void Account::withdraw(float amount) {
  if (balance >= amount)
    balance = balance - amount;
}
void Account::setNumber(int n) {
  number = n;
}
void Account::setBalance(float b) {
  balance = b;
}
int Account::getNumber() {
  return number;
}
float Account::getBalance() {
  return balance;
}
int main() {
  Account account1;
  Account account2(111, 6200);
  account1.setNumber(112);
  account1.setBalance(4600);
  account1.withdraw(200);
  account2.deposit(550);
  cout << "Account1 balance: " << account1.getBalance() << endl;
  cout << "Account2 balance: " << account2.getBalance();
}'''
write('o8_w1', 'o8', 3, 'تمرين الشرائح: اكتب كلاس Account حسب الـUML كامل. فيه constructor افتراضي، و constructor ياخذ قيم، و deposit تزيد الرصيد، و withdraw تنقصه إذا يكفي، و setter و getter لكل attribute. وفي main جرّب الاثنين.',
      'Create a C++ class called Account based on the UML. The class should have a default constructor that initializes attributes to default values and another constructor that initializes attributes to given values, a function deposit that adds to the balance, a function withdraw that reduces the balance, and setters and getters for each attribute. In main, test both constructors and the class capabilities.',
      'Account1 balance: 4400\nAccount2 balance: 6750',
      ACCOUNT_FULL,
      ['number و balance تحت private، وكل الدوال تحت public', 'الـconstructorين بدون نوع رجوع، والافتراضي يصفّر', 'withdraw تسحب بس إذا `balance >= amount`', 'setter و getter لكل attribute (أربع دوال)', 'كل تعريف برا الكلاس فيه `Account::`', 'main تسوي account1 بدون قيم و account2 بقيم، وتجرّب الدوال'],
      ['oop_write', 'oop_ctor_rule', 'oop_scope', 'oop_getset'],
      {'t': 'run', 'stdin': '', 'out': 'Account1 balance: 4400\nAccount2 balance: 6750'},
      uml=['Account', ['- number: int', '- balance: float'], ['+ Account()', '+ Account(int n, float b)', '+ deposit(float amount): void', '+ withdraw(float amount): void']],
      src='الكلاسات ش61 لين 63',
      explain='1. **الكلاس:** من الـUML، اللي قدامه `-` تحت private، واللي قدامه `+` تحت public. والـsetters والـgetters طلبها نص السؤال، فضيفها.\n2. **الـconstructors:** الافتراضي يحط 0، والثاني ينسخ n و b.\n3. **التعريفات:** deposit تجمع، و withdraw تطرح بس إذا الرصيد يكفي، وكل setter و getter سطر واحد.\n4. **main:** نفس أرقام ش63: account1 رصيده 4600 ويسحب 200، و account2 رصيده 6200 ويودع 550.')

RECT_X = """#include <iostream>
using namespace std;
class Rectangle {
private:
  float width;
  float length;
public:
  void readData();
  float area();
  float perimeter();
  void showData();
};
void Rectangle::readData() {
  cout << "Enter width: ";
  cin >> width;
  cout << "Enter length: ";
  cin >> length;
}
float Rectangle::area() {
  return width * length;
}
float Rectangle::perimeter() {
  return 2 * (width + length);
}
void Rectangle::showData() {
  cout << "Width: " << width << endl;
  cout << "Length: " << length << endl;
  cout << "Area: " << area() << endl;
  cout << "Perimeter: " << perimeter() << endl;
}
int main() {
  Rectangle r;
  r.readData();
  r.showData();
  return 0;
}"""
write('o3_x', 'o3', 2, 'سؤال بأسلوب الفاينل: اكتب برنامج فيه كلاس Rectangle حسب الجدولين، و main تسوي object وتنادي دواله.',
      'Write a C++ program to create a class Rectangle with the following specification. In main, create an object and call its methods. (8 marks)',
      'Enter width: 2.5\nEnter length: 4\nWidth: 2.5\nLength: 4\nArea: 10\nPerimeter: 13',
      RECT_X,
      ['width و length تحت `private:`، والأربع دوال تحت `public:`، و `;` بعد الكلاس',
       'كل تعريف برا الكلاس: النوع ثم `Rectangle::` ثم اسم الدالة',
       'area و perimeter نوعهم float وفيهم `return`، والمحيط `2 * (width + length)`',
       'showData تنادي `area()` و `perimeter()` بدون نقطة',
       'main: `Rectangle r;` ثم `r.readData();` و `r.showData();`'],
      ['oop_write', 'oop_scope', 'oop_which_obj', 'oop_semicolon'],
      {'t': 'run', 'stdin': '2.5\n4\n', 'out': 'Enter width: Enter length: Width: 2.5\nLength: 4\nArea: 10\nPerimeter: 13'},
      spec={'name': 'Rectangle',
            'private': [('width', 'float'), ('length', 'float')],
            'public': [('readData()', 'Function to accept values for width and length.'),
                       ('area()', 'Function to calculate width * length with float return type.'),
                       ('perimeter()', 'Function to calculate 2 * (width + length) with float return type.'),
                       ('showData()', 'Function to display the width, length, area and perimeter on the screen.')]},
      explain='نفس قالب سؤال student في فاينل 411: جدول private، وجدول دوال، و sample run. امش بالترتيب: الكلاس، بعدين تعريف كل دالة برا بـ`Rectangle::`، بعدين main. والرسائل (Enter width: وغيرها) انسخها من الـsample run.',
      marks=[2, 2, 2, 1, 1])

CLOCK_X = """#include <iostream>
using namespace std;
class Clock {
private:
  int hour;
  int min;
  int sec;
public:
  void setTime(int h, int m, int s);
  int getHours();
  void printTime();
};
void Clock::setTime(int h, int m, int s) {
%s
}
int Clock::getHours() {
%s
}
void Clock::printTime() {
%s
}
int main() {
  Clock myClock;
  myClock.setTime(3, 15, 5);
  myClock.printTime();
  cout << endl;
  myClock.setTime(25, 70, 30);
  myClock.printTime();
  cout << endl << "Hours: " << myClock.getHours();
}"""
_SET_BODY = '  if (h >= 0 && h < 24)\n    hour = h;\n  else\n    hour = 0;\n  if (m >= 0 && m < 60)\n    min = m;\n  else\n    min = 0;\n  if (s >= 0 && s < 60)\n    sec = s;\n  else\n    sec = 0;'
_PRINT_BODY = '  if (hour < 10)\n    cout << "0";\n  cout << hour << ":";\n  if (min < 10)\n    cout << "0";\n  cout << min << ":";\n  if (sec < 10)\n    cout << "0";\n  cout << sec;'
write('o4_x', 'o4', 2, 'سؤال بأسلوب فاينل 2018: الكلاس و main جاهزين. كمّل الكود الناقص (جسم setTime و getHours و printTime) عشان يطلع نفس الـoutput.',
      'Complete the missing code in the program below. Any value out of range is set to 0, and the time is printed as hh:mm:ss. (6 marks)',
      '03:15:05\n00:00:30\nHours: 0',
      CLOCK_X % (_SET_BODY, '  return hour;', _PRINT_BODY),
      ['setTime: كل attribute له if و else، واللي برا مداه يصير 0',
       'الشرط بـ`&&`: `h >= 0 && h < 24`، والدقايق والثواني أقل من 60',
       'getHours فيها `return hour;`',
       'printTime تطبع "0" قبل أي رقم أقل من 10، وبينهم `:`'],
      ['oop_getset', 'range_and', 'oop_scope'],
      {'t': 'run', 'stdin': '', 'out': '03:15:05\n00:00:30\nHours: 0'},
      code=CLOCK_X % ('  // ...............', '  // ...............', '  // ...............'),
      explain='هذا مثال Clock من الشرائح (ش78 و 80 و 81) بشكل سؤال 2018: setTime هي الـsetter اللي يحمي البيانات (25 و 70 صاروا 0)، و getHours هو الـgetter، و printTime دالة الطباعة.',
      marks=[2, 1, 1, 2])

trace('o6_q4', 'o6', 2, 'وش يطبع؟',
      [('23:30:15\n0:30:15', 'getCopy رجّعت نسخة من c2 وانحطت في c1. بعدها c2 زادت ساعة (24 تصير 0)، و c1 ما تتأثر.', None),
       ('0:30:15\n0:30:15', 'c1 أخذت نسخة قبل ما c2 تتغيّر، فتبقى 23.', 'oop_copy'),
       ('1:0:0\n0:30:15', '`c1 = c2.getCopy();` نسخت وقت c2 في c1.', 'oop_copy'),
       ('23:30:15\n24:30:15', 'incrementHours تفحص: 24 أكبر من 23، فتصير 0.', 'calc')],
      0, {'t': 'out'},
      code='class Clock {\nprivate:\n  int hour, min, sec;\npublic:\n  Clock(int h, int m, int s);\n  Clock getCopy();\n  void incrementHours();\n  void printTime();\n};\nClock::Clock(int h, int m, int s) {\n  hour = h;\n  min = m;\n  sec = s;\n}\nClock Clock::getCopy() {\n  Clock c(hour, min, sec);\n  return c;\n}\nvoid Clock::incrementHours() {\n  hour++;\n  if (hour > 23)\n    hour = 0;\n}\nvoid Clock::printTime() {\n  cout << hour << ":" << min << ":" << sec << endl;\n}\nint main() {\n  Clock c1(1, 0, 0);\n  Clock c2(23, 30, 15);\n  c1 = c2.getCopy();\n  c2.incrementHours();\n  c1.printTime();\n  c2.printTime();\n}',
      src='مبني على getCopy في الشرائح (ش85)')
