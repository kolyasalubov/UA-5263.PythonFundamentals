class WrongDayError(Exception):
    pass

def find_day(day_number):
    week = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    if day_number < 1 or day_number > 7:
        raise WrongDayError("Choose a number from 1 to 7!")

    return week[day_number - 1]

if __name__ == "__main__":
    try:
        user_number = int(input("Enter weekday number: "))
        day_name = find_day(user_number)
        print("Today is", day_name)

    except ValueError:
        print("You need to enter a number!")

    except WrongDayError as error:
        print(error)
