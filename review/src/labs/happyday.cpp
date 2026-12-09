#include <iostream>
#include <string>
#include <cctype>
using namespace std;
int main() {
  int n = 0, i;
  string str = "HappyDay";
  for (i = 0; i < str.length(); i++) {
    if (islower(str[i]))
      n++;
    else {
      if ('A' <= str[i] && str[i] <= 'D')
        n = n + 2;
      else
        n--;
    }
  }
  cout << n;
}
