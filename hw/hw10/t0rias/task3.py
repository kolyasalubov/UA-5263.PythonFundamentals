"""Task 3: Employee class with an employee counter."""


class Employee:
    """Employee with a name and a salary."""

    total_employees = 0

    def __init__(self, name, salary):
        """Store the employee's data and increase the counter."""
        self.name = name
        self.salary = salary
        Employee.total_employees += 1

    @classmethod
    def show_total(cls):
        """Print the total number of employees."""
        print(f"Total employees: {cls.total_employees}")

    def show_info(self):
        """Print the employee's name and salary."""
        print(f"Name: {self.name}, Salary: {self.salary}")


if __name__ == "__main__":
    employees = [Employee("Anna", 2500), Employee("Ivan", 3000)]

    for employee in employees:
        employee.show_info()

    Employee.show_total()

    print(f"__base__: {Employee.__base__}")
    print(f"__dict__: {Employee.__dict__}")
    print(f"__name__: {Employee.__name__}")
    print(f"__module__: {Employee.__module__}")
    print(f"__doc__: {Employee.__doc__}")
