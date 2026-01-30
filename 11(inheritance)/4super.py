class Employee:
 def __init__(self):
   print("constructor of Employee:")


class Coder(Employee):
 def __init__(self):
   print("constructor of coder:")
  

class Programmer(Coder): 
 def __init__(self):
   super().__init__()
   print("constructor of programmer:")


# a = Employee()
b = Programmer()
# c= Coder()


