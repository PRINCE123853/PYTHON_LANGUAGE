class Employee:
  salary = 234
  increment = 20
  @property
  def salaryAfterIncrewment(self):
    return (self.salary + self.salary*(self.increment/100))
    
    #main complete code next me hai
  
e = Employee()
print(e.salaryAfterIncrewment)