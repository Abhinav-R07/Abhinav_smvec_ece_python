username = "student"
password = "python123"
entered_username = input("Enter username: ")
entered_password = input("Enter password: ")
username_correct = entered_username == username
password_correct = entered_password == password
login_success = username_correct and password_correct
print("Username: ", username_correct)
print("Password: ", password_correct)
print("Login: ", login_success)
