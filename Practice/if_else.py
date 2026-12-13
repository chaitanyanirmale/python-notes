#1) WAP to check if a number entered by the user is even or odd

number = int(input("Enter the Number: "))
if(number % 2 == 0):
  print("Even")
else: 
  print("Odd")

#2) WAP to find the greatest of three numbers entered by the user

a = int(input("Enter the first Number: "))
b = int(input("Enter the second Number: "))
c = int(input("Enter the third Number: ")) 

if(a >= b and a >= c):
  print("First no. is greatest")
elif(b >= c):
  print("Second no. is greatest")
else: 
  print("Third is largest")

#3) WAP to check if a number is multiple of 7 or not

number = int(input("Enter number: "))

if(number % 7 == 0):
  print("Multiple of 7")
else:
  print("Not a multiple of 7")

#--------------------------------------------------
# Exercise 1 – Positive, Negative or Zero

# Ask the user to enter a number.
# - If greater than 0, print Positive.
# - If less than 0, print Negative.
# - Otherwise, print Zero.

number = int(input("Enter the number: "))
if number < 0:
  print("Negative")
elif number > 0:
  print("Positive")
else:
  print("Zero")

#-------------------------------------------------

# Exercise 3 – Voting Eligibility

# Ask the user to enter their age.
# - Age 18 or above: Eligible to vote.
# - Otherwise: Not eligible to vote.

age = int(input("Enter the age: "))
if age < 0:
  print("Invalid age")
elif age >= 18:
  print("Eligible to vote")
else:
  print("Not eligible to vote")
#---------------------------------------------------
# Exercise 4 – Find the Greatest Number

# Accept two numbers from the user.
# Print the greatest number. If both are equal, print Both numbers are equal.

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

if num1 == num2:
  print("Both numbers are equal")
elif num1 > num2:
  print(f"Greatest number: {num1}")
else:
  print(f"Greatest number: {num2}")

#--------------------------------------------------
# Exercise 5 – Pass or Fail

# Accept marks from the user.
# - Marks 35 or above: Pass.
# - Below 35: Fail.
# Also, reject marks below 0 or above 100.

marks = int(input("Enter the marks: "))
if marks < 0 or  marks > 100:
  print("Invalid marks")
elif marks >= 35:
  print("Pass")
else:
  print("Fail")

#---------------------------------------------------
# Exercise 6 – Grade Calculator

marks = int(input("Enter the marks: "))

if marks < 0 or marks > 100:
  print("Invalid marks")
elif marks >= 90:
  print("Grade A")
elif marks >= 80:
  print("Grade B")
elif marks >= 70:
  print("Grade C")
elif marks >= 60:
  print("Grade D")
elif marks >= 35:
  print("Grade E")
else:
  print("Fail")

#---------------------------------------------------
# Exercise 7 – Greatest Among Three Numbers

# Accept three numbers and print the greatest number.
# Handle cases where two or all three numbers are equal.

a = int(input("Enter 1st Number: "))
b = int(input("Enter 2nd Number: "))
c = int(input("Enter 3rd Number: "))

if a == b == c:
    print("All three numbers are equal.")
elif a >= b and a >= c:
    print("Greatest number is:", a)
elif b >= a and b >= c:
    print("Greatest number is:", b)
else:
    print("Greatest number is:", c)

#---------------------------------------------------
# Exercise 8 – Leap Year Checker

# Accept a year and check whether it is a leap year.

# Hint:
# - Divisible by 400 → Leap year.
# - Divisible by 100 → Not a leap year.
# - Divisible by 4 → Leap year.
# - Otherwise → Not a leap year.

year = int(input("Enter the year: "))

if year % 400 == 0:
  print(year, "is a Leap Year")
elif year % 100 == 0:
  print(year, "is not a Leap Year")
elif year % 4 == 0:
  print(year, "is a Leap Year")
else:
  print(year, "is not a Leap Year")

#--------------------------------------------------
# Exercise 9 – Simple Calculator

# Accept two numbers and an operator (+, -, *, /).

# Perform the selected operation.

# Requirements:
# - Handle invalid operators.
# - Handle division by zero.

num1 = int(input("Enter the First number: "))
num2 = int(input("Enter the Second number: "))
choice = input('Enter choice (+, -, *, /): ')

if choice == "+":
  print(f"Addition of two numbers: {num1+num2}")
elif choice == "-":
  print(f"Subtraction of two numbers: {num1-num2}")
elif choice == "*":
  print(f"Multiplication of two numbers: {num1*num2}")
elif choice == "/":
  if num2 != 0:
    print(f'Division is {num1 / num2:.2f}')
  else:
    print('Cannot divide by zero')
else:
  print("Invalid Operator")
#---------------------------------------------------

# Exercise 10 – Electricity Bill Calculator

# Accept electricity units consumed.

# Calculate the bill using these slabs:
# Units	Rate
# First 100 units	₹5/unit
# Next 100 units	₹7/unit
# Above 200 units	₹10/unit

# For example, if consumption is 250 units:
# - First 100 = ₹500
# - Next 100 = ₹700
# - Remaining 50 = ₹500
# - Total = ₹1,700

units = float(input('Enter units consumed: '))
if units < 0:
  print("Invalid units")
elif units <= 100:
  bill = units * 5
elif units <= 200:
  bill = (100 * 5) + ((units - 100) * 7)
else:
  bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)
print(f"Electricity Bill: ₹{bill:.2f}")

#---------------------------------------------------
# Exercise 11 – Character Checker
# Accept one character from the user.

# Check whether it is:
# - Uppercase alphabet
# - Lowercase alphabet
# - Digit
# - Special character

char = input("Enter a character: ")

if len(char) != 1:
  print("Please enter only one character.")
elif char.isupper():
  print("Uppercase alphabet")
elif char.islower():
  print("Lowercase alphabet")
elif char.isdigit():
  print("Digit")
else:
  print("Special character")
#---------------------------------------------------
# Exercise 12 – Triangle Validity

# Accept three sides of a triangle.

# Check whether the triangle is valid.

# Hint: The sum of any two sides must be greater than the third side.

# If valid, identify whether it is:
# - Equilateral
# - Isosceles
# - Scalene

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if (a+b)>c and (a+c)>b and (b+c)>a:
  if a == b == c:
    print("The Triangle is Equilateral")
  elif a == b or b == c or a == c:
    print("The Triangle is Isosceles")
  else:
    print("The Triangle is Scalene")
else:
  print("Not a triangle")

#--------------------------------------------------

# Exercise 13 – Login Authentication

# Set predefined credentials:
correct_username = "admin"
correct_password = "python123"
# Ask the user to enter username and password.
# - Both correct → Login successful.
# - Username incorrect → Invalid username.
# - Password incorrect → Invalid password.
# - Both incorrect → Invalid credentials.

username = input("Enter the username: ")
password = input("Enter the password: ")

if username == correct_username and password == correct_password:
  print("Login Successful")
elif username != correct_username and password != correct_password:
  print("Invalid Credentials")
elif username != correct_username:
  print("Invalid username")
else:
  print("Invalid password")

#-------------------------------------------------
# Exercise 14 – ATM Withdrawal

# Assume the account balance is ₹10,000.
# Ask the user to enter a withdrawal amount.
# Conditions:
# - Amount must be greater than zero.
# - Amount must be a multiple of 100.
# - Amount must not exceed the account balance.
# Print the remaining balance after successful withdrawal.

balance = 10000
deposit = float(input('Enter the amount to deposit: '))
withdraw = float(input('Enter the amount to withdraw: '))
balance += deposit
if withdraw <= balance:
  balance -= withdraw
  print(f"Final Balance: ₹{balance:.2f}")
else:
  print("Insufficient Balance")

#----------------------------------------------------
# Exercise 15 – Discount Calculator

# Accept the shopping amount.

# Apply discounts:
# Shopping amount	Discount
# Below ₹1,000	0%
# ₹1,000–₹4,999	5%
# ₹5,000–₹9,999	10%
# ₹10,000 or above	20%

# Display:
# - Original amount
# - Discount percentage
# - Discount amount
# - Final payable amount

amount = float(input("Enter shopping amount: "))

if amount >= 10000: 
  discount = 20
  discount_amount = (amount * discount) /100
elif amount >= 5000:
  discount = 10
  discount_amount = (amount * discount) /100
elif amount >= 1000:
  discount = 5
  discount_amount = (amount * discount) /100
else:
  discount = 0

final_amount = amount - discount_amount

print(f"Original Amount: {amount}")
print(f"Discount Percentage: {discount}")
print(f"Discount Amount: {discount_amount}")
print(f"Final Payable Amount: {final_amount}")

