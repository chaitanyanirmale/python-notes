# Exercise 1 – Print numbers
# Create a program that:
# - Prints numbers from 1 to 100 using a for loop.
# - Prints numbers from 100 to 1 using a while loop.

for i in range(1, 101):
  print(i)

count = 100
while count > 0:
  print(count)
  count -= 1

# -------------------------------------------------
# Exercise 2 – Multiplication table
# Create a program that:
# - Accepts a number from the user.
# - Prints its multiplication table from 1 to 10.

num = int(input('Enter the number: '))

for i in range(1, 11):
  print(f'{num} x {i} = {num * i}')

# -----------------------------------------------
# Exercise 3 – Sum of numbers
# Create a program that:
# - Accepts a positive integer n.
# - Calculates the sum of all numbers from 1 to n.
# - Displays the final sum.
# Example: n = 5
# Result: 1 + 2 + 3 + 4 + 5 = 15
# Bonus: Solve it using both for and while loops.

n = int(input('Enter the number: '))

# Using for loop
total = 0
for i in range(1, n + 1):
    total += i

print(f"Sum using for loop = {total}")

# Using while loop
total = 0
i = 1

while i <= n:
    total += i
    i += 1

print(f"Sum using while loop = {total}")

#---------------------------------------------------
# Exercise 4 – Even and odd numbers
# Create a program that:
# - Accepts a number n.
# - Prints all even numbers from 1 to n.
# - Prints all odd numbers from 1 to n.
# Use a loop and the modulus operator.

num = int(input('Enter the number: '))

even_num = []
odd_num = []
for i in range(1, num+1):
  if i % 2 == 0:
    even_num.append(i)
  else:
    odd_num.append(i)

print('Even Numbers:', *even_num)
print('Odd Numbers:', *odd_num)

#------------------------------------------------

# Exercise 5 – Number guessing game
# Create a simple number guessing game:
# - Set a secret number, for example 7.
# - Ask the user to guess the number.
# - If the guess is too high, print Too high.
# - If the guess is too low, print Too low.
# - If correct, print Correct! You guessed the number.
# - Stop the loop when the user guesses correctly.
# Bonus: Count how many attempts the user takes.


import random

random_number = random.randint(1, 10)
attempts = 0

while True:
    guess = int(input("Guess the number: "))
    attempts += 1
    if guess > random_number:
        print("Too high")
    elif guess < random_number:
        print("Too low")
    else:
        print("Correct! You guessed the number")
        break

print(f"Total attempts: {attempts}")

  