#include <iostream>
using namespace std;
class Clock {
private:
  int hour;
  int min;
  int sec;
public:
  Clock(int h, int m, int s);
  void incrementHours();
  void printTime();
};
Clock::Clock(int h, int m, int s) {
  hour = h;
  min = m;
  sec = s;
}
void Clock::incrementHours() {
  hour++;
  if (hour > 23)
    hour = 0;
}
void Clock::printTime() {
  cout << hour << ":" << min << ":" << sec << endl;
}
int main() {
  Clock myClock(10, 28, 45);
  Clock yourClock(7, 26, 36);
  myClock = yourClock;
  yourClock.incrementHours();
  myClock.printTime();
  yourClock.printTime();
}
