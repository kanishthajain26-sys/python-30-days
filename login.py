correct_username = "admin"
correct_password = "12345"

username = input("enter your name: ")
password = input("enter your password: ")


if username == correct_username and password == correct_password:
    print("login successful")

else:
    print("Invalid username or password")
