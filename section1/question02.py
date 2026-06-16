class Person:
  def walk(self):
    print("walks")
  def talk(self):
    print("talks")

class Teacher(Person):
  def teach(self):
    print("teachs")

class Student(Person):
  def study(self):
    print('study')

std=Student()
std.study()
std.talk()
std.walk()
print("\n")
t=Teacher()
t.talk()
t.walk()
t.teach()

