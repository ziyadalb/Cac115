#include <iostream>
#include <string>
using namespace std;
int main() {
  string str1 = "abcdefghij", str2 = "";
  int i;
  for (i = 0; i < 10; i = i + 2)
    str2 = str2 + str1[i];
  cout << str2;
}
