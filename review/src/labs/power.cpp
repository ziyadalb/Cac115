#include <iostream>
using namespace std;
int power(int num1, int num2);
int main() {
  int result;
  result = power(2, 5);
  cout << result << endl;
  result = power(5, 2);
  cout << result;
}
int power(int num1, int num2) {
  int i;
  int product = 1;
  for (i = 1; i <= num2; i++)
    product *= num1;
  return product;
}
