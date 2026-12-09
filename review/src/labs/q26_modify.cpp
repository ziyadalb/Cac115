#include <iostream>
using namespace std;
void modify(int size, int list[], int num) {
  int index;
  for (index = 0; index <= size; index++)
    list[index] = list[index] * 2;
  num = num + 9;
}
int main() {
  int array[] = {1, 2, 3, 4, 5, 6, 7, 8};
  modify(5, array, array[2]);
  for (int i = 0; i <= 5; i++)
    cout << array[i] << " ";
}
