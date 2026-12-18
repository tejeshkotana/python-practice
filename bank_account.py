class Account:
    def __init__(self, owner, bal=0):
        self.owner = owner
        self.__bal = bal
    def deposit(self, amt):
        self.__bal += amt
    def withdraw(self, amt):
        if amt > self.__bal:
            print("Insufficient funds")
        else:
            self.__bal -= amt
    @property
    def balance(self):
        return self.__bal
class Savings(Account):
    def add_interest(self):
        self.deposit(self.balance * 0.1)
s = Savings("tejesh", 1000)
s.deposit(1000)
s.withdraw(1000)
s.add_interest()
print(s.owner, s.balance)