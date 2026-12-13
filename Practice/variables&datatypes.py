# Exercise 1 – Basic variable declaration
# Create variables for:

name = "Ajnikya"
age = 20
city = "Pune"
qualification = "Master's degree"

print(f"My name is {name}")
print(f"My age is {age}")
print(f"I live in {city}")
print(f"I have completed {qualification}")

#--------------------------------------------------
# Exercise 2 – Data types
# Create five variables containing:

number = 20
price = 199.50
name = "Rahul"
passed = True
users = ['Ajinkya', 'Rohit', 'Manish']

print(f"Number: {number}, Type: {type(number)}")
print(f"Price: {price}, Type: {type(price)}")
print(f"Name: {name}, Type: {type(name)}")
print(f"Pass: {passed}, Type: {type(passed)}")
print(f"Users: {users}, Type: {type(users)}")

#--------------------------------------------------
# Exercise 3 – Basic calculations
# Create two variables:

a = 25
b = 10

print(f"Addition: {a + b}")
print(f"Subtraction: {a - b}")
print(f"Multiplication: {a * b}")
print(f"Division: {a / b}")
print(f"Floor Division: {a // b}")
print(f"Modulus: {a % b}")

#--------------------------------------------------
# Exercise 4 – Type conversion
# Create these variables:

num1 = "100"
num2 = "50"

print(f"Sum: ", int(num1) + int(num2))

#---------------------------------------------------
# Exercise 5 – Float conversion
# Create a variable:

price = "199.99"

print(f"Total Price: ", float(price) + 50)

#---------------------------------------------------
# Exercise 6 – User input
# Ask the user to enter:
# - Name
# - Age
# - Salary
# Print all three details with appropriate labels.

name = input("Enter the Name: ")
age = int(input("Enter the age: "))
salary = float(input("Enter the salary: "))

print(f"The username is: {name}")
print(f"Age is: {age}")
print(f"Salary is: {salary}")

#--------------------------------------------------
# Exercise 7 – Calculate age
# Ask the user to enter their birth year.

# Calculate their approximate age using the current year, 2026.

birth_year = int(input('Enter your Birth Year: '))
current_year = 2026

print(f"Your approximate age is: ", current_year - birth_year)

#--------------------------------------------------
# Exercise 8 – Swap variables
# Create two variables:

a = 10
b = 20

a, b = b, a

print(a, b)

#--------------------------------------------------
# Exercise 9 – Simple interest
# Ask the user to enter:
# - Principal amount
# - Rate of interest
# - Time in years
# Calculate simple interest using: si = p * r * t/ 100

p = float(input('Enter the Principal amount: '))
r = float(input("Enter rate of intrest: "))
t = float(input("Enter time in years: "))

si = (p * r * t)/100

print(f"Simple Interest is: {si}")

#---------------------------------------------------
# Exercise 10 – Employee salary calculation
# Create a program that accepts:
# - Employee name
# - Basic salary
# - Bonus
# - Allowance

def employee_details():
  name = input("Enter the employee name: ")
  basic_salary = float(input("Enter the basic salary: "))
  bonus = float(input("Enter the bonus: "))
  allowance = float(input('Enter the allowance: '))

  total_salary = basic_salary + bonus + allowance

  print(f"Total salary of {name}: {total_salary:.2f}")

employee_details()