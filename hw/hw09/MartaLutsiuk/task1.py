from random import randint

def number_guessing_game():
    secret_number = randint(1, 100)
    max_tries = 10
    guessed = False

    print("I have picked a number between 1 and 100.")
    print(f"You have {max_tries} tries to guess it.\n")

    for attempt in range(1, max_tries + 1):
        try:
            guess = int(input(f"Attempt {attempt}/{max_tries} - Enter your guess: "))
        except ValueError:
            print("Please enter a valid integer.\n")
            continue

        if guess == secret_number:
            guessed = True
            break
        elif guess < secret_number:
            print("Too low! Try a higher number.\n")
        else:
            print("Too high! Try a lower number.\n")

    if guessed:
        print(f"Congratulations! You guessed the number {secret_number} "
              f"in {attempt} attempt(s).")
    else:
        print(f"Sorry, you've used all {max_tries} attempts. "
              f"The number was {secret_number}.")

if __name__ == "__main__":
    number_guessing_game()