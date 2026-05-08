class Employee:
    def __init__(self,id,name,salary_per_day):
        self.id=id
        self.name=name
        self.salary_per_day=salary_per_day

    def display(self):
        print("Id:",self.id)
        print("Name:",self.name)
        print("Salary_per_day:",self.salary_per_day)


class payrollEmployee(Employee):
    def __init__(self, id, name, salary_per_day,attendence_day):
        super().__init__(id, name, salary_per_day)
        self.attendence_day=attendence_day

    def calculate_salary(self):
        total_salary=self.salary_per_day*self.attendence_day
        print("Attendence day:",self.attendence_day)
        print("Total salary:",total_salary)

id=int(input("Enter id="))
name=input("Enter name=")
salary_per_day=float(input("Enter salary per day="))
attendence_day=int(input("Enter how many day present="))

p=payrollEmployee(id,name,salary_per_day,attendence_day)
p.display()
p.calculate_salary()
        