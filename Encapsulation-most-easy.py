class Student:
  def __init__(self):
    self.__name = ""

  #getter function
  def getname(self):
    return self.__name

  def setname(self, name):
    self.__name = name

s = Student()
s.setname("David")
name = s.getname()
print(name)
