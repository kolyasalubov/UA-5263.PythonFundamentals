import random

def guess_number():
    attempts_quantity = 10
    secret_number = random.randint(1, 100)

    for attempt in range(1, attempts_quantity + 1):

        try:
            guess = int(input(f"Attempt {attempt}/{attempts_quantity}. Guess the number (1-100): "))
        except ValueError:
            print("Please enter a valid integer!")
            continue
        if guess < 1 or guess > 100:
            print("Invalid input! Please enter a number between 1 and 100.")
        elif guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print("Congratulations! You've guessed the secret number.")
            break
    else:
        print(f"Game over! You ran out of attempts. The secret number was {secret_number}.")


if __name__ == "__main__":
    guess_number()