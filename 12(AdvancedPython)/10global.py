a = 89

def fun():
  global a # ye karke ham "a" ka new global value daal de rahe hai
  a = 3
  print(a)


fun()
print(a)