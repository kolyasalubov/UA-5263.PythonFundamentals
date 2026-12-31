"""Task 2: Human class with instance, class and static methods."""


class Human:
    """Human with a name."""

    species = "Homosapiens"

    def __init__(self, name):
        """Store the person's name."""
        self.name = name

    def welcome(self):
        """Print a welcome message for the person."""
        print(f"Welcome, {self.name}!")

    @classmethod
    def get_species(cls):
        """Return information about the species."""
        return f"Species: {cls.species}"

    @staticmethod
    def get_message():
        """Return an arbitrary message."""
        return "Have a nice day!"


if __name__ == "__main__":
    for person in (Human("Anna"), Human("Ivan")):
        person.welcome()

    print(Human.get_species())
    print(Human.get_message())
