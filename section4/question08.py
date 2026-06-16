import os

fn="employees.txt"

with open(fn,'w') as file:
  file.write("rahul-35000\n")
  file.write("priya-45000\n")
  file.write("rohan-55000\n")
  file.write("sneha-65000\n")
  file.write("amit-25000\n")

print('Initial File content')
with open(fn,'r') as file:
  print(file.read())

with open(fn,'a') as file:
  file.write("ram-65000\n")
  file.write("sita-75000\n")

print("update")
with open(fn,'r') as file:
  print(file.read())

if os.path.exists(fn):
  print("file exists")

  os.remove(fn)
  print("deleted")
else:
  print("file does not exist")

