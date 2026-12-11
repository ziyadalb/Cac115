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
     ('compile error، لأن Box ما فيه constructor', 'بدون constructor المترجم يسوي واحد فاضي، و `Box b;` تمشي.', 'oop_ctor_rule')],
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
mcq('o4_q1', 'o4', 1, 'عشان نطبع قيمة الـattribute حق الـobject، نكتب:',
    [('cout << s.value;', 'value تحت private، فـmain ما تقدر تقراها.', 'oop_private'),
     ('cout << s.getValue();', 'الطريق الوحيد من main: الـgetter لأنه public.', None),
     ('~Both (a) and (b) are correct.', '(a) غلط لأن value private.', 'oop_private'),
     ('~None of the above.', '(b) صحيحة: الـgetter يرجّع القيمة.', 'oop_getset')],
    1, {'t': 'compile', 'harness': (SOMETHING % 'private').replace('Something s(7);', 'Something s(7);\n  @@'),
        'opts': ['cout << s.value;', 'cout << s.getValue();', None, None], 'meta': {2: 'both:0,1', 3: 'none'}},
    code=SOMETHING % 'private', src='فاينل 422 (نموذج 7)', en="To print object's attribute value, we write:",
    explain='قارن هالسؤال بالجاي: نفس الكود بالضبط، بس كلمة وحدة تغيّرت (private صارت public)، فتغيّر الجواب.')

mcq('o4_q2', 'o4', 2, 'نفس السؤال، بس هالمرة value تحت **public**:',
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
      [('2 10 2', 'كل عنصر بدأ بـ1 من الـconstructor، و b[1] صار 5. بعدين اللوب ضاعف الكل.', None),
       ('0 10 0', '`Box b[3];` تشغّل `Box()` لكل عنصر، فكلهم يبدون بـ1.', 'oop_ctor_auto'),
       ('2 5 2', 'اللوب يضاعف كل العناصر، حتى b[1].', 'calc'),
       ('1 10 1', 'اللوب يضاعف كل العناصر.', 'calc')],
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
      'Write a C++ program to create a class student with the following specification.\n'
      'Private members of class student: id (integer), name (string), English, math, science (integer).\n'
      'Public member function of class student:\n'
      'student(): Default constructor.\n'
      'Take_data(): Function to accept values for id, name, English, math and science.\n'
      'Show_data(): Function to display all the data members on the screen.\n'
      'total(): Function to calculate English + math + science with integer return type.',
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
      note='المسافات بين الأعمدة ما تفرق، المهم الترتيب والقيم. و `\\t` تسوي مسافة جدول.',
      explain='1. **الكلاس:** نقلت جدول الـprivate كما هو (id و name والثلاث درجات)، والأربع دوال تحت public.\n'
              '2. **الـconstructor:** default، يصفّر كل شي.\n'
              '3. **التعريفات:** Take_data تقرا بنفس رسائل الـsample run. و total ترجّع المجموع. و Show_data تطبع سطر الطالب وتنادي total() جواها.\n'
              '4. **main:** يسأل عن العدد، لوب يقرا كل طالب، يطبع العنوان، لوب يعرض كل طالب.\n'
              'حل المفتاح سمّى الدالة ctotal وسوّى `student obj[n]` و n من المستخدم. الأسلم: نفس اسم الدالة اللي في السؤال (total)، ومصفوفة بحجم ثابت.')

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

RECT_MODEL = '''#include <iostream>
using namespace std;
class Rectangle {
private:
  float width;
  float length;
public:
  Rectangle(float w, float l);
  float calculateArea();
  float calculatePerimeter();
  void print();
};
Rectangle::Rectangle(float w, float l) {
  width = w;
  length = l;
}
float Rectangle::calculateArea() {
  return length * width;
}
float Rectangle::calculatePerimeter() {
  return 2 * (length + width);
}
void Rectangle::print() {
  cout << "The area is " << calculateArea() << endl;
  cout << "The perimeter is " << calculatePerimeter();
}
int main() {
  Rectangle r(2.5, 4);
  r.print();
  return 0;
}'''

write('o8_q3', 'o8', 2, 'اكتب كلاس Rectangle حسب الـUML، وفيه constructor ياخذ العرض والطول. وفي main سوّ مستطيل عرضه 2.5 وطوله 4 واطبع.',
      'Create a class Rectangle based on the UML: - width: float, - length: float, + Rectangle(float w, float l), + calculateArea(): float, + calculatePerimeter(): float, + print(): void. In main, create a rectangle (width 2.5, length 4) and print its area and perimeter.',
      'The area is 10\nThe perimeter is 13',
      RECT_MODEL,
      ['`width` و `length` تحت private ونوعهم float',
       'الـconstructor بدون نوع رجوع، ويحط الباراميترات في الـattributes',
       'المحيط `2 * (length + width)`، مو الغلط اللي في الشرائح',
       'print تنادي calculateArea و calculatePerimeter بدون نقطة',
       'كل تعريف برا الكلاس فيه `Rectangle::`'],
      ['oop_write', 'oop_scope', 'oop_ctor_rule'],
      {'t': 'run', 'stdin': '', 'out': 'The area is 10\nThe perimeter is 13'},
      src=None)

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
      'Write a C++ program to create a class bank with members: account, balance, cash, withdraw and name and for methods: input, display, input1 and credit. Also create an object and call the methods display.',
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
  cout << "ID: " << id << ", Name: " << studentname << ", Grade: " << grade << endl;
}
int main() {
  Student s1;
  Student s2(441105, "Sara", 'A');
  s1.display();
  s2.display();
  return 0;
}'''

write('ob3', 'o8', 2, 'اكتب كلاس Student فيه id و studentname و grade، وconstructor بدون باراميترات، وconstructor بباراميترات، ودالة display.',
      'Write a c++ program to create a class Student with student id, studentname, grade as attributes and create constructor, constructor with parameters and display method.',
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

_ACC_FILL = ('class Account {\nprivate:\n  int number;\n  float balance;\npublic:\n  Account(int n, float b);\n  float getBalance();\n};\n'
             'Account::Account(int n, float b) {\n  number = n;\n  %s\n}\nfloat Account::getBalance() {\n  return balance;\n}')
fill('ob7', 'o5', 1, 'كمّل الـconstructor: السطر الناقص يحط الرصيد.',
     _ACC_FILL % '______________', 'balance = b;', [],
     ['الـattribute على اليسار والباراميتر على اليمين', 'ما تكتب نوع قبلها (`float balance = b;` تسوي متغير جديد محلي)'],
     ['oop_ctor_rule', 'oop_shadow'],
     {'t': 'fill', 'template': _ACC_FILL % '@@' + '\nint main() {\n  Account a(5, 250.5);\n  cout << a.getBalance();\n}', 'cases': [('', '250.5')]})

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

bank('obank', ['ob1', 'ob6', 'ob9', 'ob7', 'ob12', 'ob8', 'ob10', 'ob11', 'ob5', 'ob4', 'o8_q3', 'ob3', 'ob2'])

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

_CAR = 'class Car {\nprivate:\n  int speed;\npublic:\n  string model;\n  void setSpeed(int s);\n  int getSpeed();\n};'
mcq('m22', 'o2', 1, 'على هالكلاس، أي سطر في main يطلع compile error؟',
    [('c.model = "Camry";', 'model تحت public.', 'oop_private'),
     ('c.setSpeed(120);', 'setSpeed دالة public.', 'oop_private'),
     ('cout << c.speed;', 'speed تحت private، فـmain ما تقراها.', None),
     ('cout << c.getSpeed();', 'getSpeed دالة public.', 'oop_private')],
    2, {'t': 'compile_fail_one', 'harness': '#include <iostream>\n#include <string>\nusing namespace std;\n' + _CAR + '\nint main() {\n  Car c;\n  @@\n}',
        'opts': ['c.model = "Camry";', 'c.setSpeed(120);', 'cout << c.speed;', 'cout << c.getSpeed();']},
    code=_CAR)

trace('m23', 'o6', 2, 'وش يطبع؟',
      [('15 10', 'b أخذ نسخة (5). a صارت 15، و b صارت 5 × 2 = 10.', None),
       ('15 30', 'b انسخت قبل ما a تزيد، فـb = 5 × 2.', 'oop_copy'),
       ('10 10', 'a = 5 + 10 = 15.', 'calc'),
       ('15 5', 'b.value انضربت في 2.', 'calc')],
      0, {'t': 'out'},
      code='class Score {\npublic:\n  int value;\n};\nint main() {\n  Score a, b;\n  a.value = 5;\n  b = a;\n  a.value = a.value + 10;\n  b.value = b.value * 2;\n  cout << a.value << " " << b.value;\n}')

_STU = ('class Student {\nprivate:\n  int id;\npublic:\n  Student();\n  void setId(int i);\n  void display();\n};\n'
        'Student::Student() {\n  id = 0;\n}\nvoid Student::setId(int i) {\n  id = i;\n}\nvoid Student::display() {\n  cout << id << " ";\n}\n'
        'int main() {\n  Student list[4];\n  for (int i = 0; i < 4; i++)\n    list[i].setId(i + 1);\n  for (int i = 0; i < 4; i++)\n    %s\n}')
fill('m24', 'o7', 1, 'كمّل السطر: اطبع كل الطلاب بنداء display على كل object.',
     _STU % '______________', 'list[i].display();', [],
     ['`list[i]` يختار الطالب', 'النقطة بعد الأقواس ثم `display()`'],
     ['oop_array', 'oop_dot'],
     {'t': 'fill', 'template': _STU % '@@', 'cases': [('', '1 2 3 4')]})

BOOK_MODEL = '''#include <iostream>
#include <string>
using namespace std;
class Book {
private:
  string title;
  float price;
public:
  Book(string t, float p);
  float getPrice();
  void display();
};
Book::Book(string t, float p) {
  title = t;
  price = p;
}
float Book::getPrice() {
  return price;
}
void Book::display() {
  cout << title << ": " << price << " SR" << endl;
}
int main() {
  Book b("C++", 75.5);
  b.display();
  cout << "Price: " << b.getPrice();
  return 0;
}'''
write('m25', 'o8', 2, 'اكتب كلاس Book فيه title و price (private)، وconstructor ياخذهم، و getPrice، و display. وفي main سوّ كتاب واطبعه.',
      'Write a class Book with private title and price, a constructor that takes both, getPrice() and display(). In main, create a book and print it.',
      'C++: 75.5 SR\nPrice: 75.5',
      BOOK_MODEL,
      ['title و price تحت private', 'الـconstructor بدون نوع رجوع، وباراميتراته بأسماء مختلفة', 'getPrice ترجّع price', 'كل تعريف برا الكلاس فيه `Book::`', 'main تسوي الكتاب بقيمتين وتنادي الدوال'],
      ['oop_write', 'oop_scope', 'oop_getset'],
      {'t': 'run', 'stdin': '', 'out': 'C++: 75.5 SR\nPrice: 75.5'})

BANKS['mock'] = BANKS['mock'] + ['m21', 'm22', 'm23', 'm24', 'm25']

# ───────────────────────────── تمارين داخل الشرح ─────────────────────────────
# Slide code the student writes at the point it is taught, plus checkpoints.

mcq('o1_uml', 'o1', 1, 'في الـUML، وش يعني السطر `- balance: float`؟',
    [('attribute اسمه balance نوعه float، وهو private', '`-` تعني private، والسطر في طبقة الـattributes: الاسم ثم `:` ثم النوع.', None),
     ('attribute اسمه balance نوعه float، وهو public', '`+` هي اللي تعني public. و `-` تعني private.', 'oop_uml'),
     ('دالة اسمها balance ترجّع float', 'الدالة فيها أقواس، مثل `+ getBalance(): float`.', 'oop_uml'),
     ('متغير قيمته سالبة اسمه balance', '`-` في الـUML مو علامة سالب، هي رمز private.', 'oop_uml')],
    0, {'t': 'manual', 'why': 'UML notation from slides 13-14 (not code)'})

write('o1_w1', 'o1', 1, 'اكتب كلاس Course من هالـUML.',
      'Write class Course based on the UML: + courseName: string, + hours: int.',
      None,
      'class Course {\npublic:\n  string courseName;\n  int hours;\n};',
      ['كلمة `class` صغيرة، بعدها اسم الكلاس', '`+` في الـUML يعني تكتبها تحت `public:`', 'كل attribute: النوع ثم الاسم ثم `;`', '`;` بعد قوس الكلاس الأخير'],
      ['oop_semicolon', 'oop_uml', 'oop_write'],
      {'t': 'run_with', 'template': '@@\nint main() {\n  Course c;\n  c.courseName = "X";\n  c.hours = 1;\n  cout << c.courseName << c.hours;\n}', 'out': 'X1'},
      code='Course\n+ courseName: string\n+ hours: int', src='الكلاسات ش26 و 29')

write('o1_w2', 'o1', 1, 'اكتب main: سوّ objectين course1 و course2 من Course، وعطهم القيم، واطبعهم مثل الـsample run.',
      'In main, create two Course objects. Set course1 to "CSC 115" with 3 hours and course2 to "CSC 111" with 4 hours, then print them.',
      'CSC 115 has 3 hours.\nCSC 111 has 4 hours.',
      'int main() {\n  Course course1, course2;\n  course1.courseName = "CSC 115";\n  course1.hours = 3;\n  course2.courseName = "CSC 111";\n  course2.hours = 4;\n  cout << course1.courseName << " has " << course1.hours << " hours." << endl;\n  cout << course2.courseName << " has " << course2.hours << " hours.";\n}',
      ['`Course course1, course2;` مثل تعريف المتغيرات', 'كل قيمة تنحط بالنقطة: `course1.hours = 3;`', 'الطباعة تاخذ القيم من الـobject بالنقطة', 'كل object يتعامل مع صناديقه هو'],
      ['oop_dot', 'oop_classobj'],
      {'t': 'run_with', 'template': 'class Course {\npublic:\n  string courseName;\n  int hours;\n};\n@@', 'out': 'CSC 115 has 3 hours.\nCSC 111 has 4 hours.'},
      code='class Course {\npublic:\n  string courseName;\n  int hours;\n};', src='الكلاسات ش30')

_PERSON = 'class Person {\nprivate:\n  string name;\n  int dateOfBirth;\n  char gender;\npublic:\n  string email;\n  int calculateAge();\n};'
write('o2_w1', 'o2', 1, 'اكتب كلاس Person من هالـUML.',
      'Write class Person based on the UML.',
      None, _PERSON,
      ['اللي قدامه `-` تحت `private:`', 'اللي قدامه `+` تحت `public:`', 'الدالة تنكتب prototype: `int calculateAge();`', '`;` بعد قوس الكلاس'],
      ['oop_uml', 'oop_private', 'oop_semicolon'],
      {'t': 'run_with', 'template': '@@\nint Person::calculateAge() { return 0; }\nint main() {\n  Person p;\n  p.email = "a";\n  cout << p.email << p.calculateAge();\n}', 'out': 'a0'},
      code='Person\n- name: string\n- dateOfBirth: int\n- gender: char\n+ email: string\n+ calculateAge(): int', src='الكلاسات ش39')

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

_COURSE33 = 'class Course {\npublic:\n  string courseName;\n  int hours;\n  void inputDataFromKeyboard();\n  void display();\n};\nvoid Course::display() {\n  cout << courseName << " has " << hours << " hours." << endl;\n}'
write('o3_w1', 'o3', 2, 'اكتب تعريف `inputDataFromKeyboard` برا الكلاس: تسأل عن اسم المادة وساعاتها وتقراهم. بعدين اكتب main: course1 و course2، كل واحد تقرا بياناته وتعرضه.',
      'Define inputDataFromKeyboard() outside the class to read the course name and hours. Then write main: create course1 and course2, read each one and display it.',
      'Enter course name: CSC115\nEnter course hours: 3\nCSC115 has 3 hours.\nEnter course name: CSC111\nEnter course hours: 4\nCSC111 has 4 hours.',
      'void Course::inputDataFromKeyboard() {\n  cout << "Enter course name: ";\n  cin >> courseName;\n  cout << "Enter course hours: ";\n  cin >> hours;\n}\nint main() {\n  Course course1, course2;\n  course1.inputDataFromKeyboard();\n  course1.display();\n  course2.inputDataFromKeyboard();\n  course2.display();\n}',
      ['الترويسة `void Course::inputDataFromKeyboard()`', 'داخلها `cin >> courseName;` بدون نقطة: تقرا في الـobject اللي ناداها', 'في main كل نداء على object: `course1.inputDataFromKeyboard();`', 'نفس الدالة تنادى مرتين، كل مرة على object'],
      ['oop_scope', 'oop_which_obj', 'oop_dot'],
      {'t': 'run_with', 'template': _COURSE33 + '\n@@', 'stdin': 'CSC115\n3\nCSC111\n4\n',
       'out': 'Enter course name: Enter course hours: CSC115 has 3 hours.\nEnter course name: Enter course hours: CSC111 has 4 hours.'},
      code=_COURSE33, src='الكلاسات ش33 و 34',
      explain='الدالة نفسها مكتوبة مرة وحدة، بس كل نداء يعبّي صناديق object مختلف: `course1.inputDataFromKeyboard()` تقرا في course1، والثانية في course2.')

_RECT22 = 'class Rectangle {\nprivate:\n  float width;\n  float length;\npublic:\n  float calculateArea();\n  float calculatePerimeter();\n  void print();\n};'
write('o3_w2', 'o3', 2, 'عندك كلاس Rectangle من الشريحة 22. اكتب تعريف الدوال الثلاث برا الكلاس: المساحة، والمحيط الصح، و print تطبعهم.',
      'Define calculateArea(), calculatePerimeter() and print() outside the class Rectangle.',
      None,
      'float Rectangle::calculateArea() {\n  return length * width;\n}\nfloat Rectangle::calculatePerimeter() {\n  return 2 * (length + width);\n}\nvoid Rectangle::print() {\n  cout << "The area is " << calculateArea() << endl;\n  cout << "The perimeter is " << calculatePerimeter();\n}',
      ['كل ترويسة فيها نوع الرجوع ثم `Rectangle::`', 'المحيط `2 * (length + width)`، مو اللي في الشريحة', 'print تنادي `calculateArea()` و `calculatePerimeter()` بدون نقطة', 'الدوال توصل لـwidth و length حتى لو private'],
      ['oop_scope', 'oop_which_obj', 'oop_write'],
      {'t': 'run_with', 'template': _RECT22.replace('public:\n', 'public:\n  void setSize(float w, float l) { width = w; length = l; }\n') + '\n@@\nint main() {\n  Rectangle r;\n  r.setSize(2.5, 4);\n  r.print();\n}',
       'out': 'The area is 10\nThe perimeter is 13'},
      code=_RECT22, src='الكلاسات ش22')

_CLOCK82 = 'class Clock {\nprivate:\n  int hour, min, sec;\npublic:\n  void incrementHours();\n  void incrementMinutes();\n};\nvoid Clock::incrementHours() {\n  hour++;\n  if (hour > 23)\n    hour = 0;\n}'
write('o3_w3', 'o3', 2, 'في كلاس Clock، الدالة incrementHours جاهزة. اكتب incrementMinutes: تزيد الدقايق 1، وإذا صارت أكثر من 59 ترجعها 0 وتنادي incrementHours.',
      'Define incrementMinutes(): add one minute; if the minutes pass 59, set them to 0 and call incrementHours().',
      None,
      'void Clock::incrementMinutes() {\n  min++;\n  if (min > 59) {\n    min = 0;\n    incrementHours();\n  }\n}',
      ['الترويسة `void Clock::incrementMinutes()`', 'أقواس `{ }` بعد الـif لأن داخلها سطرين', 'تنادي `incrementHours();` بدون نقطة، فتشتغل على نفس الـobject'],
      ['oop_scope', 'oop_which_obj'],
      {'t': 'run_with', 'template': _CLOCK82.replace('public:\n', 'public:\n  void set(int h, int m) { hour = h; min = m; sec = 0; }\n  void show() { cout << hour << ":" << min; }\n')
                                    + '\n@@\nint main() {\n  Clock c;\n  c.set(23, 59);\n  c.incrementMinutes();\n  c.show();\n  cout << " ";\n  c.set(5, 10);\n  c.incrementMinutes();\n  c.show();\n}',
       'out': '0:0 5:11'},
      code=_CLOCK82, src='الكلاسات ش82')

_GETSET_MODEL = '''#include <iostream>
#include <string>
using namespace std;
class Course {
private:
  string courseName;
  int hours;
public:
  string getCourseName();
  int getHours();
  void setCourseName(string n);
  void setHours(int h);
};
string Course::getCourseName() {
  return courseName;
}
int Course::getHours() {
  return hours;
}
void Course::setCourseName(string n) {
  courseName = n;
}
void Course::setHours(int h) {
  hours = h;
}
int main() {
  Course course1, course2;
  course1.setCourseName("CSC115");
  course1.setHours(3);
  course2.setCourseName("CSC111");
  course2.setHours(4);
  cout << course1.getCourseName() << " has " << course1.getHours() << " hours." << endl;
  cout << course2.getCourseName() << " has " << course2.getHours() << " hours." << endl;
}'''
write('o4_w1', 'o4', 2, 'كمّل كلاس Course: اكتب getCourseName و setCourseName (الـprototype داخل الكلاس والتعريف برا). بعدين اكتب main الشريحة 50: course1 و course2 بالـsetters، واطبعهم بالـgetters.',
      'Add getCourseName() and setCourseName(string n) to class Course. Then in main, set two courses with the setters and print them with the getters.',
      'CSC115 has 3 hours.\nCSC111 has 4 hours.',
      _GETSET_MODEL,
      ['الـprototypes تحت `public:`: `string getCourseName();` و `void setCourseName(string n);`', 'الـgetter نوعه string وفيه `return courseName;`', 'الـsetter نوعه void وفيه `courseName = n;`', 'في main تستخدم الـsetters والـgetters، مو `course1.courseName`'],
      ['oop_getset', 'oop_private', 'oop_scope'],
      {'t': 'run', 'stdin': '', 'out': 'CSC115 has 3 hours.\nCSC111 has 4 hours.'},
      code='class Course {\nprivate:\n  string courseName;\n  int hours;\npublic:\n  int getHours();\n  void setHours(int h);\n  // add getCourseName and setCourseName\n};\nint Course::getHours() {\n  return hours;\n}\nvoid Course::setHours(int h) {\n  hours = h;\n}',
      src='الكلاسات ش49 و 50')

_SETTIME = 'void Clock::setTime(int h, int m, int s) {\n  if (h >= 0 && h < 24)\n    hour = h;\n  else\n    hour = 0;\n  if (m >= 0 && m < 60)\n    min = m;\n  else\n    min = 0;\n  if (s >= 0 && s < 60)\n    sec = s;\n  else\n    sec = 0;\n}'
_CLOCK78 = 'class Clock {\nprivate:\n  int hour, min, sec;\npublic:\n  void setTime(int h, int m, int s);\n  void printTime();\n};'
write('o4_w2', 'o4', 2, 'اكتب setTime لكلاس Clock: تاخذ h و m و s، وكل قيمة برا مداها تحط بدالها 0 (الساعة من 0 لين 23، والدقايق والثواني من 0 لين 59).',
      'Define setTime(int h, int m, int s). Any value out of its range (hours 0-23, minutes and seconds 0-59) is set to 0.',
      None, _SETTIME,
      ['الترويسة `void Clock::setTime(int h, int m, int s)`', 'كل attribute له if و else لحاله', 'الشرط فيه `&&`: من 0 وأقل من 24 (أو 60)', 'الـsetter نوعه void'],
      ['oop_getset', 'oop_scope', 'range_and'],
      {'t': 'run_with', 'template': _CLOCK78 + '\nvoid Clock::printTime() {\n  cout << hour << ":" << min << ":" << sec << endl;\n}\n@@\nint main() {\n  Clock c;\n  c.setTime(3, 48, 52);\n  c.printTime();\n  c.setTime(25, 30, 60);\n  c.printTime();\n}',
       'out': '3:48:52\n0:30:0'},
      code=_CLOCK78, src='الكلاسات ش78 و 79')

_COURSE59 = 'class Course {\nprivate:\n  string courseName;\n  int hours;\npublic:\n  Course();\n  Course(string n, int h);\n  void display();\n};'
write('o5_w1', 'o5', 2, 'اكتب الـconstructorين لكلاس Course: الأول بدون باراميترات يحط "***" و 0، والثاني ياخذ n و h ويحطهم.',
      'Define the default constructor (courseName "***", hours 0) and the constructor with parameters for class Course.',
      None,
      'Course::Course() {\n  courseName = "***";\n  hours = 0;\n}\nCourse::Course(string n, int h) {\n  courseName = n;\n  hours = h;\n}',
      ['ما فيه نوع رجوع قبل `Course::Course`، ولا حتى void', 'الاسم مرتين: `Course::Course`', 'الثاني: الـattribute على اليسار والباراميتر على اليمين'],
      ['oop_ctor_rule', 'oop_scope', 'oop_shadow'],
      {'t': 'run_with', 'template': _COURSE59 + '\nvoid Course::display() {\n  cout << courseName << " has " << hours << " hours." << endl;\n}\n@@\nint main() {\n  Course c1;\n  Course c2("CSC115", 3);\n  c1.display();\n  c2.display();\n}',
       'out': '*** has 0 hours.\nCSC115 has 3 hours.'},
      code=_COURSE59, src='الكلاسات ش59 و 60')

_ACC63 = ('class Account {\nprivate:\n  int number;\n  float balance;\npublic:\n  Account();\n  Account(int n, float b);\n  float getBalance();\n};\n'
          'Account::Account() {\n  number = 0;\n  balance = 0.0;\n}\nAccount::Account(int n, float b) {\n  number = n;\n  balance = b;\n}\nfloat Account::getBalance() {\n  return balance;\n}\n'
          'int main() {\n  %s\n  cout << account2.getBalance();\n}')
fill('o5_f1', 'o5', 1, 'اكتب سطر في main يسوي object اسمه account2، رقمه 111 ورصيده 6200، بالـconstructor اللي ياخذ قيم.',
     _ACC63 % '______________', 'Account account2(111, 6200);', [],
     ['اسم الكلاس ثم اسم الـobject', 'القيم بين أقواس بنفس ترتيب الباراميترات: الرقم ثم الرصيد', 'ما تكتب أنواع داخل الأقواس، ولا تنادي الـconstructor بنفسك'],
     ['oop_ctor_pick', 'oop_ctor_rule'],
     {'t': 'fill', 'template': _ACC63 % '@@', 'cases': [('', '6200')]},
     src='الكلاسات ش63')

_CLOCK86 = 'class Clock {\nprivate:\n  int hour, min, sec;\npublic:\n  Clock();\n  void setTime(int h, int m, int s);\n  void printTime();\n};'
write('o5_w2', 'o5', 2, 'اكتب الـdefault constructor لكلاس Clock بطريقتين: مرة تصفّر الثلاثة بنفسك، ومرة تنادي `setTime(0, 0, 0)`.',
      'Write the default constructor of class Clock in two ways: set the three attributes to 0, or call setTime(0, 0, 0).',
      None,
      'Clock::Clock() {\n  hour = 0;\n  min = 0;\n  sec = 0;\n}',
      ['ما فيه نوع رجوع', 'الطريقة الثانية تنادي setTime بدون نقطة، فتشتغل على نفس الـobject', 'الطريقتين يطلعون نفس النتيجة'],
      ['oop_ctor_rule', 'oop_which_obj'],
      {'t': 'run_with', 'template': _CLOCK86 + '\n' + _SETTIME + '\nvoid Clock::printTime() {\n  cout << hour << ":" << min << ":" << sec;\n}\n@@\nint main() {\n  Clock c;\n  c.printTime();\n}',
       'out': '0:0:0'},
      code=_CLOCK86, src='الكلاسات ش86 و 87', variants=['Clock::Clock() {\n  setTime(0, 0, 0);\n}'],
      explain='ونفس الفكرة للـconstructor اللي ياخذ قيم (ش87): `Clock::Clock(int h, int m, int s) { setTime(h, m, s); }`، فيستفيد من الفحص اللي في setTime.')

_CLOCK84 = 'class Clock {\nprivate:\n  int hour, min, sec;\npublic:\n  Clock(int h, int m, int s);\n  void makeCopy(Clock c);\n  void printTime();\n};'
write('o6_w1', 'o6', 2, 'اكتب makeCopy لكلاس Clock: تاخذ Clock اسمه c، وتنسخ ساعاته ودقايقه وثوانيه في الـobject اللي ناداها.',
      'Define makeCopy(Clock c) that copies the time of c into the calling object.',
      None,
      'void Clock::makeCopy(Clock c) {\n  hour = c.hour;\n  min = c.min;\n  sec = c.sec;\n}',
      ['الترويسة `void Clock::makeCopy(Clock c)`', 'على اليسار attributes الـobject اللي نادى (بدون نقطة)', 'على اليمين `c.hour`: صناديق النسخة المرسلة', 'تقدر تقرا `c.hour` لأنك داخل نفس الكلاس'],
      ['oop_which_obj', 'oop_copy', 'oop_scope'],
      {'t': 'run_with', 'template': _CLOCK84 + '\nClock::Clock(int h, int m, int s) {\n  hour = h;\n  min = m;\n  sec = s;\n}\nvoid Clock::printTime() {\n  cout << hour << ":" << min << ":" << sec;\n}\n@@\nint main() {\n  Clock c1(1, 2, 3);\n  Clock c2(3, 30, 15);\n  c1.makeCopy(c2);\n  c1.printTime();\n}',
       'out': '3:30:15'},
      code=_CLOCK84, src='الكلاسات ش84')

_CLOCK85 = 'class Clock {\nprivate:\n  int hour, min, sec;\npublic:\n  Clock();\n  Clock(int h, int m, int s);\n  Clock getCopy();\n  void printTime();\n};'
write('o6_w2', 'o6', 3, 'اكتب getCopy لكلاس Clock: ترجّع object جديد فيه نفس الوقت. (في main بنكتب `c1 = c2.getCopy();`)',
      'Define getCopy() that returns a new Clock with the same time. In main: c1 = c2.getCopy();',
      None,
      'Clock Clock::getCopy() {\n  Clock c(hour, min, sec);\n  return c;\n}',
      ['نوع الرجوع `Clock` قبل `Clock::getCopy()`', 'تسوي object محلي بالـconstructor: `Clock c(hour, min, sec);`', '`return c;` ترجّعه', 'في main `c1 = c2.getCopy();` تنسخ اللي رجع في c1'],
      ['oop_ctor_pick', 'oop_copy', 'oop_scope'],
      {'t': 'run_with', 'template': _CLOCK85 + '\nClock::Clock() {\n  hour = 0;\n  min = 0;\n  sec = 0;\n}\nClock::Clock(int h, int m, int s) {\n  hour = h;\n  min = m;\n  sec = s;\n}\nvoid Clock::printTime() {\n  cout << hour << ":" << min << ":" << sec;\n}\n@@\nint main() {\n  Clock c1;\n  Clock c2(3, 30, 15);\n  c1 = c2.getCopy();\n  c1.printTime();\n}',
       'out': '3:30:15'},
      code=_CLOCK85, src='الكلاسات ش85',
      explain='`Clock` في البداية نوع الرجوع، و `Clock::` يقول إنها دالة من كلاس Clock. وداخلها `Clock c(hour, min, sec);` تشغّل الـconstructor اللي ياخذ قيم، بقيم الـobject اللي نادى (c2).')

_EMP = ('class Employee {\nprivate:\n  string name;\n  int ID;\n  float salary;\npublic:\n  Employee();\n  void readInfo();\n  void printInfo();\n};\n'
        'Employee::Employee() {\n  name = "***";\n  ID = 0;\n  salary = 0.0;\n}\nvoid Employee::readInfo() {\n  cin >> name >> ID >> salary;\n}\n'
        'void Employee::printInfo() {\n  cout << name << " " << ID << " " << salary << endl;\n}')
write('o7_w1', 'o7', 2, 'عندك كلاس Employee جاهز. اكتب main: مصفوفة فيها 3 موظفين، ولوب يقرا بيانات كل واحد بـreadInfo، ولوب ثاني يطبعهم بـprintInfo.',
      'Write main: create an array of 3 Employee objects, read each one with readInfo() in a loop, then print them with printInfo() in another loop.',
      'Sara 111 6500\nAli 112 7000\nNora 113 8000\nSara 111 6500\nAli 112 7000\nNora 113 8000',
      'int main() {\n  Employee empArray[3];\n  for (int i = 0; i < 3; i++)\n    empArray[i].readInfo();\n  for (int i = 0; i < 3; i++)\n    empArray[i].printInfo();\n}',
      ['`Employee empArray[3];` تسوي 3 objects، وكل واحد يشتغل له `Employee()` لحاله', 'اللوب من 0 لين أقل من 3', '`empArray[i].readInfo();`: الرقم ثم النقطة ثم الدالة'],
      ['oop_array', 'loop_bound', 'oop_dot'],
      {'t': 'run_with', 'template': _EMP + '\n@@', 'stdin': 'Sara 111 6500\nAli 112 7000\nNora 113 8000\n',
       'out': 'Sara 111 6500\nAli 112 7000\nNora 113 8000'},
      code=_EMP, src='الكلاسات ش70 لين 72')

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
      code='Account\n- number: int\n- balance: float\n+ Account()\n+ Account(int n, float b)\n+ deposit(float amount): void\n+ withdraw(float amount): void',
      src='الكلاسات ش61 لين 63',
      explain='1. **الكلاس:** من الـUML، اللي قدامه `-` تحت private، واللي قدامه `+` تحت public. وأضفت الـsetters والـgetters لأن نص السؤال طلبها.\n2. **الـconstructors:** الافتراضي يحط 0، والثاني ينسخ n و b.\n3. **التعريفات:** deposit تجمع، و withdraw تطرح بس إذا الرصيد يكفي، وكل setter وgetter سطر واحد.\n4. **main:** نفس الشريحة 63: account1 = 4600 - 200 = 4400، و account2 = 6200 + 550 = 6750.')
