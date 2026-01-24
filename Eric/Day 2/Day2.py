# STRINGS

user_name = input("Enter your name: ")
favorite_word = input("Enter your favorite word: ")

# String operations
upper_name = user_name.upper()
lower_word = favorite_word.lower()
name_length = len(user_name)
word_length = len(favorite_word)
combined = user_name + " " + favorite_word
reversed_name = user_name[::-1]
initials = user_name[0] + favorite_word[0]

print("\n My String results are:")
print(f"Your name in uppercase: {upper_name}")
print(f"Your favorite word in lowercase: {lower_word}")
print(f"Length of your name: {name_length} characters")
print(f"Length of your favorite word: {word_length} characters")
print(f"Combined username: {combined}")
print(f"Your name reversed: {reversed_name}")
print(f"Your initials: {initials}")
