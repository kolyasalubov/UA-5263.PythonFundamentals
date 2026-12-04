class Human:
    def __init__(self, name):
        self.name = name

    def welcome_message(self):
        print(f"Welcome, {self.name}!")

    @classmethod
    def species(cls):
        return "Homosapiens"

    @staticmethod
    def message():
        return "Have a nice day!"

person1 = Human("Tom")
person2 = Human("Anna")
person1.welcome_message()
person2.welcome_message()
print(Human.species())
print(Human.message())
