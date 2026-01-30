class Employee:
  language = "py"
  salary = 120000
  
  def __init__(self,name , salary , language): # this type of method is called dunder methond identify by __dunder__, this will automatically call , jitna object banega utna baar call hoga ye
    self.name = name
    self.salary= salary
    self.language= language
    print("I am creating an object")
   
    
  # def getInfo(self):
  #   print(f"the lang is {self.language} and salary is {self.salary}")

  @staticmethod 
  def greet(): 
    print("good morning")

employee1 = Employee("harry" , 13000 , "javascript")  
# employee1.name="prince" 
print(employee1.name, employee1.salary, employee1.language)

# employee2 = Employee()  