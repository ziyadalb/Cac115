#include <iostream>
using namespace std;
void e(int a, int b);
int main() {
  int a = 3, b = 5;
  e(a, b);
  cout << endl << a << "," << b;
}
void e(int a, int b) {
  int c;
  c = a; a = b; b = c;
  cout << a << "," << b;
}
