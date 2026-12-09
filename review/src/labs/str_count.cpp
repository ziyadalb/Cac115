#include <iostream>
#include <string>
#include <cctype>
using namespace std;
int countUpper(string s);
int main() {
  string word = "HappyDay";
  int n = countUpper(word);
  cout << "Uppercase letters: " << n;
}
int countUpper(string s) {
  int count = 0;
  for (int i = 0; i < s.length(); i++)
    if (isupper(s[i]))
      count++;
  return count;
}
