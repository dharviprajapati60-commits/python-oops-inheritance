class Account:
    def __init__(self,acc_no,name,balance):
        self.acc_no=acc_no
        self.name=name
        self.balance=balance


class CurrentAccount(Account):
    def __init__(self, acc_no, name, balance,min_balance):
        super().__init__(acc_no, name, balance)
        self.min_balance=min_balance

    def check_penalty(self):
        if self.balance<self.min_balance:
            self.balance-=500
            print("penalty applied:500")
        else:
            print("no penalty")

        print("final balance:",self.balance)

acc_no=int(input("Enter account number="))
name=input("Enter name=")
balance=float(input("Enter balance="))
min_balance=float(input("Enter minimum balance="))

currentAcc=CurrentAccount(acc_no,name,balance,min_balance)
currentAcc.check_penalty()

    