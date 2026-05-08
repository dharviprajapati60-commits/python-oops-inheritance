class Employee:
    def __init__(self,id,name,salary):
        self.id=id
        self.name=name
        self.salary=salary

    def display(self):
        print("id:",self.id)
        print("Name:",self.name)
        print("salary:",self.salary)

class Devloper(Employee):
    def __init__(self, id, name, salary,project_bonus,increment):
        super().__init__(id, name, salary)
        self.project_bonus=project_bonus
        self.increment=increment

    def calculate_total_salary(self):
        increment_amount=(self.salary*self.increment)/100
        total_salary=self.salary+self.project_bonus+increment_amount

        print("project bonus:",self.project_bonus)
        print("performance increment:",self.increment)
        print("Total salary:",total_salary)

id=int(input("Enter id="))
name=input("Enter name=")
salary=float(input("Enter salary="))
project_bonus=float(input("Enter bonus="))
increment=float(input("Enter performance increment="))

dev=Devloper(id,name,salary,project_bonus,increment)
dev.display()
dev.calculate_total_salary()



        