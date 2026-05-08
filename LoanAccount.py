class Account:
    def __init__(self,acc_no,name):
        self.acc_no=acc_no
        self.name=name

class LoanAccount(Account):
    def __init__(self, acc_no, name,loan_amount,rate,time):
        super().__init__(acc_no, name)
        self.loan_amount=loan_amount
        self.rate=rate
        self.time=time

    def calculate_emi(self):
        interest=(self.loan_amount*self.rate*self.time)/100
        total=self.loan_amount+interest
        emi=total/(self.time*12)

        print("\n Emi calculation")
        print("Monthly emi:",emi)


acc_no=int(input("Enter account number="))
name=input("Enter name=")
loan_amount=int(input("Enter loan amount="))
rate=float(input("Enter rate="))
time=float(input("Enter time="))

loan=LoanAccount(acc_no,name,loan_amount,rate,time)
loan.calculate_emi()

   