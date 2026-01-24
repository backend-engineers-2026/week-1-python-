# takes text as input, processes it (uppercase, lowercase, count characters, count words, find and replace), prints processed text

def to_uppercase(text):
    return text.upper()

def to_lowercase(text):
    return text.lower()

def count_words(text):
    words = text.split() # The quick brown fox. ["The", "quick", "brown", "fox"]
    return len(words)

def count_characters(text):
    return len(text) # len() counts all characters including whitespaces, periods and special characters

def reverse_text(text):
    return text[::-1] # text[::-1]

def find_replace(text, find_str, replace_str):
    return text.replace(find_str, replace_str) # text.replace(old_string, new_string)

def process_text():
    prettier = "="*3
    print(f"{prettier} SIMPLE TEXT PROCESSOR {prettier}")
    print("Enter your text below:")

    user_text = input("> ")

    print("\nWhat would you like to do with the text?")
    print("""
        1. Convert to UPPERCASE
        2. Convert to lowercase
        3. Count words
        4. Count characters
        5. Reverse text
        6. Find and replace
        7. Do everything
        8. Exit
""")
    
    while True:
        choice = input("\nChoose an option (1-8): ")

        if choice == "1":
            result = to_uppercase(user_text)
            print(f"\nResult: {result}")

        elif choice == "2":
            result = to_lowercase(user_text)
            print(f"\nResult: {result}")
        
        elif choice == "3":
            result = count_words(user_text)
            print(f"\nWord count: {result}")
        
        elif choice == "4":
            result = count_characters(user_text)
            print(f"Characters (with spaces): {result}")
        
        elif choice == "5":
            result = reverse_text(user_text)
            print(f"\nReversed: {result}")

        elif choice == "6":
            find_str = input("Enter the text to find: ")
            replace_str = input("Enter the text to replace: ")
            result = find_replace(user_text, find_str, replace_str)

            if find_str in user_text:
                print(f"\nResult: {result}")
            else: 
                print("\nEnter text that is in the provided sentence.")
        
        elif choice == "7":
            print("\n=== ALL OPERATIONS ===")
            print(f"Uppercase: {to_uppercase(user_text)}")
            print(f"Lowercase: {to_lowercase(user_text)}")
            print(f"Word count: {count_words(user_text)}")
            print(f"Character count: {count_characters(user_text)}")
        
        elif choice == "8":
            print("oops!")
            break

        else:
            print("Invalid choice. Choice must be 1-8.")

if __name__ == "__main__":
    process_text()