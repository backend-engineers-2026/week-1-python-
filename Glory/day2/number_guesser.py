import random

secret_number = random.randint(1, 10)

for attempt in range(1, 6):
    if attempt == 1:
        user_guess = int(input("Enter a number: "))
    else:
        user_guess = int(input("Try again: "))

    print(f"Attempt {attempt} of 5")

    if user_guess == secret_number:
        print(f"Correct! You got it in {attempt} attempts")
        break
    elif user_guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

    if attempt == 5:
        print(f"Game over! The number was {secret_number}")
    
