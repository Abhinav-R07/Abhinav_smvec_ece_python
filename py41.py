username = input("Enter the username:")
password = input("Enter the password:")
if(username == "Student"):
    if(password == "Student@123"):
        print("Login Successful")
    else:
        print("Password Incorrect")
else:
    print("Incorrect Username")
