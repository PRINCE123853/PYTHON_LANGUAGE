class Calculator:
  def __init__(self,n):
    self.number=n
  def squre(self):
    print(f"The squre of number {self.number} = {self.number*self.number}")
  def cube(self):
    print(f"The cube of number {self.number} = {self.number*self.number*self.number}")
  def squreroot(self):
    print(f"The squre root of number {self.number} = {self.number**1/2}")

  @staticmethod
  def hello():
    print("Hello there!")

a = Calculator(4)
# print(a.number)
a.squre()
a.cube()
a.squreroot()
a.hello()