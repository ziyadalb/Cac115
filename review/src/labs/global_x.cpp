#include <iostream>
using namespace std;
void one();
void two();
int x = 5;
int main() {
  cout << x << endl;
  one();
  two();
}
void one() {
  x++;
  cout << x << endl;
}
void two() {
  cout << x << endl;
}
