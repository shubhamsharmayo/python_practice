class ATM:
    def __init__(self):
        self.pin = ""
        self.balance = 0

        self.menu()

    def menu(self):
        a = int(input("""
                    1. Create Pin
                    2. Deposit
                    3. Withdraw
                    4. Check Balance
                  """))
        if(a==1):
           self.create_pin()
        elif(a==2):
            self.deposit()
        elif(a==3):
            self.withdraw()
        elif(a==4):
            self.check()

    def create_pin(self):
        self.pin = input("Enter the pin ")
    def deposit(self):
        pin = input("Enter the Pin for deposit ")
        if(pin==self.pin):
            amount = int(input("Enter the amount"))
            self.balance = self.balance + amount

    def withdraw(self):
        pin = input("Enter the Pin")
        if(pin==self.pin):
            amount = int(input("Enter the amount to withdraw"))
            self.balance = self.balance - amount
    def check(self):
        print(self.balance)



x = ATM()

x.deposit()
x.withdraw()
x.check()
