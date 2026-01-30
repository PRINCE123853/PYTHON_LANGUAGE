class Number:
  def __init__(self,n):
    self.n = n

  def __add__(self,num):
    return self.n + num.n


n = Number(1)
m = Number(2)
print(n+m)  

#simple hai complecated mat karna samajhane me


"""
class Box:
    def __init__(self, value):
        self.value = value

    def __add__(self, other_box):
        return self.value + other_box.value


box1 = Box(5) #box1.value=5 , simple baat hai jaise hi ye line aayega init automatically chal jayega aur self ka matlab hota hai ki khud me hi value assign karte hai usei type boz1.value ban jayega
box2 = Box(7)#box2.value=7

print(box1 + box2)

"""