#include <iostream>
#include <string>
using namespace std;
class Course {
private:
  string courseName;
  int hours;
public:
  Course();
  Course(string n, int h);
  void display();
};
Course::Course() {
  courseName = "***";
  hours = 0;
}
Course::Course(string n, int h) {
  courseName = n;
  hours = h;
}
void Course::display() {
  cout << courseName << " has " << hours << " hours." << endl;
}
int main() {
  Course course1;
  Course course2("CSC115", 3);
  course1.display();
  course2.display();
}
