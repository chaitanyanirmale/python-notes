# Create a Python program that:
# - Accepts two numbers from the user.
# - Performs addition, subtraction, multiplication, division, modulus, and floor division.
# - Displays all results.

def arithmetic_calculator():
  a = int(input("Enter First Number: "))
  b = int(input("Enter Second Number: "))

  print("---------------------")
  print(f"Addition: {a + b}")
  print(f"Subtraction: {a - b}")
  print(f"Multiplication: {a * b}")
  if b != 0:
    print(f"Division: {a / b}")
    print(f"Modulus: {a % b}")
    print(f"Floor Division: {a // b}")
  else:
    print("Division, modulus and floor division are not possible by zero.")
  print('---------------------')

# arithmetic_calculator()

# ----------------------------------------------------

# Create a program that:
# - Accepts student marks.
# - Checks whether marks are greater than or equal to 40.
# - Displays Passed or Failed.

def result():
  marks = float(input('Enter the marks: '))

  if marks < 0 or marks > 100:
    print("Invalid marks")
  elif marks >= 40:
    print("Passed")
  else:
    print("Failed")

# result()

# -------------------------------------------------

# Create a program that:
# - Accepts a username and password.
# - Checks whether the username is "admin" and password is "12345".
# - Displays Login Successful or Invalid Credentials.
# Use the and operator.

def login():
  username = input('Enter Username: ')
  password = input('Enter Password: ')

  if username == 'admin' and password == '12345':
    print('Login Successful')
  else: 
    print('Invalid Credentials')

# login()

# ------------------------------------------------------

# Create a program that:
# - Accepts electricity units consumed.
# - Calculates the bill using these rates:
#   - First 100 units: ₹5 per unit.
#   - Next 100 units: ₹7 per unit.
#   - Above 200 units: ₹10 per unit.
# - Displays the total bill.
# Hint: Use arithmetic operators and conditional statements. For example, 250 units cost ₹1,800.

def electricity_bill():
  units = float(input('Enter units consumed: '))
  if units < 0:
    print("Invalid units")

  elif units <= 100:
    bill = units * 5
    print(f"Electricity Bill: ₹{bill:.2f}")

  elif units <= 200:
    bill = (100 * 5) + ((units - 100) * 7)
    print(f"Electricity Bill: ₹{bill:.2f}")

  else:
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)
    print(f"Electricity Bill: ₹{bill:.2f}")

# electricity_bill() 

# -------------------------------------------------

# Create a program that:
# - Starts with a balance of ₹10,000.
# - Accepts a deposit amount.
# - Adds the deposit to the balance.
# - Accepts a withdrawal amount.
# - Subtracts the withdrawal from the balance.
# - Displays the final balance.
# Bonus: Prevent withdrawal if the amount is greater than the available balance.
  

def bank_account():
  balance = 10000

  deposit = float(input('Enter the amount to deposit: '))
  withdraw = float(input('Enter the amount to withdraw: '))
  balance += deposit
  if withdraw <= balance:
    balance -= withdraw
    print(f"Final Balance: ₹{balance:.2f}")
  else:
    print("Insufficient Balance")

bank_account()



