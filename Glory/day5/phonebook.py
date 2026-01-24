phonebook = {}

def phonebook_menu():
    print("=== Phonebook Menu ===")
    print("1. Add contacts")
    print("2. View contacts")
    print("3. Search contact")
    print("4. Delete contact")
    print("5. Exit")

def add_contact():
    name = input("\nEnter name: ")
    number = input("Enter phone number: ")

    if name in phonebook:
        print(f"\nContact '{name}' already exists.")
    else:
        phonebook[name] = number
        print(f"\nContact '{name}' added!")

def view_contacts():
    if len(phonebook) == 0:
        print("\nPhone book is empty.")
        return
    
    for name in sorted(phonebook, key=str.lower):
        print(f"{name}: {phonebook[name]}")
        print(f"You have {len(phonebook)} contacts in your phonebook.")

def search_contact():
    name = input("Enter name to search: ")
    number = phonebook.get(name)

    if number:
        print(f"\n{name}'s number is {number}")
    else:
        print(f"\nContact not found.")

def delete_contact():
    name = input("Enter name to delete: ")

    if name in phonebook:
        del phonebook[name]
        print(f"\nContact '{name}' deleted.")
    else:
        print(f"\nContact not found.")

def main():
    while True:
        phonebook_menu()
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("\nExiting Phonebook. Goodbye!")
            break
        else:
            print("\nInvalid choice. Try again.")

if __name__ == "__main__":
    main()