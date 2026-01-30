# class Complex:

#   def Number(self,r,i):
#     print(F"{r} + {i}i")

# C1 = Complex()
# C1.Number(4,5)
  




#agar __add__ is type ke function kaise kam karte hai nhi pata hai to is code se 100% clear ho jayega

class Complex:
  def __init__(self,r,i):
    self.r=r
    self.i=i

  def __add__(self,c2):
    return Complex(self.r + c2.r , self.i + c2.i)
  """
    def __add__(c1,c2): # this and above 2 line are same meaning
    return Complex(c1.r + c2.r , c1.i + c2.i)
  """

  def __mul__(self,c2):
   real_part = self.r * c2.r - self.i * c2.i
   imag_part = self.r * c2.i + self.i * c2.r
   return Complex(real_part , imag_part)


  def __str__(self): #iske bare me thoda jayada explore karo kyuki sab function ka kaam karne ke baad vakue fianl retirn karne me kaam aata hai
    return f"{self.r} + {self.i}i"

C1 = Complex(4,5)
C2 = Complex(3,7)
print(C1 + C2)
print(C1 * C2)