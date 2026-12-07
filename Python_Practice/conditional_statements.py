# Exercise 1 – Even or Odd
# Create a program that:
# - Accepts a number from the user.
# - Checks whether the number is even or odd.
# - Displays the appropriate message.
# Hint: Use the modulus operator %.

def odd_even():
  num = int(input('Enter the number: '))
  if num % 2 == 0:
    print('The given number is even')
  else:
    print('The given number is odd')

# odd_even()
# -------------------------------------------------
# Exercise 2 – Student grading system
# Accept student marks and display grades:
# Marks	Grade
# 90–100	A
# 75–89	B
# 60–74	C
# 40–59	D
# Below 40	Fail

# Bonus: Reject marks below 0 or above 100.

def display_grade():
  marks = float(input('Enter the marks: '))

  if marks < 0 or marks > 100:
    print('Marks can not be negative or greater than 100')
  elif marks >= 90:
    print("Grade A")
  elif marks >= 75:
    print("Grade B")
  elif marks >= 60:
    print("Grade C")
  elif marks >= 40:
    print("Grade D")
  else: 
    print('Failed')

# display_grade()
# -------------------------------------------------

# Exercise 3 – Login system
# Create a login system:
# - Accept username and password.
# - If username is admin, check the password.
# - If password is 12345, display Login Successful.
# - If username is correct but password is wrong, display Incorrect Password.
# - Otherwise, display Invalid Username.
# Use nested if statements.

def login():
  username = input('Enter username: ')
  password = input('Enter password: ')

  if username == 'admin':
    if password == '12345':
      print('Login Successful')
    else:
      print('Incorrect Password')
  else:
    print('Invalid Username')

# login()

# --------------------------------------------------
# Exercise 4 – Electricity bill calculator
# Accept electricity units and calculate the bill:
# - First 100 units: ₹5 per unit.
# - Next 100 units: ₹7 per unit.
# - Above 200 units: ₹10 per unit.
# Use if-elif-else and slab-wise billing logic.

def electricity_bill():
  units = float(input('Enter units consumed: '))
  if units < 0:
    print("Invalid units")
  else:
    if units <= 100:
      bill = units * 5
    elif units <= 200:
      bill = (100 * 5) + ((units - 100) * 7)
    else:
      bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)
    print(f"Electricity Bill: ₹{bill:.2f}")

# electricity_bill()

# -------------------------------------------------

# Exercise 5 – Simple calculator using match-case
# Challenge

# Create a calculator that:
# - Accepts two numbers.
# - Displays a menu:
#   1. Addition
#   2. Subtraction
#   3. Multiplication
#   4. Division
# - Accepts the user's choice.
# - Uses match-case to perform the selected operation.
# - Handles division by zero.
# - Displays an invalid choice message when necessary.

def calculator():
  num1 = int(input('Enter First Number: '))
  num2 = int(input('Enter Second Number: '))

  print(
    ' 1. Addition\n 2. Subtraction\n 3. Multiplication\n 4. Division'
  )
  choice = int(input('Enter choice (1-4): '))

  match choice:
    case 1:
      print(f'Addition is {num1 + num2}')
    case 2:
      print(f'Subtraction is {num1 - num2}')
    case 3:
      print(f'Multiplication is {num1 * num2}')
    case 4:
      if num2 != 0:
        print(f'Division is {num1 / num2:.2f}')
      else:
        print('Cannot divide by zero')
    case _:
      print('Invalid choice')

calculator()