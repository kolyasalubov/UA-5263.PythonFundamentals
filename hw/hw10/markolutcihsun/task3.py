class Employee:
    """This class represents an employee."""
    employee_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    @classmethod
    def display_count(cls):
        print("Total employees:", cls.employee_count)

    def display_employee(self):
        print(f"Name: {self.name}, Salary: {self.salary}")


employee1 = Employee("Tom", 1500)
employee2 = Employee("Anna", 2000)
employee3 = Employee("John", 2500)

Employee.display_count()

employee1.display_employee()
employee2.display_employee()
employee3.display_employee()

print("Base class:", Employee.__base__)
print("Class namespace:", Employee.__dict__)
print("Class name:", Employee.__name__)
print("Module:", Employee.__module__)
print("Documentation:", Employee.__doc__)
