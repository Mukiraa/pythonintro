Employee_name = input("Enter your name:")
print(Employee_name)
Hours_worked = input("Enter hours worked:")
print(Hours_worked)
Hourly_rate = input("Enter hourly rate:")
Gross_salary = print(int(Hours_worked)*int(Hourly_rate))
Tax_rate = 0.1
Tax_amount = print(int(Gross_salary)*float(Tax_rate))
print(int(Gross_salary)-int(Tax_amount))