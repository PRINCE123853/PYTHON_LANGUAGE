class Employee:
  company = "ITC"
  def show(self):
    print(f"The name is {self.name} and the salary is {self.salary}")

# class Programmer:
#   company = "ITC Infotech"
#   def show(self):
#     print(f"The name is {self.name} and the salary is {self.salary}")

#   def show(self):
#     print(f"The name is {self.name} and he is good with {self.language}")

class Programmer(Employee): # ye inharite kar liya upar bale class ka functions bhi
  company = "ITC Infotech" #agar yaha nhi denge to upar bala ka hi ITC le lega because inheritance
  def shoLanguage(self):
    print(f"The name is {self.name} and he is good with {self.language}")


a = Employee()
b = Programmer()

print(a.company,b.company)