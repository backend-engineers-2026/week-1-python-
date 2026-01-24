"""
Ask the user for their name and current age.
Calculate the specific year they will turn 100 years old.
Print a personalized message.
"""

user_name = input("Please enter your name: ")
current_age = int(input("Please enter your current age: "))
current_year = int(input("Please enter the current year: "))
year_turn_100 = current_year + (100 - current_age)
print(f"Hello {user_name}! You will turn 100 years old in the year {year_turn_100}.")
