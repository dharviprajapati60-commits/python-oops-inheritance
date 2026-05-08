class Account:
    def __init__(self,acc_no,name,balance):
        self.acc_no=acc_no
        self.name=name
        self.balance=balance

    def display(self):
        print("Acc_no:",self.acc_no)
        print("Name:",self.name)
        print("Balance:",self.balance)

class CreditAccoutnt(Account):
    def __init__(self, acc_no, name, balance,credit_limit):
        super().__init__(acc_no, name, balance)
        self.credit_limit=credit_limit

    def  check_available_credit(self):
        available_credit=self.balance-self.credit_limit
        print("Available credit:",available_credit)

acc_no=int(input("Enter account number="))
name=input("Enter name=")
balance=float(input("Enter balance="))
credit_limit=float(input("Enter credit limit="))

credit=CreditAccoutnt(acc_no,name,balance,credit_limit)
credit.display()
credit.check_available_credit()