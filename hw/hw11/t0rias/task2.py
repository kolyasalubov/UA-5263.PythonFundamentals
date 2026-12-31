"""Task 2: show the day of the week for the entered number."""

DAYS = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday",
}


def get_day(number):
    """Return the day name or raise KeyError for an unknown number."""
    return DAYS[number]


def main():
    """Ask for a day number and print the day name."""
    try:
        number = int(input("Enter day number (1-7): "))
        day = get_day(number)
    except ValueError:
        print("You must enter an integer.")
    except KeyError:
        print("Day number must be between 1 and 7.")
    else:
        print(day)


if __name__ == "__main__":
    main()
