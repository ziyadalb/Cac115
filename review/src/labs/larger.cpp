#include <iostream>
using namespace std;
float larger(float x, float y);
int main() {
  float a = 3.5, b = 7;
  float big = larger(a, b);
  cout << "The larger is " << big;
}
float larger(float x, float y) {
  if (x >= y)
    return x;
  return y;
}
