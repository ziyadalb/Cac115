#include <iostream>
using namespace std;
float updateSalary(float s);
int main() {
  float salary, bonus_sal;
  salary = 5700;
  bonus_sal = updateSalary(salary);
  cout << "Salary after bonus is " << bonus_sal;
}
float updateSalary(float s) {
  s = s + s * 2.5 / 100;
  return s;
}
