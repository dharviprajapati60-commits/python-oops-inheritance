class Employee:
    def __init__(self,id,name,salary):
        self.id=id
        self.name=name
        self.salary=salary

    def display(self):
        print("Id:",self.id)
        print("Name:",self.name)
        print("Salary:",self.salary)

class HR(Employee):
    def __init__(self, id, name, salary,recuriment_count,incentive_per_hire):
        super().__init__(id, name, salary)
        self.recuriment_count=recuriment_count
        self.incentive_per_hire=incentive_per_hire

    def calculate_total_incentive(self):
        total_incentive=self.recuriment_count*self.incentive_per_hire
        print("Recuriment count:",self.recuriment_count)
        print("Incentive per hire:",self.incentive_per_hire)
        print("Total incentive:",total_incentive)

id=int(input("Enter id="))
name=input("Enter name=")
salary=float(input("Enter salary="))
recuriment_count=int(input("Enter recuriment count="))
incentive_per_hire=float(input("Enter incentive per hire="))

hr=HR(id,name,salary,recuriment_count,incentive_per_hire)
hr.display()
hr.calculate_total_incentive()