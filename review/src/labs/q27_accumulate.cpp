#include <iostream>
using namespace std;
int maximum(int num1, int num2) {
  if (num1 > num2)
    return num1;
  else
    return num2;
}
void accumulate(int x[], int size) {
  for (int i = 1; i < 5; i++)
    x[i] = x[i] + x[i-1];
}
void printArray(const int y[], int size) {
  for (int i = 0; i < size; i++)
    cout << y[i] << " ";
  cout << endl;
}
int main() {
  int list1[] = {2, 5, -4, 3, 1};
  int list2[] = {-1, 5, 2, 8, 2};
  int max[5];
  for (int i = 0; i < 5; i++)
    max[i] = maximum(list1[i], list2[i]);
  accumulate(list1, 5);
  printArray(list1, 5);
  printArray(max, 5);
}
