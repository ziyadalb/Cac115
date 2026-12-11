#include <iostream>
#include <string>
using namespace std;
class Employee {
private:
  string name;
  int ID;
  float salary;
public:
  Employee();
  void setInfo(string n, int id, float s);
  void printInfo();
};
Employee::Employee() {
  name = "***";
  ID = 0;
  salary = 0.0;
}
void Employee::setInfo(string n, int id, float s) {
  name = n;
  ID = id;
  salary = s;
}
void Employee::printInfo() {
  cout << name << " " << ID << " " << salary << endl;
}
int main() {
  Employee empArray[3];
  empArray[1].setInfo("Sara", 111, 6500);
  for (int i = 0; i < 3; i++)
    empArray[i].printInfo();
}
