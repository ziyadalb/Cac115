#include <iostream>
#include <string>
using namespace std;
class Course {
public:
  string courseName;
  int hours;
  void display();
};
void Course::display() {
  cout << courseName << " has " << hours << " hours." << endl;
}
int main() {
  Course course1, course2;
  course1.courseName = "CSC115";
  course1.hours = 3;
  course2.courseName = "CSC111";
  course2.hours = 4;
  course1.display();
  course2.display();
}
