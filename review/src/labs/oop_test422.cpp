#include <iostream>
using namespace std;
class Test {
public:
  Test();
  Test(int x, char y);
  Test(char x, int y);
};
Test::Test() {
  cout << "Default" << " ";
}
Test::Test(int x, char y) {
  cout << "Parameter-1" << " ";
  cout << x << " ";
}
Test::Test(char x, int y) {
  cout << "Parameter-2" << " ";
  cout << x << " ";
}
int main() {
  Test t1;
  Test t2('A', 6);
}
