random_number = 70
while True:
    guess = int(input("Guess a number between 1 and 100: "))
    if guess < random_number:
        print("Too low! Try again.")
    elif guess > random_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You've guessed the correct number.")
        break
# I will learn on how to use import random module to generate random numbers later
