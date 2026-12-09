#include <iostream>
using namespace std;
void menu();
int main() {
  cout << "Start" << endl;
  menu();
  menu();
  cout << "End";
}
void menu() {
  cout << "+: Addition" << endl;
  cout << "-: Subtraction" << endl;
}
