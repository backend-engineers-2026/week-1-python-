name = input("Enter your name: ") # returns a str
age = int(input("Enter your age: "))
years_until_100 = 100 - age

print(f"\nHello, {name}!")
print("Next year, you will be", age + 1, " years old.")
print(f"And you will turn 100 years old in {years_until_100} years.")