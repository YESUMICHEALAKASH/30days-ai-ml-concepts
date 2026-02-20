'''class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

for animal in (Dog(), Cat()):
    animal.sound()'''
from abc import ABC, abstractmethod

# ---------- ABSTRACT BASE CLASS ----------
class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


# ---------- CHILD CLASS 1 ----------
class UPI(Payment):
    def pay(self, amount):
        print(f"UPI Payment of ₹{amount} successful")


# ---------- CHILD CLASS 2 ----------
class CreditCard(Payment):
    def pay(self, amount):
        print(f"Credit Card charged ₹{amount}")


# ---------- CHILD CLASS 3 ----------
class NetBanking(Payment):
    def pay(self, amount):
        print(f"Net Banking transfer of ₹{amount} completed")


# ---------- POLYMORPHISM FUNCTION ----------
def process_payment(payment_method, amount):
    payment_method.pay(amount)


# ---------- MAIN PROGRAM ----------
upi = UPI()
card = CreditCard()
net = NetBanking()

payments = [upi, card, net]

for p in payments:
    process_payment(p, 5000)
