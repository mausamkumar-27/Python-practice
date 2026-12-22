class Atm:
    def __init__(self):
        self.pin=""
        self.balance=0
        self.menu()
    def menu(self):
        user_input=input("""
        Hello,How would you like to proceed?
        1.Enter 1 to create PIN
        2.Enter 2 to deposit
        3.Enter 3 to withdraw
        4.Enter 4 to check balance 
        5.Enter 5 to exit
""")
    if user_input=="1":
        print("Create PIN")