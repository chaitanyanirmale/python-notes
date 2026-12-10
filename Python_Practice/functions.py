def add(a, b):
  return a + b

def subtract(a, b):
  return a - b

def multiply(a, b):
  return a * b

def divide(a, b):
  if b != 0:
    return a / b
  else:
    return 'Zero division Error!'

# print(add(10, 20))
# print(subtract(20, 10))
# print(multiply(5, 2))
# print(divide(10, 2))

#--------------------------------------------------

def even_odd(num):
  return 'Even' if num % 2 == 0 else 'Odd'

result = even_odd(10)
# print(result)
#--------------------------------------------------

def emp_salary(basic_salary, da, hra = 2000):
  return basic_salary + hra + da

total_salary = emp_salary(20000, 800, 3000)

print(total_salary)

#-------------------------------------------------

def student_details(name, marks):
    if marks < 0 or marks > 100:
        return f'{name}: Invalid Marks'
    elif marks >= 40:
        return f'{name}: Pass'
    else:
        return f'{name}: Fail'

result = student_details('Aakash', 75)
print(result)
  
