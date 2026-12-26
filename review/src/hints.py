# -*- coding: utf-8 -*-
"""The second hint of every writing question: the shape of the answer with the main lines left out.

HINTS[question id] = (skeleton, {line number: note})

The first hint is the question's own `explain` (how to think about it). In a skeleton, `...` stands for what
the student still has to write, and its note says in words what goes there. tools/verify.py checks that every
other line is in the model answer, in the same order.
"""

HINTS = {
# ───────────────────────────── التكرار ─────────────────────────────
'r5_x': ("""int n, fact = 1;
cout << "Enter a positive number: ";
cin >> n;
while (...) {
    ...
}
cout << n << "! = ";
for (...) {
    ...
}
cout << " = " << fact;""",
         {1: '`fact` من 1، لأنها ضرب', 4: 'ما دام الرقم غلط: مو موجب', 5: 'أعد السؤال والقراءة',
          8: 'ينزل من n لين 1', 9: 'اضرب، واطبع i، ومعه x إذا باقي أرقام'}),

'r6_x': ("""char code;
int num;
float due, total = 0;
do {
    ...
    cin >> code;
    if (code != 'X' && code != 'x') {
        ...
        switch (code) {
            case 'F': due = 1500 * num; break;
            ...
        }
        cout << "Due amount = " << due << endl;
        ...
    }
} while (...);
cout << "Total = " << total;""",
         {5: 'اطبع القائمة، واسأل عن الرمز', 8: 'اسأل عن عدد الركاب واقراه', 11: 'باقي الحالات، و `default` للغلط',
          14: 'زِد المبلغ على المجموع', 16: 'يعيد ما دام مو X ولا x'}),

'r8_x': ("""int n;
cout << "Enter the number of lines: ";
cin >> n;
for (...) {
    cout << line << " ";
    for (...)
        cout << "*";
    cout << endl;
}""",
         {4: 'السطور: `line` من n لين 1', 6: 'النجوم: على قد `line`'}),

'lb10': ("""float score, sum = 0, highest = 0;
int count = 0, passed = 0;
cout << "Enter score (or -999 to quit): ";
cin >> score;
while (...) {
    ...
    cout << "Enter score (or -999 to quit): ";
    cin >> score;
}
if (count == 0)
    ...
else {
    ...
}""",
         {5: 'ما دام ما كتب `-999`', 6: 'اجمع، وعُد، وشيّك: ناجح؟ أعلى من الأعلى؟', 11: 'رسالة No scores',
          13: 'المتوسط، والأعلى، وعدد الناجحين'}),

'lb11': ("""int number = -1;
int sumOdd = 0, sumEven = 0, skipped = 0;
while (number != 0) {
    cout << "Enter number: ";
    cin >> number;
    if (number < 0) {
        ...
    }
    ...
}
cout << "Sum odd = " << sumOdd << ", Sum even = " << sumEven << endl;
cout << "Skipped = " << skipped;""",
         {1: 'أي قيمة غير 0، عشان يدخل أول مرة', 7: 'عُدّه، وروح للفة الجاية', 9: 'زوجي ولا فردي؟ كل واحد له مجموع'}),

'lb13': ("""int id;
float score, total, sum;
for (int student = 1; student <= 2; student++) {
    ...
    sum = 0;
    for (...) {
        total = 0;
        for (...) {
            ...
        }
        ...
    }
    ...
}""",
         {4: 'اقرا رقم الطالب', 6: 'مقررين', 8: 'ثلاث اختبارات', 9: 'اقرا الدرجة، واجمعها في `total`',
          11: 'اطبع مجموع المقرر، وزِده على `sum`', 13: 'اطبع متوسط الطالب'}),

# ───────────────────────────── المصفوفات ─────────────────────────────
'a3_x': ("""const int SIZE = 5;
int id[SIZE], target, index;
float gpa[SIZE];
bool found = false;
for (int i = 0; i < SIZE; i++) {
    ...
}
cout << "Enter the ID you are looking for: ";
cin >> target;
for (int i = 0; i < SIZE; i++)
    if (...) {
        ...
    }
if (found)
    ...
else
    cout << "Student not found";""",
         {6: 'اقرا الرقم والمعدل في نفس الخانة', 11: 'هالخانة فيها الرقم المطلوب؟', 12: 'احفظ المكان، واقلب `found`، واطلع',
          15: 'المكان، والمعدل من نفس الخانة'}),

'a4_x': ("""int arr[20];
int items = 0;
char input = 'Y';
while (...) {
    cout << "Do you want to enter more items? (Y/N) ";
    cin >> input;
    ...
}
if (items > 0) {
    int max = arr[0];
    int sub = 0;
    for (...)
        ...
    cout << "The maximum element is arr[" << sub << "] = " << max;
}
else
    cout << "No data is entered!";""",
         {4: 'قال Y، والمصفوفة ما امتلت', 7: 'قال Y؟ اقرا في أول خانة فاضية، وزِد `items`', 12: 'من 1 لين `items`، مو لين 20',
          13: 'أكبر من `max`؟ غيّر القيمة والمكان'}),

'a5_x': ("""int a[7], temp, index_min;
for (int i = 0; i < 7; i++) {
    ...
}
for (int current = 0; current < 6; current++) {
    index_min = current;
    for (...)
        ...
    ...
}
cout << "The ordering array is:";
...""",
         {3: 'اسأل واقرا رقم', 7: 'من اللي بعد `current` لين الأخيرة', 8: 'لقيت أصغر؟ احفظ **مكانه**',
          9: 'ثلاث أسطر التبديل بـ`temp`', 12: 'لوب يطبع المصفوفة'}),

'a6_x': ("""int counter[5];
char letter[5] = {'A', 'B', 'C', 'D', 'F'};
char grade = 'A';
...
while (grade != 'X') {
    cout << "Enter next grade, X to exit: ";
    cin >> grade;
    switch (grade) {
        case 'A': counter[0]++; break;
        ...
    }
}
...""",
         {4: 'لوب يصفّر العدّادات', 10: 'باقي التقديرات، و `X`، و `default`', 13: 'لوب يطبع كل حرف وعدده'}),

'ab8': ("""double salary[25];
int raised = 0;
for (int i = 0; i < 25; i++) {
    ...
}
for (int i = 0; i < 25; i++)
    if (...) {
        ...
    }
cout << "Number of employees whose salaries were raised: " << raised;""",
        {4: 'اسأل واقرا راتب', 7: 'أقل من 1500', 8: 'زِد الراتب في نفس الخانة، وزِد العداد'}),

# ───────────────────────────── النصوص والدوال ─────────────────────────────
'sb13': ("""string name;
int i;
cout << "Enter name: ";
cin >> name;
for (i = 1; i < name.length(); i++)
    ...
int last = name.length() - i;
...
cout << name << endl;
...""",
         {2: 'قبل اللوب، عشان تستخدمها بعده', 5: 'من 1، عشان تتجاوز أول حرف كبير', 6: 'حرف كبير؟ وقّف',
          7: 'قبل ما تزيد المسافة، لأنها تطوّل الاسم', 8: 'دخّل مسافة في المكان `i`', 10: 'عدد حروف كل اسم'}),

'fb14': ("""void add(int, int);
int max(int, int);
int main() {
    ...
    cout << "The sum of " << a << " and " << b << " is :";
    add(a, b);
    ...
}
void add(int x, int y) {
    ...
}
int max(int u, int v) {
    ...
}""",
         {4: 'اقرا الرقمين', 6: 'في سطر لحاله، لأنها تطبع بنفسها', 7: 'اطبع الأكبر: النداء داخل `cout`',
          10: 'اطبع المجموع', 13: 'رجّع الأكبر بـ`return`'}),

'fb20': ("""void mathOps(double n, double r[]);
void print(double n);
int main() {
    ...
    print(num);
    return 0;
}
void print(double n) {
    double r[2];
    mathOps(n, r);
    ...
}
void mathOps(double n, double r[]) {
    ...
}""",
         {4: 'اسأل عن الرقم واقراه', 9: 'خانة للمربع وخانة للمكعب', 10: 'اسم المصفوفة بدون `[]`', 11: 'اطبع الخانتين',
          14: '`pow` مرتين: أس 2، وأس 3'}),
'fb18': ("""int raiseSalaries(float salary[], int size);
int main() {
    float salary[5];
    ...
    int raised = raiseSalaries(salary, 5);
    ...
}
int raiseSalaries(float salary[], int size) {
    int count = 0;
    for (int i = 0; i < size; i++)
        ...
    return count;
}""",
         {4: 'لوب يقرا الرواتب', 5: 'اسم المصفوفة بدون أقواس', 6: 'اطبع العدد، وبعده الرواتب بلوب',
          11: 'أقل من 1500؟ زِد الراتب، وزِد العداد'}),

'fb19': ("""char getGrade(float score);
int main() {
    float score;
    int passed = 0;
    cout << "Enter score: ";
    cin >> score;
    while (score != -999) {
        char grade = getGrade(score);
        ...
        cout << "Enter score: ";
        cin >> score;
    }
    cout << "Passed: " << passed;
}
char getGrade(float score) {
    if (score >= 90 && score <= 100)
        return 'A';
    ...
    return 'X';
}""",
         {8: 'الدالة تعطيك الحرف', 9: 'اطبع التقدير أو الرسالة، وزِد العداد للناجح', 18: 'باقي التقديرات بنفس الشكل',
          19: 'ولا تقدير طابق'}),

'mx8': ("""int countUpper(string s);
string fixName(string s);
int main() {
    ...
}
int countUpper(string s) {
    int count = 0;
    ...
    return count;
}
string fixName(string s) {
    s[0] = toupper(s[0]);
    ...
    return s;
}""",
        {4: 'اقرا الاسم، واطبع اللي ترجّعه كل دالة', 8: 'لوب على كل الحروف: كبير؟ زِد العداد', 13: 'لوب من 1: كل حرف يصير صغير'}),

# ───────────────────────────── الكلاسات ─────────────────────────────
'o3_x': ("""class Rectangle {
private:
  ...
public:
  ...
};
void Rectangle::readData() {
  cout << "Enter width: ";
  cin >> width;
  ...
}
...
void Rectangle::showData() {
  ...
}
int main() {
  Rectangle r;
  ...
}""",
         {3: 'من الجدول الأول', 5: 'من الجدول الثاني: الـprototypes بس', 10: 'ونفس الشي للطول',
          12: '`area` و `perimeter`: نوعهم `float` وفيهم `return`', 14: 'اطبع الأربعة، ونادِ `area()` بدون نقطة', 18: 'اقرا، ثم اعرض'}),

'o4_x': ("""void Clock::setTime(int h, int m, int s) {
  if (h >= 0 && h < 24)
    hour = h;
  else
    hour = 0;
  ...
}
int Clock::getHours() {
  ...
}
void Clock::printTime() {
  if (hour < 10)
    cout << "0";
  cout << hour << ":";
  ...
}""",
         {6: 'نفس الشي للدقايق والثواني، وحدّهم 60', 9: 'سطر واحد', 15: 'نفس الشي لـ`min` و `sec`'}),

'ob3': ("""class Student {
private:
  ...
public:
  Student();
  Student(int i, string n, char g);
  void display();
};
Student::Student() {
  ...
}
Student::Student(int i, string n, char g) {
  id = i;
  ...
}
...
int main() {
  Student s1;
  Student s2(441105, "Sara", 'A');
  ...
}""",
        {3: 'الثلاث attributes بأنواعها', 10: 'قيم بداية من عندك', 14: 'والباقي بنفس الشكل', 16: '`display` تطبع الثلاثة',
         20: 'اعرض الاثنين'}),

'o8_w1': ("""class Account {
private:
  int number;
  float balance;
public:
  Account();
  Account(int n, float b);
  ...
};
Account::Account() {
  ...
}
Account::Account(int n, float b) {
  ...
}
...
void Account::withdraw(float amount) {
  if (...)
    ...
}
...
int main() {
  Account account1;
  Account account2(111, 6200);
  ...
}""",
          {8: '`deposit` و `withdraw`، و setter و getter لكل attribute', 11: 'أصفار', 14: 'انسخ الباراميترات في الـattributes',
           16: '`deposit`: سطر واحد', 18: 'الرصيد يكفي؟', 19: 'اطرح من الرصيد', 21: 'الـsetters والـgetters: سطر لكل وحدة',
           25: 'رقم ورصيد لـaccount1، ثم اسحب وأودع واطبع'}),

'o8_q1': ("""class student {
private:
  ...
public:
  ...
};
...
int student::total() {
  return English + math + science;
}
...
int main() {
  student s[50];
  int n;
  cout << "How many students in your section:";
  cin >> n;
  for (int i = 0; i < n; i++)
    s[i].Take_data();
  ...
}""",
          {3: 'من الجدول الأول', 5: 'من الجدول الثاني', 7: 'الـconstructor، و `Take_data` بنفس رسائل الـsample run',
           11: '`Show_data` تطبع سطر الطالب، وتنادي `total()`', 19: 'اطبع العنوان، وبعده لوب يعرض كل طالب'}),

'ob2': ("""class bank {
private:
  int account;
  float balance, cash, withdraw;
  string name;
public:
  ...
};
...
void bank::input1() {
  int choice;
  ...
  if (choice == 1) {
    ...
  } else if (choice == 2) {
    ...
  }
}
void bank::credit() {
  int n;
  ...
  for (int i = 0; i < n; i++) {
    input1();
    display();
  }
  cout << "See you soon!";
}
...""",
        {7: 'الأربع prototypes', 9: '`input` تقرا البيانات، و `display` تطبع الكشف', 12: 'اطبع الخيارين، واقرا الاختيار',
         14: 'اقرا المبلغ، وزِده على `balance`', 16: 'اقرا المبلغ، وانقصه إذا الرصيد يكفي', 21: 'كم عملية؟',
         28: 'main: سوّ object، ونادِ `input` ثم `display` ثم `credit`'}),

# ── selection ──
'c3_x': ("""...
int main() {
    int m1, m2, m3;
    ...
    if (...)
        cout << "Invalid mark";
    else {
        float avg = ...;
        cout << "Average: " << avg << endl;
        if (avg >= 90)
            cout << "Grade: A";
        ...
        else
            cout << "Grade: F";
    }
    return 0;
}""",
        {1: 'أول سطرين الثابتة', 4: 'اطلب الدرجات واقراها', 5: 'أي درجة برا 0 لين 100: ست شروط بينهم `||`',
         8: 'المجموع على 3، وانتبه للكسر', 12: 'B ثم C ثم D بـ`else if`'}),
'c5_x': ("""...
int main() {
    float balance, amount;
    int choice;
    ...
    switch (choice) {
        case 1:
            ...
            break;
        case 2:
            ...
            if (amount > balance)
                ...
            else
                ...
            break;
        default:
            ...
    }
    cout << "Balance: " << balance << " SR";
    return 0;
}""",
        {1: 'أول سطرين الثابتة', 5: 'اقرا الرصيد، واطبع القائمة، واقرا الاختيار', 8: 'اقرا المبلغ وزِده على `balance`',
         11: 'اقرا المبلغ', 13: 'ما يكفي: رسالة بس', 15: 'يكفي: انقصه', 18: 'أي اختيار ثاني'}),
'cb6': ("""...
int main() {
    int month, year, days = 0;
    ...
    switch (month) {
        case 4: case 6: case 9: case 11:
            days = 30;
            break;
        case 2:
            if (...)
                days = 29;
            else
                days = 28;
            break;
        ...
    }
    if (...)
        cout << "Invalid month";
    else
        cout << "Number of days: " << days;
    return 0;
}""",
        {1: 'أول سطرين الثابتة', 4: 'اقرا الشهر والسنة', 10: 'تنقسم على 4 وما تنقسم على 100، أو تنقسم على 400',
         15: 'باقي الأشهر: 31', 17: '`days` بدأت من 0. متى تبقى 0؟'}),
'cb7': ("""...
int main() {
    int y1, m1, d1, y2, m2, d2;
    ...
    if (...)
        cout << "Dates are equal";
    else {
        cout << "Dates are not equal" << endl;
        if (...)
            cout << "The first date is earlier";
        else
            cout << "The second date is earlier";
    }
    return 0;
}""",
        {1: 'أول سطرين الثابتة', 4: 'اقرا التاريخين', 5: 'السنة والشهر واليوم، كلهم متساوين',
         9: 'ثلاث حالات بينها `||`: السنة أصغر، أو تساوت والشهر أصغر، أو تساووا واليوم أصغر'}),
# ── arrays: the one from homework 2 ──
'a2_h15': ("""for (...) {
    ...
    ...
}
...""",
        {1: 'من أول خانة لين آخر خانة', 2: 'اطبع الخانة', 3: 'زِدها على `sum`', 5: 'المتوسط'}),
}
