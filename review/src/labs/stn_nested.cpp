#include <iostream>
using namespace std;
int stn(int a) {
  return a - 2;
}
int main() {
  cout << stn(stn(stn(12)));
}
