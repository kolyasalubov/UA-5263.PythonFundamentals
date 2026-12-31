class Human:
    def __init__(self, name):
        self.name = name
       
    def greet(self):
        print(f"Hello, my name is {self.name}.")

    @staticmethod
    def arbitrary_message():
        return "Hello! Have a great day!"

    def get_species(self):
        return "Homo sapiens"

person = Human("Alice")
person.greet()
print(person.arbitrary_message())
print(person.get_species())