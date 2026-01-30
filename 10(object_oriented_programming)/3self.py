class Employee:
  language = "py"
  salary = 120000
  
  def getInfo(self):#use kare ya na but self dena parega otjherwise error
    print(f"the lang is {self.language} and salary is {self.salary}")

  @staticmethod #agar static nhi dena chahte hai to
  def greet(): 
    print("good morning")

employee1 = Employee()  
employee1.language="java" 


employee1.getInfo()
# Employee.getInfo(employee1) #thi is meaning of above line only

employee1.greet()
