#include <iostream>
#include <string>
using namespace std;
int main() {
  string name = "TimJohn";
  int i;
  for (i = 1; i < name.length(); i++)
    if (name.at(i) >= 'A' && name.at(i) <= 'Z')
      break;
  name.insert(i, " ");
  cout << name;
}
