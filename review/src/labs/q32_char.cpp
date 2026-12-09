#include <iostream>
using namespace std;
char ch = 'A';
void doSomething(char ch) {
  cout << ++ch;
  cout << ch++;
}
int main() {
  for (int n = 0; n < 2; n++)
    doSomething(ch++);
}
