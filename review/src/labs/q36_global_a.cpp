#include <iostream>
using namespace std;
void f1(int a);
void f2();
int a = 3;
int main()
{
  f2();
  for (int i = 0; i < 2; i++)
  {
    f1(a);
  }
  a = a + 2;
  cout << a;
}
void f1(int a) {
  a++;
}
void f2() {
  a = 0;
}
