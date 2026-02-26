class Account:
    def __init__(self):
        self.__balance = 0

    def deposit(self, amt):
        self.__balance += amt

    def withdraw(self, amt):
        self.__balance -= amt

    def show(self):
        print("Balance:", self.__balance)

a = Account()
a.deposit(2000)
a.withdraw(500)
a.show()