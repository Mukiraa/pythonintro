

def welcome():
    print("Welcome home")
    print("You are welcomed")
    print("Feel at home")
welcome()
def greet(name):
    print(f"Hi, {name}, Please login")
greet("Joseph")
greet("Mark")
greet("Andrew")

def sum(num1, num2):
    return num1 + num2
print(sum(10,23))
print(sum(76, 92))

def calculate_area(length, width):
    area = length*width
    return area
print(calculate_area(12,24))

def calculate_bmi(weight, height):
    bmi = weight/ height
    return bmi
print(calculate_bmi(40,2))
if calculate_bmi => 30:
    print("Obese")
elif calculate_bmi >= 25 and calculate_bmi<30:
    print("Overweight")
elif calculate_bmi >= 18.5 and calculate_bmi< 25:
    print("Normal weight")
else:
    print("Underweight")
