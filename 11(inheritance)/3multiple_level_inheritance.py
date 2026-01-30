class Employee:
  company = "ITC"
  salary = 120000
  def show(self):
    print(f"The name is {self.company} and the salary is {self.salary}")

class Coder(Employee):
  language = "java"
  def printLanguage(self):
   print(f"here is your alng {self.language}")

class Programmer(Coder): 
  company = "ITC Infotech"
  def shoLanguage(self):
    print(f"The name is {self.company} and he is good with {self.language}")


a = Employee()
b = Programmer()

b.show()
b.printLanguage()
b.shoLanguage()


# Employee ka sara properties coder me hoga aur coder ka sara propertties programmer me ho is hisab se programmer me sara properties hoga