class Human:
    species = "Homosapiens"

    def __init__(self, name: str):
        self.name = name

    def greetings(self):
         print(f"Welcome {self.name}")

    @classmethod
    def return_species_info(cls):
        return f"Species: {cls.species}"

    @staticmethod
    def random_message():
        return "Hello from static method"

if __name__ == "__main__":
    person_1 = Human("Alex")
    person_1.greetings()
    print(Human.return_species_info())
    print(Human.random_message())