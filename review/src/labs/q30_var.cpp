#include <iostream>
using namespace std;
int var = 2;
void myFunc() {
  var++;
}
int yourFunc() {
  var += 5;
  return var;
}
int main() {
  cout << var << " ";
  myFunc();
  cout << var << " ";
  int var = 5;
  cout << yourFunc() << " ";
  cout << var << " ";
}
