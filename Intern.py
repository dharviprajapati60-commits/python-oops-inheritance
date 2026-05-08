class Employee:
    def __init__(self,id,name,salary):
        self.id=id
        self.name=name
        self.salary=salary

    def display(self):
        print("Id:",self.id)
        print("Name:",self.name)
        print("Salary:",self.salary)

class Intern(Employee):
    def __init__(self, id, name, salary,stipend):
        super().__init__(id, name, salary)
        self.stipend=stipend

    def calculate_total_amount(self):
        total_amount=self.salary+self.stipend
        print("Stipend:",self.stipend)
        print("Total amount:",total_amount)


id=int(input("Enter id="))
name=input("Enter name=")
salary=float(input("Enter salary="))
stipend=float(input("Enter stipend="))

In=Intern(id,name,salary,stipend)
In.display()
In.calculate_total_amount()