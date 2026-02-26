class BankAccount:
    def withdraw(self, amount):
        print("Withdraw:", amount)

class SavingsAccount(BankAccount):
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if self.balance - amount >= 1000:
            self.balance -= amount
            print("Withdraw successful")
        else:
            print("Minimum balance required")

s = SavingsAccount(5000)
s.withdraw(3000)