from functools import reduce

l = [13325,3534,54,568807,7,564,6535,3565,680,7567]

def greater(a,b):
  if(a>b):
    return a
  return b

print(reduce(greater,l))

