#include <iostream>
using namespace std;
void one(int y, float num2);
void two(int x, char y);
int main() {
  int test = 7;
  one(10, 2.5);
  two(test, 'z');
}
void one(int y, float num2) {
  cout << y << endl;
}
void two(int x, char y) {
  cout << y << endl;
  cout << x;
}
