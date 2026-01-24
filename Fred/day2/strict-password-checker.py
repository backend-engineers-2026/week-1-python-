# Ask user for a password
password = input("Enter your password: ")

# Check if it is at least 8 characters long and NOT "password123"
if len(password) >= 8 and password != "password123":
    print("Access Granted")
else:
    print("Access Denied")
