# LOOPS,  RANGE, IF AND IF ELSE STATEMENTS

# range creates a sequence of indexes

name = input("Enter your name: ")

print("\nPrinting each letter with its position:")

for i in range(len(name)):   
    letter = name[i]

    if letter.isalpha():
        if letter.lower() in "aeiou":
            print(f"Position {i}: {letter} → Vowel")
        else:
            print(f"Position {i}: {letter} → Consonant")
    elif letter == " ":
        print(f"Position {i}: Space detected")
    else:
        print(f"Position {i}: {letter} → Special character")
