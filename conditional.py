# conditional statements
age = 16
if age >= 18:
    print("You are an adult")
else:
    print("You are a child")
marks = 75
if marks >= 80 and marks <= 100:
    print("Grade A")
elif marks >= 70 and marks < 80:
    print("Grade B")
elif marks >= 60 and marks < 70:
    print("Grade C")
elif marks >= 50 and marks < 60:
    print("Grade D")
else:
    print:("Below Average")
correct_username = "Mark"
correct_password = "123456"
username = input("Enter username:")
password = input("Enter password:")
if username == correct_username and password == correct_password:
    print("Login successful")
else:
    print("Invalid credentials") 