class Bank_Account:
    def __init__(self, initial_balance=0):
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited", amount,"\nNew balance", self.balance)
        else:
            print("Please contact the Bank ")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance.\nAvailable balance :", self.balance)
        elif amount <= 0:
            print("Wrong Data")
        else:
            self.balance -= amount
            print("Withdrawn", amount, "\nNew balance", self.balance)

    def display_balance(self):
        print("Current balance", self.balance)



account = Bank_Account()
account.display_balance()
account.deposit(100)
account.withdraw(2000)
account.withdraw(30)
account.display_balance()
