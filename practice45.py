class Account:
    def interest_rate(self):
        return 3.0

class SavingsAccount(Account):
    def interest_rate(self):
        return 4.5

class FixedDeposit(Account):
    def interest_rate(self):
        return 7.0

a=SavingsAccount()
print(a.interest_rate())