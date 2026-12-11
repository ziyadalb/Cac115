#include <iostream>
#include <string>
using namespace std;
class Car {
private:
  string brand;
  string color;
public:
  Car(string b, string c);
  void setColor(string c);
};
Car::Car(string b, string c) {
  brand = b;
  color = c;
}
void Car::setColor(string c) {
  color = c;
}
int main (){
  Car c1("BMW", "Black");
  Car c2("Audi", "White");
  c2 = c1;
  c2.setColor("Blue");
}
