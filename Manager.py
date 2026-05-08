class Employee:
    def __init__(self,id,name,salary):
        self.id=id
        self.name=name
        self.salary=salary

    def display(self):
        print("ID:",self.id)
        print("Name:",self.name)
        print("Salary:",self.salary)

class Manager(Employee):
    def __init__(self, id, name, salary,bonus):
        super().__init__(id, name, salary)
        self.bonus=bonus

    def calculate_total_salary(self):
        total_salary=self.salary+self.bonus
        print("Bonus:",self.bonus)
        print("Total salary:",total_salary)

id=int(input("Enter Employee id="))
name=input("Enter Employee name=")
salary=float(input("Enter salary="))
bonus=float(input("Enter  bonus="))

m=Manager(id,name,salary,bonus)
m.display()
m.calculate_total_salary()


        