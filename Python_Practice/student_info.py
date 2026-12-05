def student_details():
  name = input('Enter Name: ')
  roll_no = int(input('Enter Roll Number: '))

  sub1 = int(input('Enter Sub1 Marks: '))
  
  sub2 = int(input('Enter Sub2 Marks: '))
  
  sub3 = int(input('Enter Sub3 Marks: '))

  total_marks = sub1 + sub2 + sub3
  average = total_marks / 3

  print('---------------------')
  print(f'Name of Student: {name}')
  print('---------------------')
  print(f'Roll Number of Student: {roll_no}')
  print('---------------------')
  print(f'Total marks of Student: {total_marks}')
  print('---------------------')
  print(f'Average of Student: {average:.2f}')
  print('---------------------')


student_details()
