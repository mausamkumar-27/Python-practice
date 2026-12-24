# class Account:
#     def interest_rate(self):
#         return 3.0

# class SavingsAccount(Account):
#     def interest_rate(self):
#         return 4.5

# class FixedDeposit(Account):
#     def interest_rate(self):
#         return 7.0

# a=SavingsAccount()
# print(a.interest_rate())

# class Calculator:
#     def add(self, *nums):
#         return sum(nums)

# c = Calculator()
# print(c.add(2, 3))        # 5
# print(c.add(2, 3, 4, 5))  # 14

# class Balance:
#     def __init__(self, amount):
#         self.amount = amount

#     def __add__(self, other):
#         return Balance(self.amount + other.amount)

#     def __str__(self):
#         return f"Balance({self.amount})"

# print(Balance(500) + Balance(250))  # Balance(750)

from abc import ABC, abstractmethod

class Pay(ABC):
    @abstractmethod
    def send(self): pass

class UPI(Pay):
    def send(self): print("Paid")

UPI().send()  # Paid