"""Task 1: check whether the entered age is even or odd."""


class NegativeAgeError(Exception):
    """Error raised when the age is negative."""


def check_age(age):
    """Return 'even' or 'odd', or raise NegativeAgeError."""
    if age < 0:
        raise NegativeAgeError("Age cannot be negative.")
    return "even" if age % 2 == 0 else "odd"


def main():
    """Ask for the age and print the result."""
    try:
        age = int(input("Enter your age: "))
        parity = check_age(age)
    except ValueError:
        print("Age must be an integer.")
    except NegativeAgeError as error:
        print(f"Invalid age: {error}")
    else:
        print(f"Your age {age} is {parity}.")


if __name__ == "__main__":
    main()
