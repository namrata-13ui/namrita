from abc import ABC, abstractmethod

# Abstract class
class Payment(ABC):

    @abstractmethod
    def pay(self):
        pass

    @abstractmethod
    def receipt(self):
        pass


# Child class 1
class GPay(Payment):

    def pay(self):
        print("Payment done using GPay.")

    def receipt(self):
        print("GPay Receipt Generated.")


# Child class 2
class CreditCard(Payment):

    def pay(self):
        print("Payment done using Credit Card.")

    def receipt(self):
        print("Credit Card Receipt Generated.")


# Create objects
gpay = GPay()
card = CreditCard()

# Call methods
print("GPay:")

gpay.pay()
gpay.receipt()

print()

print("Credit Card:")

card.pay()
card.receipt()