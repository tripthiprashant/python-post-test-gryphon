student={"aryan","prashant","aditya","mohit","ankit","mohit"}
print(student)
student.add("priyanshi")
student.add("shreya")
print(student)

student1={
  'Rahul':65,
  'Priya':80,
  'Rohan':55,
  'Sneha':91
}
for name,marks in student1.items():
  if marks>=75:
    print(name,marks,"Distinction")
  elif marks>=60:
    print(name,marks," passed")
  else:
    print(name," fail")