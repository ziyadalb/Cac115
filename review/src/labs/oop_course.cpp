#include <iostream>
#include <string>
using namespace std;
class Course {
public:
  string courseName;
  int hours;
};
int main() {
  Course course1, course2;
  course1.courseName = "CSC 115";
  course1.hours = 3;
  course2.courseName = "CSC 111";
  course2.hours = 4;
  cout << course1.courseName << " has " << course1.hours << " hours." << endl;
  cout << course2.courseName << " has " << course2.hours << " hours.";
}
