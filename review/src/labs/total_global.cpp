#include <iostream>
using namespace std;
int total = 10;
void add(int total) {
  total = total + 5;
}
void addGlobal(int n) {
  total = total + n;
}
int main() {
  add(total);
  addGlobal(3);
  int total = 1;
  addGlobal(total);
  total++;
}
