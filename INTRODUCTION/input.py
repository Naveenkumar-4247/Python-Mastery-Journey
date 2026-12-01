#Q1. User Name

name = input("Enter your name:")
print("Welcome,",name)

#Q2. User Age

age = int(input("Enter your age:"))
print("Your age is:",age)

#Q3. Add Two Numbers

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
total = a + b
print("Total:",total)

#Q4. Rectangle Area

length = int(input("Enter length:"))
width = int(input("Enter width:"))
area = length * width
print("Area of Rectangle:",area)

#$Q5. Circle Area

radius = int(input("Enter radius:"))
circle = 3.14 * radius**2
print("Circle Area:",circle)

#Q6. Temperature Converter

celsius = int(input("Enter celsius:"))
fahrenheit = (celsius * 9/5) + 32
print("Fahrenheit:",fahrenheit)

#Q7. Simple Interest Calculator

Principal = int(input("Principal:"))
Rate = int(input("Rate:"))
Time = int(input("Time:"))
si = (Principal * Rate * Time) / 100
print("Simple Interest:",si)
total = Principal + si
print("Total Amount:",total)

#Q8. BMI Calculator

weight = int(input("Enter Weight:"))
height = float(input("Enter Height:"))
bmi = weight / (height ** 2)
print("BMI:",bmi)

#Q9. Student Total and Percentage

tamil = int(input("Tamil mark:"))
english = int(input("English mark:"))
maths = int(input("Maths mark:"))
science = int(input("Science mark:"))
social = int(input("Social mark:"))

total = tamil + english + maths + science + social
print("Total Marks:",total)
percentage = total/500*100
print("Percentage:",percentage,"%")

#Q10. Employee Salary Calculator

salary = int(input("Basic Salary:"))
allowance = int(input("Allowance:"))
deduction = int(input("Deduction:"))
total = salary + allowance - deduction
print("Net Salary:",total)

#Q11. Shopping Bill Calculator

product_1 = float(input("Product 1:"))
product_2 = float(input("Product 2:"))
product_3 = float(input("Product 3:"))
total = product_1 + product_2 + product_3
print("Total Bill:",total)

#Q12. Average of Five Numbers

a = int(input("firs number:"))
b = int(input("second number:"))
c = int(input("third number:"))
d = int(input("fourth number:"))
e = int(input("fifth number:"))
average = (a+b+c+d+e)/5
print("Average:",average)

#Q13. Travel Distance and Time

speed = int(input("Speed:"))
time = int(input("Time:"))
distance = speed * time
print("Speed:",speed,"km/h")
print("Time:",time,"hours")
print("Distance:",distance,"km")

#Q14. Personal Information Collector

name = input("Enter your name:")
age = int(input("Enter your age:"))
city = input("Enter City:")
course = input(" Enter Course:")
college = input("Enter College:")
print("========== PROFILE ==========")
print("Name:",name)
print("Age:",age)
print("City:",city)
print("Course:",course)
print("College:",college)
print("=============================")

#Q15. Monthly Expense Calculator

income = int(input("Monthly Income:"))
food = int(input("Food Expense:"))
transport = int(input("Transport Expense:"))
shopping = int(input("Shopping Expense:"))
other_expense = int(input("Other Expenses:"))
total_expense = food + transport + shopping + other_expense
balance = income - total_expense

print("Monthly Income:",income)
print("Food Expense:",food)
print("Transport Expense:",transport)
print("Shopping Expense:",shopping)
print("Other Expenses:",other_expense)
print("Total Expense:",total_expense)
print("Remaining Balance:",balance)



