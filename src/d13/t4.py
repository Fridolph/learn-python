class Department: 
    def __init__(self, name):
        self.name = name
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def show_employees(self):
        print("当前雇员有:")
        for employee in self.employees:
            print(f"{employee.name}")

class Employee:
    def __init__(self, name):
        self.name = name

dept = Department("研发部")
emp1 = Employee("张三")
emp2 = Employee("李四")

dept.add_employee(emp1) # 聚合关系
dept.add_employee(emp2) # 聚合关系

dept.show_employees()