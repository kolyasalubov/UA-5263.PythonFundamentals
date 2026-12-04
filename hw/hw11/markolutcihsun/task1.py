class NegativeAgeError(Exception):
    pass

def check_age(years):
    if years < 0:
        raise NegativeAgeError("Negative age is not allowed!")

    if years % 2 != 0:
        return f"Age {years} is odd"
    else:
        return f"Age {years} is even"
if __name__ == "__main__":
    try:
        user_age = int(input("How old are you? "))
        answer = check_age(user_age)
        print(answer)

    except ValueError:
        print("Please enter a whole number!")

    except NegativeAgeError as error:
        print(error)

