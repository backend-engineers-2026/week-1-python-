# Ask user for a password
password = input("Enter your password: ")

# Check if it is at least 8 characters long and NOT "password124"
if len(password) >= 8 and password != "password124":
    print("Access Granted")
else:
    print("Access Denied")
