class Employee:
    """Common base class for all employees."""
    
    emp_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.emp_count += 1

    def display_count(self):
        print(f"Total Employees: {Employee.emp_count}")

    def display_employee(self):
        print(f"Name: {self.name}, Salary: {self.salary}")


emp1 = Employee("Alice", 5000)
emp2 = Employee("Bob", 6500)

emp1.display_employee()
emp2.display_employee()

emp1.display_count()

print("Employee.__base__:", Employee.__base__)
print("Employee.__dict__:", Employee.__dict__)
print("Employee.__name__:", Employee.__name__)
print("Employee.__module__:", Employee.__module__)
print("Employee.__doc__:", Employee.__doc__)
