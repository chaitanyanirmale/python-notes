def calculator():
  a = int(input('Enter First Number: '))
  b = int(input('Enter Second Number: '))

  add = a + b
  sub = a - b
  multiply = a * b
  division = a / b

  print('---------------------------')
  print(f'Given Numbers: {a}, {b}')
  print('---------------------------')
  print(f'Addition of Numbers {add}') 
  print('---------------------------')
  print(f'Subtraction of Numbers {sub}') 
  print('---------------------------')
  print(f'Multiplication of Numbers {multiply}') 
  print('---------------------------')
  if b != 0:
    division = a / b
    print(f"Division: {division:.2f}")
  else:
    print("Division is not possible by zero.")

calculator()