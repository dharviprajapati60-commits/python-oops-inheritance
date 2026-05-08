class Account:
    def __init__(self,acc_no,name,balance):
        self.acc_no=acc_no
        self.name=name
        self.balance=balance

    def display(self):
        print("\n --Account details---")
        print("Acc_no:",self.acc_no)
        print("Name:",self.name)
        print("Balance:",self.balance)

class SavingAccount(Account):
    def __init__(self, acc_no, name, balance,interest_rate):
        super().__init__(acc_no, name, balance)
        self.interest_rate=interest_rate

    def calculate_interest(self):
        interest=(self.balance*self.interest_rate)/100
        print("Yearly interest:",interest)

acc_no=int(input("Enter account number="))
name=input("Enter name=")
balance=float(input("Enter balance="))
interest_rate=float(input("Enter interest rate(%)="))

savings=SavingAccount(acc_no,name,balance,interest_rate)
savings.display()
savings.calculate_interest()

   