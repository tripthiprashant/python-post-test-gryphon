fn=input("enter the filename")
try:
  f=open(fn,'r')
  content=f.readlines()

  if len(content):
    print("total number of lines :",len(content))
  f.close()

except FileNotFoundError:
  print("file does not exist")

finally:
  print("Opertaion complete")