tasks = []

def todo_menu():
    print("\n=== To-Do List Menu ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark task as completed")
    print("4. Exit")

def add_task():
    task = input("Enter a new task: ")
    tasks.append(task) # adds an item at the end of the list. lists accept
    print(f"Task '{task}' added.")

def view_tasks():
    if len(tasks) == 0:
        print("No tasks yet.")
        return
    
    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1): # counter, task
        print(f"{i}. {task}")

def mark_task_completed():
    view_tasks()
    if len(tasks) == 0:
        return # default returns None
    
    task_number = int(input("\nEnter the task number to mark as completed: "))
    if task_number >= 1 and task_number <= len(tasks):
        complete_task = tasks.pop(task_number - 1) #TODO: understand complete task...
        print(f"Task '{complete_task}' marked as completed!")
    else:
        print("Invalid task number.")

def main():
    while True:
        todo_menu()
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_task_completed()
        elif choice == "4":
            print("\nExiting To-Do List. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()