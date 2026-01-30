def divisibles(n):
  if(n%5==0):
    return True
  return False

a = [13325,3534,54,568807,7,564,6535,3565,680,7567]

f = list(filter(divisibles,a))
print(f)