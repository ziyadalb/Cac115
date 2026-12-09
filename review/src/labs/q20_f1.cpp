#include <iostream>
using namespace std;
int x = 10;
void f1(int a, int b) {
  x = x + a + b;
  b++;
}
int main() {
  int a = 1, b = 3;
  for (int i = 0; i < 2; i++)
    f1(a, b);
  cout << x << " " << b;
}
