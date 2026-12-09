#include <iostream>
using namespace std;
int g = 4;
int twice(int g) {
  g = g * 2;
  return g;
}
int main() {
  g = twice(g);
  twice(g);
  g = g + twice(1);
  cout << g;
}
