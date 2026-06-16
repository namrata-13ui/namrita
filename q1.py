class BankAccount:

    def __init__(self):
        self.__balance = 10000   # Private variable

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)
        print("New Balance:", self.__balance)

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient!")
        else:
            self.__balance -= amount
            print("Withdrawn:", amount)