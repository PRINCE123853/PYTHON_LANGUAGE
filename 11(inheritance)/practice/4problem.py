class Employee:
  salary = 234
  increment = 20
  @property
  def salaryAfterIncrewment(self):
    return (self.salary + self.salary*(self.increment/100))
  
  @salaryAfterIncrewment.setter
  def salaryAfterIncrewment(self,salary):
    self.increment = ((salary/self.salary)-1)*100

e = Employee()
print(e.salaryAfterIncrewment) # value get ho raha hai 
e.salaryAfterIncrewment=280 #ye setter ke pass jayega kyuki ham value set kar rahe hai
print(e.increment)