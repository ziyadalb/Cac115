#include <iostream>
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
  Course course1;
  course1.setCourseName("CSC115");
  course1.setHours(3);
  cout << course1.getCourseName() << " has " << course1.getHours() << " hours." << endl;
}
