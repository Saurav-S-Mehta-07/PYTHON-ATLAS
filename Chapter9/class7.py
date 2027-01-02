"""
create account class with 3 attributes- name, balance and 
account no. create methods for debit, credit and printing
the balance
"""

class Bank:
    def __init__(self, name, balance, account_no):
        self.name = name
        self.balance = balance
        self.account_no = account_no

    def debit(self, amount):
        if(amount<=0):
            print("enter valid amount to debit")
        elif(amount > self.balance):
            print("your balance is low")
        else:
            self.balance = self.balance - amount
            print(f"your account debited by Rs.{amount}")

    def credit(self, amount):
        self.balance+=amount
        print(f"your account credited by Rs.{amount}")

    def check_balance(self):
        print(f"your account balance is Rs.{self.balance}")


acc1 = Bank("saurav", 100, 10101)
acc2 = Bank("mayank", 500, 10102)


acc1.debit(50)
acc1.check_balance()
acc1.credit(100)
acc1.check_balance()
