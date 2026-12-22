class Atm:
    def __init__(self):
        self.__pin=""
        self.__balance=0
        self.menu()
    def menu(self):
        while True:
            user_input=input("""
            Hello,How would you like to proceed?
            1.Enter 1 to create PIN
            2.Enter 2 to deposit
            3.Enter 3 to withdraw
            4.Enter 4 to check balance 
            5.Enter 5 to exit
    """).strip()
            if user_input=="1":
                self.create_pin()
            elif user_input=="2":
                self.deposit()
            elif user_input=="3":
                self.withdraw()
            elif user_input=="4":
                self.check_balance()
            else:
                print("Bye")
        def create_pin(self):
            self.__pin=input("Enter your PIN").strip()
            print("Pin set successfully")
        def deposit(self):
            temp=input("Enter your pin").strip()
            if temp==self.__pin:
                amount=int(input("Enter the amount"))
                self.__balance=self.__balance+amount
                print("Deposit successful")
            else:
                print("Invalid pin")
        def withdraw(self):
            if temp==self.__pin:
                amount=int(input("Enter the amount"))
                if amount < self.__balance:
                    self.__balance=self.__balance-amount
                    print("Operation successfull")
                else:
                    print("Insufficient funds")
            else:
                print("Invalid pin")
        def check_balance(self):
            temp=input("Enter your pin").strip()
            if temp==self.__pin:
                print(self.__balance)
            else:
                print("Invalid pin")


sbi=Atm()
        
