# Project: Week 1 Finale - Expense Tracker
# Concepts: Loops (While), Lists, Dictionaries, Summing

expenses = []  # List to store our data

print("💰 Welcome to the Expense Tracker 💰")

while True:
    print("\n1. Add Expense")
    print("2. View Summary")
    print("3. Exit")

    choice = input("Choose an option (1-3): ")

    # OPTION 1: ADD DATA
    if choice == "1":
        name = input("What did you buy? ")
        amount = float(input("How much was it (KES)? "))

        # Store as a Dictionary inside the List
        transaction = {"item": name, "cost": amount}
        expenses.append(transaction)
        print("✅ Saved!")

    # OPTION 2: PROCESS DATA
    elif choice == "2":
        if len(expenses) == 0:
            print("⚠️ No expenses yet.")
        else:
            print("\n--- Your Spending ---")
            total = 0

            # Loop through the list
            for entry in expenses:
                print(f"- {entry['item']}: KES {entry['cost']}")
                total += entry["cost"]  # Accumulate the total

            print(f"---------------------")
            print(f"TOTAL SPENT: KES {total}")

    # OPTION 3: BREAK THE LOOP
    elif choice == "3":
        print("Goodbye! Save that money. 💸")
        break

    else:
        print("❌ Invalid choice. Try again.")
