class Account:
    def __init__(self,acc_no,name):
        self.acc_no=acc_no
        self.name=name
        

    def display(self):
        print("Acc no:",self.acc_no)
        print("Name:",self.name)
       

class FixedDeposite(Account):
    def __init__(self, acc_no, name,principal,rate,time):
        super().__init__(acc_no, name)
        self.principal=principal
        self.rate=rate
        self.time=time

    def maturity_amount(self):
        amount=self.principal+(self.principal*self.rate*self.time)/100
        print("matuarity amount:",amount)

acc_no=int(input("Enter account number="))
name=input("Enter name=")
principal=int(input("Enter principal="))
rate=int(input("Enter rate="))
time=int(input("Enter time="))

fd=FixedDeposite(acc_no,name,principal,rate,time)
fd.display()
fd.maturity_amount()


        