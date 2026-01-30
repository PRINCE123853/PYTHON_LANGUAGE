class Employee:
  language = "py"
  salary = 120000

employee1 = Employee()  
employee1.name = "prince"
employee1.language="java" #Note: Instance attributes, take preference over class attributes during assignment & retrieval.
print(employee1.name , employee1.salary, employee1.language)
