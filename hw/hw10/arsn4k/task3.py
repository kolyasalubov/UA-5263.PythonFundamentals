class Employee:
    """Employee class"""

    employee_counter = 0

    def __init__(self, name, salary = 1000):
        self.name = name
        self.salary = salary

        Employee.employee_counter += 1

    def display_employee_info(self):
        print(f"Employee: {self.name}\nSalary: {self.salary}\n")

    @classmethod
    def display_employee_counter(cls):
        print(f"The total number of employees: {cls.employee_counter}\n")


employee_1 = Employee("Alex")
employee_2 = Employee("Arsen", 2000)

employee_1.display_employee_info()
employee_2.display_employee_info()

Employee.display_employee_counter()


print(Employee.__bases__)
print(Employee.__dict__)
print(Employee.__name__)
print(Employee.__module__)
print(Employee.__doc__)
