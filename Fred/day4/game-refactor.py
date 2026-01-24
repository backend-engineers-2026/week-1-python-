# Take yesterday's game and wrap it in a function called `start_game()`.

# - Create a separate function `check_guess(actual, guess)` that returns a boolean.
random_number = 70


def check_guess(actual, guess):
    return actual == guess


def start_game():
    while True:
        guess = int(input("Guess a number between 1 and 100: "))
        if check_guess(random_number, guess):
            print("Congratulations! You've guessed the correct number.")
            break
        elif guess < random_number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")


if __name__ == "__main__":
    start_game()
