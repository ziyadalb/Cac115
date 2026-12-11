#include <iostream>
using namespace std;
class Account {
private:
  int number;
  float balance;
public:
  Account();
  Account(int n, float b);
  void setNumber(int n);
  void setBalance(float b);
  float getBalance();
  void deposit(float amount);
  void withdraw(float amount);
};
Account::Account() {
  number = 0;
  balance = 0.0;
}
Account::Account(int n, float b) {
  number = n;
  balance = b;
}
void Account::setNumber(int n) {
  number = n;
}
void Account::setBalance(float b) {
  balance = b;
}
float Account::getBalance() {
  return balance;
}
void Account::deposit(float amount) {
  balance = balance + amount;
}
void Account::withdraw(float amount) {
  if (balance >= amount)
    balance = balance - amount;
}
int main() {
  Account account1;
  Account account2(111, 6200);
  account1.setNumber(112);
  account1.setBalance(4600);
  account1.withdraw(200);
  account2.deposit(550);
  cout << "Account1 balance: " << account1.getBalance() << endl;
  cout << "Account2 balance: " << account2.getBalance();
}
