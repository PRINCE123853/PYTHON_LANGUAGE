class TwoDVector:
  def __init__(self,i,j):
    self.i = i
    self.j = j
  def show(self):
    print(f"vector is : {self.i}i + {self.j}j")

class ThreeDVector(TwoDVector):
  def __init__(self,i1,j1,k):
   super().__init__(i1,j1) # prince = i,j variable se koi problem nhi hoga koi bhi variable ho
   self.k = k
  def show(self):
    print(f"vector is : {self.i}i + {self.j}j + {self.k}k")


a = TwoDVector(1,2)
a.show()
b= ThreeDVector(1,2,3)
b.show()