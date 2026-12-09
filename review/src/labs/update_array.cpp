#include <iostream>
using namespace std;
void updateArray(int arr[]);
int main() {
  int array[] = {1, 2, 5};
  updateArray(array);
  cout << "Array after update is " << array[0] << ", " << array[1] << ", " << array[2];
}
void updateArray(int arr[]) {
  int i;
  for (i = 0; i < 3; i++)
    arr[i] *= 2;
}
