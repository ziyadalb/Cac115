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
  void incrementMinutes();
  void incrementSeconds();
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
void Clock::incrementMinutes() {
  min++;
  if (min > 59) {
    min = 0;
    incrementHours();
  }
}
void Clock::incrementSeconds() {
  sec++;
  if (sec > 59) {
    sec = 0;
    incrementMinutes();
  }
}
void Clock::printTime() {
  if (hour < 10)
    cout << "0";
  cout << hour << ":";
  if (min < 10)
    cout << "0";
  cout << min << ":";
  if (sec < 10)
    cout << "0";
  cout << sec;
}
int main() {
  Clock myClock(23, 59, 59);
  myClock.incrementSeconds();
  myClock.printTime();
}
