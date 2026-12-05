def employee_details():
  emp_name = input('Enter the name of employee: ')
  basic_salary = float(input('Enter the basic salary of employee: '))
  hra = float(input('Enter HRA: '))
  da = float(input('Enter DA: '))

  total_salary = basic_salary + hra + da

  print("---------------------------")
  print(f"Employee Name: {emp_name}")
  print(f"Basic Salary: {basic_salary:.2f}")
  print(f"HRA: {hra:.2f}")
  print(f"DA: {da:.2f}")
  print(f"Total Salary: {total_salary:.2f}")
  print("---------------------------")

employee_details()