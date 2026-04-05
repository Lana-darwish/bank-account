class BankAccount:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance

    def deposit(self,amount):
        self.balance +=amount
        print(f"deposit {amount}, balance {self.balance}")

    def withdraw(self,amount):
        if amount >= self.balance:
            print("your balance is less than the amount ")
        else:
            self.balance -=amount
            print(f"withdraw: {amount}, balance: {self.balance}")

    def showBalance(self):
       print(f"balance: {self.balance}")

account=BankAccount("lana", 1000)
account.deposit(500)
account.withdraw(200)
account.withdraw(2000)
account.showBalance()
