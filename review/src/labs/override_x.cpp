#include <iostream>
using namespace std;
void one();
void two(int x);
int x = 5;
int main() {
  cout << x << endl;
  one();
  two(10);
  cout << x;
}
void one() {
  int x = 2;
  cout << x << endl;
}
void two(int x) {
  cout << x << endl;
}
