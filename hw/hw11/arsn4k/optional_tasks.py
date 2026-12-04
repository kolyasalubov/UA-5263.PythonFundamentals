# Task 1 (optional)
class CustomError(Exception):
    def __init__(self, data):
        self.data = data

    def __str__(self):
        return self.data

def age_even_checker(number):
    if number < 0 or number > 100:
        raise CustomError("Wrong age")
    
    elif number % 2 == 0:
        print("Your age is even")
    
    else:
        print("Your age is odd")
    
def task_1():
    while True:
        try:
            age = int(input("Please enter your age: "))
            age_even_checker(age)

        except ValueError:
            print("Please, enter a number")

        except CustomError as e:
            print(e)
        
        except Exception:
            print("Error occured during entering the age")
        
        else:
            break

#task_1()

# Task 2 (optional)
week_dict = {1: "Monday", 2: "Tuesday", 3: "Wednesday",
            4: "Thursday", 5: "Friday", 6: "Saturday", 7: "Sunday"}

def task_2():
    while True:
        try:
            day = int(input("Enter a number of week's day: "))
            print(f"Number {day} is {week_dict[day]}")

        except ValueError:
            print("Please enter a valid integer")

        except KeyError:
            print("Please enter a number from 1 to 7")

        else:
            break

#task_2()


# Tasks from presentation
def presentation_task_1():
    while True:
        try:
            user_input = int(input("Введіть ціле число для визначеності парності: "))
            if user_input % 2 == 0:
                print(f"{user_input} є парним числом")
                break
            else:
                print(f"{user_input} не є парним числом")
                break
        except ValueError:
            print("Помилка введення, спробуй ще раз")

#presentation_task_1()

def division_calculator():
    while True:
        user_input = input("Введіть два числа через кому: ")
        try:
            num1, num2 = user_input.split(",")
            result = float(num1) / float(num2)

        except ValueError:
            print("Неправильно введені дані")

        except ZeroDivisionError:
            print("На нуль ділити не можна")

        except Exception as e:
            print(f"Інша помилка: {e}")

        else:
            print(f"Результат: {result}")
            break

        finally:
            print("Спробу завершено")

#division_calculator()